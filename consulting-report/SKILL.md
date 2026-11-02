---
name: consulting-report
description: >-
  Use only when the user explicitly requests a consulting-standard report or
  explicitly invokes consulting-report. Draft, structure, rewrite, or review
  reports within that explicit request. Do not activate for ordinary reports,
  summaries, analysis, executive memos, progress updates, or file reviews merely
  because consulting-style writing could help. New report artifacts default to
  Markdown (.md); inspect existing reports in any format.
---

# Consulting Report

Turn evidence and analysis into a report that readers can understand, verify,
and use without a presenter. Preserve the user's language, terminology, scope,
audience, length, structure, and review criteria unless they ask for changes.
The user's direct request takes precedence over this skill's writing and workflow
defaults. It does not override evidence integrity, safety, permissions, or system
constraints.

Throughout this skill, **material** means capable of changing a conclusion,
recommendation, required scope, risk, cost, timing, or level of confidence.

## Activation condition

Use this skill only when the user explicitly asks for a report to follow
consulting standards or explicitly invokes `consulting-report`. Natural-language
requests such as "viet report chuan consulting" ("viết report chuẩn consulting"),
"write a consulting-standard report", or "rewrite this report in consulting
style" satisfy this condition; the skill name or a slash command is not required.
An explicit request to review a report against consulting standards also qualifies.

An ordinary request to write, summarize, analyze, improve, or review a report,
executive memo, board paper, progress update, or proposal does not qualify on its
own. Do not infer consulting intent from the topic, audience, source format,
complexity, or the potential benefit of this workflow. Handle those requests
normally without applying this skill or imposing its Markdown artifact default.
Do not ask the user to opt into consulting style merely to use this skill.
Mentioning or editing this skill's files is maintenance, not a report request.

Once activated, apply the modes below only within the explicitly requested scope.
Continue revisions of the same report under an established consulting mandate,
unless the user changes that mandate; do not carry it into unrelated tasks.

## Resolve the mode and artifact contract

Choose the smallest mode that satisfies the request:

- **Outline:** Produce an annotated structure with section messages, evidence,
  proposed exhibits, and material gaps. Do not substitute it for a requested
  complete report.
- **Draft or rewrite:** Produce the complete report or requested section from
  the available evidence. Preserve supplied conclusions only to the extent the
  evidence supports them and disclose material changes to the user's position.
- **Executive memo:** Compress the decision, recommendation or options, reasons,
  trade-offs, uncertainty, and requested action into a short standalone document.
- **Progress report:** Explain status, emerging findings, deviations, issues,
  decisions needed, and next work relative to an agreed baseline and period.
- **Review:** Assess an existing report without rewriting it unless requested.
  Read [Review rubric](references/review-rubric.md) and follow its verdict,
  severity, locator, and finding schema.

Inputs are format-agnostic. In Review mode, accept any user-supplied file format;
do not reject a report because of its extension. Use the available file-specific
inspection capability, including visual inspection where layout carries meaning.
If a file is encrypted, damaged, inaccessible, or only partly extractable, inspect
what is available and state the limitation instead of reconstructing missing
content. Once the activation condition is met, the report-review purpose, not the
extension, determines how to inspect the report; generic code, data, or file review belongs elsewhere.

A newly created report artifact under this skill is UTF-8 Markdown (`.md`). A
rewrite into a new report artifact is also `.md`. Review findings are returned in
chat by default and do not require a separate file. If the user explicitly asks
to edit an existing non-Markdown file in place, save a review as a file, or create
another output format, honor that request through the appropriate format-specific
capability. Do not convert or overwrite a review target unless the user asks.

Resolve the target before drafting or editing. When the user identifies an
existing report, inspect that file rather than creating a parallel artifact. Use
available task history to recover the intended target and accepted constraints.
If several files remain equally plausible and choosing one would change the
result, clarify the target.

