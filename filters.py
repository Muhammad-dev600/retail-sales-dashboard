import pandas as pd
import streamlit as st

def load_and_clean_data(path):
    df = pd.read_csv(path)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.drop_duplicates()
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()
            if "date" in col.lower():
                df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

def apply_filters(df):
    st.sidebar.header("Dashboard Filters")
    if st.sidebar.button("Reset filters"):
        st.rerun()

    result = df.copy()
    date_cols = [c for c in result.columns if "date" in c.lower() and pd.api.types.is_datetime64_any_dtype(result[c])]
    if date_cols and result[date_cols[0]].notna().any():
        col = date_cols[0]
        valid = result[col].dropna()
        chosen = st.sidebar.date_input("Date range", (valid.min().date(), valid.max().date()))
        if isinstance(chosen, tuple) and len(chosen) == 2:
            result = result[result[col].dt.date.between(chosen[0], chosen[1])]

    category_cols = [c for c in result.select_dtypes(include="object").columns]
    if category_cols:
        cat = st.sidebar.selectbox("Category filter column", ["None"] + category_cols)
        if cat != "None":
            vals = sorted(result[cat].dropna().unique().tolist())
            selected = st.sidebar.multiselect("Choose values", vals, default=vals)
            result = result[result[cat].isin(selected)]

    numeric_cols = result.select_dtypes(include="number").columns.tolist()
    if numeric_cols:
        num = st.sidebar.selectbox("Numerical range column", ["None"] + numeric_cols)
        if num != "None" and not result[num].dropna().empty:
            low, high = float(result[num].min()), float(result[num].max())
            if low < high:
                chosen_range = st.sidebar.slider("Value range", low, high, (low, high))
                result = result[result[num].between(*chosen_range)]

    search = st.sidebar.text_input("Search all text")
    if search:
        mask = result.astype(str).apply(lambda s: s.str.contains(search, case=False, na=False)).any(axis=1)
        result = result[mask]
    return result
