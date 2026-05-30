import pandas as pd


def standardize_column_names(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the data with simple, consistent column names."""
    cleaned = data.copy()
    cleaned.columns = (
        cleaned.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    return cleaned
