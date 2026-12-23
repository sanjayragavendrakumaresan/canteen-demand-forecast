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
rows = data[data.date == day]
plan = rows[["item", "day_type", "forecast_rain_mm"]].assign(cook=recommend(data[data.date < day], rows).astype(int))
st.dataframe(plan, hide_index=True)
if st.checkbox("Reveal what happened"):
    st.dataframe(rows[["item", "true_demand", "prepared_qty"]].assign(model_qty=plan.cook), hide_index=True)
