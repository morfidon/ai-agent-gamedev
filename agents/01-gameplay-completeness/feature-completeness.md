# Feature Completeness

Can the player finish the task and use its result?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Trace unlock, discovery, input, cost, result and first downstream use. Inspect cancellation immediately before the cost is paid.

## Verification scenario

Attempt once with one missing ingredient, then retry with exactly enough. Compare inventory and usable output.

## Decision rule

A menu opening proves only entry. Identify the first step that breaks.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
