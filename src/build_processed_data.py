from src.cleaning import prepare_waste_analysis_data
from src.data_loader import (
    WASTE_ANALYSIS_FILE,
    load_waste_country_data,
    save_processed_data,
)


def main() -> None:
    """Build the processed analysis dataset from the raw World Bank workbook."""
    raw_data = load_waste_country_data()
    analysis_data = prepare_waste_analysis_data(raw_data)
    save_processed_data(analysis_data, WASTE_ANALYSIS_FILE)
    print(
        f"Saved {WASTE_ANALYSIS_FILE} with "
        f"{analysis_data.shape[0]} rows and {analysis_data.shape[1]} columns."
    )


if __name__ == "__main__":
    main()
