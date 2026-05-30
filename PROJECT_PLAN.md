# Project Plan

## Recommended MVP Direction

Build a Streamlit dashboard focused on municipal solid waste generation, recycling, disposal, and regional comparison.

Recommended working title:

**Global Waste & Recycling Analytics Dashboard**

This title is clearer and more resume-friendly than the broader working title because it tells recruiters exactly what the project analyzes.

## Dataset Options

### Option 1: World Bank - What a Waste 3.0

Recommended as the primary dataset.

Source:

- https://www.worldbank.org/what-a-waste
- https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database

Why it fits:

- Covers municipal solid waste across countries and cities
- Includes waste generation, composition, collection, treatment, disposal, and plastic waste indicators
- Strong sustainability relevance
- Good for country comparisons, regional analysis, and insight storytelling
- Professional and credible source

Best project angle:

Analyze how waste generation and waste treatment patterns differ across countries, income groups, and regions.

### Option 2: Our World in Data - Plastic Pollution

Useful as a focused secondary dataset later.

Source:

- https://ourworldindata.org/plastic-pollution

Why it fits:

- Beginner-friendly data access
- Strong storytelling potential around plastic pollution
- Good for trend charts and global comparisons

Best project angle:

Analyze plastic pollution patterns, plastic waste mismanagement, and ocean leakage risk.

### Option 3: Eurostat - Municipal Waste by Waste Management Operations

Good future expansion dataset.

Source:

- https://ec.europa.eu/eurostat/cache/metadata/en/env_wasmun_esms.htm

Why it fits:

- Strong time-series data for European countries
- Useful for recycling, composting, landfill, and incineration comparisons
- More structured but slightly more complex for a beginner-to-intermediate project

Best project angle:

Analyze how European countries changed their municipal waste treatment strategies over time.

## Final Scope for Version 1

Use one primary dataset first: **World Bank What a Waste 3.0**.

Version 1 should answer:

- Which countries or regions generate the most municipal solid waste?
- How does waste generation vary per person?
- Which regions rely more on recycling, composting, landfill, incineration, or open dumping?
- Are higher-income countries better at waste treatment, or do they simply generate more waste?
- What sustainability insights can be communicated from the data?

Version 1 should not include:

- Machine learning
- User accounts
- Live APIs
- Complex prediction models
- Heavy carbon accounting
- Deployment complexity

## Proposed Folder Structure

```text
Sustainability Analytics Dashboard/
├── app/
│   ├── main.py
│   ├── pages/
│   │   ├── 1_Dataset_Explorer.py
│   │   ├── 2_Visual_Analytics.py
│   │   └── 3_Insights.py
│   └── components/
│       └── layout.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── 01_initial_exploration.ipynb
├── src/
│   ├── data_loader.py
│   ├── cleaning.py
│   ├── analysis.py
│   └── visuals.py
├── reports/
│   └── insights_summary.md
├── PROJECT_CONTEXT.md
├── PROJECT_PLAN.md
├── README.md
└── requirements.txt
```

## MVP Roadmap

### Phase 1: Project Setup

- Create folder structure
- Add README
- Add requirements file
- Set up Streamlit entry point

Learning goal:

Understand how a clean analytics project is organized.

### Phase 2: Dataset Selection and Ingestion

- Download or add the selected dataset
- Understand columns and metadata
- Load data using Pandas
- Create a small dataset explorer

Learning goal:

Learn how real sustainability datasets are structured and why metadata matters.

### Phase 3: Cleaning and Preprocessing

- Standardize column names
- Handle missing values
- Convert numeric columns
- Create derived metrics if needed

Learning goal:

Learn how raw public datasets become analysis-ready data.

### Phase 4: Exploratory Analysis

- Summary statistics
- Country and region comparisons
- Per-capita waste analysis
- Treatment method comparisons

Learning goal:

Move from raw numbers to meaningful sustainability questions.

### Phase 5: Visual Dashboard

- Build Streamlit pages
- Add charts with Plotly
- Add filters for country, region, and income group
- Add clear insight text near charts

Learning goal:

Learn how to turn analysis into a user-friendly story.

### Phase 6: Final Polish

- Improve layout
- Add project explanation
- Add limitations section
- Add GitHub-ready documentation

Learning goal:

Make the project portfolio-ready.

## Recommended First Build Step

Start with Phase 1:

- Create folders
- Add `README.md`
- Add `requirements.txt`
- Add a minimal Streamlit app shell

After that, move into dataset download and exploration.
