# Audio State

Does sound track the current state across transitions?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Follow loop start, stop, ownership, pause and cleanup on unload. Check mixer fades and virtualization.

## Verification scenario

Start a machine, block it, leave the area, return and restart. Count active voices and listen for stale loops.

## Decision rule

A playing voice may be inaudible. Separate voice counts from audible defects.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
