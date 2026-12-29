# Diagnose frame time on a device

**Bring** Scene, device, timing trace and performance target.

Locate the critical path before recommending a move. Without measurements return a benchmark plan.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Frame Budget](../agents/11-performance/frame-budget.md) — Where do long frames occur during ordinary play?
2. [Hardware Utilization](../agents/hardware/hardware-utilization.md) — Which resource constrains this scene?
3. [CPU vs GPU Workload](../agents/hardware/cpu-vs-gpu-workload.md) — Where should this calculation run?
4. [Multicore Opportunity](../agents/hardware/multicore-opportunity.md) — Can independent jobs shorten the critical path?
5. [Behavior Equivalence](../agents/14-behavior-preserving-optimization/behavior-equivalence.md) — What observable difference would disqualify a faster variant?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py hardware` from the toolkit root.
