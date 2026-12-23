from canteen.generate import generate

df = generate()


def test_one_row_per_item_per_day():
    assert not df.duplicated(["date", "item"]).any()
    assert df.groupby("date").size().eq(10).all()


def test_quantities_add_up():
    assert (df.sold_qty <= df.prepared_qty).all()
    assert (df.sold_qty <= df.true_demand).all()
    assert (df.prepared_qty == df.sold_qty + df.wasted_qty).all()


def test_no_sundays():
    assert "Sunday" not in set(df.day_of_week)


def test_same_seed_same_data():
    assert generate().equals(df)
