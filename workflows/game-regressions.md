# Which bugs could slip through our current tests?

Design isolated reproducible fixtures with a failing control, passing control and exact assertion. Return test code as a proposal only.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Regression Test Generator](../agents/31-game-regressions/regression-test-generator.md) — How do I turn this bug into a test that actually fails?
2. [Historical Bug Replay](../agents/31-game-regressions/historical-bug-replay.md) — Would our current tests catch the old bug?
3. [Boundary Condition Generator](../agents/31-game-regressions/boundary-condition-generator.md) — Which exact number breaks the rule?
4. [State Combination Explorer](../agents/31-game-regressions/state-combination-explorer.md) — Which features break only when used together?
5. [Rapid Action Stress](../agents/31-game-regressions/rapid-action-stress.md) — What if I click twice before the response arrives?
6. [Long Session Simulation](../agents/31-game-regressions/long-session-simulation.md) — What breaks after hundreds of runs?
7. [Save Load Fuzzer](../agents/31-game-regressions/save-load-fuzzer.md) — Which sequence of ordinary actions breaks a save?
8. [Test Fixture Isolation](../agents/31-game-regressions/test-fixture-isolation.md) — Why does this test only fail in the full suite?
9. [Screenshot Regression](../agents/31-game-regressions/screenshot-regression.md) — Is that screenshot difference a real UI regression?
10. [Test Coverage Illusion](../agents/31-game-regressions/test-coverage-illusion.md) — Would this test pass even if the feature stopped working?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py game-regressions --mode deep`
