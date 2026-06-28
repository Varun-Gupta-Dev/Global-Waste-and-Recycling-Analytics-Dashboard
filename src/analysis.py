import pandas as pd


def get_dataset_summary(data: pd.DataFrame) -> dict:
    """Create a beginner-friendly summary of a dataset."""
    return {
        "rows": data.shape[0],
        "columns": data.shape[1],
        "missing_values": int(data.isna().sum().sum()),
    }


def get_missing_values_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Return missing-value counts and percentages for each column."""
    missing_count = data.isna().sum()
    missing_percent = (missing_count / len(data) * 100).round(2)

    summary = pd.DataFrame(
        {
            "column": missing_count.index,
            "missing_values": missing_count.values,
            "missing_percent": missing_percent.values,
        }
    )

    return summary.sort_values("missing_values", ascending=False)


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
