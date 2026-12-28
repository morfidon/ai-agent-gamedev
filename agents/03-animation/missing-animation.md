# Missing Animation

Does a gameplay event produce an unintended visual jump?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Inspect clip selection, blending, attachment changes and fallback states at the transition. Compare neighboring objects.

## Verification scenario

Step through pickup, interruption and release. Track the item position and owner on adjacent frames.

## Decision rule

Check for deliberate snapping and reduced-motion settings before suggesting a blend.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