Read [Report structures](references/report-structures.md) when planning a full
report, memo, progress report, proposal, or a report whose genre or architecture
is unresolved. Identify proposals and procurement submissions before adapting
them: qualifications, prices, and future-tense methods are not completed findings.
Preserve the proposal genre only when the user requests it.

## Frame the assignment and sources

Infer the audience, decision or purpose, scope, reporting period, evidence base,
and constraints from the brief. Ask only when missing information would cause a
materially different deliverable and cannot reasonably be inferred. Otherwise
proceed and state assumptions that are material to interpretation.

Inventory source material by role: primary evidence, analysis, third-party claim,
contractual requirement, or style reference. Inspect the relevant content, not
only filenames, extracted headings, or search snippets. Preserve source locators
so consequential claims can be traced to a page, section, slide, sheet/cell,
record, timestamp, URL, or other format-appropriate location.

Rebuild the argument when converting slides, notes, workstream lists, or source
documents; do not expand each input item into a report section. Keep evidence and
caveats needed to judge the answer in the body. Move detail to an appendix only
when it is needed for verification or execution but would interrupt the main
decision path, and point to it from the body.

Read [Narrative and revision](references/narrative-and-revision.md) when any of
these conditions applies:

- multiple existing sections must be moved, merged, or assigned new roles;
- slides, notes, or workplans must become connected report prose;
- a supplied publication is being used as an architecture or writing reference;
- feedback concerns flow, repetition, disconnected prose, or section order.

## Choose working controls from observable complexity

Form the current answer and its supporting arguments before drafting the body.
Build an annotated working outline when at least one structural condition applies:

- several reader questions depend on a deliberate sequence;
- several source groups must be synthesized into a new argument;
- distinct audiences require different reading routes or modules;
- mandatory requirements must be mapped to report sections;
- existing material needs structural reorganization rather than local editing.

Use this working table:

| Section | Reader question | Intended message | Evidence/exhibit | Gap or caveat |
|---|---|---|---|---|

Revise it as evidence changes. Deliver the outline separately only when requested
or when the assignment is explicitly staged; do not create an approval pause.

Maintain a working claim ledger when at least one evidence condition applies:

- a consequential claim depends on an estimate, forecast, scenario, or sensitivity;
- sources conflict or use different definitions, periods, or populations;
- third-party case results are being transferred to the present context;
- several sources must be reconciled to support one consequential claim;
- an evidence error could materially change the decision or confidence level.

Link each ledger entry to its source, evidence status, assumptions, and decision
implication. Include the ledger in the report only when requested or needed for
the reader to verify the conclusion.

Provide a reading route only when distinct audience groups can omit or prioritize
different modules. Do not add one merely because the report is long.

## Write for independent reading

- Lead with the supported answer or current assessment. The summary function must
  convey the answer, strongest reasons, supported impact, decisive caveats, and
  action or decision needed. It may be an executive summary, an at-a-glance page,
  or an introduction; do not require a heading named "Executive Summary."
- Use a second, shorter summary layer only when different audience roles or a long
  modular report make a single opening inadequate for time-limited readers.
- Give each analytical section a central claim or reader question. Develop the
  reasoning through finding, evidence, interpretation, and implication as the
  content requires; do not label or mechanically repeat that sequence.
- Use conclusion-led analytical headings when evidence supports them. Retain
  neutral headings such as Methods or Implementation Plan where they aid navigation.
- Explain why each finding matters and how it advances the next part of the case.
  Use connected prose for reasoning and lists for genuinely parallel content.
- Keep analytical scaffolding out of finished prose. Labels such as **Analysis:**,
  **Implication:**, and **Recommendation:** do not substitute for transitions.
- Define unfamiliar terms and abbreviations when they first affect the argument.
  Do not hide decisive limitations in an appendix.
- Do not apply slide rules such as one page per message. Avoid marketing claims,
  slogan density, repetitive conclusions, and unnecessary credential descriptions.

