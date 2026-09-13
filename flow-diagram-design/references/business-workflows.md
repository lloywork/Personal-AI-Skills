# Business workflow rules

Use this reference for process maps, operating procedures, approval flows, cross-functional workflows, and swimlane diagrams. Apply ISO 5807 symbols where they fit, but classify swimlanes, grouping containers, and other business conventions as extensions.

## Define the process boundary

- State the trigger, desired outcome, included actors or systems, and important exclusions.
- Use specific start and end events rather than generic labels such as "Start" and "Done" when the business event matters.
- Keep one primary audience and level of abstraction per diagram.
- Do not invent policy, ownership, service levels, or exception handling. Mark unresolved logic as an assumption or `TBD`.

## Model activities and decisions

- Name activities with a concrete verb and object, such as "Validate customer identity."
- Name decisions as answerable questions, such as "Is the request complete?"
- Label each decision exit with an outcome or condition. Prefer branches that are mutually exclusive and collectively cover the intended cases.
- Do not use a decision diamond to combine work and judgment. Model "Review request" as an activity followed by "Approved?" as a decision when both occur.
- Distinguish human work, automated processing, manual data entry, documents, and stored data only when the distinction improves the intended reader's understanding.
- Model a notification as a transmission or activity, not proof that the recipient acted on it.

## Responsibility and handoffs

- Add lanes only when ownership or handoff is decision-relevant.
- Give every activity one accountable lane unless joint responsibility is intentionally modeled.
- A lane is a responsibility container, not a sequence, state, or branch.
- Show every cross-lane handoff with an explicit flow. Add the transferred item or triggering event when ambiguity would remain.
- Do not duplicate an activity across lanes to imply collaboration; either choose the accountable owner or model separate contributions.
- Keep lane orientation and ordering stable. Avoid excessive lane changes that make the main path hard to follow.

## Exceptions and completion

- Include rejection, cancellation, validation failure, timeout, retry, rework, and escalation paths when they are in scope or materially affect the outcome.
- Give every retry or rework loop a cause, return point, and exit condition.
- Distinguish recoverable exceptions from terminal failures.
- Ensure every material path reaches a defined end state or an explicitly referenced continuation.
- Do not hide exception behavior in an annotation when it changes control flow.

## Documents and data

- Use nouns for documents and data; keep the same name throughout the diagram.
- Show creation, consumption, update, and storage only when relevant to the process purpose.
- Distinguish a document from a database or other stored record.
- Do not draw a data object as if it were an activity.
- When a step both receives and produces data, make the direction clear rather than relying on proximity.

## Decomposition

- Keep the top-level process readable without opening every child diagram.
- Move detailed procedures into named subprocess diagrams when they create long lines, crossings, or mixed levels of detail.
- Preserve a stable subprocess name or identifier between parent and child.
- Do not split a tightly coupled decision and its immediate outcomes across diagrams unless the boundary is explicit.

## Business-extension disclosure

Swimlanes, phase bands, color categories, SLA badges, RACI annotations, risks, controls, and custom icons are not ISO 5807 symbols. They may be used in ISO-aligned diagrams when useful, but list the extensions and ensure the diagram remains understandable without color or decorative icons.

