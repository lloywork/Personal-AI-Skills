# Exhibits and Evidence

Use this reference for reports with several quantitative exhibits, scenarios,
model outputs, complex tables, or an explicit exhibit-design or exhibit-review
request. An exhibit is part of the argument, not decoration or a data appendix
placed in the body.

## Give each exhibit a job

Use an exhibit when it communicates a decision-relevant comparison, trend,
distribution, relationship, process, scenario, or choice more clearly than prose.
Before building it, state the question it answers and the conclusion the reader
should be able to assess. If it only repeats the paragraph, keep the stronger form.

Match the form to the relationship:

- table for exact values or multi-attribute comparison;
- line or area chart for change over time;
- bars or dots for category comparison or ranking;
- waterfall for an additive bridge with a valid baseline;
- matrix for two explicit dimensions and comparable items;
- flow or diagram for sequence, dependency, decision, or system interaction;
- scenario table or chart for outcomes under stated assumptions.

Do not select a chart because a reference report used it. Preserve the analytical
relationship even when Markdown requires a table or text-based diagram.

## Build a complete exhibit

Each consequential exhibit should contain, as applicable:

1. A number and a claim-led title that states the supported message.
2. Units, scale, period, population, geography, currency, and price basis.
3. Definitions for categories, metrics, baselines, and calculated fields.
4. Notes for exclusions, rounding, missing values, or methodological constraints.
5. A real source or keyed source note with a precise locator.
6. A nearby interpretation explaining why the pattern matters for the decision.

Use a descriptive title only when the evidence cannot support a stronger claim.
Do not imply causation from correlation, generalize beyond the sampled population,
or hide an adverse comparison in notes.

## Separate evidence states

Make observed, source-reported, calculated, assumed, forecast, target, and proposed
values distinguishable. For calculated outputs, preserve the formula or method at
the level needed to reproduce the result. For estimates, show the assumptions
that drive the range.

Treat scenarios as decision tools, not predictions. State:

- which inputs vary and which remain fixed;
- why the range is plausible;
- the outcome measure and time horizon;
- the threshold or decision rule that changes the recommended action.

When sources conflict, show the definitions or periods causing the difference
before choosing a value. Do not average incompatible figures to create false
precision.

## Place exhibits in the narrative

Introduce the question or claim before the exhibit when readers need context.
Place the exhibit close to the passage that interprets it. The surrounding prose
should explain the decision-relevant pattern, exception, uncertainty, and
implication without narrating every cell or data point.

Read section headings and exhibit titles in sequence. They should form an
evidence path that supports the opening answer. Move verification-heavy detail to
an appendix only if the body preserves the decisive result and caveat.

## Implement in Markdown

Use Markdown tables for compact comparisons and exact values. Split a wide table
when horizontal scanning or paragraph-length cells make it hard to interpret.
Align decimal precision with the evidence; do not add digits that imply accuracy
the source does not have.

Use Mermaid only when the target renderer supports it. Provide enough prose that
the report retains its meaning when a diagram does not render. Do not create a
separate image, spreadsheet, HTML page, or other artifact unless the user asks
and the appropriate capability is used.

## Review an existing exhibit

Check five questions:

1. Does the exhibit answer a question that matters to the argument?
2. Does the title state only what the evidence supports?
3. Can a reader interpret the values from the units, definitions, period,
   population, baseline, notes, and source?
4. Does nearby prose explain the implication and material uncertainty?
5. Does the exhibit agree with the summary, body, and other exhibits?

Classify any finding with the severity definitions in
[Review rubric](review-rubric.md), not with priority codes.
