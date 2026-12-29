# Will my save survive a restart and an update?

Use copies in a disposable profile. Compare canonical state after a fresh process load.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Save Contamination](../agents/23-save-integrity/save-contamination.md) — Why is an ability still on cooldown after restarting?
2. [Save Bloat](../agents/23-save-integrity/save-bloat.md) — Why does my save keep growing in an empty level?
3. [Derived Data Persistence](../agents/23-save-integrity/derived-data-persistence.md) — Can a balance patch leave old stats in my save?
4. [Save Version Migration](../agents/23-save-integrity/save-version-migration.md) — Does upgrading twice grant the same item again?
5. [Interrupted Save](../agents/23-save-integrity/interrupted-save.md) — What if the game closes halfway through saving?
6. [Save Recovery](../agents/23-save-integrity/save-recovery.md) — Can a broken autosave replace my last good backup?
7. [Save Determinism](../agents/23-save-integrity/save-determinism.md) — Why do two saves of the same state differ?
8. [Save Performance](../agents/23-save-integrity/save-performance.md) — Does autosave cause the spike every minute?
9. [Save Compatibility Matrix](../agents/23-save-integrity/save-compatibility-matrix.md) — Which old saves do we actually test?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py save-integrity --mode deep`
