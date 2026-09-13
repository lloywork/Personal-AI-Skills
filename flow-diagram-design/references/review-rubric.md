# Flow diagram review rubric

Use this rubric for review, audit, correction, or redesign requests. Inspect the diagram against the reference for its declared family before assigning conformance.

## Severity

- **Error:** changes, breaks, or obscures the intended logic; uses a symbol with materially wrong semantics; leaves a material path incomplete; or makes a false compliance claim.
- **Warning:** creates plausible ambiguity, violates an applicable convention, mixes notation, or makes maintenance difficult without necessarily changing the current logic.
- **Suggestion:** improves readability, consistency, or economy without correcting a semantic defect.

Prioritize errors, then warnings, then suggestions. Do not inflate cosmetic preferences into compliance defects.

## Review dimensions

### 1. Purpose and boundary

- Is the communication goal clear?
- Is the chosen diagram family appropriate?
- Are the trigger, outcome, scope, actors, systems, or boundaries defined at the needed level?

### 2. Notation and semantics

- Does every shape have one stable meaning?
- Are the symbols valid for the declared notation and chart family?
- Are extensions or hybrid notation disclosed and explained?
- Are activities, data, states, actors, resources, and annotations kept semantically distinct?

### 3. Logic

- Does every material node participate in a valid path?
- Does every edge have a source and target?
- Are decision exits labeled, mutually understandable, and sufficiently complete?
- Do loops have a cause, return point, and exit?
- Are forks and joins semantically matched?
- Do all material paths terminate or continue through a valid reference?

### 4. Completeness

- Are inputs, outputs, owners, handoffs, exceptions, and failure outcomes included when relevant?
- Are documents, data stores, interfaces, or transition events missing from logic that depends on them?
- Are assumptions or unknown rules visible instead of invented?

### 5. Readability

- Is there one primary reading direction?
- Are crossings, backtracking, long lines, and dense clusters minimized?
- Are labels concise, specific, and legible?
- Are shapes, spacing, line styles, arrowheads, and lanes consistent?
- Does the diagram remain understandable in grayscale?

### 6. Abstraction and traceability

- Does the diagram remain at a coherent level of detail?
- Are child diagrams used where detail would overload the parent?
- Do identifiers, subprocess names, connectors, and references match across views?

### 7. Conformance

Classify the result as:

- **ISO 5807 compliant** only after checking ISO symbol applicability, geometry, and conventions;
- **ISO-aligned** when compatible ISO rules are used with disclosed extensions; or
- **Notation-specific** when another native notation governs the diagram.

If evidence is insufficient, say that conformance is unverified rather than guessing.

## Finding format

For each material finding, report:

1. location or affected node/edge;
2. severity;
3. violated or relevant rule;
4. effect on interpretation or operation; and
5. a concrete correction.

After the findings, summarize the conformance mode, unresolved assumptions, and the smallest set of changes needed to make the diagram correct and readable. If no material issue exists, say so directly and avoid manufacturing findings.

