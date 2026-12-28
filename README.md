![AI Agent GameDev — Read-only game review toolkit](docs/assets/banner.svg)

<p align="center">
  <a href="#individual-agents"><strong>111 agents</strong></a> &nbsp; · &nbsp;
  <a href="#choose-a-workflow"><strong>19 workflows</strong></a> &nbsp; · &nbsp;
  <a href="#player-profiles"><strong>10 player profiles</strong></a> &nbsp; · &nbsp;
  <a href="#assemble-a-brief-locally">CLI setup</a> &nbsp; · &nbsp;
  <a href="#try-it-without-a-game">Examples</a>
</p>

**Can a player unlock the drill without a debug command?** The demo shows it working. A review follows the player from finding ore to crafting the drill and mining the first rock.

Give your coding assistant access to this toolkit and your game. Pick one Markdown prompt for a focused check, or choose a workflow to combine several checks. Reviews leave the game unchanged.

## Choose one agent

**With a coding assistant** · Copy this prompt and replace the question or file as needed.

```text
Read ai-agent-gamedev/PROTOCOL.md and use only
ai-agent-gamedev/agents/implementation/demo-vs-gameplay.md.
Can a player unlock the drill without debug commands?
Trace the controls, cite the code and flag any untested steps.
```

**With Python** · Run one command from the toolkit root. Give the printed brief to your assistant with your question and target branch.

```sh
python3 review.py --agent demo-vs-gameplay
```

## Individual agents

Jump to a specialty or search this page with **Ctrl+F** or **⌘F**. Each name opens the full prompt. Copy the option under it after `python3 review.py`.

| Area | Specialties |
| :--- | :--- |
| <img src="docs/assets/design.svg" alt="" width="24" height="24" align="middle"> **Game design** | [Gameplay completeness](#gameplay-completeness) · [Game feel](#game-feel) · [Progression](#progression) · [Economy](#economy) · [Exploration](#exploration) · [Design](#design) · [Spare tokens](#spare-tokens) |
| <img src="docs/assets/player.svg" alt="" width="24" height="24" align="middle"> **Player experience** | [Interface](#interface) · [Quality of life](#quality-of-life) · [Co-op](#co-op) · [Animation](#animation) · [Visuals](#visuals) · [Audio playback](#audio-playback) · [Sound design](#sound-design) |
| <img src="docs/assets/engineering.svg" alt="" width="24" height="24" align="middle"> **Engineering** | [Performance](#performance) · [Behavior-preserving optimization](#behavior-preserving-optimization) · [Memory and residency](#memory-and-residency) · [Hardware](#hardware) · [Release QA](#release-qa) · [Implementation](#implementation) · [Commit history](#commit-history) |
| <img src="docs/assets/research.svg" alt="" width="24" height="24" align="middle"> **Research and publishing** | [Game knowledge](#game-knowledge) · [Historical research](#historical-research) · [Competitors](#competitors) · [Steam and content](#steam-and-content) |

### Game design

<img src="docs/assets/design.svg" alt="" width="24" height="24" align="middle"> &nbsp; **7 specialties** &nbsp; · &nbsp; [↑ All areas](#individual-agents)

#### Gameplay completeness

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Feature Completeness](agents/01-gameplay-completeness/feature-completeness.md)**<br>`--agent feature-completeness` | Can the player finish the task and use its result? |
| **[System Interaction](agents/01-gameplay-completeness/system-interaction.md)**<br>`--agent system-interaction` | Does a handoff preserve resources under pressure? |
| **[Interrupted Action](agents/01-gameplay-completeness/interrupted-action.md)**<br>`--agent interrupted-action` | Can an interrupted action leave stale state? |

#### Game feel

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Action Feedback](agents/02-game-feel/action-feedback.md)**<br>`--agent action-feedback` | Can players distinguish success, rejection and delay? |
| **[Anticipation](agents/02-game-feel/anticipation.md)**<br>`--agent anticipation` | Is a threat readable before the last safe response? |

#### Progression

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Core Gameplay Loop](agents/06-progression/core-gameplay-loop.md)**<br>`--agent core-gameplay-loop` | Does a reward enable another meaningful action? |
| **[Progression Bottleneck](agents/06-progression/progression-bottleneck.md)**<br>`--agent progression-bottleneck` | Can a reachable state block all paths to the next goal? |

#### Economy

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Automation Value](agents/07-economy/automation-value.md)**<br>`--agent automation-value` | When does automation repay its cost? |
| **[Recipe Balance](agents/07-economy/recipe-balance.md)**<br>`--agent recipe-balance` | Does one recipe dominate under realistic constraints? |

#### Exploration

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Curiosity and Discovery](agents/08-exploration/curiosity-and-discovery.md)**<br>`--agent curiosity-and-discovery` | Can a player notice, reach and benefit from a destination? |
| **[Player Expectation](agents/08-exploration/player-expectation.md)**<br>`--agent player-expectation` | Do similar objects teach conflicting interaction rules? |

