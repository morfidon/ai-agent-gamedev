# What should we measure before optimizing?

Pin device, build, scene, seed and warmup. Compare repeated matched runs and separate measurement cost from game work.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Profiling Opportunity](../agents/32-performance-instrumentation/profiling-opportunity.md) — Where should I put the first profiler marker?
2. [Missing Performance Counters](../agents/32-performance-instrumentation/missing-performance-counters.md) — Why does the same system cost more in some runs?
3. [Benchmark Scenario Designer](../agents/32-performance-instrumentation/benchmark-scenario-designer.md) — Does the benchmark reproduce the actual slowdown?
4. [Performance Baseline](../agents/32-performance-instrumentation/performance-baseline.md) — How much variation is normal on this machine?
5. [Measurement Overhead](../agents/32-performance-instrumentation/measurement-overhead.md) — Is profiling itself causing the hitch?
6. [Frame Spike Attribution](../agents/32-performance-instrumentation/frame-spike-attribution.md) — Which job actually held up the slow frame?
7. [Performance Regression Tracking](../agents/32-performance-instrumentation/performance-regression-tracking.md) — Which change first made this scene slower?
8. [Measurement Parity](../agents/32-performance-instrumentation/measurement-parity.md) — Did the faster version simply do less work?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py performance-instrumentation --mode deep`
