# Find a useful sound change

**Bring** Gameplay event, clips or event code and mix context.

Check whether silence or remixing existing sounds solves the problem first. Prepare a generation brief only for a justified gap.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Audio Quality Review](../agents/sound/audio-quality-review.md) — Does the actual recording work in the mix?
2. [Missing Audio Opportunity](../agents/sound/missing-audio-opportunity.md) — Which player decision lacks an audible cue?
3. [Sound Identity](../agents/sound/sound-identity.md) — Do related events share a recognizable vocabulary?
4. [Audio Repetition](../agents/09-audio/audio-repetition.md) — Can frequent sounds obscure higher priority cues?
5. [Audio Generation Brief](../agents/sound/audio-generation-brief.md) — What original sound should be commissioned?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py audio` from the toolkit root.
