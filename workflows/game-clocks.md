# What keeps running while the game is paused?

Map each system to its intended clock and compare wall time with simulation ticks.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Pause Integrity](../agents/26-game-clocks/pause-integrity.md) — Can enemies still hurt me in the pause menu?
2. [Time Scale Consistency](../agents/26-game-clocks/time-scale-consistency.md) — Does slow motion affect both attack and cooldown?
3. [Real Time vs Game Time](../agents/26-game-clocks/real-time-vs-game-time.md) — Does pausing extend a real-world deadline?
4. [Timer Precision](../agents/26-game-clocks/timer-precision.md) — Can a short timer skip pulses on a slow frame?
5. [Delta Time Independence](../agents/26-game-clocks/delta-time-independence.md) — Does movement change at 30 and 144 FPS?
6. [Time Accumulation](../agents/26-game-clocks/time-accumulation.md) — Does production slowly fall behind over an hour?
7. [Hit Stop Consistency](../agents/26-game-clocks/hit-stop-consistency.md) — Can overlapping hits leave the game in slow motion?
8. [Resume Spike](../agents/26-game-clocks/resume-spike.md) — Does returning from sleep advance the whole world at once?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py game-clocks --mode deep`
