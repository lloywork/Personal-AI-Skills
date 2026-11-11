# Page geometry, typography, and covers

Choose geometry from the use case and source. A long prose book and a dense reference atlas need not share a page size or line length. The example template uses A4 and asymmetric binding margins as an editable starting point. Single-sided left binding is not the same as mirrored inside/outside margins for duplex printing. The bundled renderer supports single-sided margins only; duplex adaptations must be explicit and checked on odd/even pages.

Typography must support the manuscript's actual code points, including Vietnamese combining marks. Always use Google Sans for all generated text, including code and page numbers. Supply the regular, bold, italic, and bold-italic faces actually required, using explicit Google Sans files. If a required face or character is unavailable, stop and report it instead of substituting another family. Original lettering embedded in source images remains unchanged. The helper checks configured font file character coverage and runtime loading, while PDF audit lists actual embedded fonts. A font-family declaration or one font name in a PDF does not prove absence of fallback. Do not distribute proprietary font files without the right to do so.

## Cover policy

Resolve these independently: physical page dimensions, edge-to-edge coverage, permission to crop, and preservation of aspect ratio. Use one explicit configuration:

| Policy | Page | Artwork behavior |
| --- | --- | --- |
| `none` | No extra cover | The first source image remains ordinary content |
| `contain` | Body page dimensions | Entire image visible; white space may remain |
| `crop` | Body page dimensions | Aspect ratio retained, artwork cropped to fill; inspect text safety |
| `image-aspect` | Width matches body page; height follows image | Entire image fills a differently proportioned first page |

Supply `cover.image` relative to the configuration file. For a cover already present as the first image-only source paragraph, `cover.consume_first_image: true` moves that one occurrence into the cover; it must match the configured file. Other occurrences remain untouched. Do not silently create a duplicate cover or remove title artwork. Headers and page number are absent on the cover. In the baseline helper the cover still counts as physical page 1.

If identical page size, full coverage, zero cropping, and zero distortion conflict, explain the conflict. A mixed-size cover can suit screen reading but may be unsuitable for a fixed-sheet print job. Never silently select mixed page sizes for a user who requested uniform A4.

Edge-to-edge coverage in a PDF is not a promise that an ordinary printer can print borderlessly. Printer bleed, trim boxes, marks, and color management are a separate scope.

## Runtime configuration and portability

Copy `templates/config.example.json` into a task directory and edit it. Relative font and cover paths are resolved from that config file, while Markdown images resolve from the Markdown directory. Paths to input, output, browser, and temporary directories are runtime arguments. The package does not search any developer-specific font or browser location. An absent requested resource is a blocker with a reported error.
