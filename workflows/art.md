# Improve one scene without new assets

**Bring** Frame or capture route, style reference and target device.

Rank changes using existing assets. Choose one variable and pre-register the comparison. Do not claim a visual improvement without captures.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Visual Improvement Research](../agents/visuals/visual-improvement-research.md) — Which proven art technique fits this exact scene?
2. [Art Direction Consistency](../agents/visuals/art-direction-consistency.md) — Which asset breaks the established visual language?
3. [Visual Readability](../agents/visuals/visual-readability.md) — Can a target be picked out in motion?
4. [Lighting Quality](../agents/visuals/lighting-quality.md) — Does lighting reveal the action?
5. [Visual Performance Tradeoff](../agents/visuals/visual-performance-tradeoff.md) — What does each effect cost for the visible benefit?
6. [Constraint Challenge](../agents/design/constraint-challenge.md) — What can improve while the specified constraint stays fixed?
7. [Before and After Director](../agents/visuals/before-and-after-director.md) — Which shot would actually show this change?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py art` from the toolkit root.
