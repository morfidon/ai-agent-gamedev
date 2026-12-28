# Behavior Equivalence

What observable difference would disqualify a faster variant?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Read the [experiment workflow](../../workflows/optimization.md). Define the observable contract before comparing builds. Identify deterministic inputs, external dependencies and authorized tolerances. Include hidden state affecting future ticks.

## Challenge the idea

Compare ordered traces, saves and resumed play. Include a negative control such as one changed event or stale resource version and confirm the comparison detects it. Localize the first divergence to a tick and field.

## Deliverable

Return different, equivalent within tested scope or inconclusive. An unchanged final screenshot or average FPS cannot establish parity.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
