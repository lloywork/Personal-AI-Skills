# Quality assurance and acceptance

## Automatic evidence

The preparation manifest records source and asset hashes; ordered baseline text blocks and image occurrences; heading IDs; font configuration; geometry; and the original HTML's text. Before rendering, compare the adapted HTML against that baseline. The helper refuses text changes and reordered/missing image assets. HTML grouping changes can still corrupt meaning without changing the text stream, so inspect structural adaptations separately.

Rendering checks local-only resource scope, images loaded, configured font faces loaded, duplicate IDs, local link resolution, text and image parity, target convergence, and horizontal DOM overflow. The headless screen DOM is not a paginated-page proof. Some shapes, vertical overflow, source clipping, reading order, and column errors require PDF or visual checks.

PDF audit binds its results to the candidate hash and render receipt. It checks source hashes, page dimensions, named and explicit internal destination validity, visible reference numbers recorded during rendering, baseline text block coverage with normalized whitespace, actual PDF font embedding, and empty/text-sparse pages as review signals. It also reports limitations. A font listed as embedded does not prove every character used that font. A count of image XObjects is not a count of source placements, so the helper does not equate them.

Whitespace-normalized text matching can produce false negatives at ligatures and unusual extraction boundaries; investigate rather than disabling checks. It does not prove complete reading order, cell alignment, emphasis, or semantic target correctness. A source-side omission from an earlier EPUB conversion is outside what a Markdown baseline can establish.

PDF parser warnings are blockers until explained or fixed. A narrowly scoped normalization may repair an output's cross-reference structure but must preserve and revalidate page references, links, outlines, and content. Never silently suppress warnings and call the PDF clean.

## Visual evidence

Use the bundled `pages` command to render ordered PNGs; it uses `pypdfium2` and needs no external PDF executable. Honor the host's visual-reading workflow when available. Supply the exact PDF, page count, selected original page numbers, and PNGs. Inspect contact sheets for overall rhythm and full pages for fine details. Successful rendering alone proves no visual quality.

Sample by layout and risk, not a fixed arbitrary page count: cover, front matter, contents continuation, chapter starts/ends, every image category, widest and longest tables, tall rows, all custom chart formats, footnotes/endnotes, index, appendix boundaries, and every previously failing page plus its neighbors. Automated warnings should expand the sample. After a global geometry/font change, reselect samples from the rebuilt PDF.

Check edge-to-edge cover coverage and crop safety; Vietnamese accents and fallback glyphs; readable embedded image labels; headings stranded at page bottoms; figures separated from captions; diagram/explanation separation; table cells wrapping into wrong columns; lost repeated headers; unintended blank pages; oversized gaps; and notes confused with numbered lists. Do not treat legitimate source defects as newly introduced layout bugs, but disclose them.

## Acceptance and publication

Accept only the exact candidate whose automatic checks and visual review have been examined. The automatic audit's `passed` means its implemented checks passed, not visual approval or press readiness. Record additional semantic/manual checks explicitly. A missing vision capability leaves visual acceptance unverified; report that limitation before handing over a draft.

Report source/output paths, page count, file size, geometry, font evidence, cover policy, convergence, structural adaptations, visual coverage, and source limitations in proportion to the task. Never claim all pages were visually inspected unless that occurred. Publish without overwriting existing user work unless specifically authorized. Verify the delivered bytes against the accepted candidate.
