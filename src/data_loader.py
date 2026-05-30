from pathlib import Path

import pandas as pd


RAW_DATA_DIR = Path("data/raw")


def load_csv(file_name: str) -> pd.DataFrame:
    """Load a CSV file from the raw data folder."""
    file_path = RAW_DATA_DIR / file_name
    return pd.read_csv(file_path)
