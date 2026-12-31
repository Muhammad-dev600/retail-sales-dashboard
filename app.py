import streamlit as st
import pandas as pd
from filters import load_and_clean_data, apply_filters
from charts import make_charts

st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
st.title("Retail Sales Analysis Dashboard")
st.caption("Explore retail sales data using interactive filters and visualizations.")

DATA_PATH = "data/SampleSuperstore.csv"

@st.cache_data
def get_data():
    return load_and_clean_data(DATA_PATH)

try:
    df = get_data()
except Exception as e:
    st.error("Dataset not found. Run `python download_data.py` from this project folder.")
    st.exception(e)
    st.stop()

filtered = apply_filters(df)

c1, c2, c3 = st.columns(3)
sales_col = next((c for c in filtered.columns if c.lower() == "sales"), None)
profit_col = next((c for c in filtered.columns if c.lower() == "profit"), None)
quantity_col = next((c for c in filtered.columns if c.lower() == "quantity"), None)

with c1:
    st.metric("Total Sales", f"{filtered[sales_col].sum():,.2f}" if sales_col else "N/A")
with c2:
    st.metric("Total Profit", f"{filtered[profit_col].sum():,.2f}" if profit_col else "N/A")
with c3:
    st.metric("Total Records", f"{len(filtered):,}")

st.subheader("Filtered Data")
st.dataframe(filtered, use_container_width=True)

st.subheader("Visualizations")
make_charts(filtered)
