# Agent coordination

## Authorization and agent selection

Follow the host's permissions and load its required coordination references before launching a worker. This procedure applies only when delegation is authorized; ordinary conversion or review requests do not authorize it merely because the skill supports it.

Discover agents through the current runtime or supported configuration interface. Honor a named agent's configured model unless the user specifies an override; resolve exact available model IDs only when needed. Bind role-specific choices to those roles. If a required agent or model is unavailable, report the mismatch and ask before substituting unless a fallback is already authorized. Do not change the primary session's model, agent profiles, providers, credentials, or permissions to satisfy an assignment. Respect read-only workers.

## Work allocation and ownership

The primary agent keeps difficult interpretation, source-specific conversion decisions, engine architecture, global IDs and link resolution, integration, complete verification, and final publication. Delegate only bounded work whose evidence the primary can inspect. Keep short or tightly coupled work local.

| Suitable assignment | Expected result |
| --- | --- |
| Inspect a declared spine range or resource group | Source-based observations and unresolved structures, keyed by exact archive paths |
| Review a frozen conversion candidate | Evidence-backed discrepancies against the original EPUB and explicit reviewed scope |
| Develop focused regression coverage | Tests or proposed fixtures in assigned files or scratch space, with observed outcomes |
| Review a skill revision | Findings against the current conversion contract and interacting rules, following the review policy |

Choose scope from document structure, complexity and actual context limits. Keep complete paragraphs and tables; include adjacent context as reference-only. Review cross-document references with their targets rather than assuming a chapter is self-contained. Do not create separately converted chapter outputs for concatenation: the bundled converter must resolve and verify the whole book's ordering, anchors, links, tables and image sequence.

Assign disjoint files or read-only ranges. Workers must not modify the source EPUB, shared profile, other workers' files, final output, or conversion report. Keep changes to the shared converter with the primary unless exclusive ownership is explicitly transferred. A reviewer can inspect a completed range only after its producer has stopped editing it; never treat an actively changing candidate as reviewed.

## Assignment and evidence

Each assignment identifies source path and hash, exact spine/resource paths or code scope, role, selected agent/model, relevant policies, mode and profile, readable candidate version, permitted writes, and completion checks. Require findings or results keyed to their source location, with observed evidence, reviewed coverage and unresolved uncertainty. Workers must read past truncated output before claiming coverage. Further delegation, external uploads, network lookup and unrelated edits require separate authorization.

Track assignment ownership, source/candidate identity, output location, status and actual agent/model metadata when exposed by the runtime in task-local records. Distinguish requested configuration from verified runtime metadata. Workers return evidence or assigned test changes, not a replacement final book or a certified report. Do not invent a universal worker API, command, provider ID or machine-specific agent name.

## Integration, review and recovery

Respect requested concurrency and available capacity. Use supported completion notifications; distinguish dispatched, active, submitted and accepted work. A completion message alone is not proof: inspect the actual artifacts and coverage before accepting them. Same-model workers are not independent-model validation, and parsed Markdown is not evidence of Obsidian application rendering.

Apply accepted changes through the primary agent and rerun whole-book verification against the original EPUB. For engine changes, follow [review-policy](review-policy.md), including negative verifier checks and the regression suite. Worker review supplements these checks. Review once across the assigned scope, then recheck corrections; expand only when evidence indicates a broader problem.

Take over incomplete, failed or unverifiable work, or reassign it within the existing authorization. Before reassignment, confirm worker state and end its write ownership; do not duplicate active assignments or overwrite files because a notification is late. Resume only with exact handles supported by the current runtime. Revalidate changed sources or candidates and invalidate affected review results. Report remaining blockers and label self-review when separate review is unavailable. Keep the user-facing report concise and clean only task-owned artifacts after no worker needs them.
