# Which assets are worth optimizing first?

Inventory the release first. Group by actual cost and select applicable checks. Rank surviving opportunities separately by constrained resource.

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
20. [Build Time vs Runtime](../agents/20-asset-optimization/build-time-vs-runtime.md) — What can we calculate once before shipping?
21. [Audio Format Optimization](../agents/20-asset-optimization/audio-format-optimization.md) — Would a smaller audio file cost more CPU during playback?
22. [Audio Sample Rate](../agents/20-asset-optimization/audio-sample-rate.md) — Does this sound need its current sample rate?
23. [Stereo vs Mono](../agents/20-asset-optimization/stereo-vs-mono.md) — Are both audio channels carrying the same sound?
24. [Audio Silence Removal](../agents/20-asset-optimization/audio-silence-removal.md) — Is this silence wasted or part of the animation?
25. [Duplicate Audio](../agents/20-asset-optimization/duplicate-audio.md) — Do separate sound files contain the same recording?
26. [Audio Streaming Strategy](../agents/20-asset-optimization/audio-streaming-strategy.md) — Which clips should stay in RAM and which should stream?
27. [Audio Decode Cost](../agents/20-asset-optimization/audio-decode-cost.md) — Does decoding sound cause the spike during combat?
28. [Mesh Complexity](../agents/20-asset-optimization/mesh-complexity.md) — Which models have more triangles than the camera can show?
29. [LOD Opportunity](../agents/20-asset-optimization/lod-opportunity.md) — Where could simpler models help at a distance?
30. [Hidden Geometry](../agents/20-asset-optimization/hidden-geometry.md) — Which faces can never be seen?
31. [Mesh Compression](../agents/20-asset-optimization/mesh-compression.md) — Can smaller vertex buffers preserve the shape?
32. [Duplicate Mesh](../agents/20-asset-optimization/duplicate-mesh.md) — Do these objects really need separate geometry?
33. [Material Consolidation](../agents/20-asset-optimization/material-consolidation.md) — Could these materials share a draw state?
34. [Vertex Attribute](../agents/20-asset-optimization/vertex-attribute.md) — Which vertex data does the renderer never read?
35. [Collision Mesh Optimization](../agents/20-asset-optimization/collision-mesh-optimization.md) — Is the physics shape more detailed than gameplay requires?
36. [Mesh Instancing](../agents/20-asset-optimization/mesh-instancing.md) — Can repeated props share one draw without hurting culling?
37. [Skeleton Optimization](../agents/20-asset-optimization/skeleton-optimization.md) — Which bones and tracks are really unused?
38. [Impostor Opportunity](../agents/20-asset-optimization/impostor-opportunity.md) — Could distant objects use a cheaper representation?
39. [Unused Asset Hunter](../agents/20-asset-optimization/unused-asset-hunter.md) — Which assets are shipped but apparently unreachable?
40. [Export Waste](../agents/20-asset-optimization/export-waste.md) — What made it into the release package by accident?
41. [Source Asset Exclusion](../agents/20-asset-optimization/source-asset-exclusion.md) — Are we shipping editable masters alongside runtime copies?
42. [Duplicate File](../agents/20-asset-optimization/duplicate-file.md) — Which identical files are stored twice in the build?
43. [Debug Asset](../agents/20-asset-optimization/debug-asset.md) — Are QA screenshots and development fixtures in the release?
44. [Build Size Regression](../agents/20-asset-optimization/build-size-regression.md) — Which change made the download or installation bigger?
45. [Localization Asset](../agents/20-asset-optimization/localization-asset.md) — Are we shipping duplicate images for each language?
46. [Patch Size Optimization](../agents/20-asset-optimization/patch-size-optimization.md) — Why does changing one icon trigger a huge update?
47. [Asset Quality Preservation](../agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Return

One consolidated report. For each survivor include asset and consumer, original and proposed settings, measured or estimated delta with units, tradeoffs, evidence scores, generation steps, pass criteria and rollback. Record uncovered devices and tests. If nothing qualifies, state coverage and the next missing measurement.

[Worked asset study](../examples/asset-study.md) · `python3 review.py asset-optimization`
