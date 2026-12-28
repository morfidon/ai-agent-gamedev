# What can players actually do?

**Bring** Wishlist, target branch and release mode.

Carry each claimed feature through one legal path. Return a status table and one test for the biggest gap.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Game Knowledge](../agents/knowledge/game-knowledge.md) — What rules actually apply in this build?
2. [Feature Reality Check](../agents/knowledge/feature-reality-check.md) — Which requested features are actually playable?
3. [Demo vs Gameplay](../agents/implementation/demo-vs-gameplay.md) — Can normal controls reproduce the showcase?
4. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Give one consolidated answer, the inspected revision, the decisive evidence, what remains untested and the next verification step. Keep the target read-only.

To assemble the brief locally, run `python3 review.py reality` from the toolkit root.
