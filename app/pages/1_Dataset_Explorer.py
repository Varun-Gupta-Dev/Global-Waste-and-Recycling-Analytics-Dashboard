import sys
from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.analysis import get_dataset_summary, get_missing_values_summary
from src.cleaning import standardize_column_names
from src.data_loader import load_waste_country_data


st.title("Dataset Explorer")

st.write(
    "This page explores the official World Bank What a Waste country-level dataset."
)


@st.cache_data
def get_data():
    raw_data = load_waste_country_data()
    cleaned_data = standardize_column_names(raw_data)
    return raw_data, cleaned_data


raw_data, cleaned_data = get_data()
summary = get_dataset_summary(cleaned_data)

st.subheader("Dataset Snapshot")

metric_1, metric_2, metric_3 = st.columns(3)
metric_1.metric("Rows", f"{summary['rows']:,}")
metric_2.metric("Columns", f"{summary['columns']:,}")
metric_3.metric("Missing Values", f"{summary['missing_values']:,}")

st.subheader("Preview")

rows_to_show = st.slider("Rows to preview", min_value=5, max_value=50, value=10)
st.dataframe(cleaned_data.head(rows_to_show), width="stretch")

st.subheader("Columns")

with st.expander("View all column names"):
    st.write(list(cleaned_data.columns))

st.subheader("Data Types")

data_types = cleaned_data.dtypes.astype(str).reset_index()
data_types.columns = ["column", "data_type"]
st.dataframe(data_types, width="stretch", hide_index=True)

st.subheader("Missing Values")

missing_summary = get_missing_values_summary(cleaned_data)
st.dataframe(missing_summary, width="stretch", hide_index=True)

st.caption(
    "Why this matters: real sustainability datasets often contain missing values, "
    "different reporting years, and mixed measurement methods. Exploring the data "
    "first helps us avoid misleading conclusions later."
)
