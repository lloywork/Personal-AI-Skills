# Portable agent coordination

## Authorization and discovery

Follow host instructions and permissions before launching any child agent. Load host-required coordination references when applicable. This document explains how to delegate once authorized; it does not make every translation request an authorization for delegation. Do not launch workers merely because this skill mentions them.

Discover available agents from the current harness's agent catalog or supported configuration/discovery interface. A name in a prompt or this documentation is not proof that an agent exists. Discover and verify exact model IDs only when the user requests a model. Do not assume a provider namespace, CLI, background-execution mechanism, or API from another machine. Do not create or modify agent profiles, providers, credentials, or permissions to satisfy an assignment without authorization.

| User instruction | Resolution |
|---|---|
| Named subagent only | Use that available agent with its configured model; omit a model override |
| Model only | Resolve the exact available model, then select a permitted suitable worker that supports that override |
| Named subagent and model | Use both only if supported and compatible with the agent's role and permissions |
| Separate translator/reviewer choices | Bind each choice to its stated role; do not expand it to other roles |
| Explicit model for all child work | Apply to all delegated roles within that instruction's scope |
| Delegation authorized, no agent/model choice | Select an appropriate available configured worker according to host policy and retain its default model |
| Required agent/model unavailable or ambiguous | Report the exact mismatch; ask before substituting or use an already-authorized fallback |

For example, a machine may expose `@gemini-worker`, while another exposes a differently named translation worker. Neither that name nor its model is required by this skill. Selecting a child model must not change the primary session's model. If a named agent is read-only, do not bypass its permissions: use a review-only output contract or clarify the requested role.

## Work allocation

The primary agent assesses difficulty and keeps responsibility for ambiguous interpretation, architecture, source representation, glossary decisions, rendering, integration, and final claims. Delegate bounded units that the selected worker can realistically complete. Take over or reassign failed/uncertain work under host policy; do not let an unreliable completion claim block verification indefinitely.

Choose packet size from source structure, complexity, context/output limits, and unit count. A thousand short index items may be harder than a prose packet with the same word count. Preserve complete paragraphs/tables and provide section plus adjacent reference-only context. Avoid forced equal packet sizes that break coherent passages.

Respect requested concurrency and actual capacity. Do not hardcode 24 translators or 6 reviewers. Distinguish total assignments, launched workers, active workers, submitted results, technically checked work, and reviewed work. Never claim every background worker is simultaneously reasoning. Use supported background completion notifications rather than speculative polling or duplicate dispatch.

Each worker owns disjoint translation files or a disjoint result range. Review may start as soon as its entire assigned range is available and its translator has stopped editing that range. No reviewer edits concurrently with its translator. Reviewers compare source and translation fully and do not review their own initial translation. Where feasible, independent context helps, but same-model workers are not independent-model validation.

## Assignment contract

Give each child a self-contained brief containing:

1. Role, exact requested agent/model resolution, source identity, scope, and unit IDs.
2. Shared translation policy, document glossary, voice, output mode, translate/preserve-only unit classification, and all necessary context or readable paths.
3. Output schema, exact allowed files/ranges, and forbidden edits: source, other workers' files, glossary, final assembly.
4. Technical rules by unit type, including labels versus destinations and no duplicate IDs, images, or list markers.
5. Required checks, completion evidence, uncertainty reporting, and instructions to page through truncated reads.
6. No further delegation, external uploads, web lookup, or unrelated edits unless separately authorized.

Workers return the Vietnamese mapping for translation-required units only, not a rewritten English copy or final bilingual document. Preserve-only units may be supplied as reference context and must not receive a Vietnamese counterpart. For review-only agents, return evidence-backed corrections keyed by unit ID for the coordinator to apply.

Track source version/hash, assignment ownership, IDs, actual agent/model when reported by the runtime, output location, and status in task-local records. A requested model is not independently verified runtime metadata. Do not fabricate the latter. Resume existing child sessions only with exact handles returned by the current execution tool and supported by host policy.

## Review and recovery

Reviewer receipts should state fully compared IDs/ranges, real corrections and unresolved issues. One optional exchange schema is:

```json
{
  "unit_ids": ["U000001"],
  "complete": true,
  "changes": [{"id": "U000001", "reason": "Restored the source negation."}],
  "unresolved": []
}
```

A receipt does not by itself prove full semantic review. The coordinator inspects changes and evidence, checks actual outputs and coverage, and takes over verification gaps. Missing, malformed, partial, or suspicious results are not completed assignments. Do not copy `complete: true` into a report when unread/truncated source remains.

Perform one complete semantic review, then targeted rechecks of corrections. Expand only when evidence shows a systemic problem. Never relaunch work merely because a notification is late. Confirm state and file ownership before resuming or reassigning; do not overwrite a worker's active files. If no separate reviewer is available, disclose self-review rather than inventing cross-review.
