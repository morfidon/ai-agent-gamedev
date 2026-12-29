# Can an old action affect a new run?

Record owner, run generation, scheduling site, invalidation and delivery.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Stale Callback Hunter](../agents/22-event-lifetime/stale-callback-hunter.md) — Can damage from the last run hit me after restart?
2. [Orphan Timer](../agents/22-event-lifetime/orphan-timer.md) — Which timers keep ticking after I leave?
3. [Tween Lifetime](../agents/22-event-lifetime/tween-lifetime.md) — Can a finished tween overwrite a newer animation?
4. [Scene Transition Safety](../agents/22-event-lifetime/scene-transition-safety.md) — Can two levels receive the same event?
5. [Deferred Action](../agents/22-event-lifetime/deferred-action.md) — What if the target disappears before the end of the frame?
6. [Async Result Ownership](../agents/22-event-lifetime/async-result-ownership.md) — Can a late result replace my current selection?
7. [Object Pool Reset](../agents/22-event-lifetime/object-pool-reset.md) — Does a reused enemy inherit an old debuff?
8. [Event Subscription Lifecycle](../agents/22-event-lifetime/event-subscription-lifecycle.md) — Why does reopening a menu multiply callbacks?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py event-lifetime --mode deep`
