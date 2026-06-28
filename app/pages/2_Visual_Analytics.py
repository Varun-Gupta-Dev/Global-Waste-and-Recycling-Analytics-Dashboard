from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "waste_country_analysis.csv"

CHART_LABELS = {
    "country_name": "Country / Territory",
    "region": "Region",
    "income_group_2022": "Income group",
    "msw_generation_t_y": "Municipal solid waste generated (tonnes/year)",
    "msw_generation_kg_capita_day": "Waste generated per person (kg/person/day)",
    "recycling_rate_percent": "Recycling rate (% of municipal waste)",
    "open_dump_rate_percent": "Open dumping rate (% of municipal waste)",
}

INCOME_GROUP_LABELS = {
    "HIC": "High income",
    "UMIC": "Upper middle income",
    "LMIC": "Lower middle income",
    "LIC": "Low income",
}


def get_top_countries(
    data: pd.DataFrame,
    metric: str,
    limit: int = 10,
) -> pd.DataFrame:
    """Return countries with the highest values for a selected metric."""
    columns = ["country_name", "region", "income_group_2022", metric]
    return (
        data[columns]
        .dropna(subset=[metric])
        .sort_values(metric, ascending=False)
        .head(limit)
    )


def get_group_average(
    data: pd.DataFrame,
    group_column: str,
    metric: str,
) -> pd.DataFrame:
    """Return average metric values by region or income group."""
    return (
        data.dropna(subset=[group_column, metric])
        .groupby(group_column, as_index=False)[metric]
        .mean()
        .sort_values(metric, ascending=False)
    )


def create_bar_chart(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str,
):
    """Create a reusable Plotly bar chart."""
    return px.bar(
        data,
        x=x_column,
        y=y_column,
        title=title,
        labels=CHART_LABELS,
    )


def create_horizontal_bar_chart(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str,
):
    """Create a readable horizontal bar chart for rankings."""
    return px.bar(
        data,
        x=x_column,
        y=y_column,
        orientation="h",
        title=title,
        labels=CHART_LABELS,
    ).update_layout(yaxis={"categoryorder": "total ascending"})


st.title("Visual Analytics")

st.write(
    "This page turns the cleaned waste dataset into visual sustainability insights."
)


@st.cache_data
def get_data():
    return pd.read_csv(PROCESSED_DATA_PATH)


try:
    data = get_data()
except FileNotFoundError:
    st.error(
        "The processed analysis dataset was not found. Run "
        "`python -m src.build_processed_data` once, then restart Streamlit."
    )
    st.stop()

data["income_group_label"] = data["income_group_2022"].map(INCOME_GROUP_LABELS).fillna(
    data["income_group_2022"]
)
CHART_LABELS["income_group_label"] = "Income group"

st.sidebar.header("Filters")

regions = sorted(data["region"].dropna().unique())
income_groups = sorted(data["income_group_label"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Region",
    options=regions,
    default=regions,
)

selected_income_groups = st.sidebar.multiselect(
    "Income group",
    options=income_groups,
    default=income_groups,
)

filtered_data = data[
    data["region"].isin(selected_regions)
    & data["income_group_label"].isin(selected_income_groups)
]

st.subheader("Filtered Dataset")

metric_1, metric_2, metric_3 = st.columns(3)
metric_1.metric("Countries / Territories", f"{filtered_data.shape[0]:,}")
metric_2.metric(
    "Average waste per person",
    f"{filtered_data['msw_generation_kg_capita_day'].mean():.2f} kg/day",
)
metric_3.metric(
    "Average recycling rate",
    f"{filtered_data['recycling_rate_percent'].mean():.1f}%",
)

st.subheader("Waste Generation Leaders")

top_total_waste = get_top_countries(filtered_data, "msw_generation_t_y")
fig_total_waste = create_horizontal_bar_chart(
    top_total_waste,
    x_column="msw_generation_t_y",
    y_column="country_name",
    title="Top Countries by Total Municipal Solid Waste Generated per Year",
)
st.plotly_chart(fig_total_waste, width="stretch")

st.caption(
    "Total waste is strongly influenced by population size. A large country can "
    "generate more total waste even if each person produces a moderate amount."
)

st.subheader("Waste Per Person")

top_per_capita_waste = get_top_countries(
    filtered_data,
    "msw_generation_kg_capita_day",
)
fig_per_capita = create_horizontal_bar_chart(
    top_per_capita_waste,
    x_column="msw_generation_kg_capita_day",
    y_column="country_name",
    title="Top Countries by Daily Waste Generated Per Person",
)
st.plotly_chart(fig_per_capita, width="stretch")

st.caption(
    "Per-person waste helps compare consumption and waste habits more fairly "
    "than total waste alone."
)

st.subheader("Regional Comparison")

region_waste = get_group_average(
    filtered_data,
    group_column="region",
    metric="msw_generation_kg_capita_day",
)
fig_region_waste = create_bar_chart(
    region_waste,
    x_column="region",
    y_column="msw_generation_kg_capita_day",
    title="Average Waste Generated Per Person by Region",
)
st.plotly_chart(fig_region_waste, width="stretch")

st.subheader("Waste Treatment Comparison")

comparison_column_1, comparison_column_2 = st.columns(2)

with comparison_column_1:
    recycling_by_income = get_group_average(
        filtered_data,
        group_column="income_group_label",
        metric="recycling_rate_percent",
    )
    fig_recycling = create_bar_chart(
        recycling_by_income,
        x_column="income_group_label",
        y_column="recycling_rate_percent",
        title="Average Recycling Rate by Income Group",
    )
    st.plotly_chart(fig_recycling, width="stretch")

with comparison_column_2:
    dumping_by_income = get_group_average(
        filtered_data,
        group_column="income_group_label",
        metric="open_dump_rate_percent",
    )
    fig_dumping = create_bar_chart(
        dumping_by_income,
        x_column="income_group_label",
        y_column="open_dump_rate_percent",
        title="Average Open Dumping Rate by Income Group",
    )
    st.plotly_chart(fig_dumping, width="stretch")

st.caption(
    "Recycling and open dumping are useful sustainability indicators because "
    "they show how waste is handled after it is generated."
)
