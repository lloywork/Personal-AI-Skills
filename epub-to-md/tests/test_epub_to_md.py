"""Portable synthetic regression suite. No copyrighted book fixtures required."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "epub_to_md.py"
SPEC = importlib.util.spec_from_file_location("epub_to_md", SCRIPT)
engine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(engine)

PNG = bytes.fromhex("89504e470d0a1a0a0000000049454e44ae426082")


class ConversionTests(unittest.TestCase):
    def setUp(self):
        base = os.environ.get("OPENCODE_AGENT_TMPDIR") or os.environ.get("TMPDIR")
        if base:
            Path(base).mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="epub-to-md-test-", dir=base)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def book(self, bodies, extras=None, linear=None):
        source = self.root / "Sách thử.epub"
        container = ('<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                     '<rootfiles><rootfile full-path="OPS/book.opf"/></rootfiles></container>')
        extras = extras or {}
        manifest = []
        spine = []
        for i, body in enumerate(bodies):
            manifest.append(f'<item id="d{i}" href="part{i}.xhtml" media-type="application/xhtml+xml"/>')
            spine.append(f'<itemref idref="d{i}" linear="{(linear or {}).get(i, "yes")}"/>')
        for i, (path, (_, mime)) in enumerate(extras.items()):
            manifest.append(f'<item id="a{i}" href="{path}" media-type="{mime}"/>')
        package = ('<package xmlns="http://www.idpf.org/2007/opf" version="3.0">'
                   '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Test Book</dc:title></metadata>'
                   '<manifest>' + "".join(manifest) + '</manifest><spine>' + "".join(spine) + '</spine></package>')
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("mimetype", "application/epub+zip")
            archive.writestr("META-INF/container.xml", container)
            archive.writestr("OPS/book.opf", package)
            # Opposite ZIP order proves that archive ordering is not reading order.
            for i in reversed(range(len(bodies))):
                archive.writestr(f"OPS/part{i}.xhtml", '<html xmlns="http://www.w3.org/1999/xhtml"><head/>'
                                 '<body>' + bodies[i] + '</body></html>')
            for path, (data, _) in extras.items():
                archive.writestr("OPS/" + path, data)
        return source

    def convert(self, source, mode="markdown", profile=None, dry=False):
        book = engine.Book(source)
        try:
            result = engine.Converter(book, mode, profile).run(self.root / "output", dry)
        finally:
            book.close()
        return result, (self.root / "output" / (source.stem + ".md"))

    def test_spine_unicode_and_source_hash(self):
        source = self.book(['<h1>First</h1><p>Tiếng Việt &amp; punctuation.</p>', '<h2>Second</h2>'], linear={1: "no"})
        before = source.read_bytes()
        report, path = self.convert(source)
        md = path.read_text(encoding="utf-8")
        self.assertLess(md.index("First"), md.index("Second"))
        self.assertEqual(source.read_bytes(), before)
        self.assertEqual(report["markdown_sha256"], engine.sha(path.read_bytes()))
        self.assertEqual(report["spine_sections"], 2)
        self.assertTrue(any("non-linear" in w for w in report["warnings"]))

    def test_literal_numbers_blockquotes_entities_and_italic_punctuation(self):
        source = self.book(['<p>1) Literal number</p><blockquote><p>2. Still literal</p></blockquote>'
                            '<p>Virgo<i>.</i> <i>Word</i>next &amp; &#8212; end * literal.</p>'])
        _, path = self.convert(source)
        md = path.read_text(encoding="utf-8")
        self.assertIn('1\\)', md)
        self.assertIn('2\\.', md)
        self.assertNotIn('&amp;#8212;', md)

    def test_asset_collisions_inline_order_and_hashes(self):
        source = self.book(['<p>A<img src="a/cover.png" alt="a"/>B<img src="b/cover.png"/>C</p>'],
                           {"a/cover.png": (PNG, "image/png"), "b/cover.png": (PNG+b"b", "image/png")})
        report, path = self.convert(source)
        self.assertEqual(report["exported_original_images"], 2)
        self.assertEqual(report["image_occurrences"], 2)
        for name, digest in report["image_sha256"].items():
            self.assertEqual(engine.sha((path.parent / name).read_bytes()), digest)

    def test_plain_and_complex_tables(self):
        source = self.book(['<table><tr><td>A|B</td><td>C</td></tr><tr><td>D</td><td>E</td></tr></table>'
                            '<table><tr><td colspan="2"><p>Complex</p><p>Second paragraph</p></td></tr></table>'])
        report, _ = self.convert(source)
        self.assertEqual(report["counts"]["markdown_tables"], 1)
        self.assertEqual(report["counts"]["html_tables"], 1)
        self.assertEqual(report["structure"]["generated_header_cells"], 2)
        self.assertEqual(report["structure"]["source_table_cells"], 5)

    def test_unique_ids_and_links(self):
        source = self.book(['<h1 id="same">One</h1><p><a href="part1.xhtml#same">Two</a></p>',
                            '<h2 id="same">Two</h2><p><a href="part0.xhtml#same">One</a></p>'])
        report, _ = self.convert(source)
        self.assertEqual(report["structure"]["source_links"], 2)
        self.assertEqual(report["structure"]["anchors"], 4)

    def test_obsidian_links_and_plain_contents(self):
        source = self.book(['<nav class="contents"><p>Chapter One</p></nav>'
                            '<p><a href="#c1">Read chapter</a></p><h1 id="c1">Chapter One</h1>'])
        report, path = self.convert(source, "obsidian", {"toc_selectors": ["nav.contents"]})
        md = path.read_text(encoding="utf-8")
        self.assertIn('[[#Chapter One|Read chapter]]', md)
        self.assertIn('[[#Chapter One|Chapter One]]', md)
        self.assertEqual(report["counts"]["contents_wikilinks_added"], 1)
        self.assertFalse(report["verification"]["application_ui_rendering_tested"])

    def test_obsidian_duplicate_heading_uses_anchors(self):
        source = self.book(['<h2 id="x">Repeat</h2><h2 id="y">Repeat</h2><p><a href="#y">Go</a></p>'])
        report, path = self.convert(source, "obsidian")
        self.assertNotIn('[[#', path.read_text(encoding="utf-8"))
        self.assertEqual(report["structure"]["html_anchor_links_requiring_app_test"], 1)

    def test_profile_headings_and_emphasis(self):
        source = self.book(['<p class="chapter">Chapter</p><p><span class="weight">Bold</span></p>'])
        _, path = self.convert(source, profile={"heading_selectors": {"p.chapter": 2},
                                               "bold_selectors": ["span.weight"]})
        md = path.read_text(encoding="utf-8")
        self.assertIn('## Chapter', md)
        self.assertIn('**Bold**', md)

    def test_dry_run_writes_nothing(self):
        source = self.book(['<p>Read only</p>'])
        report, path = self.convert(source, dry=True)
        self.assertTrue(report["dry_run"])
        self.assertFalse(path.parent.exists())

    def test_output_overwrite_refused(self):
        source = self.book(['<p>Keep me</p>'])
        self.convert(source)
        sentinel = self.root / "output" / "sentinel"
        sentinel.write_text("user data")
        with self.assertRaisesRegex(engine.ConversionError, "overwrite"):
            self.convert(source)
        self.assertEqual(sentinel.read_text(), "user data")

    def test_broken_links_block_before_output(self):
        source = self.book(['<p><a href="#missing">Broken</a></p>'])
        with self.assertRaisesRegex(engine.ConversionError, "Unresolved internal"):
            self.convert(source)
        self.assertFalse((self.root / "output").exists())

    def test_active_content_and_unsupported_math(self):
        for body in ['<script>bad()</script>', '<math><mi>x</mi></math>', '<p onclick="bad()">Text</p>']:
            with self.subTest(body=body):
                source = self.book([body])
                with self.assertRaises(engine.ConversionError):
                    self.convert(source)
                self.assertFalse((self.root / "output").exists())

    def test_svg_cover_wrapper(self):
        source = self.book(['<div><svg xmlns="http://www.w3.org/2000/svg" '
                            'xmlns:xlink="http://www.w3.org/1999/xlink" width="100%" height="100%">'
                            '<image width="250" height="375" xlink:href="cover.png"/></svg></div>'],
                           {"cover.png": (PNG, "image/png")})
        report, _ = self.convert(source)
        self.assertEqual(report["counts"]["svg_image_wrappers_unwrapped"], 1)

    def test_vector_svg_is_not_silently_discarded(self):
        source = self.book(['<svg xmlns="http://www.w3.org/2000/svg"><path d="M0 0"/></svg>'])
        with self.assertRaisesRegex(engine.ConversionError, "SVG"):
            self.convert(source)

    def test_archive_traversal_rejected(self):
        source = self.book(['<p>Safe</p>'])
        with zipfile.ZipFile(source, "a") as archive:
            archive.writestr("../escape.txt", "bad")
        with self.assertRaisesRegex(engine.ConversionError, "Unsafe ZIP"):
            engine.Book(source)

    def test_portable_after_relocation(self):
        relocated = self.root / "relocated skill" / "scripts"
        relocated.mkdir(parents=True)
        shutil.copyfile(SCRIPT, relocated / SCRIPT.name)
        spec = importlib.util.spec_from_file_location("relocated_epub", relocated / SCRIPT.name)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        source = self.book(['<p>Portable</p>'])
        book = module.Book(source)
        try:
            report = module.Converter(book).run(self.root / "relocated output")
        finally:
            book.close()
        self.assertTrue(report["verification"]["source_unchanged"])

    def test_profile_validation(self):
        profile = self.root / "profile.json"
        for value in [{"unknown": []}, {"heading_selectors": {"p": 7}}, {"toc_selectors": "p"}]:
            profile.write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaises(engine.ConversionError):
                engine.load_profile(profile)

    def test_nested_lists_code_and_merged_table_structure(self):
        source = self.book(['<ol start="3"><li>Third<ul><li>Nested</li></ul></li></ol>'
                            '<pre><code> a * b\n  c &lt; d</code></pre>'
                            '<table><tr><td rowspan="2">A</td><td>B</td></tr><tr><td>C</td></tr></table>'])
        report, path = self.convert(source)
        self.assertEqual(report["counts"]["html_tables"], 1)
        self.assertIn('start="3"', path.read_text(encoding="utf-8"))

    def test_duplicate_source_ids_refused(self):
        source = self.book(['<p id="same">A</p><p id="same">B</p>'])
        with self.assertRaisesRegex(engine.ConversionError, "Duplicate"):
            self.convert(source)

    def test_svg_external_dependency_refused(self):
        svg = b'<svg xmlns="http://www.w3.org/2000/svg"><image href="outside.png"/></svg>'
        source = self.book(['<p><img src="chart.svg"/></p>'], {"chart.svg": (svg, "image/svg+xml")})
        with self.assertRaisesRegex(engine.ConversionError, "SVG dependency"):
            self.convert(source)
        self.assertFalse((self.root / "output").exists())

    def test_container_inline_flow_in_both_modes(self):
        source = self.book(['<div>Hello <b>world</b> again</div>'
                            '<section><div>First <span>nested</span></div>'
                            '<p>Second</p><div>Third <i>unit</i></div></section>'])
        for mode in ("markdown", "obsidian"):
            with self.subTest(mode=mode):
                book = engine.Book(source)
                try:
                    report = engine.Converter(book, mode).run(self.root / mode)
                finally:
                    book.close()
                md = Path(report["markdown"]).read_text(encoding="utf-8")
                rendered = engine.BeautifulSoup(engine.PARSER.render(md), "html.parser")
                paragraphs = [p.get_text() for p in rendered.find_all("p") if p.get_text().strip()]
                self.assertEqual(paragraphs, ["Hello world again", "First nested", "Second", "Third unit"])
                self.assertEqual(rendered.strong.get_text(), "world")
                self.assertTrue(report["verification"]["reading_block_boundaries"])

    def test_table_header_roles_survive_conversion(self):
        source = self.book(['<table><tr><td>A</td><th>B</th></tr><tr><th>C</th><td>D</td></tr></table>'
                            '<table><tr><th>E</th><th>F</th></tr><tr><td>G</td><td>H</td></tr></table>'])
        report, path = self.convert(source)
        rendered = engine.BeautifulSoup(engine.PARSER.render(path.read_text(encoding="utf-8")), "html.parser")
        self.assertEqual([c.name for c in rendered.find_all(["td", "th"])],
                         ["td", "th", "th", "td", "th", "th", "td", "td"])
        self.assertEqual(report["counts"]["html_tables"], 1)
        self.assertEqual(report["counts"]["markdown_tables"], 1)

    def test_verifier_rejects_changed_reading_blocks(self):
        book = engine.Book(self.book(['<p>Fixture</p>']))
        self.addCleanup(book.close)
        converter = engine.Converter(book)
        parse = lambda s: engine.BeautifulSoup(s, "html.parser")
        expected = parse('<div>Hello <strong>world</strong> again</div>')
        converter.verify_structure(expected, parse('<p>Hello <strong>world</strong> again</p>'))
        broken = parse('<p>Hello</p><p><strong>world</strong></p><p>again</p>')
        with self.assertRaisesRegex(engine.ConversionError, "Reading block"):
            converter.verify_structure(expected, broken)

    def test_verifier_rejects_changed_table_cell_roles(self):
        book = engine.Book(self.book(['<p>Fixture</p>']))
        self.addCleanup(book.close)
        converter = engine.Converter(book)
        source = engine.BeautifulSoup('<table><tr><th>Header</th><td>Value</td></tr></table>', "html.parser")
        candidate = engine.BeautifulSoup(str(source), "html.parser")
        converter.verify_structure(source, candidate)
        candidate.th.name = "td"
        with self.assertRaisesRegex(engine.ConversionError, "Table cell role"):
            converter.verify_structure(source, candidate)

    def test_svg_css_dependencies_and_local_references(self):
        for function in ("url", "URL", "uRl"):
            with self.subTest(function=function):
                svg = ('<svg xmlns="http://www.w3.org/2000/svg"><rect '
                       f'style="fill:{function}(https://example.com/fill.svg#paint)"/></svg>').encode()
                source = self.book(['<p><img src="chart.svg"/></p>'], {"chart.svg": (svg, "image/svg+xml")})
                with self.assertRaisesRegex(engine.ConversionError, "SVG CSS dependency"):
                    self.convert(source)
                self.assertFalse((self.root / "output").exists())
        svg = b'<svg xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="paint"/></defs><rect fill="URL(#paint)"/></svg>'
        source = self.book(['<p><img src="chart.svg"/></p>'], {"chart.svg": (svg, "image/svg+xml")})
        report, _ = self.convert(source)
        self.assertEqual(report["exported_original_images"], 1)

    def test_encrypted_resource_declaration_refused(self):
        source = self.book(['<p>Text</p>'])
        with zipfile.ZipFile(source, "a") as archive:
            archive.writestr('META-INF/encryption.xml', '<encryption><EncryptedData/></encryption>')
        with self.assertRaisesRegex(engine.ConversionError, "encrypted resources"):
            engine.Book(source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
