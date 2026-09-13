---
name: consulting-report
description: >-
  Draft, structure, edit, and review consulting-style analytical reports,
  recommendation reports, executive memos, and project progress reports as
  Markdown (.md) files. Use to turn evidence and analysis into a standalone,
  decision-ready written document. Not for slide planning, primary problem
  solving alone, or producing Word, PDF, or presentation files.
---

# Consulting Report

Turn analysis into a report that readers can understand, verify, and use to
decide or act without a presenter. Deliver report artifacts only as `.md` files.
Preserve the user's requested language, terminology, scope, audience, and length;
the English language of these instructions does not set the report language.

## Select the deliverable

Choose the smallest mode that satisfies the request:

Resolve the target artifact before drafting. When the user identifies an existing
report for improvement, inspect and revise that file rather than creating a
parallel report. Use referenced task history to recover the intended artifact
and accepted constraints when available. If several files remain equally
plausible, clarify the target; do not ask again when the context resolves it.

- **Outline:** Produce an annotated structure with section messages, supporting
  evidence, proposed exhibits, and material gaps. Do not substitute an outline
  when the user requested a complete report.
- **Draft or rewrite:** Produce the complete requested report or section from
  the available evidence. Preserve supplied conclusions only to the extent the
  evidence supports them; flag substantive changes to the user's position.
- **Executive memo:** Compress the decision, recommendation or options, reasons,
  trade-offs, and requested action into a short standalone document.
- **Progress report:** Explain delivery status, emerging findings, issues,
  decisions needed, and next work relative to the agreed plan.
- **Review:** Prioritize weaknesses in reasoning, evidence, completeness, and
  usability; identify their locations and propose specific corrections. If only
  review was requested, produce a review `.md` without overwriting the source.

Read [Report structures](references/report-structures.md) when planning a full
report, memo, progress report, or a report whose genre is unclear.

Identify proposals and procurement submissions before adapting reference files.
Their qualifications, pricing, and future-tense methods are not completed
findings. If the user explicitly requests a proposal, preserve that genre and
use the proposal guidance in the reference; do not force a findings report.

## Frame and organize the report

Infer the audience, decision or purpose, scope, reporting period, evidence base,
and constraints from the brief. Ask only when missing information would
materially change the deliverable and cannot reasonably be inferred. Otherwise
proceed with explicit material assumptions.

Inventory the source material and distinguish its role: primary evidence,
analysis, third-party claims, contractual requirements, or style reference.
Inspect the relevant content, not just filenames or extracted headings. Keep
source locations so consequential claims can be traced back to their origin.

When adapting slides, notes, or workstream lists, rebuild the report's argument
instead of expanding each source item into a section. Separate material needed
to decide from material needed to learn or execute. Keep decisive evidence and
caveats in the body; place detailed primers, work packages, test cases, and
tracking templates in appendices when useful. For mixed audiences, give a brief
reading route and define essential concepts where they first affect the argument.

For substantial restructuring, conversion from slides or notes, explicit style
references, or feedback about disconnected prose, read
[Narrative and revision](references/narrative-and-revision.md).

Form the current answer and its supporting arguments before drafting the body.
For substantial reports, build an annotated outline with:

| Section | Reader question | Intended message | Evidence/exhibit | Gap or caveat |
|---|---|---|---|---|

Use this as a working artifact; deliver it separately only when requested or
useful for an explicitly staged assignment. Do not create a mandatory approval
pause. Revise the outline as evidence changes.

Organize the body around the questions and arguments needed for the decision,
not the chronology of research. Where mandatory requirements exist, track
requirement-to-section coverage without letting administrative material dominate
the main argument.

## Write for independent reading

- Lead with the supported answer or current assessment. An executive summary
  should contain the answer, strongest reasons, material impact if supported,
  decisive caveats, and action or decision needed. Write it after the argument
  stabilizes, then place it near the beginning.
- Give each analytical section a central claim. Develop paragraphs through
  finding, evidence, interpretation, and implication as appropriate; do not force
  this sequence onto every paragraph or label each component mechanically.
- Use conclusion-led analytical subheadings when evidence permits. Neutral
  navigation headings such as Methods or Implementation Plan remain useful.
- Explain why each finding matters and how it connects to the next argument.
  Use connected prose for reasoning and lists for genuinely parallel content.
- Keep analytical scaffolding out of finished prose. Repeated labels such as
  **Analysis:**, **Implication:**, or **Recommendation:** are drafting aids, not
  a substitute for transitions. Express evidence status within the sentence
  (for example, "This suggests..." or "We propose...") where needed. Structured
  labels remain useful in requested forms, tables, and operational checklists.
- Open substantial sections with their purpose and connection to the preceding
  argument when that relationship is not already clear. Connect proposed work
  to the result it produces and how that result enables the next decision.
