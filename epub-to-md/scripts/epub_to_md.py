"""Conservative EPUB conversion with independent rendered-content verification."""
from __future__ import annotations

import argparse
import copy
import hashlib
import html
import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from bs4 import BeautifulSoup, Comment, NavigableString, Tag
from markdown_it import MarkdownIt

VERSION = "1.0.1"
NS = {"c": "urn:oasis:names:tc:opendocument:xmlns:container",
      "o": "http://www.idpf.org/2007/opf"}
PARSER = MarkdownIt("commonmark", {"html": True}).enable("table")
SAFE_TAGS = set("body div section article main header footer aside nav p h1 h2 h3 h4 h5 h6 "
                "span a b strong i em u s del strike sub sup small mark abbr cite q time "
                "code pre kbd samp var br hr wbr img figure figcaption blockquote ul ol li "
                "dl dt dd table caption colgroup col thead tbody tfoot tr td th address "
                "ruby rt rp bdi bdo ins center font".split())
SAFE_ATTRS = {"id", "href", "src", "alt", "title", "width", "height", "colspan", "rowspan",
              "scope", "headers", "start", "value", "reversed", "dir", "lang", "datetime"}
FLOW_CONTAINERS = set("body div section article main header footer aside nav center blockquote".split())
BLOCK_TAGS = FLOW_CONTAINERS | set("p h1 h2 h3 h4 h5 h6 ul ol li dl dt dd pre figure figcaption address table hr".split())
PROFILE_KEYS = {"heading_selectors", "bold_selectors", "italic_selectors",
                "underline_selectors", "toc_selectors"}


class ConversionError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ConversionError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def text(value):
    return re.sub(r"\s+", "", str(value))


def plain(node):
    return re.sub(r"\s+", " ", node.get_text()).strip()


def local_path(base, ref):
    parsed = urlsplit(ref)
    require(not parsed.scheme and not parsed.netloc and not parsed.query,
            f"Expected a local resource without query: {ref}")
    raw = unquote(parsed.path)
    require("\\" not in raw and "\x00" not in raw and not raw.startswith("/"),
            f"Unsafe archive reference: {ref}")
    result = posixpath.normpath(posixpath.join(posixpath.dirname(base), raw))
    require(result not in {"", ".", ".."} and not result.startswith("../"),
            f"Reference escapes archive: {ref}")
    return result


def load_profile(path=None):
    profile = json.loads(Path(path).read_text(encoding="utf-8-sig")) if path else {}
    require(isinstance(profile, dict) and not (set(profile) - PROFILE_KEYS), "Invalid profile keys")
    for key, value in profile.items():
        if key == "heading_selectors":
            require(isinstance(value, dict), "heading_selectors must be an object")
            require(all(isinstance(s, str) and type(n) is int and 1 <= n <= 6
                        for s, n in value.items()), "Invalid heading selectors")
        else:
            require(isinstance(value, list) and all(isinstance(s, str) for s in value),
                    f"{key} must be a list of selectors")
    probe = BeautifulSoup("<body/>", "xml")
    for value in profile.values():
        for selector in value:
            probe.select(selector)  # Validate syntax, never evaluate book-provided code.
    return profile


