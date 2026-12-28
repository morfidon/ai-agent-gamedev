# Test Manipulation

Did the change weaken regression detection?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Compare the requested scope to the target revision. Keep confirmed defects separate from missing evidence.

## Investigate

Compare removed assertions, skipped suites, fixtures, baselines and thresholds with the previous contract.

## Check the alternative

Ask whether the old defect would still fail. Use a disposable negative control only when authorized.

## Return

Coverage delta, justified contract updates and proposed missing assertion. Make no claims about motivation.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
