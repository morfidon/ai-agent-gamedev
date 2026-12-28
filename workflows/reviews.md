# Turn public reviews into tests

**Bring** Comparable app IDs, date range, language and sampling method.

Use one deduplicated cohort. Test whether the strongest recurring issue has the same preconditions here. No browsing means no invented sample.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Steam Review Mining](../agents/competitors/steam-review-mining.md) — What patterns recur in public Steam reviews?
2. [Player Feedback Analysis](../agents/market/player-feedback-analysis.md) — Which reports describe the same underlying problem?
3. [Missing Opportunity](../agents/competitors/missing-opportunity.md) — What recurring need remains underserved?
4. [Feature Reality Check](../agents/knowledge/feature-reality-check.md) — Which requested features are actually playable?
5. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Give one consolidated answer, the inspected revision, the decisive evidence, what remains untested and the next verification step. Keep the target read-only.

To assemble the brief locally, run `python3 review.py reviews` from the toolkit root.
