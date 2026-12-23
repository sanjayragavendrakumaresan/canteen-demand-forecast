"""Features available the evening before. Past sales only, never true_demand."""
import pandas as pd


def add_features(df):
    df = df.sort_values(["item", "date"]).copy()
    by_item = df.groupby("item")["sold_qty"]
    df["lag_1"] = by_item.shift(1)
    df["lag_6"] = by_item.shift(6)  # six working days is about one week
    df["mean_6"] = by_item.transform(lambda s: s.shift(1).rolling(6).mean())
    df["soldout_6"] = df.groupby("item")["sold_out"].transform(lambda s: s.shift(1).rolling(6).mean())
    return df.dropna(subset=["lag_6", "mean_6"]).reset_index(drop=True)


NUMERIC = ["month", "forecast_temp_c", "forecast_rain_mm", "lag_1", "lag_6", "mean_6", "soldout_6"]
CATEGORICAL = ["item", "day_of_week", "day_type", "festival_near"]