For recommendations, explain the action, scope, rationale, trade-offs,
prerequisites, and implementation implications. Include owners, timing, resources,
milestones, or measures only when the mandate calls for implementation detail and
the evidence supports it. Label unconfirmed owners and dates as proposed.

When evidence does not distinguish options, state the decision rule and the
smallest evidence gap that would change the choice. Preserve the decision owner's
authority and the mandate of an options-only or diagnostic assignment.

## Maintain evidence and exhibit discipline

- Distinguish observed facts, source-reported results, interpretations,
  hypotheses, assumptions, forecasts, targets, and recommendations.
- Never invent data, sources, quotations, interviews, cases, or completed actions.
  A proposal's promised activity is not a result; a past forecast is not observed
  merely because its target date has passed.
- Attribute third-party results unless independently verified. Explain relevance
  and transfer limits; do not assume the same effect will recur.
- Preserve units, periods, populations, baselines, and definitions. For estimates,
  identify assumptions and methods; use scenarios or sensitivity analysis when
  they could materially change the decision.
- Put source links or keyed source notes close to consequential claims. Use actual
  URLs or accessible local paths and format-appropriate locators. Never invent a
  link or conceal an extraction limitation.
- Mark unresolved evidence explicitly, for example `[Evidence needed: ...]`.
  Label the report preliminary if missing evidence prevents a final conclusion.

Read [Exhibits and evidence](references/exhibits-and-evidence.md) when the report
contains several quantitative exhibits, scenarios, model outputs, complex tables,
or an explicit request to design or review exhibits. An exhibit belongs in the
body only when it makes a decision-relevant comparison, trend, relationship,
process, or choice clearer than prose. Give it a claim-led title, interpret it
nearby, and preserve enough metadata to verify it.

Use Markdown tables for compact comparisons, options, milestones, and ownership.
Split wide tables instead of filling cells with paragraphs. Mermaid may be used
inside Markdown only when the target renderer supports it and the prose retains
the key meaning if the diagram does not render.

## Validate and deliver

Before delivering a draft or rewrite, check:

1. **Purpose and coverage:** It answers the brief and covers mandatory requirements.
2. **Argument:** The opening answer and body support the same conclusion.
3. **Evidence:** Consequential claims are supported, attributed, qualified, or
   marked as gaps; recommendations do not outrun the evidence.
4. **Consistency:** Numbers, dates, names, scope, assumptions, milestones, and
   exhibit messages agree across the document.
5. **Decision usefulness:** Alternatives, risks, dependencies, decision rules,
   and next actions match the mandate and available evidence.
6. **Readability:** The report works without narration; headings, prose, exhibits,
   sources, tables, cross-references, and links are interpretable.

Perform the editorial pass separately from file-integrity checks. Read the
summary and headings as an argument, then read section openings and transitions
in sequence. Fix repeated scaffolding, checklist prose, duplicated conclusions,
and misplaced detail through reasoning and section placement, not formatting alone.

Apply feedback to equivalent passages throughout the requested artifact. After
moving or merging sections, update numbering, contents, cross-references,
citations, and the opening summary. Treat editorial updates separately from
evidence refreshes: changing the wording or date does not mean sources were
newly verified.

For a new or newly rewritten report, save UTF-8 Markdown to the requested path or
a descriptive `.md` filename in the current workspace. Read it back, return a
clickable link, and note material unresolved limitations without repeating the
entire report in chat. For Review mode, follow the delivery rules in the review
rubric.

## Work with adjacent capabilities

This skill owns report synthesis, report architecture, and consulting-style
review. Use `consulting-solution` when the underlying business problem still
requires substantive framing or analysis; do not require it for a straightforward
rewrite. Use `consulting-slide` for slide storyline or content and a presentation
capability for an actual deck. Use the appropriate document, PDF, spreadsheet,
presentation, image, media, or other inspection capability to access the source
format without transferring ownership of the report judgment.

When maintaining this skill rather than using it for report work, read
[Trigger evaluations](references/trigger-evals.md) and validate changes against
the documented positive, negative, overlap, and boundary cases.
