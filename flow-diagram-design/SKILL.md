---
name: flow-diagram-design
description: Design, structure, and review tool-agnostic diagrams that express processes, decisions, data flows, system interactions, control flows, or state transitions. Use for flowcharts, business workflows, swimlanes, DFDs, pipelines, integration flows, and related flow-oriented diagrams while preserving requested BPMN, UML, or other native notations. Do not use for statistical charts, Gantt timelines, ERDs, mind maps, organization charts, or purely spatial network maps.
---

# Flow Diagram Design

Create diagrams whose notation matches their meaning, whose logic is complete, and whose layout can be rendered in the user's chosen tool. Preserve the user's language, terminology, facts, and requested output format. Do not default to draw.io, Mermaid, or any other renderer.

## Route the request

Choose the diagram family from the communication goal, not from an available template:

- Use a process flow or workflow for ordered activities and decisions.
- Use a swimlane when responsibility and handoffs matter.
- Use a data flow for movement and transformation of data.
- Use a system or integration flow for interactions across systems and boundaries.
- Use a pipeline or automation flow for staged processing, branching, retry, and failure behavior.
- Use a program flow, program network, or system resource chart when those ISO 5807 views match the subject.
- Use a state diagram when states and transition events, rather than activities, are primary.
- Preserve a named notation such as BPMN, UML, DFD, or Value Stream Mapping when the user requests it.

Read only the references needed for the current task:

- For strict ISO 5807 work or a generic ISO-style flowchart, read [references/iso-5807.md](references/iso-5807.md).
- For business processes, approvals, handoffs, or swimlanes, read [references/business-workflows.md](references/business-workflows.md).
- For data, system, integration, pipeline, automation, program-network, or resource flows, read [references/technical-flows.md](references/technical-flows.md).
- For BPMN, UML, DFD variants, state machines, service blueprints, customer journeys, VSM, architecture, or dependency diagrams, read [references/notation-compatibility.md](references/notation-compatibility.md).
- For a review, audit, or correction request, also read [references/review-rubric.md](references/review-rubric.md).

When several references apply, combine their rules. A notation explicitly requested by the user takes precedence over incompatible ISO symbol rules.

## Declare the conformance mode

Use one of these modes when conformance matters:

- **ISO 5807 compliant:** use only ISO 5807 symbols and conventions relevant to the selected chart type.
- **ISO-aligned:** follow ISO flow semantics and layout conventions but disclose extensions such as swimlanes, colors, grouping containers, or custom symbols.
- **Notation-specific:** follow the requested notation; apply only compatible cross-cutting readability rules from this skill.

Never describe a diagram as ISO compliant when it contains undisclosed non-ISO notation. Do not describe a diagram as BPMN-, UML-, or DFD-compliant unless its native semantics have actually been checked.

## Preserve a semantic model

Treat the visual as a rendering of nodes and edges. Each meaningful node should have a stable type, label, and connections; add an identifier, owner or lane, data object, condition, or child-diagram reference only when useful. Every edge must have a source and target, and conditional edges must state their condition.

Do not change business or technical logic merely to improve layout. Do not invent missing policies, states, interfaces, failure behavior, or decision outcomes. Mark consequential assumptions and unresolved items explicitly.

## Apply shared invariants

- Give each shape one meaning within a diagram and use that meaning consistently.
- Prefer one primary reading direction: left-to-right or top-to-bottom.
- Make nonstandard direction explicit with arrowheads.
- Avoid ambiguous crossings, floating connectors, unexplained line styles, and decorative arrows.
- Give every decision a clear question or condition and label every exit.
- Make loop continuation and exit conditions explicit.
- Use parallel semantics only when work is genuinely concurrent or synchronized.
- Keep labels concise, specific, and terminologically consistent.
- Keep a diagram at one useful abstraction level; move detail into referenced child diagrams when needed.
- Do not rely on color alone to encode meaning; retain legibility in grayscale.
- Keep responsibility containers such as swimlanes separate from control-flow semantics.

## Produce or review

For creation, establish the purpose, audience, boundary, start and end conditions, then represent the required nodes, edges, decisions, exceptions, and handoffs. If no rendering format is specified and a concrete artifact is not required, return a tool-neutral node-edge specification rather than assuming a tool.

For review, preserve the original logic unless the user asks for redesign. Report material defects before cosmetic refinements, distinguish notation errors from readability suggestions, and disclose the conformance mode and any extensions.
