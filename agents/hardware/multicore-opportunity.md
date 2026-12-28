# Multicore Opportunity

Can independent jobs shorten the critical path?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Apply the [experiment gates](../../workflows/optimization.md) to performance claims. Separate measured results and estimates.

## Investigate

Separate pure work from shared writes and engine-bound callbacks. Account for dispatch overhead, contention and ordered merge.

## Check the alternative

Compare one worker and several under skewed workloads, cancellation and repeated seeds.

## Return

Dependency graph, safe partition and deterministic merge test.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