#### Design

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Constraint Challenge](agents/design/constraint-challenge.md)**<br>`--agent constraint-challenge` | What can improve while the specified constraint stays fixed? |
| **[Implementation Plan](agents/design/implementation-plan.md)**<br>`--agent implementation-plan` | How can the selected idea be implemented and verified? |
| **[Verification Scenario](agents/design/verification-scenario.md)**<br>`--agent verification-scenario` | How can another person falsify this proposal? |

#### Spare tokens

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Forgotten Feature](spare-tokens/forgotten-feature.md)**<br>`--agent forgotten-feature` | Did later changes invalidate an older feature? |
| **[Interaction Matrix](spare-tokens/interaction-matrix.md)**<br>`--agent interaction-matrix` | Which intended pairs of systems lack evidence of a working handoff? |
| **[First Ten Minutes](spare-tokens/first-ten-minutes.md)**<br>`--agent first-ten-minutes` | How quickly can a new player make a meaningful decision? |
| **[Hundredth Time](spare-tokens/hundredth-time.md)**<br>`--agent hundredth-time` | Does the interaction stay useful with repetition? |
| **[Remove Something](spare-tokens/remove-something.md)**<br>`--agent remove-something` | Which element can be removed with the least loss? |
| **[Game Identity](spare-tokens/game-identity.md)**<br>`--agent game-identity` | Does a proposed change support a stated design goal? |

### Player experience

<img src="docs/assets/player.svg" alt="" width="24" height="24" align="middle"> &nbsp; **7 specialties** &nbsp; · &nbsp; [↑ All areas](#individual-agents)

#### Interface

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Information Redundancy](agents/04-interface/information-redundancy.md)**<br>`--agent information-redundancy` | Can a repeated message disappear without hiding a decision? |
| **[Controller Navigation](agents/04-interface/controller-navigation.md)**<br>`--agent controller-navigation` | Can a player finish and back out using only a controller? |

#### Quality of life

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Repetitive Action](agents/05-quality-of-life/repetitive-action.md)**<br>`--agent repetitive-action` | Which repeated inputs add no new decision? |
| **[Error Recovery](agents/05-quality-of-life/error-recovery.md)**<br>`--agent error-recovery` | Can players fix a mistake without losing unrelated progress? |

#### Co-op

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Cooperative Contribution](agents/10-co-op/cooperative-contribution.md)**<br>`--agent cooperative-contribution` | Can both players make progress toward a shared goal? |
| **[Join and Disconnect](agents/10-co-op/join-and-disconnect.md)**<br>`--agent join-and-disconnect` | Does reconnecting preserve ownership and shared progress? |

#### Animation

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Visual State Consistency](agents/03-animation/visual-state-consistency.md)**<br>`--agent visual-state-consistency` | Which states require different player decisions but look identical? |
| **[Missing Animation](agents/03-animation/missing-animation.md)**<br>`--agent missing-animation` | Does a gameplay event produce an unintended visual jump? |

