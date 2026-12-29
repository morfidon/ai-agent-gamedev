![AI Agent GameDev — Read-only game review toolkit](docs/assets/banner.svg)

<p align="center">
  <a href="#individual-agents"><strong>305 agents</strong></a> &nbsp; · &nbsp;
  <a href="#choose-a-workflow"><strong>42 workflows</strong></a> &nbsp; · &nbsp;
  <a href="#player-profiles"><strong>10 player profiles</strong></a> &nbsp; · &nbsp;
  <a href="#assemble-a-brief-locally">CLI setup</a> &nbsp; · &nbsp;
  <a href="#try-it-without-a-game">Examples</a>
</p>

**You just added trains. Great!** Can they deliver ore directly to a furnace? What happens when the furnace is full? Can the player tell why the train stopped?

Pick a question below. Open the linked file and give it to your coding assistant along with your game project. The review leaves your game unchanged.

## Choose a workflow

### What do you want to check?

| Topic | Pick a question |
| :--- | :--- |
| **My game** | [Which features are actually playable?](workflows/reality.md) · [How many machines do I need to produce 60 items a minute?](workflows/knowledge.md) |
| **AI and code** | [Did AI implement everything I asked for?](workflows/implementation.md) · [Why does this bug keep coming back?](workflows/history.md) |
| **Assets** | [Where should I start?](workflows/asset-optimization.md) · [Are my textures too big?](workflows/texture-optimization.md) · [Can I free VRAM?](workflows/vram-reduction.md) |
| **Shipping** | [Shrink the build](workflows/build-size.md) · [Bake more before launch](workflows/asset-prebaking.md) · [Check quality after compression](workflows/asset-quality-check.md) |
| **Hitches** | [Can we start loading when I hover over a button so the click feels instant?](workflows/hitch-prevention.md) |
| **Small wins** | [Which low-risk changes would actually help my game?](workflows/quick-wins.md) |
| **Bigger changes** | [What should I benchmark?](workflows/measured.md) · [Do I need to rethink the architecture?](workflows/structural.md) |
| **Performance** | [What's holding back my FPS?](workflows/hardware.md) · [Would using more RAM or VRAM reduce stuttering?](workflows/memory.md) · [What happens at 165 Hz or on Steam Deck?](workflows/platforms.md) |
| **Research** | [How did other games solve this?](workflows/competitors.md) · [What do players dislike about similar games?](workflows/reviews.md) |
| **Players** | [What would confuse someone returning after a month?](workflows/playtest.md) · [Can one player explore while the other builds?](workflows/family.md) |
| **Sound** | [Are these sounds any good?](workflows/audio.md) · [How should the music change when combat starts?](workflows/music.md) |
| **Publishing** | [What makes my game worth buying?](workflows/steam.md) · [Which recent changes could I turn into a video?](workflows/content.md) |

### I just want the small wins

> Review the current game branch with quick-wins. Check why the code works this way before suggesting changes. Show only local, reversible improvements that preserve behavior. Give me the exact location, steps and a test for each one.

```sh
python3 review.py quick-wins
```

This prints the review instructions. Your assistant inspects the game. **Quick Wins** sets the risk limit. Add `--mode quick` for at most three results. The default keeps every qualifying result. A review can return zero. [See the decision examples](examples/performance-gate.md).

### What if…

- [We made exploration more rewarding using only existing mechanics and ideas published before 2022?](workflows/exploration.md)
- [We made the game easier to understand without adding another tutorial?](workflows/alternatives.md)
- [We improved the graphics without making new assets?](workflows/art.md)
- [We compared two screenshots without saying which one is newer?](workflows/comparison.md)

[Let the assistant pick a review](START.md) · [Continue a previous audit](workflows/persistent.md)

### Find a bug by symptom

| Individual agents | Review the whole group |
| :--- | :--- |
| [Animation timing](#animation-sync) | [Does the hit land when I see it?](workflows/animation-sync.md) |
| [Stale events](#event-lifetime) | [Can an old action affect a new run?](workflows/event-lifetime.md) |
| [Save files](#save-integrity) | [Will my save survive a restart and an update?](workflows/save-integrity.md) |
| [Seeds and replay](#determinism) | [Why did the same seed give me a different run?](workflows/determinism.md) |
| [Rewards and progress](#reward-integrity) | [Can I lose a reward or claim it twice?](workflows/reward-integrity.md) |
| [Pause and slow motion](#game-clocks) | [What keeps running while the game is paused?](workflows/game-clocks.md) |
| [Input and controllers](#input-edges) | [What breaks when I use a controller or switch menus quickly?](workflows/input-edges.md) |
| [UI stress tests](#ui-stress) | [Where does the HUD break across resolutions and languages?](workflows/ui-stress.md) |
| [Steam and releases](#steam-release) | [What fails offline or when switching from demo to full game?](workflows/steam-release.md) |
| [Mods and content](#mod-safety) | [What happens when a mod changes or disappears?](workflows/mod-safety.md) |
| [Regression tests](#game-regressions) | [Which bugs could slip through our current tests?](workflows/game-regressions.md) |
| [Profiling and benchmarks](#performance-instrumentation) | [What should we measure before optimizing?](workflows/performance-instrumentation.md) |
| [Lessons from past bugs](#learn-from-history) | [Where else could a bug we fixed still happen?](workflows/learn-from-history.md) |

## Choose one agent

To check just one thing, copy this prompt and swap in any linked agent below.

```text
Read ai-agent-gamedev/PROTOCOL.md and use only
ai-agent-gamedev/agents/implementation/demo-vs-gameplay.md.
Can I unlock the drill without using debug commands?
Show me the steps, the relevant code and anything you couldn't verify.
```

## Individual agents

Search with **Ctrl+F** or **⌘F** for a word like `inventory`, `HUD` or `FPS`. Click the agent name next to your question.

| Area | Specialties |
| :--- | :--- |
| <img src="docs/assets/design.svg" alt="" width="24" height="24" align="middle"> **Game design** | [Gameplay completeness](#gameplay-completeness) · [Game feel](#game-feel) · [Progression](#progression) · [Economy](#economy) · [Exploration](#exploration) · [Design](#design) · [Spare tokens](#spare-tokens) |
| <img src="docs/assets/player.svg" alt="" width="24" height="24" align="middle"> **Player experience** | [Interface](#interface) · [Quality of life](#quality-of-life) · [Co-op](#co-op) · [Animation](#animation) · [Visuals](#visuals) · [Audio playback](#audio-playback) · [Sound design](#sound-design) |
| **[Bugs and benchmarks](#find-a-bug-by-symptom)** | Saves, input, UI, replay, Steam, mods, profiling and past fixes |
| **[Asset optimization](#asset-optimization)** | [Textures and resolution](#textures-and-resolution) · [Animation and baking](#animation-and-baking) · [Audio assets](#audio-assets) · [Models and geometry](#models-and-geometry) · [Export and patches](#export-and-patches) · [Quality checks](#quality-checks) |
| <img src="docs/assets/engineering.svg" alt="" width="24" height="24" align="middle"> **Engineering** | [Hitch prevention](#hitch-prevention) · [Godot quick wins](#godot-quick-wins) · [Unnecessary work](#unnecessary-work) · [Performance review](#performance-review) · [Performance](#performance) · [Behavior-preserving optimization](#behavior-preserving-optimization) · [Memory and residency](#memory-and-residency) · [Hardware](#hardware) · [Release QA](#release-qa) · [Implementation](#implementation) · [Commit history](#commit-history) |
| <img src="docs/assets/research.svg" alt="" width="24" height="24" align="middle"> **Research and publishing** | [Game knowledge](#game-knowledge) · [Historical research](#historical-research) · [Competitors](#competitors) · [Steam and content](#steam-and-content) |

### Game design

[↑ All areas](#individual-agents)

#### Gameplay completeness

| Your question | Agent |
| :--- | :--- |
| I crafted a drill. Can I actually use it to mine anything? | **[Feature Completeness](agents/01-gameplay-completeness/feature-completeness.md)** |
| A train delivers 100 ore to a chest with 20 free slots. Where do the other 80 go? | **[System Interaction](agents/01-gameplay-completeness/system-interaction.md)** |
| If I cancel crafting at the last second, do I get charged twice when I retry? | **[Interrupted Action](agents/01-gameplay-completeness/interrupted-action.md)** |

#### Game feel

| Your question | Agent |
| :--- | :--- |
| Did I hit the enemy, miss, or press attack while it was on cooldown? | **[Action Feedback](agents/02-game-feel/action-feedback.md)** |
| When I see the warning, do I still have time to dodge? | **[Anticipation](agents/02-game-feel/anticipation.md)** |

#### Progression

| Your question | Agent |
| :--- | :--- |
| I unlocked a new machine. What can I do now that I couldn't do before? | **[Core Gameplay Loop](agents/06-progression/core-gameplay-loop.md)** |
| Can I spend my last piece of iron and get stuck forever? | **[Progression Bottleneck](agents/06-progression/progression-bottleneck.md)** |

#### Economy

| Your question | Agent |
| :--- | :--- |
| How long does it take for this machine to pay for itself? | **[Automation Value](agents/07-economy/automation-value.md)** |
| Why would I ever pick the slower recipe? | **[Recipe Balance](agents/07-economy/recipe-balance.md)** |

#### Exploration

| Your question | Agent |
| :--- | :--- |
| I can see the next planet. What makes me want to go there? | **[Curiosity and Discovery](agents/08-exploration/curiosity-and-discovery.md)** |
| These two doors look identical. Why can I open only one? | **[Player Expectation](agents/08-exploration/player-expectation.md)** |

#### Design

| Your question | Agent |
| :--- | :--- |
| What if we made the game more interesting using only mechanics we already have? | **[Constraint Challenge](agents/design/constraint-challenge.md)** |
| Which files would we change first, and how could we roll it back? | **[Implementation Plan](agents/design/implementation-plan.md)** |
| How can I prove the fix works and catch it if it breaks again? | **[Verification Scenario](agents/design/verification-scenario.md)** |

#### Spare tokens

| Your question | Agent |
| :--- | :--- |
| We added trains months ago. Did we ever hook them up to the new furnace? | **[Forgotten Feature](spare-tokens/forgotten-feature.md)** |
| Which machines work with belts but still can't accept deliveries by train? | **[Interaction Matrix](spare-tokens/interaction-matrix.md)** |
| What can a new player figure out in the first 10 minutes without help? | **[First Ten Minutes](spare-tokens/first-ten-minutes.md)** |
| That chest animation looks great. Do I still want to watch it for the 100th time? | **[Hundredth Time](spare-tokens/hundredth-time.md)** |
| What could I remove without taking anything useful away from the player? | **[Remove Something](spare-tokens/remove-something.md)** |
| Would adding hunger make exploration more fun or just send me home more often? | **[Game Identity](spare-tokens/game-identity.md)** |

### Player experience

[↑ All areas](#individual-agents)

#### Interface

| Your question | Agent |
| :--- | :--- |
| If the furnace is visibly empty, do I still need a “No fuel” message on the HUD? | **[Information Redundancy](agents/04-interface/information-redundancy.md)** |
| Can I open a menu, change a setting and get back to the game using only a controller? | **[Controller Navigation](agents/04-interface/controller-navigation.md)** |

#### Quality of life

| Your question | Agent |
| :--- | :--- |
| Why do I have to select the same building every time I place one? | **[Repetitive Action](agents/05-quality-of-life/repetitive-action.md)** |
| I put the conveyor belt down backwards. Can I fix it without rebuilding it? | **[Error Recovery](agents/05-quality-of-life/error-recovery.md)** |

#### Co-op

| Your question | Agent |
| :--- | :--- |
| Can I build the factory while my co-op partner explores, without either of us waiting? | **[Cooperative Contribution](agents/10-co-op/cooperative-contribution.md)** |
| If I disconnect while collecting a reward, do I lose it or get it twice? | **[Join and Disconnect](agents/10-co-op/join-and-disconnect.md)** |

#### Animation

| Your question | Agent |
| :--- | :--- |
| Can I tell whether the machine is out of power or its output is full? | **[Visual State Consistency](agents/03-animation/visual-state-consistency.md)** |
| Why does the item jump straight from the ground into my hand? | **[Missing Animation](agents/03-animation/missing-animation.md)** |

#### Visuals

| Your question | Agent |
| :--- | :--- |
| Why can't I see the path when I walk indoors from bright sunlight? | **[Lighting Quality](agents/visuals/lighting-quality.md)** |
| Why do metal and stone look almost the same in my game? | **[Material Quality](agents/visuals/material-quality.md)** |
| Would rounding those edges even show up at the distance I play from? | **[Geometry Detail](agents/visuals/geometry-detail.md)** |
| Where does the world feel empty, and where does the grass hide things I need? | **[Environmental Density](agents/visuals/environmental-density.md)** |
| Does red mean danger here, or does it also mark something I should pick up? | **[Color Harmony](agents/visuals/color-harmony.md)** |
| Can I still see the enemy when everything on screen explodes? | **[Visual Readability](agents/visuals/visual-readability.md)** |
| Why does this one building look like it belongs in a different game? | **[Art Direction Consistency](agents/visuals/art-direction-consistency.md)** |
| How much GPU time does this effect cost, and can I see the difference? | **[Visual Performance Tradeoff](agents/visuals/visual-performance-tradeoff.md)** |
| How did environment artists make simple scenes look good before the AI boom? | **[Visual Improvement Research](agents/visuals/visual-improvement-research.md)** |
| Where should I put the camera so the before and after shots show what changed? | **[Before and After Director](agents/visuals/before-and-after-director.md)** |
| Which version looks better if I don't tell you which one is newer? | **[Blind Comparison](agents/visuals/blind-comparison.md)** |

#### Audio playback

| Your question | Agent |
| :--- | :--- |
| Why can I still hear the drill after I turn it off? | **[Audio State](agents/09-audio/audio-state.md)** |
| One drill sounds fine. Can I still hear the warning when 100 are running? | **[Audio Repetition](agents/09-audio/audio-repetition.md)** |

#### Sound design

| Your question | Agent |
| :--- | :--- |
| Is that crackle in the sound file or does it only happen in the game? | **[Audio Quality Review](agents/sound/audio-quality-review.md)** |
| Which actions would be easier to understand if they made a sound? | **[Missing Audio Opportunity](agents/sound/missing-audio-opportunity.md)** |
| Can I tell a successful action from a failed one with my eyes closed? | **[Sound Identity](agents/sound/sound-identity.md)** |
| Does this music still fit after half an hour of building? | **[Music Direction](agents/sound/music-direction.md)** |
| What happens to the music if I leave combat and jump right back in? | **[Adaptive Music](agents/sound/adaptive-music.md)** |
| How would I describe the sound I need so someone could make it? | **[Audio Generation Brief](agents/sound/audio-generation-brief.md)** |

### Asset optimization

[Snake case study and manifest calculator](examples/asset-study.md) · [↑ All areas](#individual-agents)

#### Textures and resolution

| Your question | Agent |
| :--- | :--- |
| Is this 4K icon ever bigger than a thumbnail? | **[Asset Resolution Auditor](agents/20-asset-optimization/asset-resolution-auditor.md)** |
| How many pixels does this texture actually cover? | **[Screen Space Usage](agents/20-asset-optimization/screen-space-usage.md)** |
| Would separate low and high resolution assets help? | **[Resolution Variant](agents/20-asset-optimization/resolution-variant.md)** |
| Could a different GPU format free memory without visible artifacts? | **[Texture Compression](agents/20-asset-optimization/texture-compression.md)** |
| Does this opaque image need alpha? | **[Alpha Channel Auditor](agents/20-asset-optimization/alpha-channel-auditor.md)** |
| Which images need mipmaps and which never shrink? | **[Mipmap Analyzer](agents/20-asset-optimization/mipmap-analyzer.md)** |
| Do these masks need four color channels? | **[Texture Format](agents/20-asset-optimization/texture-format.md)** |
| How much empty space surrounds each sprite? | **[Transparent Padding](agents/20-asset-optimization/transparent-padding.md)** |
| Are we loading the same pixels under different names? | **[Duplicate Texture](agents/20-asset-optimization/duplicate-texture.md)** |
| Why does this sprite blur or shimmer at certain scales? | **[Texture Filtering](agents/20-asset-optimization/texture-filtering.md)** |
| Could several masks share one texture sample? | **[Texture Channel Packing](agents/20-asset-optimization/texture-channel-packing.md)** |

#### Animation and baking

| Your question | Agent |
| :--- | :--- |
| Would grouping sprites actually reduce draw calls? | **[Texture Atlas Opportunity](agents/20-asset-optimization/texture-atlas-opportunity.md)** |
| How much of this atlas is unused? | **[Atlas Packing Efficiency](agents/20-asset-optimization/atlas-packing-efficiency.md)** |
| Can a large animation sheet use smaller pages? | **[Sprite Sheet Optimization](agents/20-asset-optimization/sprite-sheet-optimization.md)** |
| Can identical frames share pixels without changing timing? | **[Duplicate Animation Frames](agents/20-asset-optimization/duplicate-animation-frames.md)** |
| Do animation frames need to be this large? | **[Animation Resolution](agents/20-asset-optimization/animation-resolution.md)** |
| Could we store fewer frames and keep the same motion? | **[Animation Frame Rate](agents/20-asset-optimization/animation-frame-rate.md)** |
| How many animation pages coexist during transitions? | **[Animation Memory Budget](agents/20-asset-optimization/animation-memory-budget.md)** |
| Why build the same sprite atlas on every launch? | **[Prebuilt Atlas](agents/20-asset-optimization/prebuilt-atlas.md)** |
| What can we calculate once before shipping? | **[Build Time vs Runtime](agents/20-asset-optimization/build-time-vs-runtime.md)** |

#### Audio assets

| Your question | Agent |
| :--- | :--- |
| Would a smaller audio file cost more CPU during playback? | **[Audio Format Optimization](agents/20-asset-optimization/audio-format-optimization.md)** |
| Does this sound need its current sample rate? | **[Audio Sample Rate](agents/20-asset-optimization/audio-sample-rate.md)** |
| Are both audio channels carrying the same sound? | **[Stereo vs Mono](agents/20-asset-optimization/stereo-vs-mono.md)** |
| Is this silence wasted or part of the animation? | **[Audio Silence Removal](agents/20-asset-optimization/audio-silence-removal.md)** |
| Do separate sound files contain the same recording? | **[Duplicate Audio](agents/20-asset-optimization/duplicate-audio.md)** |
| Which clips should stay in RAM and which should stream? | **[Audio Streaming Strategy](agents/20-asset-optimization/audio-streaming-strategy.md)** |
| Does decoding sound cause the spike during combat? | **[Audio Decode Cost](agents/20-asset-optimization/audio-decode-cost.md)** |

#### Models and geometry

| Your question | Agent |
| :--- | :--- |
| Which models have more triangles than the camera can show? | **[Mesh Complexity](agents/20-asset-optimization/mesh-complexity.md)** |
| Where could simpler models help at a distance? | **[LOD Opportunity](agents/20-asset-optimization/lod-opportunity.md)** |
| Which faces can never be seen? | **[Hidden Geometry](agents/20-asset-optimization/hidden-geometry.md)** |
| Can smaller vertex buffers preserve the shape? | **[Mesh Compression](agents/20-asset-optimization/mesh-compression.md)** |
| Do these objects really need separate geometry? | **[Duplicate Mesh](agents/20-asset-optimization/duplicate-mesh.md)** |
| Could these materials share a draw state? | **[Material Consolidation](agents/20-asset-optimization/material-consolidation.md)** |
| Which vertex data does the renderer never read? | **[Vertex Attribute](agents/20-asset-optimization/vertex-attribute.md)** |
| Is the physics shape more detailed than gameplay requires? | **[Collision Mesh Optimization](agents/20-asset-optimization/collision-mesh-optimization.md)** |
| Can repeated props share one draw without hurting culling? | **[Mesh Instancing](agents/20-asset-optimization/mesh-instancing.md)** |
| Which bones and tracks are really unused? | **[Skeleton Optimization](agents/20-asset-optimization/skeleton-optimization.md)** |
| Could distant objects use a cheaper representation? | **[Impostor Opportunity](agents/20-asset-optimization/impostor-opportunity.md)** |

#### Export and patches

| Your question | Agent |
| :--- | :--- |
| Which assets are shipped but apparently unreachable? | **[Unused Asset Hunter](agents/20-asset-optimization/unused-asset-hunter.md)** |
| What made it into the release package by accident? | **[Export Waste](agents/20-asset-optimization/export-waste.md)** |
| Are we shipping editable masters alongside runtime copies? | **[Source Asset Exclusion](agents/20-asset-optimization/source-asset-exclusion.md)** |
| Which identical files are stored twice in the build? | **[Duplicate File](agents/20-asset-optimization/duplicate-file.md)** |
| Are QA screenshots and development fixtures in the release? | **[Debug Asset](agents/20-asset-optimization/debug-asset.md)** |
| Which change made the download or installation bigger? | **[Build Size Regression](agents/20-asset-optimization/build-size-regression.md)** |
| Are we shipping duplicate images for each language? | **[Localization Asset](agents/20-asset-optimization/localization-asset.md)** |
| Why does changing one icon trigger a huge update? | **[Patch Size Optimization](agents/20-asset-optimization/patch-size-optimization.md)** |

#### Quality checks

| Your question | Agent |
| :--- | :--- |
| Did the smaller build lose anything players can see or hear? | **[Asset Quality Preservation](agents/20-asset-optimization/asset-quality-preservation.md)** |

<a id="animation-sync"></a>

### Animation timing

[Run this group](workflows/animation-sync.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Why does the explosion happen before I reach the wall? | **[Visual Logic Desynchronization](agents/21-animation-sync/visual-logic-desynchronization.md)** |
| Can a skipped frame swallow an event? | **[Animation Event Timing](agents/21-animation-sync/animation-event-timing.md)** |
| Does the sound match the exact frame of contact? | **[Impact Frame](agents/21-animation-sync/impact-frame.md)** |
| Why does a successful click feel ignored? | **[Delayed Feedback](agents/21-animation-sync/delayed-feedback.md)** |
| What happens if I dash halfway through a reload? | **[Animation Interruption](agents/21-animation-sync/animation-interruption.md)** |
| Can a character look frozen after thawing? | **[Visual State Transitions](agents/21-animation-sync/visual-state-transitions.md)** |

<a id="event-lifetime"></a>

### Stale events

[Run this group](workflows/event-lifetime.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Can damage from the last run hit me after restart? | **[Stale Callback Hunter](agents/22-event-lifetime/stale-callback-hunter.md)** |
| Which timers keep ticking after I leave? | **[Orphan Timer](agents/22-event-lifetime/orphan-timer.md)** |
| Can a finished tween overwrite a newer animation? | **[Tween Lifetime](agents/22-event-lifetime/tween-lifetime.md)** |
| Can two levels receive the same event? | **[Scene Transition Safety](agents/22-event-lifetime/scene-transition-safety.md)** |
| What if the target disappears before the end of the frame? | **[Deferred Action](agents/22-event-lifetime/deferred-action.md)** |
| Can a late result replace my current selection? | **[Async Result Ownership](agents/22-event-lifetime/async-result-ownership.md)** |
| Does a reused enemy inherit an old debuff? | **[Object Pool Reset](agents/22-event-lifetime/object-pool-reset.md)** |
| Why does reopening a menu multiply callbacks? | **[Event Subscription Lifecycle](agents/22-event-lifetime/event-subscription-lifecycle.md)** |

<a id="save-integrity"></a>

### Save files

[Run this group](workflows/save-integrity.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Why is an ability still on cooldown after restarting? | **[Save Contamination](agents/23-save-integrity/save-contamination.md)** |
| Why does my save keep growing in an empty level? | **[Save Bloat](agents/23-save-integrity/save-bloat.md)** |
| Can a balance patch leave old stats in my save? | **[Derived Data Persistence](agents/23-save-integrity/derived-data-persistence.md)** |
| Does upgrading twice grant the same item again? | **[Save Version Migration](agents/23-save-integrity/save-version-migration.md)** |
| What if the game closes halfway through saving? | **[Interrupted Save](agents/23-save-integrity/interrupted-save.md)** |
| Can a broken autosave replace my last good backup? | **[Save Recovery](agents/23-save-integrity/save-recovery.md)** |
| Why do two saves of the same state differ? | **[Save Determinism](agents/23-save-integrity/save-determinism.md)** |
| Does autosave cause the spike every minute? | **[Save Performance](agents/23-save-integrity/save-performance.md)** |
| Which old saves do we actually test? | **[Save Compatibility Matrix](agents/23-save-integrity/save-compatibility-matrix.md)** |

<a id="determinism"></a>

### Seeds and replay

[Run this group](workflows/determinism.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Did an optimization change the next loot roll? | **[RNG Consumption](agents/24-determinism/rng-consumption.md)** |
| Can more particles change my loot? | **[RNG Stream Isolation](agents/24-determinism/rng-stream-isolation.md)** |
| Is the seed enough to recreate this map? | **[Seed Reproducibility](agents/24-determinism/seed-reproducibility.md)** |
| Does loading objects in a different order change who wins? | **[Iteration Order](agents/24-determinism/iteration-order.md)** |
| When do tiny position differences affect gameplay? | **[Floating Point Drift](agents/24-determinism/floating-point-drift.md)** |
| Does rendering faster change simulation results? | **[Simulation Determinism](agents/24-determinism/simulation-determinism.md)** |
| Does reloading change what happens next? | **[Save Resume Determinism](agents/24-determinism/save-resume-determinism.md)** |
| Where do two peers first disagree? | **[Multiplayer Determinism](agents/24-determinism/multiplayer-determinism.md)** |

<a id="reward-integrity"></a>

### Rewards and progress

[Run this group](workflows/reward-integrity.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Can reconnecting pay the same reward twice? | **[Double Reward Hunter](agents/25-reward-integrity/double-reward-hunter.md)** |
| Can a full inventory eat my reward? | **[Missing Reward Hunter](agents/25-reward-integrity/missing-reward-hunter.md)** |
| Can a crash leave payment taken without the item? | **[Reward Transaction Integrity](agents/25-reward-integrity/reward-transaction-integrity.md)** |
| Does the final kill count if the level closes immediately? | **[Achievement Tracking](agents/25-reward-integrity/achievement-tracking.md)** |
| Can one action advance a quest twice? | **[Progress Counter](agents/25-reward-integrity/progress-counter.md)** |
| Do three wins today count as three different days? | **[Daily Weekly Reset](agents/25-reward-integrity/daily-weekly-reset.md)** |
| Does offline progress get credited again on restart? | **[Offline Progress](agents/25-reward-integrity/offline-progress.md)** |
| Why did the popup show more than I received? | **[Reward Presentation](agents/25-reward-integrity/reward-presentation.md)** |

<a id="game-clocks"></a>

### Pause and slow motion

[Run this group](workflows/game-clocks.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Can enemies still hurt me in the pause menu? | **[Pause Integrity](agents/26-game-clocks/pause-integrity.md)** |
| Does slow motion affect both attack and cooldown? | **[Time Scale Consistency](agents/26-game-clocks/time-scale-consistency.md)** |
| Does pausing extend a real-world deadline? | **[Real Time vs Game Time](agents/26-game-clocks/real-time-vs-game-time.md)** |
| Can a short timer skip pulses on a slow frame? | **[Timer Precision](agents/26-game-clocks/timer-precision.md)** |
| Does movement change at 30 and 144 FPS? | **[Delta Time Independence](agents/26-game-clocks/delta-time-independence.md)** |
| Does production slowly fall behind over an hour? | **[Time Accumulation](agents/26-game-clocks/time-accumulation.md)** |
| Can overlapping hits leave the game in slow motion? | **[Hit Stop Consistency](agents/26-game-clocks/hit-stop-consistency.md)** |
| Does returning from sleep advance the whole world at once? | **[Resume Spike](agents/26-game-clocks/resume-spike.md)** |

<a id="input-edges"></a>

### Input and controllers

[Run this group](workflows/input-edges.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Does closing a menu also fire my weapon? | **[Input Bleeding](agents/27-input-edges/input-bleeding.md)** |
| Why does one press move two rows? | **[Double Input](agents/27-input-edges/double-input.md)** |
| Why does Back take me to the first item? | **[Focus Restoration](agents/27-input-edges/focus-restoration.md)** |
| Why do controller hints keep flickering? | **[Input Device Switching](agents/27-input-edges/input-device-switching.md)** |
| Can an unplugged controller leave movement stuck? | **[Controller Disconnect](agents/27-input-edges/controller-disconnect.md)** |
| Does holding confirm skip the next dialog? | **[Held Input Transition](agents/27-input-edges/held-input-transition.md)** |
| Can Backspace delete something behind a text box? | **[Modal Input Isolation](agents/27-input-edges/modal-input-isolation.md)** |
| Does refresh select the wrong copy of an item? | **[Dynamic List Focus](agents/27-input-edges/dynamic-list-focus.md)** |
| Can refresh turn Subscribe into Unsubscribe under my finger? | **[Destructive Action Focus](agents/27-input-edges/destructive-action-focus.md)** |
| Can rebinding leave me unable to exit settings? | **[Input Remapping Integrity](agents/27-input-edges/input-remapping-integrity.md)** |

<a id="ui-stress"></a>

### UI stress tests

[Run this group](workflows/ui-stress.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Why does one HUD element grow twice as fast? | **[Double Scaling Hunter](agents/28-ui-stress/double-scaling-hunter.md)** |
| Can I still reach Apply at maximum UI scale? | **[Extreme UI Scale](agents/28-ui-stress/extreme-ui-scale.md)** |
| Which translations push buttons off screen? | **[Long Text Stress](agents/28-ui-stress/long-text-stress.md)** |
| What happens when 999 becomes 1,000? | **[Dynamic Value Overflow](agents/28-ui-stress/dynamic-value-overflow.md)** |
| Which characters turn into squares in the shipped build? | **[Font Fallback](agents/28-ui-stress/font-fallback.md)** |
| Why do buttons jump when previews load? | **[Layout Stability](agents/28-ui-stress/layout-stability.md)** |
| Can a display cutout hide a critical control? | **[Safe Area](agents/28-ui-stress/safe-area.md)** |
| Can two valid overlays hide the same prompt? | **[UI State Combination](agents/28-ui-stress/ui-state-combination.md)** |
| Which screen combinations have we never checked? | **[Screenshot Matrix](agents/28-ui-stress/screenshot-matrix.md)** |

<a id="steam-release"></a>

### Steam and releases

[Run this group](workflows/steam-release.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Can an older cloud save overwrite newer local progress? | **[Steam Cloud Conflict](agents/29-steam-release/steam-cloud-conflict.md)** |
| Can I start a run without Steam connectivity? | **[Offline Steam](agents/29-steam-release/offline-steam.md)** |
| Do offline unlocks sync after reconnect? | **[Steam Achievement Sync](agents/29-steam-release/steam-achievement-sync.md)** |
| Can an older upload replace my best score? | **[Leaderboard Reliability](agents/29-steam-release/leaderboard-reliability.md)** |
| Does a failed Steam startup crash the menu? | **[Steam Initialization Failure](agents/29-steam-release/steam-initialization-failure.md)** |
| Can a demo continue into locked content? | **[Demo vs Full Game](agents/29-steam-release/demo-vs-full-game.md)** |
| Will importing the demo erase my full-game slot? | **[Demo Save Transfer](agents/29-steam-release/demo-save-transfer.md)** |
| Are debug shortcuts active in the public build? | **[Release Configuration](agents/29-steam-release/release-configuration.md)** |
| What does the player see when a service is unavailable? | **[Platform Feature Fallback](agents/29-steam-release/platform-feature-fallback.md)** |
| Did the demo and full build ship different balance data? | **[Build Variant Consistency](agents/29-steam-release/build-variant-consistency.md)** |

<a id="mod-safety"></a>

### Mods and content

[Run this group](workflows/mod-safety.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Does an older mod still load after an update? | **[Mod Compatibility](agents/30-mod-safety/mod-compatibility.md)** |
| Does a missing dependency break unrelated content? | **[Mod Dependency](agents/30-mod-safety/mod-dependency.md)** |
| Who wins when two mods override the same item? | **[Mod Conflict](agents/30-mod-safety/mod-conflict.md)** |
| Will resaving without a mod destroy its items? | **[Missing Mod Recovery](agents/30-mod-safety/missing-mod-recovery.md)** |
| Can disabling one mod change another save slot? | **[Mod State Isolation](agents/30-mod-safety/mod-state-isolation.md)** |
| Can a new item silently replace an old ID? | **[Content Registry](agents/30-mod-safety/content-registry.md)** |
| Which extension makes every tick slower? | **[Mod Performance](agents/30-mod-safety/mod-performance.md)** |
| Does reloading leave duplicate recipes or listeners? | **[Hot Reload Integrity](agents/30-mod-safety/hot-reload-integrity.md)** |

<a id="game-regressions"></a>

### Regression tests

[Run this group](workflows/game-regressions.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| How do I turn this bug into a test that actually fails? | **[Regression Test Generator](agents/31-game-regressions/regression-test-generator.md)** |
| Would our current tests catch the old bug? | **[Historical Bug Replay](agents/31-game-regressions/historical-bug-replay.md)** |
| Which exact number breaks the rule? | **[Boundary Condition Generator](agents/31-game-regressions/boundary-condition-generator.md)** |
| Which features break only when used together? | **[State Combination Explorer](agents/31-game-regressions/state-combination-explorer.md)** |
| What if I click twice before the response arrives? | **[Rapid Action Stress](agents/31-game-regressions/rapid-action-stress.md)** |
| What breaks after hundreds of runs? | **[Long Session Simulation](agents/31-game-regressions/long-session-simulation.md)** |
| Which sequence of ordinary actions breaks a save? | **[Save Load Fuzzer](agents/31-game-regressions/save-load-fuzzer.md)** |
| Why does this test only fail in the full suite? | **[Test Fixture Isolation](agents/31-game-regressions/test-fixture-isolation.md)** |
| Is that screenshot difference a real UI regression? | **[Screenshot Regression](agents/31-game-regressions/screenshot-regression.md)** |
| Would this test pass even if the feature stopped working? | **[Test Coverage Illusion](agents/31-game-regressions/test-coverage-illusion.md)** |

<a id="performance-instrumentation"></a>

### Profiling and benchmarks

[Run this group](workflows/performance-instrumentation.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Where should I put the first profiler marker? | **[Profiling Opportunity](agents/32-performance-instrumentation/profiling-opportunity.md)** |
| Why does the same system cost more in some runs? | **[Missing Performance Counters](agents/32-performance-instrumentation/missing-performance-counters.md)** |
| Does the benchmark reproduce the actual slowdown? | **[Benchmark Scenario Designer](agents/32-performance-instrumentation/benchmark-scenario-designer.md)** |
| How much variation is normal on this machine? | **[Performance Baseline](agents/32-performance-instrumentation/performance-baseline.md)** |
| Is profiling itself causing the hitch? | **[Measurement Overhead](agents/32-performance-instrumentation/measurement-overhead.md)** |
| Which job actually held up the slow frame? | **[Frame Spike Attribution](agents/32-performance-instrumentation/frame-spike-attribution.md)** |
| Which change first made this scene slower? | **[Performance Regression Tracking](agents/32-performance-instrumentation/performance-regression-tracking.md)** |
| Did the faster version simply do less work? | **[Measurement Parity](agents/32-performance-instrumentation/measurement-parity.md)** |

<a id="learn-from-history"></a>

### Lessons from past bugs

[Run this group](workflows/learn-from-history.md) · [↑ All areas](#individual-agents)

| Your question | Agent |
| :--- | :--- |
| Did we fix the bug in one place and miss another? | **[Historical Bug Pattern Miner](agents/33-learn-from-history/historical-bug-pattern-miner.md)** |
| Could a bug from my last game happen here too? | **[Cross Project Lessons](agents/33-learn-from-history/cross-project-lessons.md)** |

### Engineering

[↑ All areas](#individual-agents)

#### Hitch prevention

**What if the player changes their mind?** Try the [Send button exercise](examples/hitch-prevention.md) to check early clicks, abandoned work and cleanup spikes.

| Your question | Agent |
| :--- | :--- |
| Why does the game freeze for a moment even when average FPS is high? | **[Hitch Root Cause](agents/19-hitch-prevention/hitch-root-cause.md)** |
| Why does the first explosion stutter while the next ten are smooth? | **[First Use Hitch](agents/19-hitch-prevention/first-use-hitch.md)** |
| What can we prepare before the player actually needs it? | **[Predictive Preloading](agents/19-hitch-prevention/predictive-preloading.md)** |
| Could hovering over Send or focusing it with a controller make the click smoother? | **[UI Intent Preloading](agents/19-hitch-prevention/ui-intent-preloading.md)** |
| Could we load terrain ahead of a train instead of waiting for it to arrive? | **[Predictive Movement](agents/19-hitch-prevention/predictive-movement.md)** |
| Which part of opening a panel could run on another thread? | **[Background Work Opportunity](agents/19-hitch-prevention/background-work-opportunity.md)** |
| Why does an asynchronous load still block the main thread? | **[Async Blocking Detection](agents/19-hitch-prevention/async-blocking-detection.md)** |
| Are two players loading the same asset twice? | **[Request Deduplication](agents/19-hitch-prevention/request-deduplication.md)** |
| Can a background preview delay something the player needs right now? | **[Loading Priority](agents/19-hitch-prevention/loading-priority.md)** |
| What happens if I change my mind before the preview finishes? | **[Speculative Work Cancellation](agents/19-hitch-prevention/speculative-work-cancellation.md)** |
| How long should the game keep a preview in RAM after I move away? | **[Temporary Cache and TTL](agents/19-hitch-prevention/temporary-cache-and-ttl.md)** |
| Does freeing old assets cause the next hitch? | **[Resource Lifetime](agents/19-hitch-prevention/resource-lifetime.md)** |
| Can we prepare the next action during quieter frames? | **[Idle Time Utilization](agents/19-hitch-prevention/idle-time-utilization.md)** |
| Can we split a large upload or build across frames without visible pop-in? | **[Frame Spreading](agents/19-hitch-prevention/frame-spreading.md)** |
| Does the first draw still hitch after the mesh is in RAM? | **[Shader and Pipeline Warmup](agents/19-hitch-prevention/shader-and-pipeline-warmup.md)** |
| Did we remove the hitch or just move it to hover, startup or cleanup? | **[Predictive Loading Reviewer](agents/19-hitch-prevention/predictive-loading-reviewer.md)** |

#### Godot quick wins

| Your question | Agent |
| :--- | :--- |
| Where could explicit GDScript types help in code that runs every frame? | **[Static Typing](agents/16-godot-quick-wins/static-typing.md)** |
| Would typing this array actually remove work? | **[Typed Collections](agents/16-godot-quick-wins/typed-collections.md)** |
| Can I use a type-specific math function without changing the result? | **[Specialized Math](agents/16-godot-quick-wins/specialized-math.md)** |
| Am I taking square roots just to compare distances? | **[Squared Distance](agents/16-godot-quick-wins/squared-distance.md)** |
| Am I converting the same identifier every tick? | **[StringName](agents/16-godot-quick-wins/stringname.md)** |
| Could I stop looking up the same node each frame? | **[Node Reference Cache](agents/16-godot-quick-wins/node-reference-cache.md)** |
| Which calculations really are constant across the whole run? | **[Constant Expression](agents/16-godot-quick-wins/constant-expression.md)** |
| What can I calculate once before a busy loop? | **[Loop Invariant](agents/16-godot-quick-wins/loop-invariant.md)** |
| Which temporary arrays could I avoid building every frame? | **[Temporary Allocation](agents/16-godot-quick-wins/temporary-allocation.md)** |
| Do I convert values back and forth without changing anything? | **[Redundant Conversion](agents/16-godot-quick-wins/redundant-conversion.md)** |
| Can I stop searching once I have the answer? | **[Early Exit](agents/16-godot-quick-wins/early-exit.md)** |
| Do I keep asking the engine for the same property inside one function? | **[Repeated Property Access](agents/16-godot-quick-wins/repeated-property-access.md)** |
| Does Godot already have a faster equivalent to my helper? | **[Built-in Function](agents/16-godot-quick-wins/built-in-function.md)** |
| Which nodes wake up every frame just to return? | **[Empty Processing](agents/16-godot-quick-wins/empty-processing.md)** |
| Am I building debug text even in release builds? | **[Debug Overhead](agents/16-godot-quick-wins/debug-overhead.md)** |

#### Unnecessary work

| Your question | Agent |
| :--- | :--- |
| Do we keep writing the same value to an expensive setter? | **[Unchanged Value](agents/17-unnecessary-work/unchanged-value.md)** |
| Why rebuild the power network when no cable changed? | **[Dirty Flag Opportunity](agents/17-unnecessary-work/dirty-flag-opportunity.md)** |
| Are two systems updating the same object in one tick? | **[Duplicate Update](agents/17-unnecessary-work/duplicate-update.md)** |
| Does this signal need to fire when nothing changed? | **[Redundant Signal](agents/17-unnecessary-work/redundant-signal.md)** |
| Why redraw the HUD when the displayed values stay the same? | **[Unnecessary Redraw](agents/17-unnecessary-work/unnecessary-redraw.md)** |
| What visual work continues off screen? | **[Invisible Work](agents/17-unnecessary-work/invisible-work.md)** |
| Which idle machines still perform expensive work each tick? | **[Idle Machine](agents/17-unnecessary-work/idle-machine.md)** |
| Are we checking the same trusted data twice? | **[Duplicate Validation](agents/17-unnecessary-work/duplicate-validation.md)** |
| Which expensive calculations produce a result nobody reads? | **[Unused Result](agents/17-unnecessary-work/unused-result.md)** |
| Do we keep restarting an animation or rebinding a material? | **[Redundant State Update](agents/17-unnecessary-work/redundant-state-update.md)** |

#### Performance review

| Your question | Agent |
| :--- | :--- |
| Does this engine version already optimize the work for us? | **[Engine Already Does It](agents/18-performance-review/engine-already-does-it.md)** |
| Which suggestions are worth trying in this project? | **[Performance Optimization Reviewer](agents/18-performance-review/performance-optimization-reviewer.md)** |

#### Performance

| Your question | Agent |
| :--- | :--- |
| Why does my game slow down as my factory grows? | **[Simulation Scaling](agents/11-performance/simulation-scaling.md)** |
| My average FPS looks fine. What's causing those occasional freezes? | **[Frame Budget](agents/11-performance/frame-budget.md)** |

#### Behavior-preserving optimization

| Your question | Agent |
| :--- | :--- |
| Could a different algorithm make this faster without changing how the game plays? | **[Alternative Algorithms](agents/14-behavior-preserving-optimization/alternative-algorithms.md)** |
| Why are 1,000 machines checking for power every frame if nothing changed? | **[Repeated Work](agents/14-behavior-preserving-optimization/repeated-work.md)** |
| Can we update all the machines without reading data we never use? | **[Data Layout](agents/14-behavior-preserving-optimization/data-layout.md)** |
| Can we prepare this work earlier and still show the result on the same frame? | **[Work Scheduling](agents/14-behavior-preserving-optimization/work-scheduling.md)** |
| It's faster now. Did movement, physics or production rates change? | **[Behavior Equivalence](agents/14-behavior-preserving-optimization/behavior-equivalence.md)** |

#### Memory and residency

| Your question | Agent |
| :--- | :--- |
| I've got RAM to spare. Why rebuild the terrain every time I come back? | **[RAM Reuse](agents/15-memory-and-residency/ram-reuse.md)** |
| Could keeping textures in VRAM reduce stuttering when I turn around? | **[VRAM Residency](agents/15-memory-and-residency/vram-residency.md)** |
| Are we spending more time moving data between the CPU and GPU than processing it? | **[Transfer Cost](agents/15-memory-and-residency/transfer-cost.md)** |
| How much extra memory actually helps before the gains level off? | **[Memory Budget Sweep](agents/15-memory-and-residency/memory-budget-sweep.md)** |

#### Hardware

| Your question | Agent |
| :--- | :--- |
| My CPU and GPU both look underused. What's holding back my FPS? | **[Hardware Utilization](agents/hardware/hardware-utilization.md)** |
| Would this calculation be faster on the GPU once we include the trip back? | **[CPU vs GPU Workload](agents/hardware/cpu-vs-gpu-workload.md)** |
| Can we put idle CPU cores to work without changing the order of events? | **[Multicore Opportunity](agents/hardware/multicore-opportunity.md)** |
| My game works at 60 FPS. Does it play the same at 144, 165 and 240 FPS? | **[High Refresh Rate](agents/hardware/high-refresh-rate.md)** |
| What breaks first on a PC that just meets the minimum specs? | **[Low End Hardware](agents/hardware/low-end-hardware.md)** |
| Can I launch, play, save and resume on a Steam Deck without a keyboard? | **[Steam Deck Readiness](agents/hardware/steam-deck-readiness.md)** |
| Does the HUD stay in reach on a 21:9 ultrawide monitor? | **[Ultrawide Compatibility](agents/hardware/ultrawide-compatibility.md)** |
| What happens if I Alt+Tab while dragging an item? | **[Background Application](agents/hardware/background-application.md)** |
| What can we preload so the game doesn't freeze when I enter a new area? | **[Loading Strategy](agents/hardware/loading-strategy.md)** |

#### Release QA

| Your question | Agent |
| :--- | :--- |
| If I save halfway through crafting, what happens when I load that save twice? | **[Save and Load Integrity](agents/12-release-qa/save-and-load-integrity.md)** |
| Does the translated button text still fit at the largest UI scale? | **[Localization Layout](agents/12-release-qa/localization-layout.md)** |

#### Implementation

| Your question | Agent |
| :--- | :--- |
| The AI says it's done. Can a player actually use what it built? | **[AI Implementation Auditor](agents/implementation/ai-implementation-auditor.md)** |
| Which parts of my original request did the AI skip? | **[Requirement Coverage](agents/implementation/requirement-coverage.md)** |
| The game says “Saved”. Is my progress still there after I restart? | **[Fake Implementation](agents/implementation/fake-implementation.md)** |
| Does the fix work on other maps or only on the seed used in the demo? | **[Hardcoded Solution](agents/implementation/hardcoded-solution.md)** |
| Can I unlock the drill myself without the demo giving it to me? | **[Demo vs Gameplay](agents/implementation/demo-vs-gameplay.md)** |
| Did the AI fix the bug or just make the test easier to pass? | **[Test Manipulation](agents/implementation/test-manipulation.md)** |
| Which changes in this diff have nothing to do with my request? | **[Scope Creep](agents/implementation/scope-creep.md)** |
| I asked for faster loading. Did anything else change for players? | **[Unrequested Behavior Change](agents/implementation/unrequested-behavior-change.md)** |
| Do we already have code that does this somewhere else? | **[Existing Solution Finder](agents/implementation/existing-solution-finder.md)** |

#### Commit history

| Your question | Agent |
| :--- | :--- |
| Which old TODOs still describe real problems? | **[Forgotten TODO](agents/history/forgotten-todo.md)** |
| We called this a temporary fix. Do we still need it? | **[Temporary Solution](agents/history/temporary-solution.md)** |
| What used to work before the refactor and no longer does? | **[Regression Hunter](agents/history/regression-hunter.md)** |
| The feature exists in the code. Can a player still get to it? | **[Feature Orphan](agents/history/feature-orphan.md)** |
| Why do we keep fixing the same problem in different places? | **[Repeated Fix](agents/history/repeated-fix.md)** |
| Didn't we fix this exact bug a few months ago? | **[Reintroduced Bug](agents/history/reintroduced-bug.md)** |
| Why did we write it this way? Did we try my idea before? | **[Decision Archaeology](agents/history/decision-archaeology.md)** |
| Why does the building preview show a different cost from what I actually pay? | **[Parallel Implementation](agents/history/parallel-implementation.md)** |

### Research and publishing

[↑ All areas](#individual-agents)

#### Game knowledge

| Your question | Agent |
| :--- | :--- |
| How many items fit in one inventory stack, and is the limit different inside a machine? | **[Game Knowledge](agents/knowledge/game-knowledge.md)** |
| Which instructions in our wiki no longer work? | **[Living Wiki](agents/knowledge/living-wiki.md)** |
| How many generators do I need to power this production line? | **[Production Calculator](agents/knowledge/production-calculator.md)** |
| How many buildings can players actually unlock in this version? | **[Game Statistics](agents/knowledge/game-statistics.md)** |
| What do I need to unlock before I can build a spaceship? | **[Dependency Explorer](agents/knowledge/dependency-explorer.md)** |
| Which ideas on my list are playable, half-finished or missing? | **[Feature Reality Check](agents/knowledge/feature-reality-check.md)** |

#### Historical research

| Your question | Agent |
| :--- | :--- |
| How did developers solve this before the AI boom? Find original sources from before 2022. | **[Historical Source Scout](agents/13-historical-research/historical-source-scout.md)** |
| How did a game that actually shipped handle this problem? | **[Shipped Game Case Study](agents/13-historical-research/shipped-game-case-study.md)** |
| Would that old technique work with our engine and the way our game works? | **[Technique Transfer](agents/13-historical-research/technique-transfer.md)** |

#### Competitors

| Your question | Agent |
| :--- | :--- |
| How do other factory games get power from a solar panel to a machine? | **[Competitor Mechanics Research](agents/competitors/competitor-mechanics-research.md)** |
| How do similar games show a blocked conveyor without adding a pop-up? | **[Competitor UX Research](agents/competitors/competitor-ux-research.md)** |
| What mistakes did other games make that we might be repeating? | **[Competitor Failure Research](agents/competitors/competitor-failure-research.md)** |
| Why did the developers change this mechanic after launch? | **[Competitor Evolution](agents/competitors/competitor-evolution.md)** |
| What could a factory game learn from a puzzle game? | **[Cross Genre Inspiration](agents/competitors/cross-genre-inspiration.md)** |
| What do players keep asking for that similar games still don't offer? | **[Missing Opportunity](agents/competitors/missing-opportunity.md)** |
| What do players complain about even in positive Steam reviews? | **[Steam Review Mining](agents/competitors/steam-review-mining.md)** |

#### Steam and content

| Your question | Agent |
| :--- | :--- |
| Who would pick our game over the ones they already play? | **[Market Niche Research](agents/market/market-niche-research.md)** |
| What's one thing I can show that makes our game stand out? | **[Unique Selling Point](agents/market/unique-selling-point.md)** |
| Which Steam tags fit what players spend most of their time doing? | **[Steam Tag Research](agents/market/steam-tag-research.md)** |
| Which moment would make someone want to keep watching the trailer? | **[Trailer Opportunity](agents/market/trailer-opportunity.md)** |
| Which screenshots show different reasons to play? | **[Screenshot Director](agents/market/screenshot-director.md)** |
| Can players do everything we promise on our Steam page? | **[Store Promise Audit](agents/market/store-promise-audit.md)** |
| When the demo ends, what would make me want to keep playing? | **[Demo Conversion](agents/market/demo-conversion.md)** |
| Which of our last 50 commits could make a good YouTube video? | **[Content Opportunity](agents/market/content-opportunity.md)** |
| Are these players describing five different bugs or the same one? | **[Player Feedback Analysis](agents/market/player-feedback-analysis.md)** |

## Player profiles

Choose a perspective for a playtest. Use it to plan questions for real players.

- **[Explorer](personas/explorer.md)** — What's over that hill, and why should I go there?
- **[Builder](personas/builder.md)** — Can I move a wall without tearing down the whole house?
- **[Optimizer](personas/optimizer.md)** — How do I find the one machine slowing down my factory?
- **[Completionist](personas/completionist.md)** — Did I miss something I can never go back for?
- **[Casual Player](personas/casual-player.md)** — Can I get something done in 15 minutes?
- **[Young Player](personas/young-player.md)** — Can I figure out what to do without reading a wall of text?
- **[Returning Player](personas/returning-player.md)** — I haven't played in a month. What was I working on?
- **[Cooperative Family](personas/cooperative-family.md)** — Can my kid explore while I build and still help us reach the next planet?
- **[Speedrunner](personas/speedrunner.md)** — Can I skip this step and still finish the game?
- **[Creative Player](personas/creative-player.md)** — Can I use a conveyor belt to build something the tutorial never showed me?

[↑ All areas](#individual-agents)

## What will I get back?

A ranked list of findings with exact evidence, numbered steps to investigate or fix each problem, regression risks and a test that can prove the fix wrong. A factual question gets a direct answer. If evidence is missing, the reviewer explains what to check next.

**How sure are we about the bug? How sure are we about the fix?** A complete trace can establish that a transfer loses cargo while the proposed fix remains untested. The two percentages count [evidence checks](PROTOCOL.md#confidence-scoring), not statistical odds. See a [worked report](examples/scored-review.md).

| Mode | What to expect |
| --- | --- |
| Quick | Up to three findings from the highest-risk slice |
| Standard (default) | Every supported finding in the agreed scope |
| Deep | Standard plus history, dependencies, alternatives and a coverage ledger |

Name the mode in your prompt or append `--mode deep` or `--mode quick` to an agent or workflow command.

## Assemble a brief locally

**Optional.** You can use every Markdown file directly. If you prefer a single block of instructions, run this from the toolkit root with Python 3.9+.

```sh
python3 review.py --agent audio-quality-review
```

This prints the [shared rules](PROTOCOL.md) and the audio review prompt. Give the brief and a recording to your assistant. The script itself doesn't analyze audio.

Use the linked filename without `.md` as the ID. For a workflow, omit the agent flag. On Windows, replace `python3` with `py -3`.

```sh
python3 review.py
python3 review.py playtest --persona returning-player --mode deep
python3 review.py --check
```

## Try it without a game

- [Three crates and one free slot](examples/transfer.md) — a partial transfer that loses cargo.
- [Returning to a valley](examples/terrain.md) — test a cache against a deliberately stale result.
- [A drill unlocked only in the demo](examples/drill.md) — distinguish proof from missing coverage.

## Reference

[Godot review notes](engines/godot.md) · [Historical sources](workflows/research.md) · [Performance experiments](workflows/optimization.md) · [Finding template](templates/finding.md) · [Example profile](templates/profile.json)

The original numbered agent paths and [Spare Tokens](spare-tokens/) remain available. When contributing, include a case the reviewer should catch and a similar case it should leave alone. Use synthetic examples or material you have permission to share.

[↑ All areas](#individual-agents) · Related project [AI Agents for Codebase Auditing](https://github.com/morfidon/ai-agents).
