# Are we shipping textures larger than players can see?

Map the maximum use of each asset across consumers before selecting dimensions. Include atlas and animation checks.

Keep the project read-only. Preserve masters, licenses, metadata, mod support and a reversible generation recipe. Trace master → import → exported artifact → actual consumer. Include dynamic paths, overrides and fallbacks. Pin revision, engine, export preset, device and comparison baseline.

Separate installed, download and patch bytes, decoded RAM, GPU allocation, peak staging memory, startup, first-use spikes and steady frame time. Mark unknowns explicitly. Count shared resources once per pool. Never convert pixel savings into measured build or FPS claims. Asset proposals must pass the performance gate. A changed appearance or behavior is outside strict parity. Withhold unverified changes and request the smallest missing test.

## Run in order

Use the [protocol](../PROTOCOL.md) and [performance gate](../guides/performance.md) once. Run applicable checks, skip unrelated media and finish with the quality reviewer. Preserve the requested scope across modes.

1. [Asset Resolution Auditor](../agents/20-asset-optimization/asset-resolution-auditor.md) — Is this 4K icon ever bigger than a thumbnail?
2. [Screen Space Usage](../agents/20-asset-optimization/screen-space-usage.md) — How many pixels does this texture actually cover?
3. [Resolution Variant](../agents/20-asset-optimization/resolution-variant.md) — Would separate low and high resolution assets help?
4. [Texture Compression](../agents/20-asset-optimization/texture-compression.md) — Could a different GPU format free memory without visible artifacts?
5. [Alpha Channel Auditor](../agents/20-asset-optimization/alpha-channel-auditor.md) — Does this opaque image need alpha?
6. [Mipmap Analyzer](../agents/20-asset-optimization/mipmap-analyzer.md) — Which images need mipmaps and which never shrink?
7. [Texture Format](../agents/20-asset-optimization/texture-format.md) — Do these masks need four color channels?
8. [Transparent Padding](../agents/20-asset-optimization/transparent-padding.md) — How much empty space surrounds each sprite?
9. [Duplicate Texture](../agents/20-asset-optimization/duplicate-texture.md) — Are we loading the same pixels under different names?
10. [Texture Filtering](../agents/20-asset-optimization/texture-filtering.md) — Why does this sprite blur or shimmer at certain scales?
11. [Texture Channel Packing](../agents/20-asset-optimization/texture-channel-packing.md) — Could several masks share one texture sample?
12. [Texture Atlas Opportunity](../agents/20-asset-optimization/texture-atlas-opportunity.md) — Would grouping sprites actually reduce draw calls?
13. [Atlas Packing Efficiency](../agents/20-asset-optimization/atlas-packing-efficiency.md) — How much of this atlas is unused?
14. [Sprite Sheet Optimization](../agents/20-asset-optimization/sprite-sheet-optimization.md) — Can a large animation sheet use smaller pages?
15. [Duplicate Animation Frames](../agents/20-asset-optimization/duplicate-animation-frames.md) — Can identical frames share pixels without changing timing?
16. [Animation Resolution](../agents/20-asset-optimization/animation-resolution.md) — Do animation frames need to be this large?
17. [Animation Frame Rate](../agents/20-asset-optimization/animation-frame-rate.md) — Could we store fewer frames and keep the same motion?
18. [Animation Memory Budget](../agents/20-asset-optimization/animation-memory-budget.md) — How many animation pages coexist during transitions?
19. [Prebuilt Atlas](../agents/20-asset-optimization/prebuilt-atlas.md) — Why build the same sprite atlas on every launch?
20. [Asset Quality Preservation](../agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Return

One consolidated report. For each survivor include asset and consumer, original and proposed settings, measured or estimated delta with units, tradeoffs, evidence scores, generation steps, pass criteria and rollback. Record uncovered devices and tests. If nothing qualifies, state coverage and the next missing measurement.

[Worked asset study](../examples/asset-study.md) · `python3 review.py texture-optimization`
