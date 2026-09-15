# Review Rubric

Use this reference only for Review mode. Review the report that exists; do not
silently rewrite, convert, or overwrite it. Return findings in chat by default.
Create or edit a review artifact only when the user requests one.

## Inspect any report format

Accept every file format as a potential review source. The extension does not
determine whether the report is in scope. Use the most appropriate available
inspection capability and examine the features that carry meaning:

- page layout, figures, notes, and pagination in fixed-layout documents;
- headings, styles, tracked changes, comments, and tables in editable documents;
- slide sequence, speaker-independent meaning, and visual hierarchy in decks;
- sheets, formulas, cell ranges, charts, and visible assumptions in workbooks;
- navigation, responsive presentation, and linked evidence in HTML or websites;
- legibility and spatial relationships in images or scans;
- timestamps, captions, claims, and transitions in audio or video;
- records, fields, encodings, or schemas in other structured files.

Use a locator suited to the source: page, section, paragraph, exhibit, slide,
sheet/cell, record, timestamp, frame, filename, or URL. If the file is encrypted,
damaged, inaccessible, or incompletely extracted, separate that access limitation
from quality findings. Never infer unseen content.

The request must still concern a report or report-like decision document. A
generic request to review code, raw data quality, media production, or file
integrity does not trigger this skill unless the user also asks for consulting-
report judgment.

## Start with a readiness verdict

Choose one verdict and explain it in one or two sentences:

- **Ready to use:** No unresolved issue materially impairs the stated purpose.
- **Ready after revision:** The central conclusion is usable, but identified
  changes are needed before circulation or decision use.
- **Not ready for decision use:** A conclusion, evidence base, required coverage,
  or presentation failure makes the report materially unreliable or unusable.

Use the user's language for verdicts and severity labels.

## Use descriptive severity, never priority codes

Do not label findings P0, P1, P2, P3, or with similar priority shorthand. Assign
severity from consequence, not personal preference:

- **Critical — must fix before decision use:** The issue can invalidate the main
  conclusion, reverse the recommendation, misstate decisive evidence, omit a
  mandatory requirement, or make the document unsafe to rely on.
- **Major — fix before circulation:** The issue materially weakens an important
  line of reasoning, evidence, coverage, consistency, or usability, even if the
  central conclusion may survive.
- **Moderate — address in the next revision:** The issue does not change the main
  conclusion but clearly reduces comprehension, traceability, comparability, or
  execution readiness.
- **Minor — local editorial correction:** The effect is confined to wording,
  formatting, navigation, or consistency and has no material analytical impact.

Translate these labels into the user's language while preserving their meanings.
Do not inflate severity because a fix is easy or a passage is stylistically weak.

## Write each finding as an actionable unit

Use this schema:

| Severity | Location | Finding | Consequence | Specific correction | Basis or limitation |
|---|---|---|---|---|---|

For each finding:

1. Identify the smallest precise location that lets the user verify it.
2. State what is wrong or missing, not merely that it "could be improved."
3. Explain the consequence for reasoning, trust, coverage, or decision use.
4. Propose a correction specific enough to implement without guessing intent.
5. Cite the conflicting passage, source, exhibit, or inspection limitation.

Group findings from highest to lowest severity. Within one level, order them by
their effect on the report's central purpose. If no actionable finding exists,
say so; do not manufacture issues to populate every level. Mention strengths only
when they help preserve an effective feature during revision.

## Review dimensions

Evaluate the dimensions supported by the source and request:

- **Purpose and coverage:** Does the report answer the actual brief and mandatory
  requirements at the promised depth?
- **Architecture:** Does the chosen linear, modular, collection, or memo structure
  match how readers will use the report?
- **Argument:** Do the opening answer, section claims, evidence, implications, and
  ending form one assessable case?
- **Evidence:** Are consequential claims supported, attributed, qualified, and
  distinguishable from assumptions, forecasts, targets, and recommendations?
- **Exhibits:** Does each exhibit advance a claim, preserve definitions and
  sources, and receive a nearby interpretation?
- **Consistency:** Do numbers, dates, names, scope, assumptions, and messages agree
  across prose, exhibits, summaries, notes, and appendices?
- **Decision usefulness:** Are alternatives, trade-offs, risks, dependencies,
  decision rules, and next actions calibrated to the mandate and evidence?
- **Independent readability:** Can intended readers understand and navigate the
  report without spoken explanation?
- **Format integrity:** Are layout, links, tables, figures, formulas, media, or
  other format-specific elements intact enough to carry the intended meaning?

Do not penalize a report for omitting a standard section that its purpose does
not require. An executive summary is a function and may appear as an at-a-glance
page or introduction. Do not demand owners, timing, and implementation detail
from a diagnostic or options-only mandate.

## Close the review

After the findings, state:

- the smallest revision set needed to reach the next readiness level;
- any material content, source, or rendering limitations;
- whether the review covered content, presentation, or both.

If the user asks to implement corrections, move to edit or rewrite mode, preserve
the accepted findings and constraints, and use the target format's editing
capability. A review request alone does not authorize changes to the source.
