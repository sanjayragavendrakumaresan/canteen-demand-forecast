# Canteen Demand Forecaster

How much of each of 10 items should a college canteen cook tomorrow?

**All data is synthetic**, built from assumed patterns. Nothing here describes a real canteen.

## Run
    pip install -r requirements.txt
    python -m canteen.generate     # build the dataset
    python -m canteen.validate     # choose the sell-out uplift
    python -m canteen.run          # compare methods
    python -m canteen.by_item      # profit per item
    python -m canteen.tradeoff     # waste against missed sales
    streamlit run app.py
    python -m pytest

## How it works
1. Simulate a year of demand with calendar and weather effects.
2. Use only information known the evening before.
3. Scale up sales on sold-out days, because true demand was higher.
4. Predict the demand quantile set by each item's price and cost.

## Finding
On synthetic data, the model earns about 8% more than the canteen's simple habit and misses
about half as many sales, but wastes over twice as much food.
See [results](docs/results.md), [by item](docs/by_item.md) and [data dictionary](docs/data.md).
The [waste trade-off](docs/tradeoff.md) shows what cooking more cautiously costs.

## Next steps
- [ ] Replace guessed prices and costs in `canteen/config.py` with real ones
- [ ] Re-check the best sell-out uplift when waste has a cost
- [ ] Try a proper censored-demand method instead of a fixed uplift
- [ ] Check the result on a new, untouched period or seeds
