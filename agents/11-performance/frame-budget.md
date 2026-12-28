# Frame Budget

Where do long frames occur during ordinary play?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Correlate frame spikes with CPU, GPU, physics, loading and allocations. Derive budget as 1000 divided by target FPS in milliseconds.

## Verification scenario

Repeat one route in baseline and candidate builds with matching settings. Report p95, p99 and frames over budget.

## Decision rule

Do not add overlapping CPU and GPU durations. Keep cold and warm runs separate.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
