#!/usr/bin/env python3
"""Portable, conservative Markdown book preparation, rendering, and QA helpers."""
from __future__ import annotations

import argparse
from collections import Counter
from contextlib import contextmanager
import fnmatch
import hashlib
import html
import json
import logging
import math
from pathlib import Path
import re
import sys
import tempfile
import unicodedata
from urllib.parse import unquote, urlparse

SKILL = Path(__file__).resolve().parent.parent
DEFAULTS = {
    "title": "", "language": "en", "page": {"width_mm": 210, "height_mm": 297},
    "margins_mm": {"top": 22, "right": 25, "bottom": 23, "left": 35},
    "font_family": "Google Sans", "font_size_pt": 11, "line_height": 1.48,
    "fonts": [], "chapter_break_level": 1, "toc_page_numbers": False,
    "toc_heading": "Contents", "cover": {"policy": "none"},
    "image_rules": [], "max_passes": 6,
}
ACTIVE = {"script", "style", "iframe", "object", "embed", "form", "input", "button",
          "link", "base", "meta", "video", "audio", "source", "svg", "math"}


def require(module):
    try:
        return __import__(module)
    except ImportError as exc:
        raise ValueError(f"Missing dependency {module!r}. See this skill's requirements.txt.") from exc


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def normalized(text):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))


def heading_key(text):
    return " ".join(unicodedata.normalize("NFC", text).split()).casefold()


def write_new(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data.encode("utf-8") if isinstance(data, str) else data)


