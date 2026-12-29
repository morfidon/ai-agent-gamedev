# What got smaller in Snake: Gridbreaker?

These are aggregate results from a private project. The pixel counts come from a manifest snapshot. Timings and texture sizes come from recorded project benchmarks. The original assets, source and raw captures stay private. You can apply the method to your own project below.

## 1. Count the pixels that actually ship in runtime images

Compare the authoring dimensions with the generated dimensions for each unique runtime path. In this snapshot 698 of 1,054 rows had both sizes. Of those, 669 shrank, 27 retained the same area and two grew. Review increases individually. Missing dimensions do not prove an exclusion.

| Comparable images | Pixels |
| --- | ---: |
| Authoring | 1,331,665,613 |
| Runtime | 379,510,393 |

The area fell by **71.5%**. This calculation cannot establish installed size, simultaneous residency, patch size or FPS. To verify shipping, inspect the exported package separately.

## 2. Measure the actual texture format

A three-page animated preview kept its 640 × 360 frames and mipmaps. On the tested GPU, changing RGBA8 to BC7 reduced texture image data from **168.75 to 42.19 MiB** per preview. Compare animated edges and page boundaries on each target. Check for unsupported format fallbacks. Loading also moved off the immediate setup path, so time to interactive controls and time to the first complete preview must be recorded separately.

## 3. Move deterministic work to the build

Prepared skin atlases reduced mean preparation time from **34.707 to 8.116 ms** across 225 samples per version. The project checked identical mip data and retained runtime generation for modded content. This measures preparation, not total launch time. In your own build, deliberately change one input to test regeneration and remove one generated asset in a disposable copy to test fallback.

## Try your own data

Save this synthetic array as `manifest.json`. Dimensions are width and height in pixels. Use one unique runtime path for each comparable entry.

```json
[
  {"runtime":"icon.png","source_size":[512,512],"runtime_size":[256,256]},
  {"runtime":"panel.png","source_size":[256,256],"runtime_size":[256,256]},
  {"runtime":"excluded.png","source_size":[128,128],"runtime_size":null}
]
```

Run `python3 examples/asset_sizes.py manifest.json` from the toolkit root. Expect two comparisons, one skipped row and a 60% reduction. The [calculator](asset_sizes.py) weights by pixel count and rejects duplicate comparable paths. It reads dimensions only. Follow with the [asset audit](../workflows/asset-optimization.md) and [quality review](../workflows/asset-quality-check.md).
