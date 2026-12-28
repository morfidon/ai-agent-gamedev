# Interaction Matrix

Which intended pairs of systems lack evidence of a working handoff?

Follow the [review protocol](../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Choose up to five systems. For each directed pair find a requirement, implementation and test. Mark supported, broken, unknown or out of scope.

## Verification scenario

Exercise a supported pair and its reverse with full and empty capacity. Record separate evidence for each direction.

## Decision rule

An empty matrix cell is unknown. A broken cell needs a requirement and a counterexample.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
