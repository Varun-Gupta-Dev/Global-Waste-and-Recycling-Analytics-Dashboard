from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
WASTE_COUNTRY_FILE = "what_a_waste_3_country_dataset_codebook.xlsx"
WASTE_COUNTRY_SHEET = "Country dataset"
WASTE_ANALYSIS_FILE = "waste_country_analysis.csv"


def load_csv(file_name: str) -> pd.DataFrame:
    """Load a CSV file from the raw data folder."""
    file_path = RAW_DATA_DIR / file_name
    return pd.read_csv(file_path)


def load_excel(file_name: str, sheet_name: str) -> pd.DataFrame:
    """Load a sheet from an Excel file in the raw data folder."""
    file_path = RAW_DATA_DIR / file_name
    return pd.read_excel(file_path, sheet_name=sheet_name)


def load_waste_country_data() -> pd.DataFrame:
    """Load the World Bank What a Waste country-level dataset."""
    return load_excel(WASTE_COUNTRY_FILE, WASTE_COUNTRY_SHEET)


def save_processed_data(data: pd.DataFrame, file_name: str) -> None:
    """Save a processed dataset as a CSV file."""
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    file_path = PROCESSED_DATA_DIR / file_name
    data.to_csv(file_path, index=False)


def load_waste_analysis_data() -> pd.DataFrame:
    """Load the processed waste analysis dataset."""
    file_path = PROCESSED_DATA_DIR / WASTE_ANALYSIS_FILE
    return pd.read_csv(file_path)
