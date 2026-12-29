# What fails offline or when switching from demo to full game?

Compare supported release presets in isolated profiles with mock services. Never publish or mutate live accounts.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Steam Cloud Conflict](../agents/29-steam-release/steam-cloud-conflict.md) — Can an older cloud save overwrite newer local progress?
2. [Offline Steam](../agents/29-steam-release/offline-steam.md) — Can I start a run without Steam connectivity?
3. [Steam Achievement Sync](../agents/29-steam-release/steam-achievement-sync.md) — Do offline unlocks sync after reconnect?
4. [Leaderboard Reliability](../agents/29-steam-release/leaderboard-reliability.md) — Can an older upload replace my best score?
5. [Steam Initialization Failure](../agents/29-steam-release/steam-initialization-failure.md) — Does a failed Steam startup crash the menu?
6. [Demo vs Full Game](../agents/29-steam-release/demo-vs-full-game.md) — Can a demo continue into locked content?
7. [Demo Save Transfer](../agents/29-steam-release/demo-save-transfer.md) — Will importing the demo erase my full-game slot?
8. [Release Configuration](../agents/29-steam-release/release-configuration.md) — Are debug shortcuts active in the public build?
9. [Platform Feature Fallback](../agents/29-steam-release/platform-feature-fallback.md) — What does the player see when a service is unavailable?
10. [Build Variant Consistency](../agents/29-steam-release/build-variant-consistency.md) — Did the demo and full build ship different balance data?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py steam-release --mode deep`
