# What is using GPU memory right now?

Start with device captures at representative peaks. Track simultaneous residency, transient overlap, pooling and streaming. Check for compensating CPU or upload costs.

Keep the project read-only. Preserve masters, licenses, metadata, mod support and a reversible generation recipe. Trace master → import → exported artifact → actual consumer. Include dynamic paths, overrides and fallbacks. Pin revision, engine, export preset, device and comparison baseline.

Separate installed, download and patch bytes, decoded RAM, GPU allocation, peak staging memory, startup, first-use spikes and steady frame time. Mark unknowns explicitly. Count shared resources once per pool. Never convert pixel savings into measured build or FPS claims. Asset proposals must pass the performance gate. A changed appearance or behavior is outside strict parity. Withhold unverified changes and request the smallest missing test.

## Run in order

Use the [protocol](../PROTOCOL.md) and [performance gate](../guides/performance.md) once. Run applicable checks, skip unrelated media and finish with the quality reviewer. Preserve the requested scope across modes.

1. [Screen Space Usage](../agents/20-asset-optimization/screen-space-usage.md) — How many pixels does this texture actually cover?
2. [Resolution Variant](../agents/20-asset-optimization/resolution-variant.md) — Would separate low and high resolution assets help?
3. [Texture Compression](../agents/20-asset-optimization/texture-compression.md) — Could a different GPU format free memory without visible artifacts?
4. [Alpha Channel Auditor](../agents/20-asset-optimization/alpha-channel-auditor.md) — Does this opaque image need alpha?
5. [Mipmap Analyzer](../agents/20-asset-optimization/mipmap-analyzer.md) — Which images need mipmaps and which never shrink?
6. [Texture Format](../agents/20-asset-optimization/texture-format.md) — Do these masks need four color channels?
7. [Texture Filtering](../agents/20-asset-optimization/texture-filtering.md) — Why does this sprite blur or shimmer at certain scales?
8. [Texture Channel Packing](../agents/20-asset-optimization/texture-channel-packing.md) — Could several masks share one texture sample?
9. [Texture Atlas Opportunity](../agents/20-asset-optimization/texture-atlas-opportunity.md) — Would grouping sprites actually reduce draw calls?
10. [Animation Memory Budget](../agents/20-asset-optimization/animation-memory-budget.md) — How many animation pages coexist during transitions?
11. [LOD Opportunity](../agents/20-asset-optimization/lod-opportunity.md) — Where could simpler models help at a distance?
12. [Mesh Compression](../agents/20-asset-optimization/mesh-compression.md) — Can smaller vertex buffers preserve the shape?
13. [Duplicate Mesh](../agents/20-asset-optimization/duplicate-mesh.md) — Do these objects really need separate geometry?
14. [Material Consolidation](../agents/20-asset-optimization/material-consolidation.md) — Could these materials share a draw state?
15. [Vertex Attribute](../agents/20-asset-optimization/vertex-attribute.md) — Which vertex data does the renderer never read?
16. [Impostor Opportunity](../agents/20-asset-optimization/impostor-opportunity.md) — Could distant objects use a cheaper representation?
17. [Asset Quality Preservation](../agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Return

One consolidated report. For each survivor include asset and consumer, original and proposed settings, measured or estimated delta with units, tradeoffs, evidence scores, generation steps, pass criteria and rollback. Record uncovered devices and tests. If nothing qualifies, state coverage and the next missing measurement.

[Worked asset study](../examples/asset-study.md) · `python3 review.py vram-reduction`
