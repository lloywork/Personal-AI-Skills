# Pagination and reference convergence

## Logical keep relationships

Keep a heading with opening content, a figure with its caption, a table header with initial data, and a diagram with the explanation needed to interpret it. Use semantic wrappers and targeted `break-after: avoid`, not a global no-break rule. A group taller than the usable page must have a deliberate split strategy. Repeating headers must belong to the correct table schema.

Use widows/orphans for prose. Distinguish intentional sparse title/dedication pages from accidental blank pages. Consecutive explicit page breaks, named-page transitions, and full-page images can produce blank pages; inspect transitions. Long notes and URLs need wrapping without excessive justification. Endnotes need a visible label or separator so their numbering does not look like more exercise steps.

Define running headers and page-number suppression deliberately. The baseline has no running title, a physical page number on body pages, and no number on the cover. Quiet title/dedication pages or chapter-specific headers require reviewed named-page CSS or a separate adapted renderer. Do not present publishing conventions as universal obligations.

## References

The prepared HTML assigns stable heading IDs and automatically adds page-number spans to source contents links only when `toc_page_numbers` is true and a verified contents heading exists. It does not invent a new contents section. For custom lists, add a span with `data-page-target="actual-id"`. Keep an actual `href="#actual-id"` link to that destination: Chromium may emit named destinations only for linked targets.

Render each pass to a separate file. Read it only after the write completes. Resolve all page-reference IDs, update spans, and rerender until the complete relevant target-to-page mapping equals the prior pass. A maximum-pass failure is a blocker. Keep target membership stable as well as page values. Do not delete the only link to an anchor while deduplicating a visual page range.

The bundled renderer uses physical PDF page numbers, including a cover if present. Distinguish physical page position, printed number, PDF page label, and body page index if implementing Roman front matter or a body restart. After any cover insertion, merge, reordering, or normalization, revalidate links and reference numbers against the actual final PDF, not the body-only intermediate.

Chromium and PDF libraries may expose named destination strings with escaping or a leading slash. The helper normalizes these for lookup and rejects collisions; a mismatch is not automatically a missing destination. Target existence is still weaker evidence than correct source-reference meaning.

## Stable candidate ownership

Never read or publish a partially written PDF. Checks and visual review must name the same candidate and hash. Do not reuse stale audit JSON after a rebuild. After acceptance, copy the exact candidate bytes, verify the copy hash, and retain any requested reproducibility artifacts. Do not recreate the source from the output to hide discrepancies.
