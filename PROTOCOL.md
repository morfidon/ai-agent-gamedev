# Review protocol

## Boundaries

Keep the target read-only. Follow its project rules. Record the branch, revision, build and relevant player settings when available. Scope the review to one player goal. Treat the [sample profile](templates/profile.json) as an example only. Cite actual requirements or mark assumptions.

Use existing evidence first. Run tests only with authorization in a disposable copy using isolated test data. Never modify real saves, contact live services or publish reports. If a capability is missing, provide the exact unrun test.

## Evidence

| Source | Supports | Limit |
| --- | --- | --- |
| Code and assets | Reachable branch, rule, state transition | Check callers, overrides and fallback paths |
| Screenshot | Layout at a particular scale | Cannot establish timing |
| Recording | Visible or audible sequence | Input latency requires synchronized input markers |
| Runtime or profiler | Reproduced behavior for the tested configuration | Record setup, repetitions and raw measurements |
| Player observation | What the participant did or said | Avoid generalizing from one session |

## Triage

- **Bug** requires a violated rule and a reachable counterexample. **Missing integration** also requires an intended connection.
- **Improvement** describes avoidable friction. **Design hypothesis** requires a playtest and a result that could disprove it.
- **Critical** means unrecoverable progress loss or blocked completion. **Major** means a core task fails. **Moderate** means recoverable friction. **Minor** means a narrow inconsistency.
- **High confidence** requires direct reproduction or a complete deterministic trace within the stated scope. **Medium** has an unresolved condition. **Low** is a lead only. Never present an unresolved lead as a confirmed defect.
- Identify the player's smallest recovery action. Separate frequency estimates from observed counts. Merge symptoms that share a cause. Report zero findings when warranted.

Use the [finding template](templates/finding.md). Cite paths and symbols or timestamps. State exactly what you did and what remains untested.
