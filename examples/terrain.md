# Should returning to a valley rebuild its terrain?

This example uses a synthetic game. A player walks A → B → C → B → A, edits A and visits A again. A visible tile must always match the current world revision. Collision and simulation stay authoritative.

## Historical source card

Frank Losasso and Hugues Hoppe, [Geometry clipmaps: Terrain rendering using nested regular grids](https://hhoppe.com/proj/geomclipmap/), SIGGRAPH 2004. The authors' publication record dates the work. The abstract describes caching a moving region of terrain at several resolutions and incrementally updating it as the viewer moves.

The transferable idea is to reuse valid work across nearby viewpoints. The paper does not establish a speedup for our fixture. A height field also cannot represent every cave or overhang in a destructible volume. Keep the existing geometry and test data reuse alone. This example uses one source and lacks independent corroboration.

## Competing experiments

| Variant | Retain | Risk to measure |
| --- | --- | --- |
| Baseline | Only active data | Repeated generation and uploads |
| RAM | Inactive prepared mesh arrays | Copies, lookup cost and uploads still required |
| GPU | Inactive render buffers | Residency pressure and in-flight lifetime |
| Incremental | Only rebuild affected borders | Stale seams after neighboring edits |

In a real game include world ID, absolute tile coordinate, LOD, generator settings, tile revision and relevant neighbor revisions in the key. Drop stale results on edits and world changes. Bound capacity in bytes, release inactive entries first and preserve a safe uncached path. Do not retain active simulation nodes merely to keep their mesh.

## Run the logic check

From this toolkit's root run `python3 examples/terrain.py` with Python 3. It uses only the standard library. The fixture models equal-sized entries, including the current tile. It compares every returned value with direct generation, then deliberately omits revision from the key to check that stale output is caught.

| Entry limit | Builds | Hits | Output |
| --- | --- | --- | --- |
| 0 | 6 | 0 | Matches |
| 2 | 5 | 1 | Matches |
| 3 | 4 | 2 | Matches |

The faulty three-entry variant returns the old A at step six. These counts describe the fixture alone. To evaluate the game, profile both this return route and one-way travel using the [experiment workflow](../workflows/optimization.md). Reject stale terrain even if the frame times improve.
