# Controller Navigation

Can a player finish and back out using only a controller?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Map focus entry, directional neighbors, disabled controls, modal capture and return targets.

## Verification scenario

Open a modal, disconnect and reconnect, cancel, then activate the previous selection. Repeat with the list emptied.

## Decision rule

Direct calls to menu callbacks bypass input routing. Report the exact button sequence or missing evidence.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
