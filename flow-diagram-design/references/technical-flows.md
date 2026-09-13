# Technical flow rules

Use this reference for data flows, system and integration flows, pipelines, automations, control flows, program networks, and system resource charts.

## Select the technical view

- Use a **data flow** when the central question is where data originates, how it changes, where it is stored, and where it goes.
- Use a **system or integration flow** when components, interfaces, boundaries, calls, messages, and ownership are primary.
- Use a **pipeline** when ordered stages, artifacts, gates, parallel work, and failure behavior are primary.
- Use an **automation or control flow** when triggers, actions, decisions, waits, retries, and termination are primary.
- Use an **ISO program network chart** when program activation and program-data interaction are primary.
- Use an **ISO system resource chart** when processors, devices, stores, and transfers are primary.

Do not combine logical data transformation, software architecture, deployment topology, and runtime sequence in one diagram unless the combined view is explicitly required and remains unambiguous.

## Data flows

- Identify sources, destinations, transformations, and stores.
- Name data flows with the payload or information transferred, not vague labels such as "data."
- Show direction explicitly; bidirectional exchange should be two directed flows unless the notation defines a precise bidirectional symbol.
- Do not connect external entities or data stores directly when a process is required to explain the transformation.
- In a strict ISO data flowchart, place data before and after each process and begin and end with data except for allowed special symbols.
- Distinguish logical data from its physical medium only when the medium matters.

## System and integration flows

- Define system or trust boundaries when they affect interpretation, security, ownership, or transport.
- Give each component one stable name and role.
- Label interfaces or messages with the operation, event, or payload when it is known and relevant.
- Distinguish synchronous calls, asynchronous messages, and batch transfers only if the chosen notation defines them or a clear legend is provided.
- Do not invent protocols, ports, authentication, persistence, or message guarantees.
- Show success and failure paths when they affect downstream behavior.
- Use a sequence diagram instead when time-ordered exchanges among participants are the primary question.

## Pipelines and automation

- Identify the trigger, inputs, stages, gates, artifacts or outputs, and terminal states.
- Show concurrency only when stages can actually overlap or run independently.
- Name retry conditions, limits, backoff, timeout, and fallback only when supplied or explicitly assumed.
- Make manual gates and approvals visibly different from automated stages when the distinction matters.
- Show failure routing and recovery separately from the happy path.
- Do not treat a queue, file, database, or artifact as a processing step.

## Control and program flows

- Keep the normal path visually dominant while retaining reachable error and termination paths.
- Label every branch condition and loop exit.
- Model calls to named routines as predefined processes when using ISO notation.
- Use ISO control-transfer symbols only in program network charts and identify the transfer type.
- In a program network chart, show each program once and express repeated activation through edges rather than duplicate program nodes.

## Resource flows

- Distinguish processing units from data or storage units.
- Use edges for actual data or control transfer, not mere physical proximity.
- Avoid introducing application workflow detail into a resource configuration view.
- State whether a connection means data transfer, control transfer, or another relationship when it is not visually standardized.

## Boundaries and abstraction

- Separate internal detail from external actors or systems with a labeled boundary when useful.
- Keep logical and physical views separate unless the audience needs both.
- Use referenced child diagrams for component internals rather than shrinking text or overloading the parent diagram.
- Preserve identifiers across overview and detail views so nodes remain traceable.

