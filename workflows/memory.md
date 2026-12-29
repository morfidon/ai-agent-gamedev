# Spend memory to reduce stalls

**Bring** Travel route, target device, approved memory limits and headroom.

Compare no retention, CPU retention and GPU retention independently. Include invalidation and a negative control. Keep the baseline unless evidence supports a change.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Repeated Work](../agents/14-behavior-preserving-optimization/repeated-work.md) — Which repeated computation can safely reuse a prior result?
2. [RAM Reuse](../agents/15-memory-and-residency/ram-reuse.md) — Would storing more CPU-side data avoid expensive reconstruction?
3. [VRAM Residency](../agents/15-memory-and-residency/vram-residency.md) — Can retaining GPU resources avoid upload stalls?
4. [Transfer Cost](../agents/15-memory-and-residency/transfer-cost.md) — Would moving computation or data across CPU and GPU actually help?
5. [Memory Budget Sweep](../agents/15-memory-and-residency/memory-budget-sweep.md) — How much extra memory buys a useful reduction in frame spikes?
6. [Behavior Equivalence](../agents/14-behavior-preserving-optimization/behavior-equivalence.md) — What observable difference would disqualify a faster variant?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py memory` from the toolkit root.
