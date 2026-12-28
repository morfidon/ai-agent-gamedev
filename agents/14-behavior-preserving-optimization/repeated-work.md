# Repeated Work

Which repeated computation can safely reuse a prior result?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Trace two calls that appear equivalent. Enumerate explicit inputs, global state, time, randomness, mutable aliases and observable callbacks. Separate the pure calculation from effects that must still run.

## Challenge the idea

Compare compute-once per tick, dependency versioning and on-demand rebuild. Change each dependency independently, including neighboring cells, undo, load and scene reset. Include the cost of checking freshness.

## Deliverable

Return a dependency-to-invalidation table and the first stale-result counterexample. Reject reuse when freshness cannot be established.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
