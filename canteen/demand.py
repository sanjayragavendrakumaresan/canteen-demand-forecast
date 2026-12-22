"""True demand. These multipliers ARE the assumptions the models will try to recover."""
import numpy as np
from .config import MENU

DAY_TYPE = {"regular": 1.0, "exam": .85, "event": 1.35, "pre_holiday": .7, "semester_break": .25}
WEEKDAY = {"Monday": 1.0, "Tuesday": .98, "Wednesday": 1.0, "Thursday": 1.0, "Friday": 1.05, "Saturday": .6}


def item_multiplier(item, row):
    rainy = row.rain_mm > 5
    hot = row.temp_c > 35
    m = 1.0
    if item in ("tea_coffee", "bajji_bonda") and rainy:
        m *= 1.3
    if item == "aloo_samosa" and rainy:
        m *= 1.15
    if item == "tea_coffee" and hot:
        m *= .85
    if item == "tea_coffee" and row.day_type == "exam":
        m *= 1.35
    if item == "biryani" and row.day_of_week == "Friday":
        m *= 1.4
    if item == "rice_meals" and row.day_of_week == "Friday":
        m *= .85
    return m


def simulate_demand(days, rng):
    """Return {item: array of daily demand}. Footfall is hidden on purpose."""
    footfall = rng.lognormal(0, .08, len(days))
    out = {}
    for item, (_, _, _, base) in MENU.items():
        mean = np.array([
            base * DAY_TYPE[r.day_type] * WEEKDAY[r.day_of_week] * item_multiplier(item, r)
            for r in days.itertuples()
        ]) * footfall
        # gamma-Poisson gives more spread than plain Poisson, like real sales
        out[item] = rng.poisson(rng.gamma(40, mean / 40))
    return out