- Scale detail to the reader. Define unfamiliar terms and abbreviations on first
  use. Move extensive methods and supporting detail to appendices when that
  improves the main narrative without hiding decisive limitations.
- Do not apply a one-page-one-message slide rule. One report argument may need
  several paragraphs and exhibits. Avoid marketing language, repetitive claims,
  and unnecessary descriptions of the consulting team's credentials.

For recommendations, explain the action, scope, reasons, trade-offs, prerequisites,
and implementation implications. Include owners, timing, resources, milestones,
and measures where the assignment and evidence support them. Label proposed
owners or dates as proposed; do not imply stakeholder agreement.

When evidence does not distinguish options, state the decision rule and the
smallest evidence gap that would change the choice. Preserve the decision
owner's authority and the mandate of an options-only or diagnostic assignment.

## Maintain evidence discipline

- Distinguish observed facts, source-reported results, interpretations,
  hypotheses, assumptions, forecasts, targets, and recommendations.
- Never invent data, sources, quotations, interviews, case studies, or completed
  actions. A proposal's promised activity is not a result; a past forecast is not
  an observed outcome merely because its target date has passed.
- Attribute third-party case results to their source unless independently
  verified. Explain relevance and limits before transferring a case's lesson
  to the current problem. Do not assume the same impact will recur.
- Preserve units, periods, populations, baselines, and definitions needed to
  interpret numbers. For estimates, identify assumptions and methods; use
  scenarios or sensitivity analysis when they materially affect the decision.
- Place Markdown source links or clearly keyed source notes close to important
  claims. Use actual URLs or accessible local file paths and page/section/line
  locators as appropriate. Never invent links. Explain extraction limitations
  when tables, diagrams, redactions, or missing text affect the analysis.
- Mark unresolved evidence explicitly, for example `[Evidence needed: ...]`.
  Make useful progress with supported material and label the report preliminary
  if missing evidence prevents a final conclusion.

For a complex report, maintain a working claim ledger linking each consequential
claim to its source, evidence status, material assumptions, and decision
implication. Include it in the output only if it helps verification or is requested.

## Integrate exhibits in Markdown

Choose a table or diagram only when it communicates evidence more clearly than
prose. Use numbered exhibits with a descriptive title, necessary definitions,
sources, and a nearby explanation of the decision-relevant takeaway.

Use Markdown tables for comparisons, options, milestones, and ownership. Split
wide tables rather than filling cells with long paragraphs. Mermaid may be used
inside the `.md` when the target renderer supports it and the diagram adds value;
keep the key meaning understandable from the prose if rendering is unavailable.

Do not generate separate image, HTML, DOCX, PDF, PPTX, or spreadsheet deliverables
under this skill. Do not add publishing or conversion steps. If the user later
requests another format, handle that explicitly with the appropriate capability.

## Review and deliver

Draft incrementally for long assignments and incorporate available feedback.
Before delivery, check:

1. **Purpose and coverage:** The report answers the actual brief and covers
   material requirements without unnecessary chapters.
2. **Argument:** The summary matches the body; supporting reasons justify the
   conclusion rather than merely list completed analyses.
3. **Evidence:** Consequential claims are supported, attributed, qualified, or
   marked as gaps; recommendations do not outrun the evidence.
4. **Consistency:** Numbers, dates, option names, scope, and milestones agree
   across prose, exhibits, and appendices. Flag unresolved source conflicts
   instead of silently choosing a convenient version.
5. **Decision usefulness:** Alternatives, risks, dependencies, and next actions
   are clear to the extent required by the assignment.
6. **Readability:** The document works without narration; sources and exhibits
   are interpretable; headings, tables, and links are well-formed Markdown.

Perform an editorial pass separately from file-integrity checks. Read the summary
and headings as an argument, then read section openings and transitions in
sequence. Look for repeated analytical labels, checklist-like paragraphs,
duplicated conclusions, and detail that obscures the decision. Revise the prose
and section placement, not just the formatting. A valid table of contents and
working links do not establish narrative quality.

Apply feedback to equivalent passages throughout the requested artifact, while
preserving useful structured tables and appendices. After moving or merging
sections, update numbering, contents, cross-references, citations, and summary.
Treat editorial updates separately from evidence refreshes: changing the report
date or wording does not mean its sources were newly verified.

Save the requested deliverable as UTF-8 Markdown in the user's specified path or
a descriptive `.md` filename in the current workspace. Read back the saved file
to check completeness and formatting. Return a clickable link and briefly note
any material unresolved limitation. Avoid repeating the entire report in chat.

## Work with adjacent skills

This skill owns written synthesis and report editing. Use `consulting-solution`
when a substantive problem needs framing or further analysis and that skill is
available; do not require it for a straightforward report rewrite. Use
`consulting-slide` only when slide content is also requested. Both reports and
slides can draw from the same evidence-backed answer; neither is a compulsory
intermediate deliverable for the other.
