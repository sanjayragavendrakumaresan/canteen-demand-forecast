# Results (synthetic data, average of 5 seeds)

Test period: 1 February to 31 May 2026.

| method | mae | wasted_units | missed_units | profit_rs |
|---|---|---|---|---|
| canteen habit | 28.7 | 4262 | 24459 | 776469 |
| same as last week | 32.2 | 5658 | 26510 | 736074 |
| recent average | 31.7 | 4678 | 27014 | 743772 |
| model, sell-out uplift 1.0 | 30.0 | 3936 | 26085 | 762232 |
| model, sell-out uplift 1.15 | 25.1 | 6129 | 18929 | 814199 |
| model, sell-out uplift 1.3 | 22.6 | 9748 | 12822 | 839627 |

## Reading this honestly
- The uplift of 1.3 was chosen on November to January. At 1.3 the model earns about 8% more
  than the canteen's habit, misses about half as many sales and wastes over twice as much.
- February to May is not a fully untouched test: it had been looked at before this change.
- Scoring uses true demand, which a real canteen never sees.
- Profit ignores the cost of unhappy students and any resale of leftovers.
