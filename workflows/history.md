# Understand a repeated regression

**Bring** Feature, known-good revision if available and target revision.

Reconstruct the timeline before proposing a change. Retest against the current revision. Label unknown intent.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Decision Archaeology](../agents/history/decision-archaeology.md) — Why was this design chosen?
2. [Repeated Fix](../agents/history/repeated-fix.md) — Why does the same symptom keep returning?
3. [Regression Hunter](../agents/history/regression-hunter.md) — Which previously supported behavior disappeared?
4. [Reintroduced Bug](../agents/history/reintroduced-bug.md) — Has a particular fixed defect returned?
5. [Parallel Implementation](../agents/history/parallel-implementation.md) — Where did two versions of one rule diverge?
6. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py history` from the toolkit root.
