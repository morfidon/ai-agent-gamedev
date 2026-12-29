# Faster with the same behavior

Use the [review protocol](../PROTOCOL.md). Default to analysis and an experiment plan. Never edit the game during review. If no comparable builds, measurements or approved test setup exist, label the result **untested**.

Apply the [performance gate](../guides/performance.md) before returning any recommendation. Use [Quick Wins](quick-wins.md), [Measured](measured.md) or [Structural](structural.md) if the user requests one tier. Unsuccessful experiments may inform a requested benchmark report but never count as recommendations.

## 1. Freeze the contract

Record build, engine version, device, route, world seed, input trace, settings and target metric. Choose the acceptance threshold before examining results. Preserve simulation ticks, input response, collision results, inventory, RNG state, tie order, events, save/load, networking, visual detail and audio timing where applicable. Maintain exact observable results unless the project explicitly defines tolerances. Treat quality reductions and altered update frequencies as separate design proposals.

## 2. Choose a question

| Signal | Investigation |
| --- | --- |
| Unknown long frame | [Frame Budget](../agents/11-performance/frame-budget.md) |
| Work grows with world size | [Alternative Algorithms](../agents/14-behavior-preserving-optimization/alternative-algorithms.md) and [Data Layout](../agents/14-behavior-preserving-optimization/data-layout.md) |
| Same result rebuilt | [Repeated Work](../agents/14-behavior-preserving-optimization/repeated-work.md) and [RAM Reuse](../agents/15-memory-and-residency/ram-reuse.md) |
| Upload bursts or readback waits | [VRAM Residency](../agents/15-memory-and-residency/vram-residency.md) and [Transfer Cost](../agents/15-memory-and-residency/transfer-cost.md) |
| Workers finish on the wrong frame | [Work Scheduling](../agents/14-behavior-preserving-optimization/work-scheduling.md) |

Keep the baseline and compare at least three different mechanisms when exploring freely. Include one that spends more memory if data reuse is plausible. Record why a rejected candidate fails. Check for existing caches, duplicate ownership and engine-managed pools before proposing another.

## 3. Price the trade

Use [Memory Budget Sweep](../agents/15-memory-and-residency/memory-budget-sweep.md) when memory changes. Compute additional capacity per pool from approved limit minus measured baseline peak and reserved headroom. Account for transient overlap, fragmentation and staging. Check unified memory as one physical budget where applicable. Treat unknown limits as unknown.

Estimate CPU time saved per interval as hits times avoided rebuild cost minus lookup, insertion, invalidation and eviction costs in that interval. Include saved uploads separately. Overlapping CPU and GPU work cannot simply be summed into frame savings.

## 4. Try to break equivalence

Use [Behavior Equivalence](../agents/14-behavior-preserving-optimization/behavior-equivalence.md). Compare per-tick state and ordered events with identical inputs. Preserve list order and stable identities. Compare future behavior after save and reload. Check visual and audio output where relevant. Include empty, dense, edited, interrupted and repeated paths. Inject one known mismatch into a disposable trace to validate detection. Stop at the first unexplained difference. Missing coverage remains an explicit limitation.

## 5. Measure and decide

Use matched builds varying one change. Alternate baseline and variant order. Separate cold and warmed runs. Repeat each case at least three times as a starting point, increasing samples for unstable tails. Record frame counts, run dispersion, p50/p95/p99 frame times, worst stalls, CPU and GPU timings, peak memory, uploads, loading and cache statistics. Keep profiling overhead consistent.

Return the [experiment record](../templates/experiment.md). Reject behavior drift or pressure beyond limits. Prefer the smallest budget that reliably meets the declared target. If results overlap noise, report inconclusive. A synthetic trace can test logic and cannot establish a game's speedup.