class Book:
    def __init__(self, source):
        self.source = Path(source).resolve()
        self.source_hash = sha(self.source.read_bytes())
        self.z = zipfile.ZipFile(self.source)
        try:
            infos = self.z.infolist()
            require(len(infos) <= 20000, "Archive has too many entries")
            require(sum(i.file_size for i in infos) <= 512 * 1024 * 1024, "Archive exceeds 512 MiB")
            require(all(i.file_size <= 64 * 1024 * 1024 for i in infos), "Entry exceeds 64 MiB")
            names = [i.filename for i in infos]
            require(len(names) == len(set(names)), "Duplicate ZIP member names")
            for name in names:
                require("\\" not in name and not name.startswith("/") and
                        ".." not in name.split("/") and "\x00" not in name,
                        f"Unsafe ZIP member: {name}")
            require(not any(i.flag_bits & 1 for i in infos), "Encrypted ZIP is unsupported")
            if "META-INF/encryption.xml" in names:
                encryption = self.xml("META-INF/encryption.xml")
                require(not any(e.tag.split("}")[-1] == "EncryptedData" for e in encryption.iter()),
                        "EPUB declares encrypted resources; no DRM or deobfuscation is attempted")
            container = self.xml("META-INF/container.xml")
            root = container.find("c:rootfiles/c:rootfile", NS)
            require(root is not None, "No OPF rootfile")
            self.opf = local_path("container.xml", root.get("full-path", ""))
            package = self.xml(self.opf)
            self.manifest = {}
            for item in package.findall("o:manifest/o:item", NS):
                identifier = item.get("id")
                require(identifier and identifier not in self.manifest, "Duplicate/missing manifest ID")
                entry = dict(item.attrib)
                entry["path"] = local_path(self.opf, entry["href"])
                self.manifest[identifier] = entry
            self.documents = []
            paths = set()
            for n, ref in enumerate(package.findall("o:spine/o:itemref", NS), 1):
                require(ref.get("idref") in self.manifest, "Spine references missing manifest item")
                entry = self.manifest[ref.get("idref")]
                require(entry.get("media-type") in {"application/xhtml+xml", "text/html"},
                        f"Unsupported spine type: {entry.get('media-type')}")
                path = entry["path"]
                require(path not in paths, f"Repeated spine document: {path}")
                paths.add(path)
                self.xml(path)  # Strict parse first; do not silently repair malformed XHTML.
                soup = BeautifulSoup(self.read(path), "xml")
                require(soup.body is not None, f"Missing body: {path}")
                self.documents.append({"path": path, "prefix": f"s{n:04d}", "body": soup.body,
                                       "linear": ref.get("linear", "yes")})
            require(self.documents, "Empty spine")
            self.title = next((e.text for e in package.iter()
                               if e.tag.split("}")[-1] == "title" and e.text), self.source.stem)
            self.images = {}
            for entry in self.manifest.values():
                if entry.get("media-type", "").startswith("image/"):
                    path = entry["path"]
                    ext = posixpath.splitext(path)[1].lower()
                    require(re.fullmatch(r"\.[a-z0-9]{1,8}", ext) is not None,
                            f"Unsafe/missing image extension: {path}")
                    self.images[path] = f"images/{sha(path.encode())[:20]}{ext}"
            require(len(self.images.values()) == len(set(self.images.values())), "Asset name collision")
        except Exception:
            self.z.close()
            raise

    def close(self):
        self.z.close()

    def read(self, path):
        try:
            return self.z.read(path)
        except KeyError as exc:
            raise ConversionError(f"Missing ZIP resource: {path}") from exc

    def xml(self, path):
        data = self.read(path)
        require(b"<!ENTITY" not in data.upper() and b"<!DOCTYPE" not in data.upper(),
                f"DTD/entity declarations are unsupported: {path}")
        try:
            return ET.fromstring(data)
        except ET.ParseError as exc:
            raise ConversionError(f"Malformed XML in {path}: {exc}") from exc

    def inspect(self):
        sections = []
        for doc in self.documents:
            body = doc["body"]
            classes = Counter()
            for node in body.find_all(True):
                value = node.get("class", [])
                classes.update(value.split() if isinstance(value, str) else value)
            sections.append({"path": doc["path"], "linear": doc["linear"],
                             "characters": len(body.get_text()),
                             "tags": dict(Counter(t.name for t in body.find_all(True))),
                             "classes": dict(classes.most_common(40)),
                             "headings": [plain(t) for t in body.find_all(re.compile(r"^h[1-6]$"))][:40],
                             "block_samples": [str(t)[:450] for t in body.find_all(["p", "table"])][:8],
                             "table_shapes": [{"rows": len(t.find_all("tr")),
                                               "cells": len(t.find_all(["td", "th"])),
                                               "merged": bool(t.find(attrs={"colspan": True}) or
                                                              t.find(attrs={"rowspan": True})),
                                               "nested": bool(t.find("table"))}
                                              for t in body.find_all("table")]})
        spine = {d["path"] for d in self.documents}
        return {"source": str(self.source), "source_sha256": self.source_hash, "title": self.title,
                "opf": self.opf, "spine_sections": sections, "image_assets": self.images,
                "css_files": [e["path"] for e in self.manifest.values() if e.get("media-type") == "text/css"],
                "navigation_files": [e["path"] for e in self.manifest.values()
                                     if "nav" in e.get("properties", "").split() or
                                     e.get("media-type") == "application/x-dtbncx+xml"],
                "non_spine_xhtml": [e["path"] for e in self.manifest.values()
                                    if e.get("media-type") == "application/xhtml+xml" and e["path"] not in spine]}