#### Visuals

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Lighting Quality](agents/visuals/lighting-quality.md)**<br>`--agent lighting-quality` | Does lighting reveal the action? |
| **[Material Quality](agents/visuals/material-quality.md)**<br>`--agent material-quality` | Can players distinguish interactive materials? |
| **[Geometry Detail](agents/visuals/geometry-detail.md)**<br>`--agent geometry-detail` | Where would geometry detail actually show? |
| **[Environmental Density](agents/visuals/environmental-density.md)**<br>`--agent environmental-density` | Where does decoration help or hinder navigation? |
| **[Color Harmony](agents/visuals/color-harmony.md)**<br>`--agent color-harmony` | Are color roles consistent across environments? |
| **[Visual Readability](agents/visuals/visual-readability.md)**<br>`--agent visual-readability` | Can a target be picked out in motion? |
| **[Art Direction Consistency](agents/visuals/art-direction-consistency.md)**<br>`--agent art-direction-consistency` | Which asset breaks the established visual language? |
| **[Visual Performance Tradeoff](agents/visuals/visual-performance-tradeoff.md)**<br>`--agent visual-performance-tradeoff` | What does each effect cost for the visible benefit? |
| **[Visual Improvement Research](agents/visuals/visual-improvement-research.md)**<br>`--agent visual-improvement-research` | Which proven art technique fits this exact scene? |
| **[Before and After Director](agents/visuals/before-and-after-director.md)**<br>`--agent before-and-after-director` | Which shot would actually show this change? |
| **[Blind Comparison](agents/visuals/blind-comparison.md)**<br>`--agent blind-comparison` | Which anonymous variant best meets predetermined criteria? |

#### Audio playback

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Audio State](agents/09-audio/audio-state.md)**<br>`--agent audio-state` | Does sound track the current state across transitions? |
| **[Audio Repetition](agents/09-audio/audio-repetition.md)**<br>`--agent audio-repetition` | Can frequent sounds obscure higher priority cues? |

#### Sound design

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Audio Quality Review](agents/sound/audio-quality-review.md)**<br>`--agent audio-quality-review` | Does the actual recording work in the mix? |
| **[Missing Audio Opportunity](agents/sound/missing-audio-opportunity.md)**<br>`--agent missing-audio-opportunity` | Which player decision lacks an audible cue? |
| **[Sound Identity](agents/sound/sound-identity.md)**<br>`--agent sound-identity` | Do related events share a recognizable vocabulary? |
| **[Music Direction](agents/sound/music-direction.md)**<br>`--agent music-direction` | Does the score support the current activity? |
| **[Adaptive Music](agents/sound/adaptive-music.md)**<br>`--agent adaptive-music` | Do musical transitions survive rapid state changes? |
| **[Audio Generation Brief](agents/sound/audio-generation-brief.md)**<br>`--agent audio-generation-brief` | What original sound should be commissioned? |

### Engineering

<img src="docs/assets/engineering.svg" alt="" width="24" height="24" align="middle"> &nbsp; **7 specialties** &nbsp; · &nbsp; [↑ All areas](#individual-agents)

#### Performance

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Simulation Scaling](agents/11-performance/simulation-scaling.md)**<br>`--agent simulation-scaling` | Which work grows fastest as the world expands? |
| **[Frame Budget](agents/11-performance/frame-budget.md)**<br>`--agent frame-budget` | Where do long frames occur during ordinary play? |

