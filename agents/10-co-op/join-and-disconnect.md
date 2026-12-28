# Join and Disconnect

Does reconnecting preserve ownership and shared progress?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Trace the authoritative state, pending transfer, snapshot and replay order. Identify who can commit a reward.

## Verification scenario

Disconnect during reward delivery, reconnect twice and compare inventories and quest flags on both peers.

## Decision rule

Use isolated test sessions only. Distinguish stale presentation from duplicated authoritative state.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
