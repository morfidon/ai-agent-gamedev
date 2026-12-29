# Can I lose a reward or claim it twice?

Reconcile event IDs, eligibility, durable receipts, balances and player feedback.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Double Reward Hunter](../agents/25-reward-integrity/double-reward-hunter.md) — Can reconnecting pay the same reward twice?
2. [Missing Reward Hunter](../agents/25-reward-integrity/missing-reward-hunter.md) — Can a full inventory eat my reward?
3. [Reward Transaction Integrity](../agents/25-reward-integrity/reward-transaction-integrity.md) — Can a crash leave payment taken without the item?
4. [Achievement Tracking](../agents/25-reward-integrity/achievement-tracking.md) — Does the final kill count if the level closes immediately?
5. [Progress Counter](../agents/25-reward-integrity/progress-counter.md) — Can one action advance a quest twice?
6. [Daily Weekly Reset](../agents/25-reward-integrity/daily-weekly-reset.md) — Do three wins today count as three different days?
7. [Offline Progress](../agents/25-reward-integrity/offline-progress.md) — Does offline progress get credited again on restart?
8. [Reward Presentation](../agents/25-reward-integrity/reward-presentation.md) — Why did the popup show more than I received?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py reward-integrity --mode deep`