#### Behavior-preserving optimization

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Alternative Algorithms](agents/14-behavior-preserving-optimization/alternative-algorithms.md)**<br>`--agent alternative-algorithms` | Can a different representation eliminate work without changing results? |
| **[Repeated Work](agents/14-behavior-preserving-optimization/repeated-work.md)**<br>`--agent repeated-work` | Which repeated computation can safely reuse a prior result? |
| **[Data Layout](agents/14-behavior-preserving-optimization/data-layout.md)**<br>`--agent data-layout` | Can the same update touch less unrelated data? |
| **[Work Scheduling](agents/14-behavior-preserving-optimization/work-scheduling.md)**<br>`--agent work-scheduling` | Which independent work can move off a critical frame? |
| **[Behavior Equivalence](agents/14-behavior-preserving-optimization/behavior-equivalence.md)**<br>`--agent behavior-equivalence` | What observable difference would disqualify a faster variant? |

#### Memory and residency

| Agent and CLI option | Review question |
| :--- | :--- |
| **[RAM Reuse](agents/15-memory-and-residency/ram-reuse.md)**<br>`--agent ram-reuse` | Would storing more CPU-side data avoid expensive reconstruction? |
| **[VRAM Residency](agents/15-memory-and-residency/vram-residency.md)**<br>`--agent vram-residency` | Can retaining GPU resources avoid upload stalls? |
| **[Transfer Cost](agents/15-memory-and-residency/transfer-cost.md)**<br>`--agent transfer-cost` | Would moving computation or data across CPU and GPU actually help? |
| **[Memory Budget Sweep](agents/15-memory-and-residency/memory-budget-sweep.md)**<br>`--agent memory-budget-sweep` | How much extra memory buys a useful reduction in frame spikes? |

#### Hardware

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Hardware Utilization](agents/hardware/hardware-utilization.md)**<br>`--agent hardware-utilization` | Which resource constrains this scene? |
| **[CPU vs GPU Workload](agents/hardware/cpu-vs-gpu-workload.md)**<br>`--agent cpu-vs-gpu-workload` | Where should this calculation run? |
| **[Multicore Opportunity](agents/hardware/multicore-opportunity.md)**<br>`--agent multicore-opportunity` | Can independent jobs shorten the critical path? |
| **[High Refresh Rate](agents/hardware/high-refresh-rate.md)**<br>`--agent high-refresh-rate` | Does gameplay depend on render cadence? |
| **[Low End Hardware](agents/hardware/low-end-hardware.md)**<br>`--agent low-end-hardware` | Can the minimum device sustain normal play? |
| **[Steam Deck Readiness](agents/hardware/steam-deck-readiness.md)**<br>`--agent steam-deck-readiness` | Can a handheld player complete the core loop? |
| **[Ultrawide Compatibility](agents/hardware/ultrawide-compatibility.md)**<br>`--agent ultrawide-compatibility` | Does extra width break framing or interaction? |
| **[Background Application](agents/hardware/background-application.md)**<br>`--agent background-application` | What changes when the game loses focus? |
| **[Loading Strategy](agents/hardware/loading-strategy.md)**<br>`--agent loading-strategy` | Can preparation hide work without stale state? |

#### Release QA

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Save and Load Integrity](agents/12-release-qa/save-and-load-integrity.md)**<br>`--agent save-and-load-integrity` | Does loading preserve the next valid action? |
| **[Localization Layout](agents/12-release-qa/localization-layout.md)**<br>`--agent localization-layout` | Can every supported player read and activate the intended action? |

#### Implementation

