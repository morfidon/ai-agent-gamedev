# CPU vs GPU Workload

Where should this calculation run?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Apply the [experiment gates](../../workflows/optimization.md) to performance claims. Separate measured results and estimates.

## Investigate

Map producer, data volume, dependencies and next consumer. Include upload, dispatch, synchronization and readback.

## Check the alternative

Compare end-to-end frame cost at small and large workloads and check parity.

## Return

Break-even estimate and device-specific fallback.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
