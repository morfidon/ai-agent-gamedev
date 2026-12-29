# What small changes could save work without changing gameplay?

**Only report the Quick Wins tier.** The tier controls which recommendations qualify. Mode controls depth. Standard returns all qualifying findings. Quick returns at most three after filtering. Deep also investigates history, competing explanations and dependencies.

Read the [performance gate](../guides/performance.md) and [protocol](../PROTOCOL.md). Use one evidence ledger across all applicable steps. Trace real calls from the target project. The first step establishes what the engine already does. Apply that check again to each candidate before the last step independently challenges it.

Check the exported build as well as editor behavior. Give a minimal before/after fragment for each surviving local edit. Run only checks applicable to the installed engine. For Godot inspect type flow, actual compiled operations and all mutation paths. Skip a purely stylistic annotation. Require a specific, local, reversible substitution with no unresolved behavior risk. Exclude all other tiers.

## Review sequence

1. [Engine Already Does It](../agents/18-performance-review/engine-already-does-it.md)
2. [Static Typing](../agents/16-godot-quick-wins/static-typing.md)
3. [Typed Collections](../agents/16-godot-quick-wins/typed-collections.md)
4. [Specialized Math](../agents/16-godot-quick-wins/specialized-math.md)
5. [Squared Distance](../agents/16-godot-quick-wins/squared-distance.md)
6. [StringName](../agents/16-godot-quick-wins/stringname.md)
7. [Node Reference Cache](../agents/16-godot-quick-wins/node-reference-cache.md)
8. [Constant Expression](../agents/16-godot-quick-wins/constant-expression.md)
9. [Loop Invariant](../agents/16-godot-quick-wins/loop-invariant.md)
10. [Temporary Allocation](../agents/16-godot-quick-wins/temporary-allocation.md)
11. [Redundant Conversion](../agents/16-godot-quick-wins/redundant-conversion.md)
12. [Early Exit](../agents/16-godot-quick-wins/early-exit.md)
13. [Repeated Property Access](../agents/16-godot-quick-wins/repeated-property-access.md)
14. [Built-in Function](../agents/16-godot-quick-wins/built-in-function.md)
15. [Empty Processing](../agents/16-godot-quick-wins/empty-processing.md)
16. [Debug Overhead](../agents/16-godot-quick-wins/debug-overhead.md)
17. [Unchanged Value](../agents/17-unnecessary-work/unchanged-value.md)
18. [Dirty Flag Opportunity](../agents/17-unnecessary-work/dirty-flag-opportunity.md)
19. [Duplicate Update](../agents/17-unnecessary-work/duplicate-update.md)
20. [Redundant Signal](../agents/17-unnecessary-work/redundant-signal.md)
21. [Unnecessary Redraw](../agents/17-unnecessary-work/unnecessary-redraw.md)
22. [Invisible Work](../agents/17-unnecessary-work/invisible-work.md)
23. [Idle Machine](../agents/17-unnecessary-work/idle-machine.md)
24. [Duplicate Validation](../agents/17-unnecessary-work/duplicate-validation.md)
25. [Unused Result](../agents/17-unnecessary-work/unused-result.md)
26. [Redundant State Update](../agents/17-unnecessary-work/redundant-state-update.md)
27. [Performance Optimization Reviewer](../agents/18-performance-review/performance-optimization-reviewer.md)

## Final answer

Merge duplicate root causes. Report coverage and only surviving recommendations with evidence, costs, risks, confidence, concrete changes and tests. Omit rejected ideas and do not fill a quota. If none qualify give the scope and missing evidence only. Keep the game read-only.

Run `python3 review.py quick-wins` to print the combined prompt.
