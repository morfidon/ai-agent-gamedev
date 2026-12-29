# Plan adaptive music

**Bring** Gameplay phases, transitions and available recordings.

Return a cue sheet and a rapid state transition test, distinguishing desired sound from observed playback.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Music Direction](../agents/sound/music-direction.md) — Does the score support the current activity?
2. [Adaptive Music](../agents/sound/adaptive-music.md) — Do musical transitions survive rapid state changes?
3. [Audio State](../agents/09-audio/audio-state.md) — Does sound track the current state across transitions?
4. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py music` from the toolkit root.
