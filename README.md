# Canteen Demand Forecaster

How much of each of 10 items should a college canteen cook tomorrow?

**All data is synthetic**, built from assumed patterns. Nothing here describes a real canteen.

## Run
    pip install -r requirements.txt
    python -m canteen.generate     # build the dataset
    python -m canteen.run          # compare methods
    python -m canteen.by_item      # profit per item
    streamlit run app.py
    python -m pytest

## How it works
1. Simulate a year of demand with calendar and weather effects.
2. Use only information known the evening before.
3. Scale up sales on sold-out days, because true demand was higher.
4. Predict the demand quantile set by each item's price and cost.

## Finding
The model only roughly matches the canteen's simple habit on profit, trading fewer
missed sales for more waste. See [results](docs/results.md), [by item](docs/by_item.md)
and [data dictionary](docs/data.md).

## Next steps
- [ ] Replace guessed prices and costs in `canteen/config.py` with real ones
- [ ] Choose the sell-out uplift on a validation period (January), by profit on estimated demand
- [ ] Try a proper censored-demand method instead of a fixed uplift
- [ ] Find why biryani and rice meals lose money against habit
