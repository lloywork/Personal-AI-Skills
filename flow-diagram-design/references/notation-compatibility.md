# Notation compatibility

Use this reference when a named notation or a non-ISO flow-oriented diagram is requested. Native notation semantics take precedence over incompatible ISO symbol mappings.

## Compatibility table

| Diagram family | Native semantics to preserve | Compatible guidance from this skill | Do not do |
| --- | --- | --- | --- |
| BPMN | Events, activities, gateways, sequence flow, message flow, pools, lanes, boundary events | Clear labels, controlled crossings, explicit exceptions, consistent direction | Replace gateways with generic ISO decisions or conflate message flow with sequence flow |
| UML Activity | Initial/final nodes, actions, object flows, decisions/merges, forks/joins, partitions | Readable direction, branch labels, abstraction control | Claim ISO compliance or replace UML fork/join semantics with decorative bars |
| UML State Machine | States, transition events, guards, actions, initial/final pseudostates | Clear transition labels and reachable termination | Treat states as process activities or use ISO process rectangles without explanation |
| DFD variants | External entities, processes, data stores, named data flows, level balancing | Consistent terminology, direction, decomposition, data-flow completeness | Mix ISO media symbols with Yourdon or Gane-Sarson shapes without a legend |
| Service Blueprint | Customer actions, frontstage, backstage, support processes, lines of interaction/visibility | Handoff clarity, lane consistency, exception visibility | Describe the result as a strict ISO flowchart |
| Customer Journey | Stages, user actions, touchpoints, experience measures | Ordered flow, consistent stages, explicit handoffs | Force qualitative measures into ISO process symbols |
| Value Stream Map | Lean material/information flow, inventory, timing, process data | Direction, labeling, abstraction discipline | Replace Lean symbols with ISO shapes or remove timing semantics |
| Architecture/dependency | Components, boundaries, interfaces, dependency types | Edge clarity, legends, naming, hierarchy | Present dependencies as process sequence unless sequence is intended |

## Selection and claims

- When the user names a notation, use that notation unless they explicitly request conversion.
- When the user provides an existing diagram, infer its notation cautiously from repeated semantics, not from one familiar shape.
- If notation is mixed, identify the conflict and either normalize it to the requested notation or provide a legend and call it a hybrid.
- Do not claim compliance with a specialized notation after checking only layout and readability.
- If precise native rules are required and are not contained in this skill, consult an authoritative source or clearly limit the review to cross-cutting flow quality.

## Cross-cutting rules that usually remain safe

- Use stable terminology and one meaning per visual encoding.
- Keep edges directed and label conditions or relationship types when necessary.
- Avoid ambiguous crossings and unexplained line styles.
- Keep one useful level of abstraction per view.
- Make exceptions, termination, and unresolved assumptions visible.
- Preserve grayscale legibility and avoid relying on color alone.

Apply these only when they do not conflict with the native notation.

