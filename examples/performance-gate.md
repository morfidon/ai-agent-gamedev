# Which suggestions survive?

Synthetic practice cases for [Quick Wins](../workflows/quick-wins.md). These are examples of the review process, including rejected candidates that would normally stay out of a report.

## A local change worth testing

Assume a pinned build and an inspected trace where a pure, stable transform is recomputed 500 times per batch. Every batch is nonempty. The value is independent of the item, has no side effects and cannot change during iteration. The trace confirms no compiler hoisting. All consumers use identical value semantics.

1. Compute the transform once inside the nonempty batch branch, immediately before the loop.
2. Pass the same typed value to each item without changing order or precision.
3. Compare output and ordered events with baseline for 0, 1 and 500 items and change the transform between batches. As a negative control, deliberately reuse a stale value in a disposable fixture and require the comparison to fail.

**Quick Wins candidate.** 499 fewer transform evaluations per 500-item batch by arithmetic. Frame time unmeasured. No new retained memory. Local change, low maintenance. Revert on any divergence or no measurable payoff.

**Finding confidence 100% within the assumptions.** C1 trace, C2 baseline count, C3 full dependency trace, C4 hidden writes and compiler hoisting excluded. **Solution confidence 50%.** S1 removes repeated calls and S2 preserves the scoped contract. Candidate and regression tests remain unrun. Player impact and priority unknown pending measurements.

## Four edits to withhold

| Proposed shortcut | Why it fails | Test that exposes it |
| --- | --- | --- |
| Replace distance with squared distance when computing speed | Units change | Moving three units in one second yields 3 versus 9 |
| Iterate a dictionary directly while erasing from it | Snapshot removal changes traversal safety | Trace mutation through every helper before removing keys() |
| Type a validator argument as Array | Invalid inputs may fail before the function returns false | Compare a scalar, null, empty array and valid data |
| Change an inferred local to an explicit equivalent type | No additional typed work demonstrated | Compare emitted operations on the target version |

A matched timing win cannot override a failed correctness check. If only these four cases were present the recommendation count would be zero.
