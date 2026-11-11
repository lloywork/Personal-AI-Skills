# Runtime configuration

The configuration is JSON. Unknown top-level fields are rejected. Start with `templates/config.example.json`; copy it to the task directory rather than editing the shared template. Input/output/work directories are CLI arguments, not embedded in a reusable preset. Relative resource paths resolve against the configuration file; source image paths resolve against the Markdown file.

| Field | Meaning |
| --- | --- |
| `title`, `language` | PDF HTML title and HTML language tag; does not translate content |
| `page.width_mm`, `page.height_mm` | Positive physical body page dimensions |
| `margins_mm.top/right/bottom/left` | Nonnegative, single-sided content margins |
| `font_family` | Must be `Google Sans`; other family values are rejected |
| `font_size_pt`, `line_height` | Positive text size and unitless leading |
| `fonts` | Explicit Google Sans files, style, and weight; required before rendering |
| `chapter_break_level` | Heading rank that starts new pages, 1 by default; 0 disables |
| `toc_page_numbers`, `toc_heading` | Add generated physical page numbers to existing links under a unique contents heading |
| `cover` | Explicit policy and optional image, described below |
| `image_rules` | Ordered path-glob sizing overrides for reviewed image groups |
| `max_passes` | Maximum reference-convergence passes, 2 through 20 |

Example overrides to merge manually into the template:

```json
{
  "font_family": "Google Sans",
  "fonts": [
    {"path": "fonts/Regular.ttf", "style": "normal", "weight": 400},
    {"path": "fonts/Bold.ttf", "style": "normal", "weight": 700},
    {"path": "fonts/Italic.ttf", "style": "italic", "weight": 400},
    {"path": "fonts/BoldItalic.ttf", "style": "italic", "weight": 700}
  ],
  "cover": {
    "policy": "image-aspect",
    "image": "assets/cover.jpg",
    "consume_first_image": true
  },
  "image_rules": [
    {"pattern": "images/card-*.png", "width_mm": 35, "max_height_mm": 80},
    {"pattern": "images/reference-*.png", "width_mm": 145, "max_height_mm": 220}
  ]
}
```

These filenames and image sizes illustrate configuration shape, not required resources or universal recommendations. Supply font faces actually needed by source emphasis and headings; do not rely on synthetic bold/italic for a requested reproducible family. The template leaves `fonts` empty because no font is bundled. Supply actual Google Sans files before rendering; an empty list blocks rendering. Verify their family identity rather than relabeling another font as Google Sans. The helper checks each supplied font's coverage conservatively against the manuscript; unsupported characters must be reported, not silently rendered using another family.

Cover policies are `none`, `contain`, `crop`, or `image-aspect`. Every non-`none` policy needs `image`. `consume_first_image` defaults to false and only moves a matching first standalone source image when true. The helper uses physical PDF numbering throughout. It does not implement Roman front matter, mirrored gutters, chapter-running headers, automatic indexes, or press marks.

For host-specific settings use runtime values, not edits to the shared engine. For example, pass `--browser` with a locally resolved executable only when Playwright's managed Chromium is unavailable. `pages` accepts `--pages all` or a comma-separated selection such as `1,4-7,12`; file names retain original one-based PDF page numbers. HTML adaptation must remain local-only and preserve the manifest baseline, with any authorized content change reviewed separately.
