# What happens when a mod changes or disappears?

Use trusted synthetic fixtures and isolated saves. Record content IDs, dependency versions and load order.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Mod Compatibility](../agents/30-mod-safety/mod-compatibility.md) — Does an older mod still load after an update?
2. [Mod Dependency](../agents/30-mod-safety/mod-dependency.md) — Does a missing dependency break unrelated content?
3. [Mod Conflict](../agents/30-mod-safety/mod-conflict.md) — Who wins when two mods override the same item?
4. [Missing Mod Recovery](../agents/30-mod-safety/missing-mod-recovery.md) — Will resaving without a mod destroy its items?
5. [Mod State Isolation](../agents/30-mod-safety/mod-state-isolation.md) — Can disabling one mod change another save slot?
6. [Content Registry](../agents/30-mod-safety/content-registry.md) — Can a new item silently replace an old ID?
7. [Mod Performance](../agents/30-mod-safety/mod-performance.md) — Which extension makes every tick slower?
8. [Hot Reload Integrity](../agents/30-mod-safety/hot-reload-integrity.md) — Does reloading leave duplicate recipes or listeners?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py mod-safety --mode deep`
