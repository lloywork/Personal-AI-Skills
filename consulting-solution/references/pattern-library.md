# Structuring Pattern Library

Use these patterns as construction logics, not as templates to copy mechanically. Combine patterns across levels when that creates a more diagnostic and actionable tree.

## Algebra and driver structures

Use when the outcome is numerical and can be reconstructed from meaningful drivers.

Examples:

- `Profit = Revenue - Cost`
- `Revenue = Customers × Transactions per customer × Revenue per transaction`
- `Subscription customers_end = customers_start + acquisitions - churn`
- `Capacity output = available time × effective rate × yield`
- `Market share = penetration among eligible customers × share of their category spend`

Prefer the equation that reflects the business model:

- product-centric: units × revenue per unit;
- transaction-centric: transactions × average basket;
- customer-centric: customers × lifetime or period revenue per customer;
- subscription: opening base + acquisition - churn, then multiplied by recurring revenue;
- multi-business: sum of profit or revenue by business model before decomposing each one.

Go beyond the first equation. Add qualitative mechanisms beneath the terminal drivers and quantify their contribution where possible.

Avoid:

- tautological definitions that do not reveal a lever;
- equations that ignore the economics of the business;
- relying on point estimates for long-term strategy where variables interact and cannot be forecast reliably;
- calling variables independent merely because they appear in separate branches.

## Process structures

Use when an outcome is generated through a repeatable sequence, journey, lifecycle, or value chain.

Examples:

- awareness → consideration → purchase → onboarding → use → renewal;
- source candidates → screen → interview → offer → accept → onboard;
- order → allocate inventory → pick → pack → hand off → transport → deliver;
- raw materials → manufacture → distribute → use → maintain → dispose.

Define a stage ownership or attribution rule when cases can touch multiple stages. Quantify volume, conversion, time, quality, cost, or failure rate at each stage to locate the important break.

The observed failure may occur inside the process while its root cause lies outside it. If analysis reveals a culture, incentive, policy, technology, or strategy problem, reframe and build a new structure around that cause.

Do not assume the current process should survive a strategic redesign.

## Conceptual structures

Use when the problem is qualitative, long term, strategic, weakly measured, or dependent on understanding the whole context.

Choose a unifying question for sibling categories. Examples:

- actors whose behavior can move the outcome;
- capabilities required to win;
- sources of customer value;
- constraints on adoption;
- mechanisms through which profitability leaks;
- conditions required for an operating model to work.

Adapt familiar frameworks by adding, removing, renaming, or reordering categories. A generic `customers-company-competition` structure is useful only when those actors actually determine the decision.

Conceptual structures cannot prove completeness. Aim to include all material categories, make omissions explicit, and test relevance: would learning the answer in this branch change the recommendation?

## Segmentations

Use segmentation to:

1. separate genuinely different businesses or problem regimes;
2. locate where an outcome is concentrated;
3. generate sharper hypotheses;
4. detect mix effects hidden in averages.

Candidate axes include product, customer need, behavior, value, channel, geography, cohort, tenure, time, use case, and business model.

Choose axes likely to imply different economics, mechanisms, or actions. A convenient demographic cut is weak when its cells would receive the same treatment.

Segmentations usually answer `where`, `who`, or `when`, not `why`. After finding a material segment, decompose its mechanism.

Check mix effects whenever an aggregate average changes while segment-level performance appears stable. Reconcile:

`Aggregate metric = Σ(segment weight × segment metric)`

## Opposite or binary structures

Use `X` versus `not X` to create a fast exhaustive first cut or to organize communication.

Examples:

- real performance change versus measurement artifact;
- internal versus external;
- supply versus demand;
- controllable versus non-controllable;
- recurring versus one-time;
- existing customers versus new customers.

Define the binary precisely. Prefer a split that changes the next analysis or action. `Financial versus non-financial` may sound organized while adding little insight.

Binary structures are often a scaffold. Deepen each side with algebra, process, causal, or conceptual logic rather than stacking generic opposites.

## Diagnostic sequence

A robust real-world diagnosis often combines patterns:

1. Confirm that the observed gap is real rather than a definition, measurement, timing, or mix artifact.
2. Locate the gap by process stage, segment, or driver contribution.
3. Explain the local mechanism with causal hypotheses.
4. Trace the mechanism to controllable root causes.
5. Quantify how much of the gap each validated cause explains.
6. Build solution levers only after the important causes are understood.

## Decision structure

For `should we?` or `which option?` questions, keep four objects distinct:

- objective and decision rule;
- alternatives, including status quo and hybrid options;
- evaluation criteria;
- uncertainties and scenarios.

A common criteria logic is:

- value or attractiveness;
- ability to win or achieve the outcome;
- feasibility and required capabilities;
- risk, acceptability, and reversibility;
- implementation path and timing.

These are headings to adapt, not a universal framework. Define metrics and avoid counting the same benefit under multiple criteria.

## Solution and implementation structures

After diagnosis, generate levers through complementary lenses:

- prevent, detect, respond, and recover;
- reduce demand, increase capacity, or improve productivity;
- people, process, technology, governance, and incentives;
- quick wins, capability building, and structural change;
- pilot, scale, institutionalize, and monitor.

Mark dependencies and incompatibilities. Prioritize a portfolio based on impact, confidence, feasibility, time-to-impact, cost, risk, reversibility, and stakeholder acceptance.
