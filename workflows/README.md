# Choose a review

Use the linked file directly or run [review.py](../review.py) to assemble its instructions. Each entry names the inputs to bring.

- [Which assets are worth optimizing first?](asset-optimization.md)
- [Are we shipping textures larger than players can see?](texture-optimization.md)
- [Why is the release build so large?](build-size.md)
- [What is using GPU memory right now?](vram-reduction.md)
- [What could we prepare before shipping the game?](asset-prebaking.md)
- [Did we lose quality after compression?](asset-quality-check.md)
- [Does the hit land when I see it?](animation-sync.md)
- [Can an old action affect a new run?](event-lifetime.md)
- [Will my save survive a restart and an update?](save-integrity.md)
- [Why did the same seed give me a different run?](determinism.md)
- [Can I lose a reward or claim it twice?](reward-integrity.md)
- [What keeps running while the game is paused?](game-clocks.md)
- [What breaks when I use a controller or switch menus quickly?](input-edges.md)
- [Where does the HUD break across resolutions and languages?](ui-stress.md)
- [What fails offline or when switching from demo to full game?](steam-release.md)
- [What happens when a mod changes or disappears?](mod-safety.md)
- [Which bugs could slip through our current tests?](game-regressions.md)
- [What should we measure before optimizing?](performance-instrumentation.md)
- [Where else could a bug we fixed still happen?](learn-from-history.md)
- [Hitch prevention](hitch-prevention.md) — anticipate player actions and check whole-session frame spikes
- [Quick Wins](quick-wins.md) — low-risk local improvements only
- [Measured](measured.md) — experiment plans for changes with uncertain costs
- [Structural](structural.md) — architecture proposals for measured bottlenecks
- [What can players actually do?](reality.md) — Wishlist, target branch and release mode
- [Explain a rule or production chain](knowledge.md) — Question, item IDs, output target and units
- [Improve exploration with existing mechanics](exploration.md) — Target area, player goal, source cutoff and forbidden changes
- [Solve a problem under a hard constraint](alternatives.md) — Symptom, protected behavior and explicit constraints
- [Learn from other games and their updates](competitors.md) — Mechanic, comparable games, date range and target rules
- [Turn public reviews into tests](reviews.md) — Comparable app IDs, date range, language and sampling method
- [Review a session from a player perspective](playtest.md) — Goal, player profile, start state and available session evidence
- [Check builder and explorer co-op](family.md) — Separate goals, shared milestone and supported modes
- [Improve one scene without new assets](art.md) — Frame or capture route, style reference and target device
- [Plan a fair before and after comparison](comparison.md) — Two builds, comparison criteria and an independent preparer
- [Audit a generated change](implementation.md) — Original request, base revision, candidate revision and test evidence
- [Understand a repeated regression](history.md) — Feature, known-good revision if available and target revision
- [Diagnose frame time on a device](hardware.md) — Scene, device, timing trace and performance target
- [Spend memory to reduce stalls](memory.md) — Travel route, target device, approved memory limits and headroom
- [Check refresh rates and display support](platforms.md) — Supported devices, inputs and viewport matrix
- [Find a useful sound change](audio.md) — Gameplay event, clips or event code and mix context
- [Plan adaptive music](music.md) — Gameplay phases, transitions and available recordings
- [Check a game's market positioning](steam.md) — Audience, public build, comparable games and store copy
- [Turn commits into video ideas](content.md) — Revision range, intended audience and disclosure limits

## Reference workflows

- [Historical evidence and technique transfer](research.md)
- [Performance experiments and behavior checks](optimization.md)
- [Resume across commits with an external checkpoint](persistent.md)