def write_json(path, data):
    write_new(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def local_asset(value, root):
    parsed = urlparse(value)
    if parsed.scheme or parsed.netloc or parsed.query or parsed.fragment:
        raise ValueError(f"Expected a local relative asset path, got {value!r}")
    relative = Path(unquote(parsed.path))
    if relative.is_absolute() or re.match(r"^[A-Za-z]:", str(relative)):
        raise ValueError(f"Asset must be relative to source/config directory: {value!r}")
    path = (root / relative).resolve()
    if not path.is_file():
        raise ValueError(f"Missing local asset: {path}")
    return path


def read_config(path):
    config = json.loads(json.dumps(DEFAULTS))
    base = Path.cwd()
    if path:
        path = Path(path).resolve()
        base = path.parent
        supplied = load_json(path)
        unknown = set(supplied) - set(DEFAULTS)
        if unknown:
            raise ValueError(f"Unknown configuration fields: {sorted(unknown)}")
        for key, value in supplied.items():
            if key in ("page", "margins_mm"):
                if set(value) - set(config[key]):
                    raise ValueError(f"Unknown {key} fields")
                config[key].update(value)
            else:
                config[key] = value
    for key in ("font_size_pt", "line_height"):
        if not isinstance(config[key], (int, float)) or not math.isfinite(config[key]) or config[key] <= 0:
            raise ValueError(f"Invalid {key}")
    for group in ("page", "margins_mm"):
        for value in config[group].values():
            if not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise ValueError(f"Invalid geometry in {group}")
    page, margin = config["page"], config["margins_mm"]
    if page["width_mm"] - margin["left"] - margin["right"] < 30 or page["height_mm"] - margin["top"] - margin["bottom"] < 40:
        raise ValueError("Page has insufficient usable content area")
    if not isinstance(config["max_passes"], int) or not 2 <= config["max_passes"] <= 20:
        raise ValueError("max_passes must be between 2 and 20")
    if config["chapter_break_level"] not in range(0, 7):
        raise ValueError("chapter_break_level must be 0 through 6")
    if not isinstance(config["font_family"], str) or any(c in config["font_family"] for c in "{};\n\r\\\""):
        raise ValueError("Invalid font family")
    if config["font_family"] != "Google Sans":
        raise ValueError("font_family must be Google Sans")
    for font in config["fonts"]:
        if set(font) - {"path", "style", "weight"}:
            raise ValueError("Unknown font configuration fields")
        font["path"] = str(local_asset(font["path"], base))
        font.setdefault("style", "normal")
        font.setdefault("weight", 400)
        if font["style"] not in ("normal", "italic", "oblique") or font["weight"] not in range(100, 1000, 100):
            raise ValueError("Invalid font style/weight")
    cover = config["cover"]
    if set(cover) - {"policy", "image", "consume_first_image"}:
        raise ValueError("Unknown cover configuration fields")
    if cover.get("policy") not in ("none", "contain", "crop", "image-aspect"):
        raise ValueError("Invalid cover policy")
    if cover["policy"] != "none":
        cover["image"] = str(local_asset(cover["image"], base))
    for rule in config["image_rules"]:
        if set(rule) - {"pattern", "width_mm", "max_height_mm"} or not isinstance(rule.get("pattern"), str):
            raise ValueError("Invalid image rule")
        for key in ("width_mm", "max_height_mm"):
            if key in rule and (not isinstance(rule[key], (int, float)) or not math.isfinite(rule[key]) or rule[key] <= 0):
                raise ValueError(f"Invalid image rule {key}")
    return config


def markdown_parser(source):
    MarkdownIt = require("markdown_it").MarkdownIt
    parser = MarkdownIt("commonmark", {"html": True}).enable("table")
    if re.search(r"\[\^[^\]]+\]", source):
        try:
            from mdit_py_plugins.footnote import footnote_plugin
        except ImportError as exc:
            raise ValueError("Footnotes require mdit-py-plugins from requirements.txt") from exc
        parser.use(footnote_plugin)

    # GFM table splitting happens before inline parsing. Protect only wiki alias
    # separators with an absent-source marker, then restore literals in code.
    marker = "BOOKWIKIPIPE"
    while marker in source:
        marker += "X"

    def protect_wiki_pipes(state):
        state.src = re.sub(r"\[\[[^\]\n]+\]\]", lambda m: m.group().replace("|", marker), state.src)

    def decoded_wiki(state, silent):
        start = state.pos
        if not state.src.startswith("[[", start):
            return False
        end = state.src.find("]]", start + 2)
        if end < 0:
            return False
        if not silent:
            raw = html.unescape(state.src[start + 2:end]).replace(marker, "|")
            target, separator, alias = raw.partition("|")
            token = state.push("html_inline", "", 0)
            token.content = '<a data-wiki="' + html.escape(target, quote=True) + '">' + html.escape(alias if separator else target) + '</a>'
        state.pos = end + 2
        return True

    def restore_literals(state):
        def walk(tokens):
            for token in tokens:
                if marker in token.content:
                    token.content = token.content.replace(marker, "|")
                if token.children:
                    walk(token.children)
        walk(state.tokens)

    parser.inline.ruler.before("link", "book_wikilink", decoded_wiki)
    parser.core.ruler.before("block", "protect_wiki_pipes", protect_wiki_pipes)
    parser.core.ruler.after("inline", "restore_wiki_literals", restore_literals)
    return parser


def parsed_source(path):
    path = Path(path).resolve()
    source = path.read_text(encoding="utf-8-sig")
    if re.search(r"!\[\[", source):
        raise ValueError("Wiki image embeds need an explicit source adaptation")
    soup = require("bs4").BeautifulSoup(markdown_parser(source).render(source), "html.parser")
    for tag in soup.find_all(True):
        if tag.name in ACTIVE:
            raise ValueError(f"Unsafe/unsupported source HTML element: {tag.name}")
        for attr in tag.attrs:
            if attr.lower().startswith("on") or attr in ("style", "srcset", "background"):
                raise ValueError(f"Unsupported source HTML attribute: {attr}")
    return path, source, soup


def inspect_source(path):
    path, source, soup = parsed_source(path)
    from PIL import Image
    images = []
    for img in soup.find_all("img"):
        asset = local_asset(img.get("src", ""), path.parent)
        with Image.open(asset) as image:
            image.load()
            images.append({"source": img["src"], "width_px": image.width,
                           "height_px": image.height, "mode": image.mode,
                           "sha256": digest(asset)})
    warnings = []
    if "\t" in source:
        warnings.append("Tabs present: inspect lists/code versus tabbed charts before preparation")
    return {"source": str(path), "sha256": digest(path),
            "headings": [{"level": int(h.name[1]), "text": h.get_text(" ", strip=True)} for h in soup.find_all(re.compile(r"^h[1-6]$"))],
            "tables": len(soup.find_all("table")), "image_placements": len(images),
            "unique_images": len({i["source"] for i in images}), "images": images,
            "wikilinks": len(soup.select("[data-wiki]")), "footnote_definitions": len(re.findall(r"(?m)^\[\^[^\]]+\]:", source)),
            "warnings": warnings}


def body_text(soup):
    clone = require("bs4").BeautifulSoup(str(soup), "html.parser")
    for item in clone.select("style,script,[data-page-target]"):
        item.decompose()
    root = clone.body or clone
    return root.get_text(" ", strip=True)


def image_paths(soup):
    return [img.get("src", "") for img in soup.find_all("img")]


def font_coverage(config, text):
    if not config["fonts"]:
        return {"verified": False, "reason": "Google Sans files not supplied; preparation only, rendering is blocked"}
    require("fontTools")
    from fontTools.ttLib import TTFont
    needed = {ord(c) for c in text if not c.isspace() and unicodedata.category(c)[0] != "C"}
    results = []
    for font in config["fonts"]:
        with TTFont(font["path"]) as face:
            cmap = face.getBestCmap() or {}
        missing = sorted(needed - set(cmap))
        results.append({"path": font["path"], "missing": [f"U+{c:04X}" for c in missing]})
        if missing:
            raise ValueError(f"Configured font lacks source characters: {font['path']}: {results[-1]['missing'][:20]}")
    return {"verified": True, "faces": results}


def css_for(config, cover_height):
    page, m = config["page"], config["margins_mm"]
    w, h = page["width_mm"], page["height_mm"]
    family = config["font_family"]
    css = (SKILL / "templates" / "book.css").read_text(encoding="utf-8")
    css += f'\n@page {{ size:{w}mm {h}mm; margin:{m["top"]}mm {m["right"]}mm {m["bottom"]}mm {m["left"]}mm; font-family:"{family}"; @bottom-center {{ content:counter(page); font-size:9pt; }} }}'
    css += f'\n@page cover {{ size:{w}mm {cover_height}mm; margin:0; @bottom-center {{ content:none; }} }}'
    css += f'\nbody {{ font-family:"{family}"; font-size:{config["font_size_pt"]}pt; line-height:{config["line_height"]}; }}'
    for font in config["fonts"]:
        css += f'\n@font-face {{ font-family:"{family}"; src:url("{Path(font["path"]).as_uri()}"); font-style:{font["style"]}; font-weight:{font["weight"]}; }}'
    level = config["chapter_break_level"]
    if level:
        css += f'\nmain > h{level}:not(:first-child) {{ break-before:page; }}'
    return css


def prepare(source_path, work_dir, config_path=None):
    source_path, raw, soup = parsed_source(source_path)
    config = read_config(config_path)
    if any("\t" in pre.get_text() for pre in soup.find_all("pre")):
        raise ValueError("Tabbed preformatted blocks need semantic review/adaptation before preparation")
    ids = [tag["id"] for tag in soup.select("[id]")]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate source IDs")
    headings = []
    keys = {}
    for i, tag in enumerate(soup.find_all(re.compile(r"^h[1-6]$")), 1):
        if not tag.get("id"):
            candidate = f"book-heading-{i:04d}"
            while candidate in ids:
                candidate += "-h"
            tag["id"] = candidate
            ids.append(candidate)
        record = {"id": tag["id"], "text": tag.get_text(" ", strip=True), "level": int(tag.name[1])}
        headings.append(record)
        keys.setdefault(heading_key(record["text"]), []).append(record["id"])
    for text_node in list(soup.find_all(string=re.compile(r"\s\^[A-Za-z0-9-]+\s*$"))):
        match = re.search(r"\s\^([A-Za-z0-9-]+)\s*$", str(text_node))
        parent = text_node.parent
        if parent.name != "p" or parent.contents[-1] is not text_node or parent.get("id") or match[1] in ids:
            raise ValueError("Unsupported or conflicting block ID placement")
        parent["id"] = match[1]
        ids.append(match[1])
        text_node.replace_with(str(text_node)[:match.start()])
    for a in soup.select("[data-wiki]"):
        target = a["data-wiki"].strip()
        if not target.startswith("#"):
            raise ValueError(f"Only same-document #heading or #^block wikilinks are supported: {target!r}")
        key = target[1:]
        if key.startswith("^"):
            resolved = key[1:]
            if resolved not in ids:
                raise ValueError(f"Missing block target: {target}")
        else:
            matches = keys.get(heading_key(key), [])
            if len(matches) != 1:
                raise ValueError(f"Missing/ambiguous heading target: {target!r}")
            resolved = matches[0]
        a["href"] = "#" + resolved
        del a["data-wiki"]
    assets = {str(source_path): digest(source_path)}
    from PIL import Image
    content_width = config["page"]["width_mm"] - config["margins_mm"]["left"] - config["margins_mm"]["right"]
    content_height = config["page"]["height_mm"] - config["margins_mm"]["top"] - config["margins_mm"]["bottom"]
    image_info = []
    for img in soup.find_all("img"):
        src = img.get("src", "")
        asset = local_asset(src, source_path.parent)
        assets[str(asset)] = digest(asset)
        with Image.open(asset) as image:
            image.load()
            px_w, px_h = image.size
        width, max_height = content_width, content_height * .8
        for rule in config["image_rules"]:
            if fnmatch.fnmatchcase(src.replace("\\", "/"), rule["pattern"]):
                width, max_height = rule.get("width_mm", width), rule.get("max_height_mm", max_height)
        width = min(width, content_width, max_height * px_w / px_h)
        img["src"] = asset.as_uri()
        if img.parent.name == "p" and all(getattr(c, "name", None) == "img" or not str(c).strip() for c in img.parent.contents):
            img.parent.name = "figure"
            img["style"] = f"width:{width:.3f}mm;height:auto"
        image_info.append({"source": src, "path": str(asset), "width_mm": width,
                           "effective_ppi": px_w / (width / 25.4), "pixels": [px_w, px_h]})
    cover, cover_height = config["cover"], config["page"]["height_mm"]
    if cover["policy"] != "none":
        cover_path = Path(cover["image"])
        assets[str(cover_path)] = digest(cover_path)
        with Image.open(cover_path) as image:
            image.load()
            if cover["policy"] == "image-aspect":
                cover_height = config["page"]["width_mm"] * image.height / image.width
        if cover.get("consume_first_image"):
            first = soup.find("img")
            if not first or first["src"] != cover_path.as_uri() or first.parent.name != "figure" or len(first.parent.find_all("img")) != 1:
                raise ValueError("Cover consumption requires a matching first standalone image")
            if first.parent.get("id"):
                raise ValueError("Cannot consume a cover figure with an incoming source anchor")
            first.parent.decompose()
    font_check = font_coverage(config, body_text(soup))
    for font in config["fonts"]:
        assets[font["path"]] = digest(font["path"])
    if config["toc_page_numbers"]:
        matches = [h for h in headings if heading_key(h["text"]) == heading_key(config["toc_heading"])]
        if len(matches) != 1:
            raise ValueError("toc_page_numbers requires a unique configured contents heading")
        heading = soup.find(id=matches[0]["id"])
        for sibling in heading.find_next_siblings():
            if sibling.name and re.fullmatch(r"h[1-6]", sibling.name) and int(sibling.name[1]) <= matches[0]["level"]:
                break
            for a in sibling.find_all("a", href=re.compile(r"^#")):
                span = soup.new_tag("span", attrs={"class": "page-ref", "data-page-target": unquote(a["href"][1:])})
                span.string = "000"
                a.insert_after(span)
                span.insert_before(" ")
    # Page reference digits are generated, never source baseline content.
    for span in soup.select("[data-page-target]"):
        span.string = "000"
    fragment = str(soup)
    cover_html = ""
    if cover["policy"] != "none":
        w = config["page"]["width_mm"]
        fit = "cover" if cover["policy"] == "crop" else "contain"
        cover_html = f'<div class="cover-page" style="width:{w}mm;height:{cover_height}mm"><img src="{html.escape(Path(cover["image"]).as_uri(), quote=True)}" alt="" style="width:{w}mm;height:{cover_height}mm;object-fit:{fit};object-position:center"></div>'
    title = config["title"] or source_path.stem
    document = '<!doctype html><html lang="' + html.escape(config["language"], quote=True) + '"><head><meta charset="utf-8"><title>' + html.escape(title) + '</title><style>' + css_for(config, cover_height) + '</style></head><body>' + cover_html + '<main>' + fragment + '</main></body></html>'
    rendered = require("bs4").BeautifulSoup(document, "html.parser")
    baseline_blocks = []
    clone = require("bs4").BeautifulSoup(str(rendered.main), "html.parser")
    for span in clone.select("[data-page-target]"):
        span.decompose()
    for tag in clone.find_all(["p", "li", "blockquote", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "figcaption", "pre"]):
        if tag.get_text(strip=True) and not tag.find(["p", "li", "blockquote", "td", "th", "pre"]):
            baseline_blocks.append(tag.get_text(" ", strip=True))
    manifest = {"version": 1, "source": str(source_path), "hashes": assets, "config": config,
                "cover_height_mm": cover_height, "headings": headings, "images": image_info,
                "image_sequence": image_paths(rendered), "text": body_text(rendered),
                "text_blocks": baseline_blocks, "font_coverage": font_check,
                "limitations": ["Semantic grouping and visual quality require agent review", "Baseline is the Markdown, not its upstream EPUB", "System font fallback is not proven absent"]}
    validate_document(rendered, manifest)
    work_dir = Path(work_dir).resolve()
    work_dir.mkdir(parents=True, exist_ok=False)
    write_new(work_dir / "book.html", document)
    write_json(work_dir / "manifest.json", manifest)
    return {"html": str(work_dir / "book.html"), "manifest": str(work_dir / "manifest.json"),
            "headings": len(headings), "images": len(image_paths(rendered)), "font_coverage": font_check}


def verify_hashes(manifest):
    for path, expected in manifest["hashes"].items():
        if not Path(path).is_file() or digest(path) != expected:
            raise ValueError(f"Source/resource hash changed: {path}")


def validate_document(soup, manifest):
    if normalized(body_text(soup)) != normalized(manifest["text"]):
        raise ValueError("Prepared HTML text differs from source baseline")
    if image_paths(soup) != manifest["image_sequence"]:
        raise ValueError("Prepared HTML image occurrences/order differ from baseline")
    allowed = {Path(p).as_uri() for p in manifest["hashes"]}
    ids = [tag["id"] for tag in soup.select("[id]")]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate HTML IDs")
    for tag in soup.find_all(True):
        if tag.name in ACTIVE - {"style", "meta"}:
            raise ValueError(f"Unsafe HTML: {tag.name}")
        if tag.name == "meta" and (tag.get("http-equiv") or not tag.has_attr("charset")):
            raise ValueError("Only charset metadata is permitted")
        if any(k.lower().startswith("on") or k in ("srcset", "background") for k in tag.attrs):
            raise ValueError("Unsafe HTML attributes")
        for attr in ("src", "href"):
            if not tag.has_attr(attr):
                continue
            value = tag[attr]
            if tag.name == "a" and attr == "href":
                if value.startswith("#"):
                    if unquote(value[1:]) not in ids:
                        raise ValueError(f"Unresolved local link: {value}")
                elif urlparse(value).scheme not in ("https", "http", "mailto"):
                    raise ValueError(f"Unsafe/unsupported link: {value}")
            elif value not in allowed:
                raise ValueError(f"Resource outside manifest: {value}")
        if tag.has_attr("data-page-target") and tag["data-page-target"] not in ids:
            raise ValueError("Missing page-reference target")
    css = "\n".join(t.get_text() for t in soup.find_all("style")) + "\n" + "\n".join(t.get("style", "") for t in soup.select("[style]"))
    if re.search(r"@import|expression\s*\(|javascript:", css, re.I):
        raise ValueError("Active/external CSS forbidden")
    for match in re.finditer(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)", css, re.I):
        if match[1].strip() not in allowed:
            raise ValueError(f"CSS resource outside manifest: {match[1]}")
    if soup.select("[data-wiki]"):
        raise ValueError("Unresolved wikilinks")


def destination_map(reader):
    mapping = {}
    for name, dest in reader.named_destinations.items():
        key = unquote(str(name)).lstrip("/")
        page = reader.get_destination_page_number(dest)
        if page < 0:
            raise ValueError(f"Unresolved PDF destination: {name}")
        if key in mapping:
            raise ValueError(f"Normalized PDF destination collision: {name}")
        mapping[key] = page + 1
    return mapping


@contextmanager
def pdf_warnings():
    messages = []

    class Capture(logging.Handler):
        def emit(self, record):
            if record.levelno >= logging.WARNING:
                messages.append(record.getMessage())

    logger = logging.getLogger("pypdf")
    handler = Capture()
    logger.addHandler(handler)
    try:
        yield messages
    finally:
        logger.removeHandler(handler)


def render(html_path, manifest_path, output, browser_path=None):
    manifest = load_json(manifest_path)
    if manifest["config"]["font_family"] != "Google Sans" or not manifest["config"]["fonts"]:
        raise ValueError("Rendering requires Google Sans font files in config.fonts; no font substitution is allowed")
    require("playwright")
    require("pypdf")
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader
    verify_hashes(manifest)
    html_path, output = Path(html_path).resolve(), Path(output).resolve()
    receipt_path = output.with_suffix(output.suffix + ".render.json")
    if output.exists() or receipt_path.exists():
        raise ValueError("Output or render receipt already exists; use a fresh candidate path")
    soup = require("bs4").BeautifulSoup(html_path.read_text(encoding="utf-8"), "html.parser")
    validate_document(soup, manifest)
    config = manifest["config"]
    targets = {span["data-page-target"] for span in soup.select("[data-page-target]")}
    linked = {unquote(a["href"][1:]) for a in soup.select('a[href^="#"]')}
    if not targets <= linked:
        raise ValueError("Each page-reference target must have a real internal link")
    output.parent.mkdir(parents=True, exist_ok=True)
    history, previous = [], None
    with tempfile.TemporaryDirectory(prefix="book-render-", dir=output.parent) as temp:
        with sync_playwright() as pw:
            options = {"headless": True}
            if browser_path:
                options["executable_path"] = str(Path(browser_path).resolve())
            browser = pw.chromium.launch(**options)
            try:
                page = browser.new_page(java_script_enabled=False)
                # Route all ordinary network requests away. file resources are
                # separately constrained by the validated manifest above.
                page.route(re.compile(r"^https?://"), lambda route: route.abort())
                page.set_default_timeout(120000)
                local_html = Path(temp) / "render.html"
                local_html.write_text(str(soup), encoding="utf-8")
                page.goto(local_html.as_uri(), wait_until="load")
                page.emulate_media(media="print")
                page.evaluate("Promise.all([...document.fonts].map(f=>f.load()))")
                page.evaluate("document.fonts.ready")
                check = page.evaluate("""() => ({
                  brokenImages: [...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
                  fonts: [...document.fonts].map(f=>({family:f.family,status:f.status,style:f.style,weight:f.weight})),
                  overflow: [...document.querySelectorAll('main p, main table, main figure, main pre, main h1, main h2, main h3')]
                    .filter(e=>e.clientWidth>0 && e.scrollWidth>e.clientWidth+2)
                    .map(e=>({tag:e.tagName,text:e.textContent.slice(0,100)}))
                })""")
                if check["brokenImages"] or check["overflow"] or any(f["status"] != "loaded" for f in check["fonts"]):
                    raise ValueError(f"DOM preflight failed: {check}")
                for iteration in range(1, config["max_passes"] + 1):
                    pdf = Path(temp) / f"pass-{iteration}.pdf"
                    page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
                    with pdf_warnings() as warnings:
                        reader = PdfReader(pdf, strict=True)
                        mapping = destination_map(reader)
                        if targets - set(mapping):
                            raise ValueError(f"Missing PDF page-reference destinations: {sorted(targets - set(mapping))}")
                        relevant = {key: mapping[key] for key in sorted(targets)}
                        page_count = len(reader.pages)
                        # Force lazy extraction before closing warning capture.
                        for pdf_page in reader.pages:
                            pdf_page.extract_text()
                        reader.close()
                    if warnings:
                        raise ValueError(f"PDF parser warnings: {warnings}")
                    history.append({"pass": iteration, "pages": page_count, "mapping": relevant})
                    if previous == relevant or not targets:
                        break
                    previous = relevant
                    page.evaluate("""mapping => document.querySelectorAll('[data-page-target]').forEach(
                        e=>{e.textContent=String(mapping[e.dataset.pageTarget]);})""", relevant)
                else:
                    raise ValueError("Page-reference mapping did not converge")
                refs = page.locator("[data-page-target]").evaluate_all("nodes=>nodes.map(e=>({target:e.dataset.pageTarget,printed:e.textContent}))")
                if any(str(relevant[r["target"]]) != r["printed"].strip() for r in refs):
                    raise ValueError("Printed page references differ from converged mapping")
                verify_hashes(manifest)
                receipt = {"pdf_sha256": digest(pdf), "html_sha256": digest(html_path),
                           "manifest_sha256": digest(manifest_path), "pages": page_count,
                           "history": history, "page_references": refs, "dom": check,
                           "browser_version": browser.version}
                write_new(output, pdf.read_bytes())
                write_json(receipt_path, receipt)
            finally:
                browser.close()
    return {"pdf": str(output), "receipt": str(receipt_path), "pages": page_count, "passes": len(history)}


def font_records(reader):
    records, seen = [], set()

    def walk(resources):
        if not resources:
            return
        resources = resources.get_object()
        identity = id(resources)
        if identity in seen:
            return
        seen.add(identity)
        resource_fonts = resources.get("/Font", {})
        if hasattr(resource_fonts, "get_object"):
            resource_fonts = resource_fonts.get_object()
        for font_ref in resource_fonts.values():
            font = font_ref.get_object()
            descendants = font.get("/DescendantFonts", [font])
            for descendant in descendants:
                face = descendant.get_object()
                descriptor = face.get("/FontDescriptor")
                descriptor = descriptor.get_object() if descriptor else {}
                records.append({"name": str(face.get("/BaseFont", font.get("/BaseFont", "unknown"))),
                                "embedded": any(k in descriptor for k in ("/FontFile", "/FontFile2", "/FontFile3"))})
        xobjects = resources.get("/XObject", {})
        if hasattr(xobjects, "get_object"):
            xobjects = xobjects.get_object()
        for obj in xobjects.values():
            obj = obj.get_object()
            if obj.get("/Subtype") == "/Form":
                walk(obj.get("/Resources"))

    for page in reader.pages:
        walk(page.get("/Resources"))
    return list({(r["name"], r["embedded"]): r for r in records}.values())


def audit(pdf_path, manifest_path, report_path):
    require("pypdf")
    from pypdf import PdfReader
    pdf_path = Path(pdf_path).resolve()
    if Path(report_path).exists():
        raise ValueError("Audit report already exists; choose a new report")
    manifest = load_json(manifest_path)
    verify_hashes(manifest)
    receipt = load_json(pdf_path.with_suffix(pdf_path.suffix + ".render.json"))
    if receipt["pdf_sha256"] != digest(pdf_path) or receipt["manifest_sha256"] != digest(manifest_path):
        raise ValueError("Candidate/manifest differs from the render receipt")
    errors = []
    with pdf_warnings() as warnings:
        reader = PdfReader(pdf_path, strict=True)
        mapping = destination_map(reader)
        text_pages = [page.extract_text() or "" for page in reader.pages]
        joined = normalized(" ".join(text_pages))
        missing = [text for text in manifest["text_blocks"] if normalized(text) not in joined]
        if missing:
            errors.append("Source text blocks missing in PDF extraction")
        page_ids = {p.indirect_reference.idnum for p in reader.pages}
        broken = []

        def valid_dest(dest):
            if isinstance(dest, str):
                return unquote(str(dest)).lstrip("/") in mapping
            dest = dest.get_object() if hasattr(dest, "get_object") else dest
            return bool(isinstance(dest, list) and dest and getattr(dest[0], "idnum", None) in page_ids)

        links = 0
        for number, page in enumerate(reader.pages, 1):
            for ref in page.get("/Annots", []):
                annotation = ref.get_object()
                dest = annotation.get("/Dest")
                action = annotation.get("/A")
                action = action.get_object() if action else {}
                if action.get("/S") == "/GoTo":
                    dest = action.get("/D")
                if dest is not None:
                    links += 1
                    if not valid_dest(dest):
                        broken.append(number)
        if broken:
            errors.append("Broken internal PDF destinations")
        refs_wrong = [r for r in receipt["page_references"] if str(mapping.get(r["target"])) != r["printed"].strip()]
        if refs_wrong:
            errors.append("Final page-reference numbers differ from destinations")
        geometry = []
        cfg = manifest["config"]
        for i, page in enumerate(reader.pages):
            expected = [cfg["page"]["width_mm"], cfg["page"]["height_mm"]]
            if i == 0 and cfg["cover"]["policy"] != "none":
                expected[1] = manifest["cover_height_mm"]
            actual = [float(page.mediabox.width) * 25.4 / 72, float(page.mediabox.height) * 25.4 / 72]
            if any(abs(a - e) > .6 for a, e in zip(actual, expected)):
                geometry.append({"page": i + 1, "expected_mm": expected, "actual_mm": actual})
        if geometry:
            errors.append("Unexpected PDF page dimensions")
        fonts = font_records(reader)
        if any(not f["embedded"] for f in fonts):
            errors.append("Unembedded PDF fonts require investigation")
        if len(reader.pages) != receipt["pages"]:
            errors.append("Page count differs from receipt")
        report = {"pdf": str(pdf_path), "pdf_sha256": digest(pdf_path), "pages": len(reader.pages),
                  "bytes": pdf_path.stat().st_size, "source_hashes_unchanged": True,
                  "text_blocks_checked": len(manifest["text_blocks"]), "missing_text_blocks": missing,
                  "internal_links": links, "broken_link_pages": broken, "wrong_page_references": refs_wrong,
                  "geometry_errors": geometry, "fonts": fonts,
                  "sparse_text_pages_for_review": [i + 1 for i, t in enumerate(text_pages) if len(normalized(t)) < 100],
                  "convergence": receipt["history"], "visual_review": "not performed by this command",
                  "limitations": ["Text coverage is not complete reading-order or table-cell verification", "Source image sequence verified in HTML, not PDF placement identity", "Link destination existence does not prove source-reference meaning", "Font embedding does not prove absence of fallback", "No accessibility or print-compliance certification"]}
        reader.close()
    if warnings:
        errors.append("PDF reader warnings")
    report.update({"warnings": warnings, "errors": errors, "passed": not errors})
    write_json(report_path, report)
    return report


def selected_pages(spec, count):
    if spec == "all":
        return list(range(1, count + 1))
    result = set()
    for part in spec.split(","):
        if not re.fullmatch(r"\d+(-\d+)?", part.strip()):
            raise ValueError("Pages must be 'all' or comma-separated numbers/ranges")
        ends = list(map(int, part.strip().split("-")))
        start, end = ends[0], ends[-1]
        if not 1 <= start <= end <= count:
            raise ValueError(f"Page range outside 1..{count}: {part}")
        result.update(range(start, end + 1))
    return sorted(result)


def pages(pdf_path, output_dir, spec="all", scale=1.5):
    pdfium = require("pypdfium2")
    if not math.isfinite(scale) or not .2 <= scale <= 5:
        raise ValueError("Scale must be between 0.2 and 5")
    pdf = pdfium.PdfDocument(str(Path(pdf_path).resolve()))
    try:
        selection = selected_pages(spec, len(pdf))
        output_dir = Path(output_dir).resolve()
        output_dir.mkdir(parents=True, exist_ok=False)
        for number in selection:
            page = pdf[number - 1]
            bitmap = page.render(scale=scale)
            try:
                image = bitmap.to_pil()
                image.save(output_dir / f"page-{number:04d}.png")
                image.close()
            finally:
                bitmap.close()
                page.close()
        write_json(output_dir / "pages.json", {"pdf": str(Path(pdf_path).resolve()),
                   "sha256": digest(pdf_path), "page_count": len(pdf), "selected_pages": selection, "scale": scale})
        return {"directory": str(output_dir), "pages": selection}
    finally:
        pdf.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("inspect"); p.add_argument("source")
    p = sub.add_parser("prepare"); p.add_argument("source"); p.add_argument("--work-dir", required=True); p.add_argument("--config")
    p = sub.add_parser("render"); p.add_argument("html"); p.add_argument("--manifest", required=True); p.add_argument("--output", required=True); p.add_argument("--browser")
    p = sub.add_parser("audit"); p.add_argument("pdf"); p.add_argument("--manifest", required=True); p.add_argument("--report", required=True)
    p = sub.add_parser("pages"); p.add_argument("pdf"); p.add_argument("--output-dir", required=True); p.add_argument("--pages", default="all"); p.add_argument("--scale", type=float, default=1.5)
    args = parser.parse_args()
    try:
        if args.command == "inspect":
            result = inspect_source(args.source)
        elif args.command == "prepare":
            result = prepare(args.source, args.work_dir, args.config)
        elif args.command == "render":
            result = render(args.html, args.manifest, args.output, args.browser)
        elif args.command == "audit":
            result = audit(args.pdf, args.manifest, args.report)
        else:
            result = pages(args.pdf, args.output_dir, args.pages, args.scale)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result.get("passed") is False else 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
