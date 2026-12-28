# Scope Creep

Which changes are unrelated to the requested outcome?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Compare the requested scope to the target revision. Keep confirmed defects separate from missing evidence.

## Investigate

Group diff hunks by goal and follow shared dependencies. Identify changes removable without breaking requested behavior.

## Check the alternative

Check generated artifacts and required migrations before flagging unrelated files.

## Return

Scope map and proposed separable follow-ups without reverting anything.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
