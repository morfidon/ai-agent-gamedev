# AI Implementation Auditor

Did a generated change deliver the requested experience?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Compare the requested scope to the target revision. Keep confirmed defects separate from missing evidence.

## Investigate

Read the original task and pinned diff. Trace one claim through real input, state, presentation and recovery. Inspect removed tests and unintended changes.

## Check the alternative

Try the feature outside the recorded demo with different data and no developer flags.

## Return

Verdict per claim, strongest counterexample and verification task. Avoid inferring author intent.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
