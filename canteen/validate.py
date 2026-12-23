"""Choose the sell-out uplift on Nov 2025 to Jan 2026. Run: python -m canteen.validate

Scoring uses true demand, which only exists because the data is synthetic.
"""
import numpy as np
from .decision import recommend
from .evaluate import score
from .features import add_features
from .generate import generate

if __name__ == "__main__":
    profit = {}
    for seed in range(40, 45):
        data = add_features(generate(seed))
        train = data[data.date < "2025-11-01"]
        val = data[(data.date >= "2025-11-01") & (data.date < "2026-02-01")]
        profit.setdefault("canteen habit", []).append(score(val, val.prepared_qty)["profit_rs"])
        for up in (1.0, 1.15, 1.3, 1.5):
            profit.setdefault(f"uplift {up}", []).append(score(val, recommend(train, val, up))["profit_rs"])
    for name, values in profit.items():
        print(f"{name:15s} {np.mean(values):.0f}")
