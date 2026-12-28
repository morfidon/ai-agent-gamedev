# Hardware Utilization

Which resource constrains this scene?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Apply the [experiment gates](../../workflows/optimization.md) to performance claims. Separate measured results and estimates.

## Investigate

Align main thread, workers, GPU, memory, I/O and waits on a single timeline. Identify caps and synchronization.

## Check the alternative

Compare busy and idle scenes with matching settings. Low utilization alone cannot establish spare capacity.

## Return

Critical path, unused capacity hypothesis and a test isolating one constraint.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
