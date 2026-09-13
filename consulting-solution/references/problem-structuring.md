# Problem Structuring

Use this reference to frame an ambiguous problem, select the right tree, and audit its logic.

## 1. Create a problem brief

Before decomposing, capture the smallest useful brief:

| Field | Question |
|---|---|
| Trigger | What changed, or what decision is now required? |
| Decision | What must the decision owner choose or approve? |
| Outcome | What metric or observable condition defines success? |
| Gap | What are the baseline, target, comparison, and time window? |
| Scope | What entity, market, process, population, or geography is included? |
| Exclusions | What is deliberately outside the work? |
| Constraints | What cannot change, or what limits cost, time, risk, and resources? |
| Stakeholders | Who is affected, influential, accountable, or needed for delivery? |
| Evidence | What is known, from which source, and with what confidence? |

If the user's prompt lacks details, do not manufacture precision. State provisional definitions and identify the assumptions most likely to change the answer.

## 2. Distinguish tree semantics

### Partition tree

The children are disjoint subsets whose union equals the parent universe. This supports strict MECE.

Examples: revenue attributed to non-overlapping channels; incidents assigned to one severity band; work packages with one accountable owner.

Require boundary and attribution rules. Test several concrete instances: each should land in exactly one bucket.

### Driver tree

The parent metric is a function of child variables, such as a sum, product, ratio, or probability chain. Children are not necessarily subsets of the parent and may co-vary.

Write the function explicitly. Prefer a decomposition that reveals controllable or diagnostic drivers over a tautological definition.

### Diagnostic or causal tree

The children are candidate explanations of an observed outcome. Causes may co-occur, interact, or sit at different causal distances.

Use the tree to organize investigation, not to claim that reality is independent. Separate:

- location of the symptom;
- immediate mechanism;
- contributing condition;
- root cause;
- trigger.

When interactions or feedback determine the outcome, add a causal map or influence diagram.

### Issue tree

The root and branches are questions. Every child set must collectively provide what is needed to answer its parent. Use it when the answer is not yet known and the team needs a map of the issue space.

### Hypothesis tree

The root and branches are claims. Every important claim must be falsifiable or linked to observable evidence. Use it when there is enough prior knowledge for a working theory or when fast testing is more valuable than broad exploration.

### Decision criteria tree

The branches define what makes an option attractive, feasible, acceptable, or risky. Build the option set separately: criteria and alternatives are different dimensions.

Criteria often overlap. Define them carefully, expose trade-offs, and avoid double-counting benefits or risks in scoring.

### Solution or lever tree

The branches are interventions capable of changing the target outcome. Build this after the mechanism is understood unless the request is explicitly exploratory.

Mark whether levers are alternatives, complements, prerequisites, or mutually incompatible. Do not present a portfolio of combinable actions as an `OR` choice.

### Answer tree

The root is the evidence-backed answer and children are distinct supporting reasons. Use this for synthesis after analysis. Do not convert an untested hypothesis tree into an answer tree by changing question marks into periods.

## 3. Choose a useful first cut

Generate alternatives when the first cut would lead to materially different work. Evaluate each candidate cut against:

- fit with the exact decision;
- ability to isolate meaningful differences;
- measurability or evidence access;
- actionability;
- treatment of interactions;
- ease of mapping to workstreams and owners;
- ability to eliminate or prioritize branches.

The most familiar structure is not necessarily the best. A mathematically correct equation may be unhelpful if it merely restates the metric. A current-state process may constrain strategic thinking when the process itself should change.

## 4. Build and deepen the tree

At each node:

1. State the parent question or claim precisely.
2. Name the splitting principle.
3. State the parent-child relationship.
4. Create sibling nodes at a parallel level.
5. Define ambiguous terms and boundaries.
6. Test concrete instances for overlap and gaps.
7. Add plausible mechanisms or hypotheses beneath descriptive segments.
8. Continue until leaves are separately testable and decision-relevant.

Segmentation identifies where a difference is concentrated but usually does not explain why. Follow a meaningful segment with a driver, process, or causal decomposition.

## 5. Audit the structure

### Root audit

- Is this the actual decision or observed gap?
- Are actor, metric, scope, timing, and constraints sufficiently clear?
- Would a different interpretation lead to a different tree?

### Vertical audit

- Do the children answer, reconstruct, explain, or enable the parent?
- Is the relationship explicit and valid?
- Is a conclusion being supported by reasons, or merely followed by related topics?

### Horizontal audit

- Is one organizing principle used among siblings?
- Are the nodes parallel in abstraction and grammar?
- Can a real instance belong to more than one branch?
- Can a relevant instance belong to none?
- Are differently worded branches actually duplicates?

### Leaf audit

- Can a specific analysis, observation, interview, or experiment answer the leaf?
- Is there evidence that could disconfirm it?
- Could the result change the recommendation?
- Can the work be assigned and completed at the required precision?

### Practicality audit

- Which branches matter most and why?
- Which interactions or feedback loops are hidden by the tree?
- Are data definitions and attribution rules clear?
- Does the tree lead to a decision, not just more research?

## 6. Common failure modes

- Starting from a memorized framework before defining the problem.
- Mixing axes such as geography, product, and customer type in one sibling set.
- Mixing levels, such as a region beside a country inside that region.
- Using labels such as `market`, `operations`, or `people` without answerable questions.
- Treating a segment where the problem appears as its root cause.
- Using a metric definition that provides no new decision lever.
- Assuming a linear process is the right boundary when the root cause lies outside it.
- Treating correlations as causes or ignoring common causes.
- Forcing interdependent drivers into exclusive branches without marking interactions.
- Using `Other` as a dumping ground or evidence of exhaustiveness.
- Building a large tree with no priority or stopping rule.
- Keeping the initial tree unchanged after contradictory evidence.
