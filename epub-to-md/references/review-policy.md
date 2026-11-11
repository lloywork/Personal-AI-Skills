# Review and revision policy

Review the current skill as a conversion contract, not as a checklist of previously reported defects. Establish what must be preserved from the original EPUB, what adaptations are permitted, and which claims still need application testing. Trace each material claim through the converter, independent verification, and observable output.

When a separate reviewer is authorized, follow [agent-coordination](agent-coordination.md) and provide a frozen candidate plus original source evidence. Give the reviewer the preservation requirements without supplying the desired conclusion. The primary agent must inspect returned evidence; otherwise label the review as self-review.

## Preservation and evidence

Evaluate reading flow and structural meaning as well as text equality. Check that grouping, semantic roles, target locations, and resource dependencies survive supported transformations. Normalization must not erase the property being tested. A report flag is evidence only when an actual check supports it; distinguish source-derived expectations from generated content.

Use small synthetic EPUBs to exercise representative inputs and nearby variations of the behavior being changed, including combinations with existing features. Derive expected behavior from the source semantics rather than reproducing the converter's output. Include supported cases that must succeed and unsupported cases that must stop before publication. Add focused regression tests for confirmed failures, without keeping a detailed defect history in the instructions.

## Verification of the verifier

For changed verification claims, deliberately alter a candidate in a way that violates the relevant invariant while leaving unrelated content intact. Confirm that verification rejects it. Test both the corrected conversion and this rejection behavior, so a converter and its verifier cannot silently agree on the same mistake. Run the complete bundled regression suite after the focused checks.

Inspect the resulting Markdown and independently parsed structure where applicable. Use the actual target application for renderer-specific claims when access is available and authorized; otherwise record that scope as untested. Do not weaken checks to make a fixture pass. Preserve conservative HTML or stop with a precise limitation when a safe transformation cannot be justified.

## Delivery

Report the overall result, material remaining issues and their impact, validation performed, and untested scope. Keep implementation and reproduction detail in code and tests unless requested. Do not claim that a finite test suite proves the absence of other problems. Use task-owned temporary space and remove only the artifacts created for this review.
