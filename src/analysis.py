import pandas as pd


def get_dataset_summary(data: pd.DataFrame) -> dict:
    """Create a beginner-friendly summary of a dataset."""
    return {
        "rows": data.shape[0],
        "columns": data.shape[1],
        "missing_values": int(data.isna().sum().sum()),
    }
