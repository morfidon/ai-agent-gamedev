# Historical research for one game

Use the [review protocol](../PROTOCOL.md). Default to work published **before 1 January 2022** unless the user gives another cutoff. This is a search convention. A date alone cannot establish authorship, quality or absence of AI assistance.

## 1. Ground the question

Record the branch, revision, player action, observable problem and relevant symbols or screen. Read constraints from the game. If the project is unavailable, state that the result is general. Do not send private identifiers, source code, logs or unpublished details to a search service. Search for public terms describing the mechanism.

## 2. Search and verify

Use [Historical Source Scout](../agents/13-historical-research/historical-source-scout.md) for techniques or [Shipped Game Case Study](../agents/13-historical-research/shipped-game-case-study.md) for comparable designs. Use these as investigation steps within this workflow.

- Search developer archives, GDC talks, SIGGRAPH proceedings, Game Developer archives, technical books and original postmortems. Prefer named practitioners and reproducible descriptions.
- Try queries such as `terrain streaming incremental update SIGGRAPH before:2022-01-01` and `factory game conveyor optimization developer blog before:2022-01-01`. Adjust the date to the requested cutoff. Search filters only narrow discovery.
- Open the actual source. Verify the original publication using dated proceedings, a publisher record or an archived version of the relevant text. Check that the passage predates the cutoff. Exclude undated claims and unverified revisions from the historical evidence. Separate modern compatibility checks.
- Seek two independent sources. A mirror, translation or follow-up by the same team is related evidence. If only one source qualifies, say so. If none qualify, return the search log and gaps. Never invent links or imply a search was run offline.

## 3. Transfer and challenge

Use [Technique Transfer](../agents/13-historical-research/technique-transfer.md). Check for an existing implementation first. Cite one real target location per recommendation. Explain what fails if the old assumptions change. For UX, propose an unprompted playtest with a result that could disprove the idea. For performance, apply the [experiment gates](optimization.md).

Return the queries, cutoff, the relevant [source cards](../templates/source.md), rejected alternatives and one next experiment. Keep source claims separate from your interpretation. See the [worked example](../examples/terrain.md).
