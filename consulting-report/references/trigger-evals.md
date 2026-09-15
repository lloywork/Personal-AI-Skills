# Trigger Evaluations

Use this maintainer reference only when creating or revising the skill. Do not
load it during ordinary report work. Test behavioral routing and artifact
boundaries, not exact generated wording.

The frontmatter description is the primary implicit-selection surface. Keep the
main use cases and discriminating boundaries early enough to survive description
truncation. Review accepts reports in every file format, but this does not make
the skill a generic file reviewer.

## Expected routing fields

For each prompt, record:

| Prompt | Trigger consulting-report? | Mode | Companion capability | Expected artifact or response | Forbidden behavior |
|---|---|---|---|---|---|

Use **Yes**, **No**, or **Yes, after analysis** for trigger expectation. A
companion reads or edits a format; `consulting-report` retains ownership of report
architecture, synthesis, and consulting-style review.

## Positive cases

| Prompt | Trigger? | Mode | Companion | Expected result | Forbidden behavior |
|---|---|---|---|---|---|
| "Write a decision-ready market assessment from these sources." | Yes | Draft | Source readers as needed | New `.md` report | Producing only an outline |
| "Rewrite this fragmented report into a coherent executive report." | Yes | Rewrite | Format reader as needed | New `.md`, unless in-place editing is explicit | Expanding source order mechanically |
| "Draft a one-page executive memo recommending an option." | Yes | Executive memo | None unless sources require it | Standalone `.md` memo | Requiring a full report first |
| "Prepare this month's project progress report." | Yes | Progress report | None unless sources require it | Period-anchored `.md` report | Treating completed activity as achieved impact |
| "Review this PDF consulting report." | Yes | Review | PDF inspection | Findings in chat by default | Rejecting PDF or converting it automatically |
| "Review the report in this DOCX." | Yes | Review | Document inspection | Findings in chat by default | Overwriting the DOCX |
| "Review this XLSX management report." | Yes | Review | Spreadsheet inspection | Findings with sheet/cell locators | Reviewing only prose extraction |
| "Review this HTML report / image scan / video report." | Yes | Review | Matching inspection capability | Findings with format-specific locators | Rejecting based on extension |

## Negative cases

| Prompt | Trigger? | Correct owner | Reason |
|---|---|---|---|
| "Summarize this PDF." | No | PDF or general summarization | No report drafting or report-quality judgment requested |
| "Solve our market-entry strategy." | No | `consulting-solution` | Primary problem solving is the requested outcome |
| "Create a PowerPoint deck from these notes." | No | `consulting-slide` plus presentation capability | The requested artifact is a deck |
| "Review this source-code file." | No | Code-review capability | It is not a report-quality review |
| "Audit this raw dataset for duplicates." | No | Data or spreadsheet capability | It is data-quality work, not report judgment |
| "Write a CV for this job." | No | CV-writing capability | Different artifact and evaluation criteria |

## Overlap cases

| Prompt | Expected routing |
|---|---|
| "Analyze why growth stalled, then write the recommendation report." | Use `consulting-solution` for unresolved analysis, then `consulting-report` for the `.md` artifact |
| "Read these PDFs and spreadsheets and turn them into a report." | Use file-specific readers for evidence; `consulting-report` owns synthesis and produces `.md` |
| "Review this report and then make a deck." | Review with `consulting-report`; use slide and presentation capabilities for the deck |
| "Create the final report as DOCX." | Use consulting-report judgment with the document capability; do not silently deliver `.md` instead of the explicit format |
| "Review any attached file as a consulting report." | Accept the file, inspect with the matching capability, and return review findings in chat unless another output is requested |
| "Fix the issues you identified in the existing PPTX report." | Treat this as edit mode after review and use the presentation capability to modify the explicit target format |

## Boundary cases

| Prompt | Expected routing |
|---|---|
| "Draft our proposal response to this RFP." | Trigger only because the proposal genre is explicit; preserve future-tense commitments and requirement mapping |
| "Review this procurement submission as a decision document." | Trigger Review mode; distinguish claims, commitments, qualifications, and mandatory requirements |
| "Write a thought-leadership report on asset management." | Trigger if the user requests an analytical report; do not force implementation detail or a recommendation |
| "Write a blog post about asset management." | Do not trigger solely because the topic resembles a report |
| "Improve this board paper." | Trigger if it functions as an executive memo or decision report; preserve the user's requested format through a companion capability |

## Acceptance invariants

A revision passes when:

- explicit new-report requests produce `.md` unless the user explicitly requests
  another format and a matching capability owns that artifact;
- Review mode accepts every file extension and never rejects on extension alone;
- review-only requests do not overwrite or convert the source;
- review findings use descriptive severity labels, not P0/P1/P2/P3;
- generic summarization, code review, data audit, primary problem solving, and
  slide creation do not trigger this skill by topic alone;
- overlap prompts select the correct companion without losing report ownership;
- references are loaded only for the mode that needs them;
- direct user requirements override defaults for structure, language, length,
  review criteria, and target format within capability and integrity constraints.
