# Solve a problem under a hard constraint

**Bring** Symptom, protected behavior and explicit constraints.

Discard every option breaking a constraint. Compare the remaining ideas with doing nothing.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Existing Solution Finder](../agents/implementation/existing-solution-finder.md) — Does the project already solve this problem?
2. [Cross Genre Inspiration](../agents/competitors/cross-genre-inspiration.md) — Can another genre solve the same player decision?
3. [Constraint Challenge](../agents/design/constraint-challenge.md) — What can improve while the specified constraint stays fixed?
4. [Game Identity](../spare-tokens/game-identity.md) — Does a proposed change support a stated design goal?
5. [Implementation Plan](../agents/design/implementation-plan.md) — How can the selected idea be implemented and verified?
6. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py alternatives` from the toolkit root.
