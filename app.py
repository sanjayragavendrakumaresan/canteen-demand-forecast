"""Run: streamlit run app.py"""
import pandas as pd
import streamlit as st
from canteen.decision import recommend
from canteen.features import add_features
from canteen.generate import generate


@st.cache_data
def load():
    return add_features(generate())


data = load()
st.title("Canteen: how much to cook")
st.caption("Synthetic data. A demonstration, not advice for a real canteen.")
dates = sorted(data.date.unique())[-90:]
day = st.selectbox("Day to plan", dates, index=len(dates) - 1, format_func=lambda d: f"{pd.Timestamp(d):%a %d %b %Y}")
penalty = st.slider("How much do you want to avoid waste?", 0.0, 1.0, 0.0, 0.25,
                    help="Extra cost of a leftover, as a share of its cooking cost. Higher means cook less.")
rows = data[data.date == day]
plan = rows[["item", "day_type", "forecast_rain_mm"]].assign(cook=recommend(data[data.date < day], rows, waste_penalty=penalty).astype(int))
st.dataframe(plan, hide_index=True)
if st.checkbox("Reveal what happened"):
    st.dataframe(rows[["item", "true_demand", "prepared_qty"]].assign(model_qty=plan.cook), hide_index=True)
