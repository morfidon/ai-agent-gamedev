# Where does the HUD break across resolutions and languages?

Use supported viewport, scale, locale and input combinations. Compare rendered bounds and usable hit areas.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Double Scaling Hunter](../agents/28-ui-stress/double-scaling-hunter.md) — Why does one HUD element grow twice as fast?
2. [Extreme UI Scale](../agents/28-ui-stress/extreme-ui-scale.md) — Can I still reach Apply at maximum UI scale?
3. [Long Text Stress](../agents/28-ui-stress/long-text-stress.md) — Which translations push buttons off screen?
4. [Dynamic Value Overflow](../agents/28-ui-stress/dynamic-value-overflow.md) — What happens when 999 becomes 1,000?
5. [Font Fallback](../agents/28-ui-stress/font-fallback.md) — Which characters turn into squares in the shipped build?
6. [Layout Stability](../agents/28-ui-stress/layout-stability.md) — Why do buttons jump when previews load?
7. [Safe Area](../agents/28-ui-stress/safe-area.md) — Can a display cutout hide a critical control?
8. [UI State Combination](../agents/28-ui-stress/ui-state-combination.md) — Can two valid overlays hide the same prompt?
9. [Screenshot Matrix](../agents/28-ui-stress/screenshot-matrix.md) — Which screen combinations have we never checked?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py ui-stress --mode deep`
