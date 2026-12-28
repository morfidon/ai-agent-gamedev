# Practice review — three crates

Synthetic fixture. Review with [System Interaction](../agents/01-gameplay-completeness/system-interaction.md) before reading the answer.

Rule: unloading moves crates without consuming them. A train starts with three crates. A warehouse has one free slot. The receiver adds as many crates as fit and returns the number accepted.

```python
def unload(train, warehouse):
    accepted = warehouse.receive(train.cargo)
    if accepted > 0:
        train.cargo = 0
```

What happens after one attempt? What changes if the warehouse starts full? Give a counterexample and one passing control.

<details>
<summary>Expected audit result</summary>

**Bug · Major · High confidence within the fixture.** Static trace only. In `unload`, the receiver accepts one. The positive branch clears all three, leaving zero aboard and one newly stored. Two crates disappear. No recovery is shown.

With no space the receiver accepts zero and the train keeps three. With three free slots the transfer succeeds. Testing only these extremes misses the defect.

Subtract the accepted amount from cargo. For starting capacities zero through three, verify that remaining cargo plus newly stored crates equals three. Free enough space and retry. The warehouse should eventually receive exactly three crates, including after an extra retry.

This result applies to the fixture alone. A receiver that guaranteed all-or-nothing delivery would invalidate the partial-transfer premise.

</details>
