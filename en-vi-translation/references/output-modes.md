# Output modes and alignment

## Source representation

Keep original file bytes read-only and retain their hash. Build stable IDs with source offsets/spans, exact raw text, structural type, section context, and ordering. Account for whitespace and literal structural elements. Reconstruction must equal the original before adding translations. Store Vietnamese separately; agents should not rewrite the English as part of their output.

Use a source-aware parser/token stream with source positions, supplemented by explicit handling for Obsidian syntax. Blank-line splitting alone is unsafe for multi-paragraph list items, adjacent items, blockquotes, fences, HTML, and tables. A packet is a scheduling container, not a display unit. Split or explicitly represent actual paragraphs inside compound structures so every English paragraph can pair with its own Vietnamese paragraph.

For simple units, a portable translation exchange is:

```json
[
  {"id": "U000001", "vi": "Bản dịch tương ứng."}
]
```

Resolve navigation against the actual output filename and location. At assembly, remap verified file-qualified self-references to the corresponding edition; leave links to other documents unchanged. Record source and output targets by occurrence. In `en-vi`, only these recorded target substitutions may differ in original segments, and reversing them must recover the exact source.

Define a richer schema before dispatch for multi-part structures. Preserve parent-child relationships, list marker and continuation indentation, quote depth, table cells/spans, anchors, and inline links as structural metadata. Do not use a hardcoded range of book-specific unit IDs to decide how to render.

## Vietnamese-only edition (`vi`)

Replace translatable text with reviewed Vietnamese while preserving structural roles. Retain heading depth, list topology and numbering, tables, emphasis, necessary HTML, image paths, block IDs, and other technical identifiers. Do not retain full English paragraphs unless they are intentional identifiers or explicitly requested quotations.

Workers translate link labels but leave technical targets unchanged. At assembly, map each original heading to its translated heading using source identity and scope, not only a global text dictionary. Handle repeated headings and scoped references. Update only verified self-reference filenames and targets whose headings changed; preserve external URLs, block references, and HTML-anchor identities. Check that every target resolves uniquely. Do not invent or relocate block IDs to make a checker pass.

Prepare Obsidian-compatible syntax when requested. Correct malformed source syntax only with a deliberate documented adaptation that preserves visible content, structure, and reference identity. Do not silently normalize legitimate prose numbering into lists or remove escapes globally.

## Bilingual edition (`en-vi`)

Keep the entire Table of Contents and List of Illustrations, every heading, and each complete exhibit in English only, with no Vietnamese counterpart. Exhibit scope includes its title, caption, labels, body or table/figure, source line, and attached notes. Identify boundaries from document structure and context, not the word "Exhibit" alone; do not classify every ordinary table or image as an exhibit. Translate discussion of an exhibit outside those boundaries. A heading exclusion preserves the heading itself, not the whole section beneath it. If a boundary remains ambiguous, resolve or disclose it before claiming complete coverage.

Classify units as translate or preserve-only for each requested edition before dispatch. If both editions are requested, translate the union of required units into the shared mapping, then suppress Vietnamese counterparts for preserve-only units when rendering `en-vi`. Preserve-only units remain present in their original position and are checked for source fidelity, without an empty translation placeholder or a required Vietnamese mapping. These exclusions override the general pairing and caption rules below and do not apply to `vi`.

Preserve English text, punctuation, escapes, technical identifiers, and order. Insert Vietnamese immediately below each corresponding logical element, not after a complete chapter or several prose paragraphs. The English portions must remain exactly recoverable, reversing only recorded self-reference target substitutions; layout boundaries may require explicit handling to interleave translations inside a compound block.

| Element | Rendering contract |
|---|---|
| Paragraph | Exact English paragraph followed immediately by Vietnamese |
| Heading | Original English heading only; no Vietnamese heading or bold translated counterpart |
| List item | English and its Vietnamese continuation inside the same item; no new marker or increment |
| Nested/continuation paragraph | Pair at the original nesting position, with indentation derived from the actual parent marker |
| Blockquote | Pair each paragraph, including attribution if separate, at the same quote depth within its container |
| Table | Outside preserve-only units, complete English table followed immediately by a structurally equivalent Vietnamese table; tables are the explicit exception to prose paragraph pairing |
| Image | Keep each original image occurrence once outside paired tables; inside paired tables, retain the corresponding image in each table. Translate source-provided caption/alt text only outside preserve-only units, at the correct nesting position |
| Footnote | Keep its definition identity once; pair translatable paragraphs inside the definition and preserve backlinks |
| Contents/illustrations list | Preserve the complete section in English only, including entries and page labels |
| Exhibit | Preserve the complete exhibit in English only; do not add a translated table, caption, or body |
| Index item | Pair within the existing item, preserving ordering, page labels, and link targets |
| Code/math | Keep executable code, formulas, and identifiers intact; translate surrounding prose, not tokens blindly |

Retain all original heading and block targets. Vietnamese labels may link to the same original destination, but translated text must not define duplicate anchors or block IDs. Do not add Vietnamese headings that clutter the outline or change navigation. Do not assume a generic Markdown parser understands Obsidian block IDs or scoped links.

Example:

```md
## Decision making

The team can revise its hypothesis.

Nhóm có thể điều chỉnh giả thuyết của mình.

10. Test the assumption.

    Kiểm chứng giả định.
```

Continuation indentation depends on the marker width and nesting, not a universal two or four spaces. Preserve line-by-line indentation for wrapped or multi-paragraph translations. Avoid automatically surrounding captions with emphasis markers that could conflict with their own inline formatting.

## Unsupported structures

Inspect complex HTML tables, inline anchor targets, nested quotations, images in links, multiline footnotes, math blocks, and embedded HTML before defining the renderer. Preserve necessary HTML instead of flattening merged cells or losing semantics. For a bilingual complex table outside a preserved exhibit, keep the English structure unchanged and create a corresponding translated structure, without duplicating IDs. If a safe representation cannot be established, report the blocker and agree an adaptation instead of dropping content.

For both editions, translation must not create accidental code blocks, new list items, malformed emphasis, or new broken references. General Markdown compatibility and actual Obsidian behavior are separate claims.
