# Review a session from a player perspective

**Bring** Goal, player profile, start state and available session evidence.

Apply the selected persona throughout. Use first-session checks only for newcomers. Return neutral observation tasks and separate actual behavior from predictions.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [First Ten Minutes](../spare-tokens/first-ten-minutes.md) — How quickly can a new player make a meaningful decision?
2. [Curiosity and Discovery](../agents/08-exploration/curiosity-and-discovery.md) — Can a player notice, reach and benefit from a destination?
3. [Error Recovery](../agents/05-quality-of-life/error-recovery.md) — Can players fix a mistake without losing unrelated progress?
4. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py playtest` from the toolkit root.
