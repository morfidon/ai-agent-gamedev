# Can a player unlock the drill?

Synthetic exercise for the [implementation audit](../workflows/implementation.md). The requirement is to craft and use a drill from a fresh save without debug actions. The following is the complete unlock path in this fixture.

```python
def demo(player):
    player.ore = 5
    player.unlocked = True
    craft(player)

def craft(player):
    if player.ore >= 5 and player.unlocked:
        player.ore -= 5
        player.has_drill = True

def visit_workbench(player):
    if player.has_drill:
        player.unlocked = True
```

A new player starts with both flags false, can gather ore and can visit the workbench repeatedly. Normal controls call only the last two functions. What does a successful demo prove?

<details>
<summary>Expected review</summary>

The demo proves that crafting succeeds with injected inventory and an unlock. Normal play cannot set either flag first. The workbench requires a drill, and crafting requires the unlock. This is a confirmed circular prerequisite in the complete fixture. If other unlock paths were unknown, the verdict would be unverified.

Use control is also missing from the evidence. Owning a drill does not prove that drilling works. Test an eligible workbench visit with five ore, craft once, verify the cost and attempt to mine. Repeat with four ore and confirm no charge. As a passing control, an independent workbench unlock would break the cycle.

</details>
