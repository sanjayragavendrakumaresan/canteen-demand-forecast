# Results (synthetic data, average of 5 seeds)

Test period: 1 February to 31 May 2026.

| method | mae | wasted_units | missed_units | profit_rs |
|---|---|---|---|---|
| canteen habit | 28.7 | 4262 | 24459 | 776469 |
| same as last week | 32.2 | 5658 | 26510 | 736074 |
| recent average | 31.7 | 4678 | 27014 | 743772 |
| model, sell-out uplift 1.0 | 33.2 | 7498 | 25747 | 733148 |
| model, sell-out uplift 1.15 | 28.9 | 10105 | 18761 | 776909 |
| model, sell-out uplift 1.3 | 27.2 | 14249 | 12902 | 789733 |

## Reading this honestly
- At the 1.15 uplift the model earns almost the same as the canteen's habit (about 0.1% more).
  It misses fewer sales but wastes more than twice as much.
- With seed 42 it loses money against habit on most items, including biryani and rice meals.
- The 1.3 row earns about 1.7% more, but it was picked by looking at the test period,
  so it is not a fair claim.
- With no uplift the model does worse than habit: sell-outs hide demand.
- Profit ignores the cost of unhappy students and any resale of leftovers.
