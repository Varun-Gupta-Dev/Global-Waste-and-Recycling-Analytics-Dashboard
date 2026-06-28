# Global Waste & Recycling Analytics Dashboard

This is a sustainability-focused data analytics dashboard project built with Python and Streamlit.

The project explores municipal solid waste, recycling, disposal methods, and regional sustainability patterns using public datasets such as the World Bank What a Waste database.

## Project Goals

- Learn how sustainability datasets are structured
- Practice data loading, cleaning, and exploratory analysis
- Build interactive visualizations
- Communicate sustainability insights clearly
- Create a polished portfolio project that balances sustainability, technology, and analytics

## Planned Features

- Dataset explorer
- Data cleaning workflow
- Waste generation analysis
- Recycling and disposal comparison
- Country and region filters
- Insight and conclusion sections

## Tech Stack

- Python
- Pandas
- NumPy
- Plotly
- Streamlit

## Project Structure

```text
app/
  main.py
  pages/
  components/
data/
  raw/
  processed/
notebooks/
src/
  data_loader.py
  cleaning.py
  analysis.py
  visuals.py
reports/
PROJECT_CONTEXT.md
PROJECT_PLAN.md
requirements.txt
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app/main.py
```

## Current Status

Phase 1 project setup is complete.

Phase 2 dataset ingestion is complete using the World Bank What a Waste country-level dataset.

The dashboard now includes a dataset explorer and first visual analytics page.

Build the processed analysis dataset:

```bash
python -m src.build_processed_data
```