| Agent and CLI option | Review question |
| :--- | :--- |
| **[AI Implementation Auditor](agents/implementation/ai-implementation-auditor.md)**<br>`--agent ai-implementation-auditor` | Did a generated change deliver the requested experience? |
| **[Requirement Coverage](agents/implementation/requirement-coverage.md)**<br>`--agent requirement-coverage` | Which requirements are satisfied? |
| **[Fake Implementation](agents/implementation/fake-implementation.md)**<br>`--agent fake-implementation` | Does apparent success have a real effect? |
| **[Hardcoded Solution](agents/implementation/hardcoded-solution.md)**<br>`--agent hardcoded-solution` | Does the solution generalize beyond the fixture? |
| **[Demo vs Gameplay](agents/implementation/demo-vs-gameplay.md)**<br>`--agent demo-vs-gameplay` | Can normal controls reproduce the showcase? |
| **[Test Manipulation](agents/implementation/test-manipulation.md)**<br>`--agent test-manipulation` | Did the change weaken regression detection? |
| **[Scope Creep](agents/implementation/scope-creep.md)**<br>`--agent scope-creep` | Which changes are unrelated to the requested outcome? |
| **[Unrequested Behavior Change](agents/implementation/unrequested-behavior-change.md)**<br>`--agent unrequested-behavior-change` | What else changed for existing players? |
| **[Existing Solution Finder](agents/implementation/existing-solution-finder.md)**<br>`--agent existing-solution-finder` | Does the project already solve this problem? |

#### Commit history

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Forgotten TODO](agents/history/forgotten-todo.md)**<br>`--agent forgotten-todo` | Which old notes still describe reachable work? |
| **[Temporary Solution](agents/history/temporary-solution.md)**<br>`--agent temporary-solution` | Which workaround has outlived its original constraint? |
| **[Regression Hunter](agents/history/regression-hunter.md)**<br>`--agent regression-hunter` | Which previously supported behavior disappeared? |
| **[Feature Orphan](agents/history/feature-orphan.md)**<br>`--agent feature-orphan` | Which feature has no player entry point? |
| **[Repeated Fix](agents/history/repeated-fix.md)**<br>`--agent repeated-fix` | Why does the same symptom keep returning? |
| **[Reintroduced Bug](agents/history/reintroduced-bug.md)**<br>`--agent reintroduced-bug` | Has a particular fixed defect returned? |
| **[Decision Archaeology](agents/history/decision-archaeology.md)**<br>`--agent decision-archaeology` | Why was this design chosen? |
| **[Parallel Implementation](agents/history/parallel-implementation.md)**<br>`--agent parallel-implementation` | Where did two versions of one rule diverge? |

### Research and publishing

<img src="docs/assets/research.svg" alt="" width="24" height="24" align="middle"> &nbsp; **4 specialties** &nbsp; · &nbsp; [↑ All areas](#individual-agents)

#### Game knowledge

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Game Knowledge](agents/knowledge/game-knowledge.md)**<br>`--agent game-knowledge` | What rules actually apply in this build? |
| **[Living Wiki](agents/knowledge/living-wiki.md)**<br>`--agent living-wiki` | Which player instructions drifted from the current game? |
| **[Production Calculator](agents/knowledge/production-calculator.md)**<br>`--agent production-calculator` | How many machines sustain the requested output? |
| **[Game Statistics](agents/knowledge/game-statistics.md)**<br>`--agent game-statistics` | How much content can players reach? |
| **[Dependency Explorer](agents/knowledge/dependency-explorer.md)**<br>`--agent dependency-explorer` | What must happen before this unlock? |
| **[Feature Reality Check](agents/knowledge/feature-reality-check.md)**<br>`--agent feature-reality-check` | Which requested features are actually playable? |

#### Historical research

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Historical Source Scout](agents/13-historical-research/historical-source-scout.md)**<br>`--agent historical-source-scout` | Who solved this problem before the cutoff? |
| **[Shipped Game Case Study](agents/13-historical-research/shipped-game-case-study.md)**<br>`--agent shipped-game-case-study` | How did another game handle a comparable constraint? |
| **[Technique Transfer](agents/13-historical-research/technique-transfer.md)**<br>`--agent technique-transfer` | Which part of an older solution fits this exact game? |

