# Did we lose quality after compression?

Freeze acceptance criteria before comparison. Compare maximum zoom, minimum scale, moving frames, audio loops, controls and saved state. Record pass, fail or unverified per case.

Keep the project read-only. Preserve masters, licenses, metadata, mod support and a reversible generation recipe. Trace master → import → exported artifact → actual consumer. Include dynamic paths, overrides and fallbacks. Pin revision, engine, export preset, device and comparison baseline.

Separate installed, download and patch bytes, decoded RAM, GPU allocation, peak staging memory, startup, first-use spikes and steady frame time. Mark unknowns explicitly. Count shared resources once per pool. Never convert pixel savings into measured build or FPS claims. Asset proposals must pass the performance gate. A changed appearance or behavior is outside strict parity. Withhold unverified changes and request the smallest missing test.

## Run in order

Use the [protocol](../PROTOCOL.md) and [performance gate](../guides/performance.md) once. Run applicable checks, skip unrelated media and finish with the quality reviewer. Preserve the requested scope across modes.

1. [Screen Space Usage](../agents/20-asset-optimization/screen-space-usage.md) — How many pixels does this texture actually cover?
2. [Texture Compression](../agents/20-asset-optimization/texture-compression.md) — Could a different GPU format free memory without visible artifacts?
3. [Mipmap Analyzer](../agents/20-asset-optimization/mipmap-analyzer.md) — Which images need mipmaps and which never shrink?
4. [Transparent Padding](../agents/20-asset-optimization/transparent-padding.md) — How much empty space surrounds each sprite?
5. [Texture Filtering](../agents/20-asset-optimization/texture-filtering.md) — Why does this sprite blur or shimmer at certain scales?
6. [Sprite Sheet Optimization](../agents/20-asset-optimization/sprite-sheet-optimization.md) — Can a large animation sheet use smaller pages?
7. [Animation Frame Rate](../agents/20-asset-optimization/animation-frame-rate.md) — Could we store fewer frames and keep the same motion?
8. [Audio Format Optimization](../agents/20-asset-optimization/audio-format-optimization.md) — Would a smaller audio file cost more CPU during playback?
9. [Stereo vs Mono](../agents/20-asset-optimization/stereo-vs-mono.md) — Are both audio channels carrying the same sound?
10. [Audio Silence Removal](../agents/20-asset-optimization/audio-silence-removal.md) — Is this silence wasted or part of the animation?
11. [Hidden Geometry](../agents/20-asset-optimization/hidden-geometry.md) — Which faces can never be seen?
12. [Collision Mesh Optimization](../agents/20-asset-optimization/collision-mesh-optimization.md) — Is the physics shape more detailed than gameplay requires?
13. [Skeleton Optimization](../agents/20-asset-optimization/skeleton-optimization.md) — Which bones and tracks are really unused?
14. [Asset Quality Preservation](../agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Return

One consolidated report. For each survivor include asset and consumer, original and proposed settings, measured or estimated delta with units, tradeoffs, evidence scores, generation steps, pass criteria and rollback. Record uncovered devices and tests. If nothing qualifies, state coverage and the next missing measurement.

[Worked asset study](../examples/asset-study.md) · `python3 review.py asset-quality-check`
