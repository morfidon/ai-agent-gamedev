# Can we prepare the next action before the player needs it?

Run a read-only review of the target game. Pin the branch and engine version. Start with one action or inspect all requested routes. Follow the [performance gate](../guides/performance.md) and [report rules](../PROTOCOL.md) once across the workflow. Apply the relevant checks in order. Skip unsupported mechanisms. End with the reviewer.

Speculation may prepare data only. Never send, charge, reserve, unlock, consume RNG or advance gameplay before confirmation. Require a bounded queue and memory budget, safe thread ownership, an immediate-input fallback, revision checks at publication and safe cleanup. Avoid new waits on the input thread. A cache miss or unavailable worker must preserve the original action and timing contract.

Record request, ready, confirmation, first usable frame and cleanup on the same clock. Compare baseline and candidate over the whole route, including startup and unused predictions. Report frame p95/p99, worst frame, frames over budget, action latency, useful hits, late loads, wasted work, memory peaks and behavior parity where measured. Keep missing values unknown. Never infer a speedup from earlier I/O alone.

## Investigation

1. [Hitch Root Cause](../agents/19-hitch-prevention/hitch-root-cause.md) — Why does the game freeze for a moment even when average FPS is high?
2. [First Use Hitch](../agents/19-hitch-prevention/first-use-hitch.md) — Why does the first explosion stutter while the next ten are smooth?
3. [Predictive Preloading](../agents/19-hitch-prevention/predictive-preloading.md) — What can we prepare before the player actually needs it?
4. [UI Intent Preloading](../agents/19-hitch-prevention/ui-intent-preloading.md) — Could hovering over Send or focusing it with a controller make the click smoother?
5. [Predictive Movement](../agents/19-hitch-prevention/predictive-movement.md) — Could we load terrain ahead of a train instead of waiting for it to arrive?
6. [Background Work Opportunity](../agents/19-hitch-prevention/background-work-opportunity.md) — Which part of opening a panel could run on another thread?
7. [Async Blocking Detection](../agents/19-hitch-prevention/async-blocking-detection.md) — Why does an asynchronous load still block the main thread?
8. [Request Deduplication](../agents/19-hitch-prevention/request-deduplication.md) — Are two players loading the same asset twice?
9. [Loading Priority](../agents/19-hitch-prevention/loading-priority.md) — Can a background preview delay something the player needs right now?
10. [Speculative Work Cancellation](../agents/19-hitch-prevention/speculative-work-cancellation.md) — What happens if I change my mind before the preview finishes?
11. [Temporary Cache and TTL](../agents/19-hitch-prevention/temporary-cache-and-ttl.md) — How long should the game keep a preview in RAM after I move away?
12. [Resource Lifetime](../agents/19-hitch-prevention/resource-lifetime.md) — Does freeing old assets cause the next hitch?
13. [Idle Time Utilization](../agents/19-hitch-prevention/idle-time-utilization.md) — Can we prepare the next action during quieter frames?
14. [Frame Spreading](../agents/19-hitch-prevention/frame-spreading.md) — Can we split a large upload or build across frames without visible pop-in?
15. [Shader and Pipeline Warmup](../agents/19-hitch-prevention/shader-and-pipeline-warmup.md) — Does the first draw still hitch after the mesh is in RAM?
16. [Predictive Loading Reviewer](../agents/19-hitch-prevention/predictive-loading-reviewer.md) — Did we remove the hitch or just move it to hover, startup or cleanup?

## Decision

Compare time from request to first legal use with queue delay, preparation and publication. Segment immediate clicks, controller focus, completed predictions, misses and abandoned work. Test 50 rapid hovers, two consumers, an edit during loading, late completion and scene teardown. Keep deadlines and budgets project-specific. Verify thread safety before moving any work. For Godot see [background loading](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) and confirm behavior for the installed version.

## Report

Rank only surviving proposals. For each, cite the controlling file and function, trigger, resource, owner thread, queue and byte caps, TTL and invalidation, fallback, costs, risks, confidence, numbered changes and pass criteria. Separate measured results from experiment plans. If no proposal qualifies, give only coverage and the next missing measurement.

[Try the Send button exercise](../examples/hitch-prevention.md). Generate this brief with `python3 review.py hitch-prevention --mode deep`.