def semantic_stream(root, resolve_image=lambda src: src):
    parts = []
    for node in root.descendants:
        if isinstance(node, Comment):
            continue
        if isinstance(node, NavigableString):
            parts.append(text(node))
        elif isinstance(node, Tag) and node.name in {"img", "image"}:
            src = node.get("src") or node.get("xlink:href") or node.get("href")
            require(src is not None, "Image has no resource reference")
            parts.append("\x00IMAGE:" + resolve_image(src) + "\x00")
    return "".join(parts)


def reading_blocks(root):
    """Compare reading units independently of Markdown emission and wrapper tags."""
    blocks, pending = [], []

    def flush():
        value = "".join(pending)
        if value:
            blocks.append(value)
        pending.clear()

    for node in root.children:
        if isinstance(node, Comment):
            continue
        if isinstance(node, Tag) and node.name in BLOCK_TAGS:
            flush()
            if node.name in FLOW_CONTAINERS:
                blocks.extend(reading_blocks(node))
            else:
                value = semantic_stream(node)
                if value:
                    blocks.append(value)
        elif isinstance(node, NavigableString):
            pending.append(text(node))
        elif isinstance(node, Tag):
            if node.name in {"img", "image"}:
                pending.append("\x00IMAGE:" + node.get("src", "") + "\x00")
            else:
                pending.append(semantic_stream(node))
    flush()
    return blocks


def verify_equal(expected, actual, label):
    if expected != actual:
        index = next((i for i, (a, b) in enumerate(zip(expected, actual)) if a != b),
                     min(len(expected), len(actual)))
        raise ConversionError(f"{label} mismatch at {index}: " + json.dumps(
            {"expected": expected[max(0, index-60):index+120],
             "actual": actual[max(0, index-60):index+120]}, ensure_ascii=True))


def escape_md(value):
    value = re.sub(r"\s+", " ", str(value))
    value = html.escape(value, quote=False)
    # Includes numbers' punctuation and quote/list markers, including in blockquotes.
    return re.sub(r"([\\`*_{}\[\]|#!~>+\-.()])", r"\\\1", value)


