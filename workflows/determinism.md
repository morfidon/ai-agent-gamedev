# Why did the same seed give me a different run?

Freeze build, inputs, seed, tick and content. Find the first divergent state.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [RNG Consumption](../agents/24-determinism/rng-consumption.md) — Did an optimization change the next loot roll?
2. [RNG Stream Isolation](../agents/24-determinism/rng-stream-isolation.md) — Can more particles change my loot?
3. [Seed Reproducibility](../agents/24-determinism/seed-reproducibility.md) — Is the seed enough to recreate this map?
4. [Iteration Order](../agents/24-determinism/iteration-order.md) — Does loading objects in a different order change who wins?
5. [Floating Point Drift](../agents/24-determinism/floating-point-drift.md) — When do tiny position differences affect gameplay?
6. [Simulation Determinism](../agents/24-determinism/simulation-determinism.md) — Does rendering faster change simulation results?
7. [Save Resume Determinism](../agents/24-determinism/save-resume-determinism.md) — Does reloading change what happens next?
8. [Multiplayer Determinism](../agents/24-determinism/multiplayer-determinism.md) — Where do two peers first disagree?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py determinism --mode deep`
