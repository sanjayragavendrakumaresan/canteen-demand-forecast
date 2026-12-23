"""Newsvendor rule: cook up to the (price - cost) / price quantile of demand."""
import numpy as np
from .censoring import UPLIFT, correct_sellouts
from .features import add_features
from .model import fit, predict


def critical_ratio(price, cost):
    return (price - cost) / price


def recommend(train_raw, rows, uplift=UPLIFT):
    """One model per item. `train_raw` must hold only days before `rows`."""
    train = correct_sellouts(train_raw, uplift)
    qty = np.zeros(len(rows))
    for item in rows["item"].unique():
        mask = (rows["item"] == item).to_numpy()
        first = rows[mask].iloc[0]
        q = critical_ratio(first.price, first.cost_per_unit)
        model = fit(train[train["item"] == item], q)
        qty[mask] = predict(model, rows[mask])
    return np.ceil(qty)
