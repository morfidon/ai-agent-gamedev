# Localization Layout

Can every supported player read and activate the intended action?

Follow the [review protocol](../../PROTOCOL.md). Keep the game read-only. Choose one player goal and record the revision and available evidence.

## Trace

Inspect text expansion, fallback glyphs, plural forms, bindings and focus outlines in constrained layouts.

## Verification scenario

Compare short and long translations at the smallest supported viewport and largest supported UI scale. Include a disabled control.

## Decision rule

Report exact locale, resolution and screenshot region. String length alone cannot establish clipping.

Return the strongest supported finding with evidence, impact and a pass condition. If evidence is insufficient, name the missing observation and report the scenario as unrun.
