"""Synthetic Chennai-style weather: actual values plus a noisy day-ahead forecast."""
import numpy as np

TEMP = {1: 29, 2: 31, 3: 33, 4: 35, 5: 38, 6: 37, 7: 35, 8: 35, 9: 34, 10: 32, 11: 30, 12: 29}
RAIN_PROB = {1: .08, 2: .03, 3: .02, 4: .05, 5: .08, 6: .15, 7: .22, 8: .28, 9: .30, 10: .45, 11: .55, 12: .30}


def add_weather(cal, rng):
    n = len(cal)
    temp = cal.month.map(TEMP).to_numpy() + rng.normal(0, 1.5, n)
    wet = rng.random(n) < cal.month.map(RAIN_PROB).to_numpy()
    rain = np.where(wet, rng.gamma(1.5, 10, n), 0.0)
    return cal.assign(
        temp_c=temp.round(1),
        rain_mm=rain.round(1),
        forecast_temp_c=(temp + rng.normal(0, 1, n)).round(1),
        forecast_rain_mm=np.clip(rain * rng.lognormal(0, .4, n), 0, None).round(1),
    )
