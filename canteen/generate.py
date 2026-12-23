"""Create data/canteen_sales.csv. Run: python -m canteen.generate"""
from pathlib import Path
import numpy as np
import pandas as pd
from .calendar import build_calendar
from .config import MENU, SEED
from .demand import simulate_demand
from .weather import add_weather

OUT = Path(__file__).resolve().parents[1] / "data" / "canteen_sales.csv"


def cook_habit(true, day_types, base, rng):
    """A canteen that cooks from the last 6 similar sales, with a rough guess for unusual days."""
    adjust = {"regular": 1, "exam": .9, "event": 1.2, "pre_holiday": .8, "semester_break": .35}
    history, prepared = [], []
    for demand, kind in zip(true, day_types):
        usual = np.mean(history[-6:]) if history else base
        qty = int(round(usual * adjust[kind] * rng.normal(1.05, .08)))
        prepared.append(max(qty, 0))
        history.append(min(demand, qty) / adjust[kind])
    return np.array(prepared)


def generate(seed=SEED):
    rng = np.random.default_rng(seed)
    days = add_weather(build_calendar(), rng)
    demand = simulate_demand(days, rng)
    frames = []
    for item, (category, price, cost, base) in MENU.items():
        true = demand[item]
        prepared = cook_habit(true, days.day_type, base, rng)
        sold = np.minimum(true, prepared)
        frames.append(days.drop(columns=["temp_c", "rain_mm"]).assign(
            item=item, category=category, price=price, cost_per_unit=cost,
            prepared_qty=prepared, true_demand=true, sold_qty=sold,
            wasted_qty=prepared - sold, sold_out=(true >= prepared).astype(int)))
    return pd.concat(frames).sort_values(["date", "item"]).reset_index(drop=True)


if __name__ == "__main__":
    OUT.parent.mkdir(exist_ok=True)
    df = generate()
    df.to_csv(OUT, index=False)
    print(f"{len(df)} rows written to {OUT}")
