# Memory Budget Sweep

How much extra memory buys a useful reduction in frame spikes?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Read the [experiment workflow](../../workflows/optimization.md). Establish approved per-device RAM and GPU limits plus headroom for peaks. If unknown, give a parameterized plan. Use a baseline and at least two feasible caps per pool, varying one at a time.

## Challenge the idea

Repeat cold start, steady loop, fast travel and long one-way exploration. Check memory after returning to idle. Compare p99, worst stalls, pressure, startup and both memory pools. Then combine only promising variants.

## Deliverable

Discard over-budget or behavior-changing runs. Report the non-dominated choices and the smallest cap meeting the target. Keep the baseline if gains fall inside run-to-run noise.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
