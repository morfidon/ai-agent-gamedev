# AI Agent GameDev

**What can a player actually do in this build?** A demo can unlock a drill with one call. A player needs to find the ore, reach the workbench, craft the drill and use it. These reviews follow the whole route.

Choose from **19 workflows**, **111 specialist prompts** and **10 player profiles**. Use them with a coding assistant that can read this toolkit and your game. The reviews leave the game unchanged.

## Start with one question

> Read ai-agent-gamedev/START.md. Check which features in my wishlist are playable on the current game branch. Trace normal controls, flag demo shortcuts and show the smallest test for each uncertain claim.

[Browse specialists](CATALOG.md) · [Pick a player profile](personas/README.md) · [Resume a history review](workflows/persistent.md) · [Review rules](PROTOCOL.md)

## Choose a workflow

| Question or task | CLI name |
| --- | --- |
| [What can players actually do?](workflows/reality.md) | `reality` |
| [Explain a rule or production chain](workflows/knowledge.md) | `knowledge` |
| [Improve exploration with existing mechanics](workflows/exploration.md) | `exploration` |
| [Solve a problem under a hard constraint](workflows/alternatives.md) | `alternatives` |
| [Learn from other games and their updates](workflows/competitors.md) | `competitors` |
| [Turn public reviews into tests](workflows/reviews.md) | `reviews` |
| [Review a session from a player perspective](workflows/playtest.md) | `playtest` |
| [Check builder and explorer co-op](workflows/family.md) | `family` |
| [Improve one scene without new assets](workflows/art.md) | `art` |
| [Plan a fair before and after comparison](workflows/comparison.md) | `comparison` |
| [Audit a generated change](workflows/implementation.md) | `implementation` |
| [Understand a repeated regression](workflows/history.md) | `history` |
| [Diagnose frame time on a device](workflows/hardware.md) | `hardware` |
| [Spend memory to reduce stalls](workflows/memory.md) | `memory` |
| [Check refresh rates and display support](workflows/platforms.md) | `platforms` |
| [Find a useful sound change](workflows/audio.md) | `audio` |
| [Plan adaptive music](workflows/music.md) | `music` |
| [Check a game's market positioning](workflows/steam.md) | `steam` |
| [Turn commits into video ideas](workflows/content.md) | `content` |

## Assemble a brief locally

No installation is required to use the Markdown files. The optional helper uses Python 3.9+ and the standard library. Run it from this repository.

```sh
python3 review.py
python3 review.py reality
python3 review.py playtest --persona returning-player
python3 review.py exploration --persona explorer
python3 review.py --check
```

On Windows use `py -3` in place of `python3`. Give the printed brief, your question and the target project to your assistant. Keep the toolkit accessible for referenced files. The helper assembles instructions and checks local links. Your assistant supplies reasoning, browsing and authorized testing. There is no background process.

## Try it without a game

- [Three crates and one free slot](examples/transfer.md) — a partial transfer that loses cargo.
- [Returning to a valley](examples/terrain.md) — test a cache against a deliberately stale result.
- [A drill unlocked only in the demo](examples/drill.md) — distinguish proof from missing coverage.

## Reference

[Godot review notes](engines/godot.md) · [Historical sources](workflows/research.md) · [Performance experiments](workflows/optimization.md) · [Finding template](templates/finding.md) · [Example profile](templates/profile.json)

The original numbered agent paths and [Spare Tokens](spare-tokens/) remain available. When contributing, include a case the reviewer should catch and a similar case it should leave alone. Use synthetic examples or material you have permission to share.

Related project: [AI Agents for Codebase Auditing](https://github.com/morfidon/ai-agents).
