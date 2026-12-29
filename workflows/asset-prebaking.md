# What could we prepare before shipping the game?

Separate deterministic work from dynamic inputs. Key outputs by source and tool versions. Verify rebuilds, missing outputs, runtime fallback and mod behavior.

Keep the project read-only. Preserve masters, licenses, metadata, mod support and a reversible generation recipe. Trace master → import → exported artifact → actual consumer. Include dynamic paths, overrides and fallbacks. Pin revision, engine, export preset, device and comparison baseline.

Separate installed, download and patch bytes, decoded RAM, GPU allocation, peak staging memory, startup, first-use spikes and steady frame time. Mark unknowns explicitly. Count shared resources once per pool. Never convert pixel savings into measured build or FPS claims. Asset proposals must pass the performance gate. A changed appearance or behavior is outside strict parity. Withhold unverified changes and request the smallest missing test.

## Run in order

Use the [protocol](../PROTOCOL.md) and [performance gate](../guides/performance.md) once. Run applicable checks, skip unrelated media and finish with the quality reviewer. Preserve the requested scope across modes.

1. [Texture Atlas Opportunity](../agents/20-asset-optimization/texture-atlas-opportunity.md) — Would grouping sprites actually reduce draw calls?
2. [Atlas Packing Efficiency](../agents/20-asset-optimization/atlas-packing-efficiency.md) — How much of this atlas is unused?
3. [Sprite Sheet Optimization](../agents/20-asset-optimization/sprite-sheet-optimization.md) — Can a large animation sheet use smaller pages?
4. [Duplicate Animation Frames](../agents/20-asset-optimization/duplicate-animation-frames.md) — Can identical frames share pixels without changing timing?
5. [Prebuilt Atlas](../agents/20-asset-optimization/prebuilt-atlas.md) — Why build the same sprite atlas on every launch?
6. [Build Time vs Runtime](../agents/20-asset-optimization/build-time-vs-runtime.md) — What can we calculate once before shipping?
7. [LOD Opportunity](../agents/20-asset-optimization/lod-opportunity.md) — Where could simpler models help at a distance?
8. [Vertex Attribute](../agents/20-asset-optimization/vertex-attribute.md) — Which vertex data does the renderer never read?
9. [Source Asset Exclusion](../agents/20-asset-optimization/source-asset-exclusion.md) — Are we shipping editable masters alongside runtime copies?
10. [Asset Quality Preservation](../agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Return

One consolidated report. For each survivor include asset and consumer, original and proposed settings, measured or estimated delta with units, tradeoffs, evidence scores, generation steps, pass criteria and rollback. Record uncovered devices and tests. If nothing qualifies, state coverage and the next missing measurement.

[Worked asset study](../examples/asset-study.md) · `python3 review.py asset-prebaking`
