# Save and Load Integrity

Does loading preserve the next valid action?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

List persistent fields, derived values and pending events. Compare uninterrupted play with a round trip through a disposable save.

## Verification scenario

Save during production, load twice independently and advance both by the same number of ticks. Compare resources and outstanding jobs.

## Decision rule

Never use personal saves. Check historical compatibility only when the project promises it.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