class Converter:
    def __init__(self, book, mode="markdown", profile=None):
        self.book, self.mode, self.profile = book, mode, profile or {}
        self.warnings = ["CSS cascade, fonts, pseudo-elements and layout are not fully evaluated.",
                         "Text verification ignores whitespace; emphasis and app rendering need review."]
        self.stats = Counter()
        self.ids, self.target_headings = {}, {}
        self.bodies = {}
        headings = []
        for doc in book.documents:
            body = copy.deepcopy(doc["body"])
            self.apply_profile(body)
            self.bodies[doc["path"]] = body
            prefix = doc["prefix"]
            self.ids[(doc["path"], "")] = prefix
            for tag in [body, *body.find_all(True)]:
                if tag.has_attr("id"):
                    key = (doc["path"], tag["id"])
                    require(key not in self.ids, f"Duplicate/empty source ID: {key}")
                    self.ids[key] = prefix + "-" + sha(tag["id"].encode())[:20]
                    if re.fullmatch(r"h[1-6]", tag.name):
                        self.target_headings[self.ids[key]] = plain(tag)
                if re.fullmatch(r"h[1-6]", tag.name):
                    headings.append(plain(tag))
            if doc["linear"] == "no":
                self.warnings.append(f"Included non-linear spine item: {doc['path']}")
        self.heading_counts = Counter(headings)
        all_ids = list(self.ids.values())
        require(len(all_ids) == len(set(all_ids)), "Generated anchor collision")
        extra = book.inspect()["non_spine_xhtml"]
        if extra:
            self.warnings.append("Non-spine XHTML not appended: " + ", ".join(extra))

    def apply_profile(self, body):
        for selector, number in self.profile.get("heading_selectors", {}).items():
            for node in body.select(selector):
                require(node.name in {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6"},
                        f"Heading selector must match a text block: {selector}")
                require(not node.find(["p", "div", "table", "ul", "ol"]),
                        f"Heading selector matched a container: {selector}")
                node.name = f"h{number}"
        for key, attr in [("bold_selectors", "data-bold"), ("italic_selectors", "data-italic"),
                          ("underline_selectors", "data-underline"), ("toc_selectors", "data-toc")]:
            for selector in self.profile.get(key, []):
                for node in body.select(selector):
                    node[attr] = "yes"

    def image_target(self, base, ref):
        path = local_path(base, ref)
        require(not urlsplit(ref).fragment, f"Image fragments unsupported: {ref}")
        require(path in self.book.images, f"Image missing from manifest: {path}")
        return self.book.images[path]

    def prepare(self, doc):
        path = doc["path"]
        body = copy.deepcopy(self.bodies[path])
        for svg in list(body.find_all("svg")):
            children = [t for t in svg.find_all(True)]
            allowed = {"width", "height", "viewBox", "preserveAspectRatio", "version", "xmlns", "xmlns:xlink"}
            require(len(children) == 1 and children[0].name == "image" and not svg.get_text(strip=True)
                    and not (set(svg.attrs) - allowed), f"Unsupported inline SVG content: {path}")
            image = children[0]
            require(set(image.attrs) <= {"width", "height", "href", "xlink:href"},
                    f"Unsupported SVG image attributes: {path}")
            replacement = BeautifulSoup("", "html.parser").new_tag("img")
            replacement["src"] = image.get("xlink:href") or image.get("href")
            for key in ("width", "height"):
                if image.has_attr(key):
                    replacement[key] = image[key]
            replacement["alt"] = ""
            svg.replace_with(replacement)
            self.stats["svg_image_wrappers_unwrapped"] += 1
        for node in [body, *list(body.find_all(True))]:
            require(node.name in SAFE_TAGS, f"Unsupported element <{node.name}> in {path}")
            require(not any(k.lower().startswith("on") for k in node.attrs),
                    f"Active event handler on <{node.name}> in {path}")
            require(not node.has_attr("srcset"), f"Responsive image srcset unsupported: {path}")
            if node.has_attr("id"):
                node["id"] = self.ids[(path, node["id"])]
            if node.has_attr("headers"):
                node["headers"] = " ".join(self.ids[(path, i)] for i in str(node["headers"]).split())
            if node.name == "img":
                node["src"] = self.image_target(path, node.get("src", ""))
            if node.has_attr("href"):
                parsed = urlsplit(node["href"])
                if parsed.scheme or parsed.netloc:
                    require(parsed.scheme.lower() in {"http", "https", "mailto", "tel"} or
                            (not parsed.scheme and bool(parsed.netloc)),
                            f"Unsafe/unsupported link: {node['href']}")
                else:
                    target = local_path(path, parsed.path) if parsed.path else path
                    key = (target, unquote(parsed.fragment))
                    require(not parsed.query and key in self.ids,
                            f"Unresolved internal link from {path}: {node['href']}")
                    node["href"] = "#" + self.ids[key]
            style = node.get("style", "").lower()
            require(not re.search(r"(?:url\s*\(|expression\s*\(|content\s*:)", style),
                    f"CSS-generated/active content needs explicit handling: {path}")
            bold = node.name in {"b", "strong"} or node.has_attr("data-bold") or bool(
                re.search(r"font-weight\s*:\s*(?:bold(?:er)?|[6-9]00)\b", style))
            italic = node.name in {"i", "em"} or node.has_attr("data-italic") or bool(
                re.search(r"font-style\s*:\s*(?:italic|oblique)\b", style))
            underline = node.name == "u" or node.has_attr("data-underline") or bool(
                re.search(r"text-decoration(?:-line)?\s*:[^;]*underline", style))
            toc = node.has_attr("data-toc") or "toc" in str(node.get("epub:type", "")).split()
            node.attrs = {k: v for k, v in node.attrs.items() if k in SAFE_ATTRS}
            if toc:
                node["data-toc"] = "yes"  # Internal marker, stripped from serialized HTML.
            # Move semantic emphasis into tags before stripping publisher classes/styles.
            if node.name in {"b", "strong", "i", "em", "u"}:
                node.name = "span"
            for enabled, name in [(underline, "u"), (italic, "em"), (bold, "strong")]:
                if enabled:
                    wrapper = BeautifulSoup("", "html.parser").new_tag(name)
                    for child in list(node.contents):
                        wrapper.append(child.extract())
                    node.append(wrapper)
        return body

    @staticmethod
    def anchor(node):
        return '<a id="' + html.escape(node["id"], quote=True) + '"></a>' if node.has_attr("id") else ""

    @staticmethod
    def raw(node):
        clone = copy.deepcopy(node)
        for tag in [clone, *clone.find_all(True)]:
            tag.attrs.pop("data-toc", None)
        return str(clone)

    def wiki(self, heading, label):
        return (self.mode == "obsidian" and self.heading_counts[heading] == 1 and
                not re.search(r"[\[\]|#^\n]", heading + label))

    def inline(self, node, html_emphasis=False):
        if isinstance(node, Comment):
            return ""
        if isinstance(node, NavigableString):
            return escape_md(node)
        if not isinstance(node, Tag):
            return ""
        anchor = self.anchor(node)
        if node.name == "img":
            attrs = set(node.attrs) - {"src", "alt", "id"}
            if attrs:
                return self.raw(node)
            return anchor + "![" + escape_md(node.get("alt", "")) + "](" + quote(node["src"], safe="/.") + ")"
        if node.name == "br":
            return anchor + "<br>"
        if node.name in {"code", "kbd", "samp", "var", "ruby", "q", "sub", "sup", "u", "small",
                         "s", "del", "strike", "mark", "abbr", "cite", "time", "bdi", "bdo", "ins"}:
            # Raw inline code preserves whitespace and literal Markdown characters.
            return self.raw(node)
        content = "".join(self.inline(c, html_emphasis) for c in node.children)
        if node.name in {"strong", "em"}:
            match = re.fullmatch(r"(\s*)(.*?)(\s*)", content, re.S)
            core = match[2]
            if not core:
                return anchor + content
            if html_emphasis or not (core[0].isalnum() and core[-1].isalnum()):
                return anchor + f"<{node.name}>" + content + f"</{node.name}>"
            marker = "**" if node.name == "strong" else "*"
            return anchor + match[1] + marker + core + marker + match[3]
        if node.name == "a" and node.has_attr("href"):
            href = node["href"]
            target = self.target_headings.get(href[1:]) if href.startswith("#") else None
            label = plain(node)
            if target and self.wiki(target, label) and not node.find(True):
                return anchor + "[[#" + target + "|" + label + "]]"
            title = ' "' + html.escape(node["title"], quote=True) + '"' if node.has_attr("title") else ""
            return anchor + "[" + content + "](<" + quote(href, safe="/#:%?=&@+;,~!$'()*[]") + ">" + title + ")"
        if node.name in {"span", "a", "font", "wbr"}:
            return anchor + content
        return self.raw(node)

    def table(self, node, html_emphasis):
        rows = node.find_all("tr")
        cells = [r.find_all(["td", "th"], recursive=False) for r in rows]
        simple = (rows and cells[0] and len({len(r) for r in cells}) == 1 and
                  not node.find("table") and not node.find("caption") and
                  not node.find("colgroup") and not node.find("col") and
                  (all(c.name == "th" for c in cells[0]) or
                   all(c.name == "td" for c in cells[0])) and
                  all(c.name == "td" for row in cells[1:] for c in row) and
                  all(set(c.attrs) <= {"colspan", "rowspan"} and
                      c.get("colspan", "1") == "1" and c.get("rowspan", "1") == "1" and
                      all(t.name in {"span", "strong", "em", "b", "i", "u", "sub", "sup", "br", "a", "img", "code"}
                          and not t.has_attr("id") for t in c.find_all(True))
                      for row in cells for c in row) and not node.has_attr("id") and
                  all(not r.attrs for r in rows))
        if not simple:
            self.stats["html_tables"] += 1
            return "\n\n" + self.raw(node) + "\n\n"
        values = [["".join(self.inline(c, html_emphasis) for c in cell.children).strip()
                   .replace("\n", " ") for cell in row] for row in cells]
        values = [[re.sub(r"(?<!\\)\|", "&#124;", value) for value in row] for row in values]
        # If there is no actual header, do not promote a data row to a heading.
        if not all(cell.name == "th" for cell in cells[0]):
            values.insert(0, [""] * len(cells[0]))
            self.stats["generated_header_cells"] += len(cells[0])
        self.stats["markdown_tables"] += 1
        lines = ["| " + " | ".join(values[0]) + " |", "| " + " | ".join(["---"] * len(values[0])) + " |"]
        lines.extend("| " + " | ".join(row) + " |" for row in values[1:])
        return "\n\n" + "\n".join(lines) + "\n\n"

    def block(self, node, html_emphasis=False, in_toc=False):
        if isinstance(node, Comment):
            return ""
        if isinstance(node, NavigableString):
            return escape_md(node) if str(node).strip() else ""
        in_toc = in_toc or node.has_attr("data-toc")
        anchor = self.anchor(node)
        if node.name == "table":
            return self.table(node, html_emphasis)
        if node.name in {"ul", "ol", "dl", "pre", "figure", "address"}:
            return "\n\n" + self.raw(node) + "\n\n"
        if node.name in {"body", "div", "section", "article", "main", "header", "footer", "aside", "nav", "center"}:
            parts, pending = [], []

            def flush():
                content = "".join(pending).strip()
                if content:
                    parts.append("\n\n" + content + "\n\n")
                pending.clear()

            for child in node.children:
                if isinstance(child, Tag) and child.name in BLOCK_TAGS:
                    flush()
                    parts.append(self.block(child, html_emphasis, in_toc))
                else:
                    pending.append(self.inline(child, html_emphasis))
            flush()
            return "\n\n" + anchor + "\n\n" + "".join(parts) + "\n\n"
        if node.name == "blockquote":
            content = "".join(self.block(c, html_emphasis, in_toc) for c in node.children).strip()
            return "\n\n" + (anchor + "\n\n" if anchor else "") + "\n".join(
                "> " + line for line in content.splitlines()) + "\n\n"
        if node.name == "hr":
            return "\n\n" + anchor + "\n\n---\n\n"
        if node.name == "p" or re.fullmatch(r"h[1-6]", node.name):
            content = "".join(self.inline(c, html_emphasis) for c in node.children).strip()
            if re.fullmatch(r"h[1-6]", node.name):
                # Drop redundant emphasis only, retaining links/images and source anchors.
                content = re.sub(r"</?(?:strong|em)>", "", content)
                content = "#" * int(node.name[1]) + " " + content
            elif in_toc and not node.find("a") and not node.find("img"):
                label = plain(node)
                if label in self.heading_counts and self.wiki(label, label):
                    content = "[[#" + label + "|" + label + "]]"
                    self.stats["contents_wikilinks_added"] += 1
            return "\n\n" + (anchor + "\n\n" if anchor else "") + content + "\n\n"
        if node.name == "img":
            return "\n\n" + self.inline(node, html_emphasis) + "\n\n"
        return "\n\n" + self.raw(node) + "\n\n"

    def rendered(self, markdown):
        if self.mode == "obsidian":
            # Validate targets independently; CommonMark itself does not implement wikilinks.
            def wiki(match):
                heading, label = match[1], match[2]
                require(self.heading_counts[heading] == 1, f"Ambiguous wikilink: {heading}")
                return "[" + escape_md(label) + "](<#" + quote(heading, safe="") + ">)"
            markdown = re.sub(r"\[\[#([^|\]\n]+)\|([^\]\n]+)\]\]", wiki, markdown)
        return BeautifulSoup(PARSER.render(markdown), "html.parser")

    def verify_structure(self, expected, actual):
        require(reading_blocks(expected) == reading_blocks(actual), "Reading block boundaries changed")
        ids = [t["id"] for t in actual.find_all(id=True)]
        require(len(ids) == len(set(ids)), "Duplicate output anchors")
        require(Counter(t["id"] for t in expected.find_all(id=True)) == Counter(ids), "Anchor mismatch")
        source_links = [t["href"] for t in expected.find_all("a", href=True)]
        output_links = [t["href"] for t in actual.find_all("a", href=True)]
        # Obsidian links to unique headings are checked separately from HTML anchors.
        normalized = []
        for href in source_links:
            target = self.target_headings.get(href[1:]) if href.startswith("#") else None
            normalized.append("#" + quote(target, safe="") if target and self.mode == "obsidian" else href)
        normalized_output = []
        for href in output_links:
            target = self.target_headings.get(href[1:]) if href.startswith("#") else None
            normalized_output.append("#" + quote(target, safe="") if target and self.mode == "obsidian" else href)
        # Added contents links have no source href, but must resolve to unique headings.
        extras = Counter(normalized_output) - Counter(normalized)
        require(sum(extras.values()) == self.stats["contents_wikilinks_added"],
                "Unexpected number of generated contents links")
        for href, count in extras.items():
            require(self.mode == "obsidian" and href.startswith("#") and
                    self.heading_counts[unquote(href[1:])] == 1,
                    f"Unexpected output link: {href}")
        require(not (Counter(normalized) - Counter(normalized_output)), "Source hyperlink lost")
        # Check relative order, not just link counts. Additional TOC links may be interleaved.
        cursor = iter(normalized_output)
        require(all(any(found == wanted for found in cursor) for wanted in normalized),
                "Source hyperlink order changed")
        for href in output_links:
            if href.startswith("#"):
                require(href[1:] in ids or (self.mode == "obsidian" and
                        self.heading_counts[unquote(href[1:])] == 1), f"Broken output link: {href}")
        before = expected.find_all("table")
        after = actual.find_all("table")
        require(len(before) == len(after), "Table count changed")
        for name in ["ul", "ol", "li", "dl", "dt", "dd", "pre", "code", "blockquote"]:
            require(len(expected.find_all(name)) == len(actual.find_all(name)),
                    f"Structural element count changed: {name}")
        generated = 0
        for source, output in zip(before, after):
            a = source.find_all(["td", "th"])
            b = output.find_all(["td", "th"])
            difference = len(b) - len(a)
            if difference:
                require(difference > 0 and all(not plain(c) for c in b[:difference]),
                        "Unexpected generated table cells")
                generated += difference
                b = b[difference:]
            require(len(output.find_all("tr")) == len(source.find_all("tr")) + bool(difference),
                    "Table row count changed")
            require(len(a) == len(b), "Table cell count changed")
            for left, right in zip(a, b):
                require(left.name == right.name, "Table cell role changed")
                verify_equal(semantic_stream(left), semantic_stream(right), "Table cell")
                for key in ("rowspan", "colspan"):
                    require(str(left.get(key, "1")) == str(right.get(key, "1")), "Merged cell changed")
        return {"anchors": len(ids), "source_links": len(source_links), "output_links": len(output_links),
                "generated_header_cells": generated,
                "source_table_cells": len(expected.find_all(["td", "th"])),
                "output_table_cells": len(actual.find_all(["td", "th"])),
                "html_anchor_links_requiring_app_test": sum(h.startswith("#") and h[1:] in ids for h in output_links)}

    def validate_svg_asset(self, path, data):
        if not path.lower().endswith(".svg"):
            return
        require(b"<!DOCTYPE" not in data.upper() and b"<!ENTITY" not in data.upper(), "Unsafe SVG declarations")
        root = ET.fromstring(data)
        for tag in root.iter():
            require(tag.tag.split("}")[-1] not in {"script", "foreignObject", "style", "animate", "set"},
                    f"Active or CSS-dependent SVG asset: {path}")
            for key, value in tag.attrib.items():
                require(not key.lower().startswith("on"), f"Active SVG handler: {path}")
                if key.split("}")[-1] in {"href", "src"}:
                    require(value.startswith("#"), f"SVG dependency unsupported: {path}")
                for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)", value, re.I):
                    require(ref.startswith("#"), f"SVG CSS dependency unsupported: {path}")

    def run(self, output=None, dry_run=False):
        folder = Path(output).resolve() if output else self.book.source.with_name(self.book.source.stem + " Markdown")
        require(not folder.exists(), f"Refusing to overwrite existing output: {folder}")
        sections, references, section_reports = [], [], []
        for doc in self.book.documents:
            body = self.prepare(doc)
            expected = semantic_stream(doc["body"], lambda src: self.image_target(doc["path"], src))
            verify_equal(expected, semantic_stream(body), "Preparation " + doc["path"])
            saved_stats = self.stats.copy()
            candidate = '<a id="' + doc["prefix"] + '"></a>\n\n' + self.block(body).strip()
            actual = self.rendered(candidate)
            if semantic_stream(actual) != expected:
                # Markdown delimiter ambiguity must not corrupt text. Retain HTML emphasis.
                self.stats = saved_stats
                candidate = '<a id="' + doc["prefix"] + '"></a>\n\n' + self.block(body, html_emphasis=True).strip()
                actual = self.rendered(candidate)
                self.warnings.append("Retained HTML emphasis after delimiter ambiguity: " + doc["path"])
            verify_equal(expected, semantic_stream(actual), "Rendered section " + doc["path"])
            sections.append(candidate)
            references.append('<a id="' + doc["prefix"] + '"></a>' + self.raw(body))
            section_reports.append({"source": doc["path"], "linear": doc["linear"],
                                    "text_and_image_order_verified": True,
                                    "image_occurrences": len(body.find_all("img")),
                                    "tables": len(body.find_all("table"))})
        markdown = "\n\n".join(sections) + "\n"
        # Preserve original punctuation through an entity instead of changing its meaning.
        markdown = markdown.replace(chr(0x2014), "&#8212;")
        reference = BeautifulSoup("".join(references), "html.parser")
        rendered = self.rendered(markdown)
        verify_equal(semantic_stream(reference), semantic_stream(rendered), "Joined document")
        structure = self.verify_structure(reference, rendered)
        expected_images = [i["src"] for i in reference.find_all("img")]
        require(expected_images == [i["src"] for i in rendered.find_all("img")], "Image sequence changed")
        assets, hashes = {}, {}
        for path, target in self.book.images.items():
            data = self.book.read(path)
            self.validate_svg_asset(path, data)
            assets[target], hashes[target] = data, sha(data)
        require(all(src in assets for src in expected_images), "Unresolved output image")
        require(sha(self.book.source.read_bytes()) == self.book.source_hash, "Source changed while converting")
        md_name = self.book.source.stem + ".md"
        encoded = markdown.encode("utf-8")
        residual = Counter(t.name for t in BeautifulSoup(markdown, "html.parser").find_all(True))
        report = {"converter_version": VERSION, "source": str(self.book.source),
                  "source_sha256": self.book.source_hash, "markdown": str(folder / md_name),
                  "markdown_sha256": sha(encoded), "markdown_bytes": len(encoded), "mode": self.mode,
                  "profile": self.profile, "spine_sections": len(sections), "sections": section_reports,
                  "exported_original_images": len(assets), "image_occurrences": len(expected_images),
                  "image_sha256": hashes, "counts": dict(self.stats), "structure": structure,
                  "residual_html_tags": dict(residual), "warnings": list(dict.fromkeys(self.warnings)),
                  "verification": {"source_text_and_image_order_ignoring_whitespace": True,
                                   "reading_block_boundaries": True,
                                   "table_cell_roles_order_and_spans": True,
                                   "table_cell_order_and_spans": True, "internal_targets_checked": True,
                                   "image_bytes_sha256_checked": True, "source_unchanged": True,
                                   "emphasis_semantics_verified": False,
                                   "application_ui_rendering_tested": False},
                  "dry_run": dry_run}
        if not dry_run:
            # Validate everything in memory before creating a new, exclusive destination.
            folder.mkdir(parents=True, exist_ok=False)
            (folder / "images").mkdir()
            for target, data in assets.items():
                with (folder / target).open("xb") as stream:
                    stream.write(data)
                require(sha((folder / target).read_bytes()) == hashes[target], "Image write verification failed")
            with (folder / md_name).open("xb") as stream:
                stream.write(encoded)
            require(sha((folder / md_name).read_bytes()) == sha(encoded), "Markdown write verification failed")
            require(sha(self.book.source.read_bytes()) == self.book.source_hash, "Source changed during output write")
            with (folder / "conversion-report.json").open("x", encoding="utf-8", newline="\n") as stream:
                json.dump(report, stream, ensure_ascii=True, indent=2)
        return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    inspection = sub.add_parser("inspect", help="Read-only EPUB structure survey")
    inspection.add_argument("source")
    conversion = sub.add_parser("convert", help="Verify and convert without overwriting")
    conversion.add_argument("source")
    conversion.add_argument("--output", help="New output directory")
    conversion.add_argument("--mode", choices=["markdown", "obsidian"], default="markdown")
    conversion.add_argument("--profile", help="Source-specific selector JSON")
    conversion.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    book = None
    try:
        book = Book(args.source)
        result = book.inspect() if args.command == "inspect" else Converter(
            book, args.mode, load_profile(args.profile)).run(args.output, args.dry_run)
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (ValueError, OSError, KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(json.dumps({"error": str(exc), "output_not_certified": True}, ensure_ascii=True), file=sys.stderr)
        return 1
    finally:
        if book:
            book.close()


if __name__ == "__main__":
    sys.exit(main())
