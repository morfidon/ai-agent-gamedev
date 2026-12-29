# Which optimizations deserve a controlled benchmark?

**Only report the Measured tier.** The tier controls which recommendations qualify. Mode controls depth. Standard returns all qualifying findings. Quick returns at most three after filtering. Deep also investigates history, competing explanations and dependencies.

Read the [performance gate](../guides/performance.md) and [protocol](../PROTOCOL.md). Use one evidence ledger across all applicable steps. Trace real calls from the target project. The first step establishes what the engine already does. Apply that check again to each candidate before the last step independently challenges it.

Isolate one variable per experiment. Include memory limits, cold and warm runs, measurement dispersion and a rollback threshold. Keep an unchanged control. No confirmed speedup without measurements.

## Review sequence

1. [Engine Already Does It](../agents/18-performance-review/engine-already-does-it.md)
2. [Frame Budget](../agents/11-performance/frame-budget.md)
3. [Repeated Work](../agents/14-behavior-preserving-optimization/repeated-work.md)
4. [RAM Reuse](../agents/15-memory-and-residency/ram-reuse.md)
5. [VRAM Residency](../agents/15-memory-and-residency/vram-residency.md)
6. [Transfer Cost](../agents/15-memory-and-residency/transfer-cost.md)
7. [Memory Budget Sweep](../agents/15-memory-and-residency/memory-budget-sweep.md)
8. [Behavior Equivalence](../agents/14-behavior-preserving-optimization/behavior-equivalence.md)
9. [Performance Optimization Reviewer](../agents/18-performance-review/performance-optimization-reviewer.md)

## Final answer

Merge duplicate root causes. Report coverage and only surviving recommendations with evidence, costs, risks, confidence, concrete changes and tests. Omit rejected ideas and do not fill a quota. If none qualify give the scope and missing evidence only. Keep the game read-only.

Run `python3 review.py measured` to print the combined prompt.
