from canteen.features import add_features, NUMERIC, CATEGORICAL
from canteen.generate import generate


def test_no_leaking_columns():
    banned = {"true_demand", "sold_qty", "wasted_qty", "sold_out"}
    assert not banned & set(NUMERIC + CATEGORICAL)


def test_lag_uses_previous_day_only():
    out = add_features(generate())
    idli = out[out.item == "idli"].reset_index(drop=True)
    assert idli.lag_1.iloc[1] == idli.sold_qty.iloc[0]
