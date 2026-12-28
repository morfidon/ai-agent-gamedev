# High Refresh Rate

Does gameplay depend on render cadence?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Apply the [experiment gates](../../workflows/optimization.md) to performance claims. Separate measured results and estimates.

## Investigate

Separate display refresh, render cap, physics rate and input sampling. Replay equal simulated time at supported 30, 60, 90, 120, 144, 165 and 240 FPS settings.

## Check the alternative

Compare distance, cooldowns, animation events, timers and action order. Include irregular frames. Log achieved rates separately from requested caps.

## Return

Rate matrix, first divergent tick and untested devices. Emulation cannot verify physical display behavior.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
