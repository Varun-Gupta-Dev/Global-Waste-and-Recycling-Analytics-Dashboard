import pandas as pd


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
