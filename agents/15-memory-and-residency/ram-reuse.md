# RAM Reuse

Would storing more CPU-side data avoid expensive reconstruction?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Find data destroyed and rebuilt on a common path. Trace allocation owner, lifetime, reconstruction cost and bytes including metadata and duplicate copies. Measure reuse distance in distinct keys and bytes. Check existing engine caches first.

## Challenge the idea

Compare no extra storage, a small byte-capped cache and a larger cap. Replay travel out and back, one-way exploration, edits and reload. Track hits, misses, evictions, peak working set and rebuild time avoided.

## Deliverable

Return a cache key, invalidation triggers, byte cap, low-memory fallback and break-even estimate. Count lookup, eviction and copy costs. Never assume free system memory is an available budget.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
