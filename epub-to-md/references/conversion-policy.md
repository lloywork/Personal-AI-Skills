# Conversion policy and source-specific profiles

## Evidence from the reference workflow

This skill was informed by session `ses_e404924fdffe6HiTJYGRouWCIL`: direct ZIP/OPF/spine parsing, original-byte images, Markdown plus HTML, then Obsidian adaptation with verification after each change. That book used nine spine documents, one cover image and two tables. Those counts, its twelve chapters and its Calibre classes are not defaults for other books.

Regression cases from the session include literal list numbers accidentally parsed as Markdown, punctuation-only italic spans producing visible asterisks, and double-escaped entities. Preserve tests for these problems. The session did not test the Obsidian UI.

## Profiles

Pass a UTF-8 JSON file with `--profile <path>`. Relative input/output paths are resolved by the process working directory, not by the profile directory. Profile paths are never loaded from the EPUB itself.

```json
{
  "heading_selectors": {
    "p.chapter-title": 2,
    "p.section-title": 3
  },
  "bold_selectors": ["span.book-bold"],
  "italic_selectors": ["span.book-italic"],
  "underline_selectors": ["span.book-underline"],
  "toc_selectors": ["div.contents"]
}
```

Prefer selectors verified by inspection, such as `div.contents`, rather than assuming a namespace mapping. An empty profile is valid. Unknown keys, invalid selectors and heading values outside 1 through 6 are errors.

Heading selectors must match a whole text block, not an inline span inside a sentence. The converter also respects existing `h1` through `h6`. The profile changes structure or emphasis, not wording. CSS class names such as `calibre7` have no built-in meaning. Simple inline `font-weight`, `font-style` and `text-decoration` are recognized, but the full CSS cascade, pseudo-elements, fonts and layout are not evaluated. External CSS files are listed during inspection. If they encode meaningful emphasis or symbols, inspect and map them, or report the gap before delivery.

For plain-text contents lists, a selected TOC container makes matching paragraphs eligible for links to unique headings. Actual source hyperlinks are always remapped independently. The engine does not use fuzzy title matching or infer chapter titles from a font size alone.

## Assets, ordering, and difficult structures

Resolve ZIP references with POSIX paths, relative to the containing OPF/XHTML. Reject traversal, duplicate members, unsafe resource paths and excessive archive sizes. Never use `extractall`. File names for exported images contain a stable path hash to avoid collisions. Copy original bytes, including SVG assets, without resizing or recompression. Original SVG files may depend on external resources, so fail on unsafe SVG dependencies rather than calling them self-contained.

Include every spine item in declared order, including `linear="no"`, and report it. Do not silently lose back matter or footnotes. Non-spine XHTML is not appended automatically: inspect it and disclose the omission. When it contains required referenced content, a conversion must stop rather than drop that link target. A future adaptation may append verified supplemental content in a documented order.

Simple tables must be rectangular, have no merged cells or nested tables, and contain only safe inline structure. Keep complex tables as HTML. For a headerless simple table, add an empty Markdown header and record the generated cells separately. Preserve cell roles, values in order and row/column spans. Keep tables as HTML when their header roles cannot be represented by a single Markdown header row. Do not guess that the first data row is a header.

Keep inline images inline; ordinary block images may use `![](...)`. SVG wrappers may be unwrapped only when they contain one image and no meaningful vector content, text, identifiers or extra semantic attributes. Otherwise stop with a precise limitation. MathML, scripts, active embeds, encrypted assets and unresolved CSS-generated semantic content are not covered by a successful text-only check.

EPUBs can contain malformed XML, CSS-dependent content, JavaScript, image-only pages, or DRM. State what is unsupported. Do not execute scripts, bypass DRM or fabricate missing text. OCR and visual reconstruction require a separately requested workflow.

## Report contract

`conversion-report.json` records input/output hashes, mode and profile, spine sections, source and generated table cells, image assets and occurrences, remapped links, residual HTML, warnings, and verification scope. The Markdown SHA-256 binds the report to the verified file. Obsidian UI testing defaults to false and must not be changed without actual testing.

Verification normalizes away whitespace, but never strips punctuation or arbitrary Markdown syntax from the expected source. Image markers are compared as separate events, not text labels. A mismatch includes local diagnostic context and prevents writing the candidate. Do not replace failed checks with a hard-coded success flag, patch expected counts to hide data loss, or describe generated table headers as source cells.
