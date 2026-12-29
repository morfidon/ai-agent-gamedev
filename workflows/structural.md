# Is this bottleneck big enough to justify a redesign?

**Only report the Structural tier.** The tier controls which recommendations qualify. Mode controls depth. Standard returns all qualifying findings. Quick returns at most three after filtering. Deep also investigates history, competing explanations and dependencies.

Read the [performance gate](../guides/performance.md) and [protocol](../PROTOCOL.md). Use one evidence ledger across all applicable steps. Trace real calls from the target project. The first step establishes what the engine already does. Apply that check again to each candidate before the last step independently challenges it.

Require a measured scaling problem and compare a smaller change first. Map ownership, migration, synchronization and fallback. Propose a reversible prototype behind a boundary, with exact parity and rollback criteria.

## Review sequence

1. [Engine Already Does It](../agents/18-performance-review/engine-already-does-it.md)
2. [Simulation Scaling](../agents/11-performance/simulation-scaling.md)
3. [Alternative Algorithms](../agents/14-behavior-preserving-optimization/alternative-algorithms.md)
4. [Data Layout](../agents/14-behavior-preserving-optimization/data-layout.md)
5. [Work Scheduling](../agents/14-behavior-preserving-optimization/work-scheduling.md)
6. [Multicore Opportunity](../agents/hardware/multicore-opportunity.md)
7. [CPU vs GPU Workload](../agents/hardware/cpu-vs-gpu-workload.md)
8. [Behavior Equivalence](../agents/14-behavior-preserving-optimization/behavior-equivalence.md)
9. [Performance Optimization Reviewer](../agents/18-performance-review/performance-optimization-reviewer.md)

## Final answer

Merge duplicate root causes. Report coverage and only surviving recommendations with evidence, costs, risks, confidence, concrete changes and tests. Omit rejected ideas and do not fill a quota. If none qualify give the scope and missing evidence only. Keep the game read-only.

Run `python3 review.py structural` to print the combined prompt.
