# Forgotten Feature

Did later changes invalidate an older feature?

Follow the [review protocol](../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Find the introducing commit and a later change to a dependency. Trace both through renames into the current revision.

## Verification scenario

Replay the older feature with the newer rule enabled and disabled. Cite both revisions and the current consumer.

## Decision rule

Skip obsolete issues fixed at the target revision. Missing history limits coverage.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
