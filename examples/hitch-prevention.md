# Hover is a hint, not permission to send

Run `python3 examples/hitch_prevention.py` from the toolkit root. This is a deterministic one-slot teaching model. It simulates completion callbacks and a send counter. It does not load real assets, run worker threads or send anything.

| Time | Input | Expected result |
| --- | --- | --- |
| 0 ms | Focus Send | No side effects |
| 50 ms | Dwell threshold reached | Request a preview ticket |
| 130 ms | Matching ticket completes | Usable until 330 ms, exclusive |
| 180 ms | Confirm | One send using prepared data |

Try separate runs with immediate confirmation, blur, a selection change, or confirmation at 330 ms. A miss takes the original path. Blur invalidates this slot. A stale completion cannot publish even when the player returns to the same selection. These example timings are arbitrary. A production implementation must additionally handle ownership across consumers, byte limits, actual release, failure and cancellation of outstanding work.

## Did the hitch move?

A synthetic 48 ms click becomes 8 ms, but cleanup jumps from 8 to 48 ms. The exercise flags cleanup as a new over-budget regression. Reject this apparent win. A three-phase example cannot estimate p99. Collect repeated full traces before claiming a real improvement.

[Open the full workflow](../workflows/hitch-prevention.md).
