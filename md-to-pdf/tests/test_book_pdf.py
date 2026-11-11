"""Synthetic regression tests; no copyrighted books or machine-local fixtures."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("book_pdf", SKILL / "scripts" / "book_pdf.py")
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)


class BookTests(unittest.TestCase):
    def setUp(self):
        root = os.environ.get("OPENCODE_AGENT_TMPDIR") or os.environ.get("TMPDIR")
        self.temp = tempfile.TemporaryDirectory(prefix="book-pdf-test-", dir=root)
        self.root = Path(self.temp.name)
        self.source = self.root / "sách thử.md"

    def tearDown(self):
        self.temp.cleanup()

    def prepare(self, text, config=None):
        self.source.write_text(text, encoding="utf-8")
        cfg = None
        if config is not None:
            cfg = self.root / "config.json"
            cfg.write_text(json.dumps(config), encoding="utf-8")
        return book.prepare(self.source, self.root / "work", cfg)

    def test_text_and_heading_wiki(self):
        self.prepare("# Mục lục\n\n[[#Chương Một|Đọc chương]]\n\n# Chương Một\n\nTiếng Việt có dấu, **đậm** và *nghiêng*.\n", {"toc_page_numbers": True, "toc_heading": "Mục lục"})
        manifest = book.load_json(self.root / "work" / "manifest.json")
        soup = book.require("bs4").BeautifulSoup((self.root / "work" / "book.html").read_text(encoding="utf-8"), "html.parser")
        book.validate_document(soup, manifest)
        self.assertEqual(soup.select_one('[data-page-target]')["data-page-target"], "book-heading-0002")
        self.assertIn("Tiếng Việt", manifest["text"])
        self.assertNotIn("000", " ".join(manifest["text_blocks"]))

    def test_wiki_alias_in_gfm_table(self):
        self.prepare("# Target\n\n| Link | Value |\n| --- | --- |\n| [[#Target|Alias]] | 2 |\n")
        soup = book.require("bs4").BeautifulSoup((self.root / "work" / "book.html").read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(len(soup.select("tbody td")), 2)
        self.assertEqual(soup.select_one("tbody a").get_text(), "Alias")

    def test_block_wiki(self):
        self.prepare("# Book\n\nA target paragraph. ^target\n\n[[#^target|Back]]\n")
        soup = book.require("bs4").BeautifulSoup((self.root / "work" / "book.html").read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(soup.find(id="target").get_text(), "A target paragraph.")

    def test_wiki_like_code_preserved(self):
        self.prepare("# Book\n\n`[[#Book|Alias]]`\n\n```\n[[#Book|Alias]]\n```\n")
        soup = book.require("bs4").BeautifulSoup((self.root / "work" / "book.html").read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(soup.code.get_text(), "[[#Book|Alias]]")
        self.assertEqual(soup.pre.get_text().strip(), "[[#Book|Alias]]")

    def test_duplicate_heading_target_rejected(self):
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.prepare("# Same\n\n# Same\n\n[[#Same]]")

    def test_unresolved_link_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unresolved local link"):
            self.prepare("# Book\n\n[Missing](#nothing)")

    def test_tab_chart_rejected(self):
        with self.assertRaisesRegex(ValueError, "Tabbed"):
            self.prepare("# Book\n\n```\nA\tB\n```\n")

    def test_script_and_style_rejected(self):
        for text in ('<script>alert(1)</script>', '<p onclick="x()">Text</p>', '<p style="color:red">Text</p>'):
            with self.assertRaises(ValueError):
                self.prepare(text)

    def test_no_overwrite(self):
        self.prepare("# Original\n")
        before = (self.root / "work" / "book.html").read_bytes()
        with self.assertRaises(FileExistsError):
            book.prepare(self.source, self.root / "work")
        self.assertEqual(before, (self.root / "work" / "book.html").read_bytes())

    def test_source_change_detected(self):
        self.prepare("# Original\n")
        manifest = book.load_json(self.root / "work" / "manifest.json")
        self.source.write_text("# Changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "hash changed"):
            book.verify_hashes(manifest)

    def test_adapted_html_text_change_detected(self):
        self.prepare("# Book\n\nKeep these words.")
        manifest = book.load_json(self.root / "work" / "manifest.json")
        soup = book.require("bs4").BeautifulSoup((self.root / "work" / "book.html").read_text(encoding="utf-8"), "html.parser")
        soup.p.string = "Different words."
        with self.assertRaisesRegex(ValueError, "text differs"):
            book.validate_document(soup, manifest)

    def test_image_hash_and_cover_geometry(self):
        from PIL import Image
        Image.new("RGBA", (100, 150), (0, 0, 0, 0)).save(self.root / "cover.png")
        self.prepare("![](cover.png)\n\n# Body\n\nContent.", {"cover": {"policy": "image-aspect", "image": "cover.png", "consume_first_image": True}})
        manifest = book.load_json(self.root / "work" / "manifest.json")
        self.assertEqual(len(manifest["image_sequence"]), 1)
        self.assertEqual(manifest["cover_height_mm"], 315)
        self.assertEqual(len(manifest["hashes"]), 2)

    def test_remote_image_rejected(self):
        with self.assertRaisesRegex(ValueError, "local relative"):
            self.prepare("![](https://example.invalid/a.png)")

    def test_geometry_and_unknown_config(self):
        for config in ({"page": {"width_mm": 5}}, {"made_up": True}, {"max_passes": 1}, {"cover": {"policy": "unknown"}}):
            with self.assertRaises(ValueError):
                self.prepare("# Book", config)

    def test_other_font_family_rejected(self):
        with self.assertRaisesRegex(ValueError, "must be Google Sans"):
            self.prepare("# Book", {"font_family": "serif"})

    def test_render_without_google_sans_files_rejected(self):
        self.prepare("# Book")
        with self.assertRaisesRegex(ValueError, "requires Google Sans font files"):
            book.render(self.root / "work" / "book.html", self.root / "work" / "manifest.json", self.root / "candidate.pdf")
        self.assertFalse((self.root / "candidate.pdf").exists())

    def test_portable_resource_lookup(self):
        copy = self.root / "relocated skill"
        shutil.copytree(SKILL / "templates", copy / "templates")
        old = book.SKILL
        try:
            book.SKILL = copy
            self.assertIn("@page", book.css_for(book.read_config(None), 297))
        finally:
            book.SKILL = old

    def test_page_selection(self):
        self.assertEqual(book.selected_pages("3,1-2,2", 4), [1, 2, 3])
        for bad in ("0", "4-2", "5", "x", ""):
            with self.assertRaises(ValueError):
                book.selected_pages(bad, 4)

    def test_footnotes_when_dependency_available(self):
        try:
            import mdit_py_plugins.footnote
        except ImportError:
            self.skipTest("Optional footnote dependency not installed")
        self.prepare("# Book\n\nA note reference.[^one]\n\n[^one]: A complete note.\n")
        manifest = book.load_json(self.root / "work" / "manifest.json")
        self.assertIn("A complete note.", manifest["text"])

    @unittest.skipUnless(os.environ.get("BOOK_PDF_TEST_BROWSER") and os.environ.get("BOOK_PDF_TEST_FONTS"), "Set BOOK_PDF_TEST_BROWSER and BOOK_PDF_TEST_FONTS for real render smoke test")
    def test_real_render_audit_and_page_images(self):
        fonts = json.loads(os.environ["BOOK_PDF_TEST_FONTS"])
        for font in fonts:
            font["path"] = os.path.relpath(Path(font["path"]).resolve(), self.root)
        from PIL import Image
        Image.new("RGB", (120, 180), "navy").save(self.root / "cover.png")
        self.prepare("# Contents\n\n[[#Chapter One|Read chapter]]\n\n# Chapter One\n\nPortable book example with **bold** and *italic*.\n\n| Item | Value |\n| --- | --- |\n| Test | 12 |\n\n![Figure](cover.png)\n", {"fonts": fonts, "toc_page_numbers": True, "cover": {"policy": "crop", "image": "cover.png"}})
        manifest = self.root / "work" / "manifest.json"
        output = self.root / "candidate.pdf"
        result = book.render(self.root / "work" / "book.html", manifest, output, os.environ["BOOK_PDF_TEST_BROWSER"])
        self.assertGreaterEqual(result["pages"], 3)
        report = book.audit(output, manifest, self.root / "audit.json")
        self.assertTrue(report["passed"], report["errors"])
        self.assertGreater(report["internal_links"], 0)
        self.assertGreaterEqual(len(report["convergence"]), 2)
        book.pages(output, self.root / "pages", "1-2", .3)
        self.assertTrue((self.root / "pages" / "page-0001.png").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
