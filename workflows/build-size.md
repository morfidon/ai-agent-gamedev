# Why is the release build so large?

Reconcile installed bytes with actual shipped entries. Keep transfer and patch costs separate. Identify required dependencies before exclusions.

Keep the project read-only. Preserve masters, licenses, metadata, mod support and a reversible generation recipe. Trace master → import → exported artifact → actual consumer. Include dynamic paths, overrides and fallbacks. Pin revision, engine, export preset, device and comparison baseline.

Separate installed, download and patch bytes, decoded RAM, GPU allocation, peak staging memory, startup, first-use spikes and steady frame time. Mark unknowns explicitly. Count shared resources once per pool. Never convert pixel savings into measured build or FPS claims. Asset proposals must pass the performance gate. A changed appearance or behavior is outside strict parity. Withhold unverified changes and request the smallest missing test.

## Run in order

Use the [protocol](../PROTOCOL.md) and [performance gate](../guides/performance.md) once. Run applicable checks, skip unrelated media and finish with the quality reviewer. Preserve the requested scope across modes.

1. [Unused Asset Hunter](../agents/20-asset-optimization/unused-asset-hunter.md) — Which assets are shipped but apparently unreachable?
2. [Export Waste](../agents/20-asset-optimization/export-waste.md) — What made it into the release package by accident?
3. [Source Asset Exclusion](../agents/20-asset-optimization/source-asset-exclusion.md) — Are we shipping editable masters alongside runtime copies?
4. [Duplicate File](../agents/20-asset-optimization/duplicate-file.md) — Which identical files are stored twice in the build?
5. [Debug Asset](../agents/20-asset-optimization/debug-asset.md) — Are QA screenshots and development fixtures in the release?
6. [Build Size Regression](../agents/20-asset-optimization/build-size-regression.md) — Which change made the download or installation bigger?
7. [Localization Asset](../agents/20-asset-optimization/localization-asset.md) — Are we shipping duplicate images for each language?
8. [Patch Size Optimization](../agents/20-asset-optimization/patch-size-optimization.md) — Why does changing one icon trigger a huge update?
9. [Asset Quality Preservation](../agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Return

One consolidated report. For each survivor include asset and consumer, original and proposed settings, measured or estimated delta with units, tradeoffs, evidence scores, generation steps, pass criteria and rollback. Record uncovered devices and tests. If nothing qualifies, state coverage and the next missing measurement.

[Worked asset study](../examples/asset-study.md) · `python3 review.py build-size`
