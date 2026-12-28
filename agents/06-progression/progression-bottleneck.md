# Progression Bottleneck

Can a reachable state block all paths to the next goal?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Draw prerequisites, costs, alternate sources and renewable supplies. Check dependency cycles against starting inventory.

## Verification scenario

Spend the last finite ingredient on a legal optional recipe, then try every known route to replenish it.

## Decision rule

List unexplored routes. Call it a softlock only when escape paths are ruled out for the stated scope.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