#### Competitors

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Competitor Mechanics Research](agents/competitors/competitor-mechanics-research.md)**<br>`--agent competitor-mechanics-research` | How do comparable games solve this rule? |
| **[Competitor UX Research](agents/competitors/competitor-ux-research.md)**<br>`--agent competitor-ux-research` | How is the next action communicated? |
| **[Competitor Failure Research](agents/competitors/competitor-failure-research.md)**<br>`--agent competitor-failure-research` | Which reported problems could recur here? |
| **[Competitor Evolution](agents/competitors/competitor-evolution.md)**<br>`--agent competitor-evolution` | Why did a mechanic change over time? |
| **[Cross Genre Inspiration](agents/competitors/cross-genre-inspiration.md)**<br>`--agent cross-genre-inspiration` | Can another genre solve the same player decision? |
| **[Missing Opportunity](agents/competitors/missing-opportunity.md)**<br>`--agent missing-opportunity` | What recurring need remains underserved? |
| **[Steam Review Mining](agents/competitors/steam-review-mining.md)**<br>`--agent steam-review-mining` | What patterns recur in public Steam reviews? |

#### Steam and content

| Agent and CLI option | Review question |
| :--- | :--- |
| **[Market Niche Research](agents/market/market-niche-research.md)**<br>`--agent market-niche-research` | Which audience has a specific unmet need? |
| **[Unique Selling Point](agents/market/unique-selling-point.md)**<br>`--agent unique-selling-point` | What can this build demonstrate that matters? |
| **[Steam Tag Research](agents/market/steam-tag-research.md)**<br>`--agent steam-tag-research` | Which tags describe the actual loop? |
| **[Trailer Opportunity](agents/market/trailer-opportunity.md)**<br>`--agent trailer-opportunity` | Which moment shows the game's appeal quickly? |
| **[Screenshot Director](agents/market/screenshot-director.md)**<br>`--agent screenshot-director` | Which frames communicate distinct player goals? |
| **[Store Promise Audit](agents/market/store-promise-audit.md)**<br>`--agent store-promise-audit` | Can a buyer reproduce each advertised claim? |
| **[Demo Conversion](agents/market/demo-conversion.md)**<br>`--agent demo-conversion` | What reason does the demo give to continue? |
| **[Content Opportunity](agents/market/content-opportunity.md)**<br>`--agent content-opportunity` | Which recent change could teach a useful lesson? |
| **[Player Feedback Analysis](agents/market/player-feedback-analysis.md)**<br>`--agent player-feedback-analysis` | Which reports describe the same underlying problem? |

## Player profiles

Use a profile with a workflow, for example `python3 review.py playtest --persona explorer`.

- **[Explorer](personas/explorer.md)** — What pulls a player off the main route?
- **[Builder](personas/builder.md)** — Can a player realize and revise a design?
- **[Optimizer](personas/optimizer.md)** — Can players diagnose lost throughput?
- **[Completionist](personas/completionist.md)** — Can every promised collectible still be obtained?
- **[Casual Player](personas/casual-player.md)** — Can a short session end with visible progress?
- **[Young Player](personas/young-player.md)** — Which actions depend on reading long instructions?
- **[Returning Player](personas/returning-player.md)** — Can someone resume a save after a month away?
- **[Cooperative Family](personas/cooperative-family.md)** — Can players with different skill levels contribute together?
- **[Speedrunner](personas/speedrunner.md)** — Which legal shortcuts bypass a required dependency?
- **[Creative Player](personas/creative-player.md)** — Can unrelated systems combine into an original use?

[↑ All areas](#individual-agents)

## Choose a workflow

For a multi-step review, choose a task below. If you want the assistant to select a workflow, start with [START.md](START.md). To continue a previous audit, use [Persistent review](workflows/persistent.md).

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

[↑ All areas](#individual-agents)

## Assemble a brief locally

No installation is required to use the Markdown files. The optional helper uses Python 3.9+ and the standard library. Run it from this repository.

```sh
python3 review.py
python3 review.py --agent ram-reuse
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

[↑ All areas](#individual-agents) · Related project [AI Agents for Codebase Auditing](https://github.com/morfidon/ai-agents).
