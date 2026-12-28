# Interrupted Action

Can an interrupted action leave stale state?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Locate reservations, timers, locks and pending callbacks. Follow cancellation, teardown and re-entry.

## Verification scenario

Cancel on the last windup frame and start a different action. Check which target gets the effect and which cost is charged.

## Decision rule

Distinguish intentional interruption penalties from double charges.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
