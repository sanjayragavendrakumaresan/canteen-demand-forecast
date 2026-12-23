"""Time-based split and scoring."""
import numpy as np
import pandas as pd

TEST_START = "2026-02-01"


def split(df):
    cut = pd.Timestamp(TEST_START)
    return df[df.date < cut], df[df.date >= cut]


def score(test, qty):
    """Score cooking `qty` against hidden true demand."""
    qty = np.clip(np.round(qty), 0, None)
    demand = test.true_demand.to_numpy()
    sold = np.minimum(qty, demand)
    profit = sold * test.price.to_numpy() - qty * test.cost_per_unit.to_numpy()
    return {
        "mae": float(np.abs(qty - demand).mean()),
        "wasted_units": int((qty - sold).sum()),
        "missed_units": int((demand - sold).sum()),
        "profit_rs": int(profit.sum()),
    }
