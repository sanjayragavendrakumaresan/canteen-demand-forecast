# Data dictionary (synthetic)

One row per item per working day, 1 June 2025 to 31 May 2026.

| Column | Meaning | Known the day before? |
|---|---|---|
| date, day_of_week, month | When | yes |
| day_type, festival_near | College calendar | yes |
| forecast_temp_c, forecast_rain_mm | Noisy weather forecast | yes |
| item, category, price, cost_per_unit | Menu (guessed prices) | yes |
| prepared_qty | Cooked by the simulated canteen | it is the decision |
| sold_qty | min(demand, prepared) | no |
| wasted_qty, sold_out | Outcome | no |
| true_demand | Hidden demand, **for scoring only** | never |

## Assumptions
Effects of rain, heat, exams, events and Fridays are written in `canteen/demand.py`.
Campus footfall affects demand but is deliberately left out of the data.
