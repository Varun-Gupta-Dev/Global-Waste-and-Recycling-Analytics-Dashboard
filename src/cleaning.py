import pandas as pd


ANALYSIS_COLUMNS = [
    "country_code",
    "country_name",
    "region",
    "income_group_2022",
    "gdp",
    "population_in_waste_generation_year",
    "msw_generation_year_reported",
    "msw_generation_t_y",
    "msw_generation_kg_capita_day",
    "msw_generation_projected_2022_t_year",
    "msw_generation_projected_2030_t_y",
    "composition_food_weight_msw",
    "composition_paper_cardboard_weight_msw",
    "composition_plastic_weight_msw",
    "composition_glass_weight_msw",
    "composition_metal_weight_msw",
    "treatment_open_dump_weight_msw_generated",
    "treatment_controlled_landfill_weight_msw_generated",
    "treatment_sanitary_landfill_weight_msw_generated",
    "treatment_unspecified_landfill_weight_msw_generated",
    "treatment_composting_weight_msw_generated",
    "treatment_recycling_weight_msw_generated",
    "treatment_incineration_weight_msw_generated",
    "treatment_uncollected_weight_msw_generated",
]

NUMERIC_COLUMNS = [
    "gdp",
    "population_in_waste_generation_year",
    "msw_generation_year_reported",
    "msw_generation_t_y",
    "msw_generation_kg_capita_day",
    "msw_generation_projected_2022_t_year",
    "msw_generation_projected_2030_t_y",
    "composition_food_weight_msw",
    "composition_paper_cardboard_weight_msw",
    "composition_plastic_weight_msw",
    "composition_glass_weight_msw",
    "composition_metal_weight_msw",
    "treatment_open_dump_weight_msw_generated",
    "treatment_controlled_landfill_weight_msw_generated",
    "treatment_sanitary_landfill_weight_msw_generated",
    "treatment_unspecified_landfill_weight_msw_generated",
    "treatment_composting_weight_msw_generated",
    "treatment_recycling_weight_msw_generated",
    "treatment_incineration_weight_msw_generated",
    "treatment_uncollected_weight_msw_generated",
]


def standardize_column_names(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the data with simple, consistent column names."""
    cleaned = data.copy()
    cleaned.columns = (
        cleaned.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
        .str.replace("/", "_", regex=False)
        .str.replace(r"[^a-z0-9_]+", "", regex=True)
        .str.replace(r"_+", "_", regex=True)
        .str.strip("_")
    )
    return cleaned


def prepare_waste_analysis_data(data: pd.DataFrame) -> pd.DataFrame:
    """Create a smaller, analysis-ready waste dataset."""
    cleaned = standardize_column_names(data)
    cleaned = cleaned[cleaned["country_name"] != "country_name"].copy()

    analysis_data = cleaned[ANALYSIS_COLUMNS].copy()

    for column in NUMERIC_COLUMNS:
        analysis_data[column] = pd.to_numeric(analysis_data[column], errors="coerce")

    analysis_data["landfill_rate"] = analysis_data[
        [
            "treatment_controlled_landfill_weight_msw_generated",
            "treatment_sanitary_landfill_weight_msw_generated",
            "treatment_unspecified_landfill_weight_msw_generated",
        ]
    ].sum(axis=1, min_count=1)

    analysis_data["recovery_rate"] = analysis_data[
        [
            "treatment_recycling_weight_msw_generated",
            "treatment_composting_weight_msw_generated",
        ]
    ].sum(axis=1, min_count=1)

    analysis_data["plastic_waste_share_percent"] = (
        analysis_data["composition_plastic_weight_msw"] * 100
    )
    analysis_data["recycling_rate_percent"] = (
        analysis_data["treatment_recycling_weight_msw_generated"] * 100
    )
    analysis_data["open_dump_rate_percent"] = (
        analysis_data["treatment_open_dump_weight_msw_generated"] * 100
    )
    analysis_data["landfill_rate_percent"] = analysis_data["landfill_rate"] * 100
    analysis_data["recovery_rate_percent"] = analysis_data["recovery_rate"] * 100

    return analysis_data
