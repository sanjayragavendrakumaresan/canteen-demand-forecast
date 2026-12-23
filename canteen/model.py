"""Quantile gradient boosting: the quantile says how cautious to be."""
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OrdinalEncoder
from .features import CATEGORICAL, NUMERIC


def make_model(quantile=0.5):
    encode = ColumnTransformer(
        [("cat", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), CATEGORICAL)],
        remainder="passthrough")
    return make_pipeline(encode, HistGradientBoostingRegressor(
        loss="quantile", quantile=quantile, max_iter=250, learning_rate=.04,
        min_samples_leaf=20, random_state=0))


def fit(train, quantile=0.5):
    return make_model(quantile).fit(train[CATEGORICAL + NUMERIC], train.sold_qty)


def predict(model, rows):
    return model.predict(rows[CATEGORICAL + NUMERIC]).clip(0)
