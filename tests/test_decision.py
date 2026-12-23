from canteen.censoring import correct_sellouts
from canteen.decision import critical_ratio
from canteen.generate import generate


def test_critical_ratio():
    assert critical_ratio(10, 4) == 0.6


def test_waste_penalty_lowers_quantile():
    assert critical_ratio(10, 4, 1.0) < critical_ratio(10, 4)


def test_only_sellout_days_are_scaled():
    df = generate()
    out = correct_sellouts(df, 1.5)
    ok = df.sold_out == 0
    assert (out.sold_qty[ok] == df.sold_qty[ok]).all()
    assert (out.sold_qty[~ok] >= df.sold_qty[~ok]).all()
