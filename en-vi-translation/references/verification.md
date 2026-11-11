# Verification and publication

## Separate evidence

Keep semantic review, structural validation, bilingual alignment, and application testing distinct. Passing any one does not prove the others. Do not report a universal quality score or reuse a fixed count such as "27 checks" as a guarantee. Derive checks from actual source features and mode.

For long documents, maintain a task-local manifest of source hash, unit IDs/types/spans, required translation scope, technical destinations, assets, and review coverage. Preserve useful evidence in a requested report or concise final summary; do not retain unrequested scratch dumps or additional deliverables by default.

## Required structural checks

| Area | Evidence |
|---|---|
| Source safety | Original hash unchanged; no modifications to original images or unrelated files |
| Completeness | All source units accounted for in order; exact translation-required ID set with no duplicate/empty translations; preserve-only units retained without Vietnamese counterparts or omission placeholders |
| Source representation | Exact reconstruction from original spans/literals before translation; full requested scope accounted for |
| Navigation | Existing anchor/block definitions remain unique at the intended location; all internal references resolve, including scope and repeated headings |
| Links | External destinations unchanged; translated labels do not alter URLs, encoding, block references, or required escapes |
| Images | Paths, bytes, and source occurrence order retained; expected count accounts for images repeated only in bilingual table counterparts; all required local assets exist |
| Lists | Hierarchy, marker styles, start numbers, item order, and continuation placement preserved; not just item counts |
| Tables | Mode-appropriate table count, cell ordering and shape; merged cells and HTML spans retained where present |
| Formatting | Heading policy per mode, emphasis, line breaks, superscripts/subscripts, footnotes, fences, math, and necessary HTML intact |
| Publication | Written artifact matches the validated candidate and input has not changed since validation |

Check source defects before translating. Distinguish newly broken links from existing unresolved references, report both, and do not claim all links valid if known source problems remain. Unsupported or ambiguous destinations are limitations, not permission to remove references. A failed required check is a blocker, not a reason to weaken the check without investigating its validity.

Parser tokenization is useful but not enough: a parser automatically balancing blockquote tokens does not prove quote structure survived, and equal list counts do not prove identical nesting. Generic Markdown parsers do not resolve Obsidian block IDs, scoped heading links, or every HTML-anchor behavior. Inspect those explicitly and distinguish static resolution from app confirmation.

## Additional bilingual checks

Verify English segments character-for-character in original order, including punctuation and escapes, after reversing only the recorded self-reference target substitutions. Verify each substitution resolves to the intended edition and anchor; do not exclude whole links or paragraphs from comparison. Check actual paragraph pairing inside quotes, footnotes, and list continuations; two English prose paragraphs before one combined translation fail the layout contract even if a packet-level ID check passes. Translatable tables use the explicit whole-table exception; preserve-only units require no Vietnamese pairing.

Verify exactly one corresponding Vietnamese rendering per translation-required logical unit, with no unintended duplicate image occurrences, heading tokens, anchor definitions, or list markers. Images repeated in bilingual table counterparts must match the source cell mapping. Heading count should remain unchanged under the default bilingual heading policy. Verify that Table of Contents, List of Illustrations, all headings, and complete exhibits remain English-only and retain their source content and placement. Table count doubles only for translated whole-table pairs outside preserved exhibits; other counts need source-specific reasoning. Do not blindly require every link count to double when code, non-translatable elements, or image wrappers make that invalid.

A source substring search alone cannot prove alignment, and comparing output only with the same renderer that generated it can reproduce the renderer's bugs. Use separately derived expected invariants and small marker-based fixtures through a parser, then inspect actual output. Include ordinary paragraphs, numbered and nested lists, multi-paragraph quotations with attribution, captions with inline emphasis, tables, and block/footnote references when present. Check that translated continuation lines do not escape their containers or become accidental code blocks.

## Semantic review

Compare every requested unit against its source for omissions/additions, argument and causal relationships, subjects, negation, uncertainty, terminology, quotations, names, numbers, dates, units, and references. Preserve author's voice and readable Vietnamese. Inspect reported corrections and materially ambiguous passages directly.

Length ratios, unchanged prose detection, glossary scans, and numeric extraction are triage signals, not automatic judgments. Calibrate to the document and distinguish permitted identifiers from untranslated text. Vietnamese whitespace-separated syllables are not equivalent to English words. Numeric checks must retain signs, decimal precision, magnitudes, currencies, and units; never normalize away every decimal/thousands separator and call that proof of equality. Human-readable number words, localized dates, and decimal commas require contextual comparison.

Record apparent source errors separately. Do not silently fix a source equation or add a narrower legal, medical, financial, or statistical claim. If a semantic ambiguity remains material, disclose it rather than marking the translation unconditionally complete.

## Review revisions

Review the actual current artifact, its requirements, and the relevant surrounding rules. For a revised translation, compare changed units with their source and inspect affected structure and references. When reviewing this skill, read changed instructions together with the references they affect and trace a representative input through the resulting workflow. Prior findings are context, not an exhaustive checklist or proof that a fix works.

Confirm that each intended correction works, then look for remaining contradictions and regressions introduced by the change. Derive a small behavioral check from the affected requirement when useful; do not turn each past defect into a permanent special case. Label conclusions as inspected, tested, or unverified according to the evidence. Reopen a broader review only when the change or evidence warrants it.

Keep user-facing findings concise: state the actionable problem, its practical effect, and a precise location. Group findings with the same cause; omit speculative edge cases, repeated explanations, and resolved-issue catalogs unless requested. If no substantive issue is found, say so with the verification scope and limits. Do not require another agent or claim independent review unless one was actually used.

## Publication and stop rule

Validate a candidate before writing the final file. Never overwrite a pre-existing output or externally modified task output without authorization. If updating the task's own output, verify ownership and the previous hash. After publication, verify the written bytes against the candidate and the original input hash. Keep original assets reachable relative to the deliverable; explain which companion folders must travel with it.

Stop after one complete review plus targeted correction checks when meaning is faithful, Vietnamese is clear, required structural/alignment checks pass, and remaining issues are disclosed. Do not reopen broad stylistic reviews without evidence of systemic errors. If required checks fail, hand over an explicitly incomplete result only with clear scope and limitations, not as a finished book.

The final response should identify mode, output path(s), translated/reviewed extent, actual agent/model use if applicable, important checks and corrections, unresolved concerns, image-text exclusions, and application-test status. State plainly when Obsidian has not been opened. Retain a full validation report only if requested or agreed as part of the deliverable. Remove only task-created temporary artifacts when no active worker needs them; never clean shared roots or another task's files.
