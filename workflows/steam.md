# Check a game's market positioning

**Bring** Audience, public build, comparable games and store copy.

Tie each promise to a player action on the public build. Return copy suggestions, proof gaps and one demo test.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Market Niche Research](../agents/market/market-niche-research.md) — Which audience has a specific unmet need?
2. [Unique Selling Point](../agents/market/unique-selling-point.md) — What can this build demonstrate that matters?
3. [Steam Tag Research](../agents/market/steam-tag-research.md) — Which tags describe the actual loop?
4. [Store Promise Audit](../agents/market/store-promise-audit.md) — Can a buyer reproduce each advertised claim?
5. [Demo Conversion](../agents/market/demo-conversion.md) — What reason does the demo give to continue?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py steam` from the toolkit root.
