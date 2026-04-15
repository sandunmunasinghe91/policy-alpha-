# Policy Opportunity Dashboard

A big-data pipeline and Streamlit dashboard that analyzes policy-driven business and real-estate opportunities from U.S. government data (Federal Register + Congress bills).

## Project Structure

```
.
├── app.py                     # Streamlit dashboard entry point
├── requirements.txt
├── setup.py
├── .env                       # API keys (not committed)
├── data/
│   ├── raw_data/              # Raw ingested data
│   └── processed/             # Cleaned, scored, merged outputs
├── src/
│   ├── ingestion/             # Federal Register + Congress API clients
│   │   ├── federal_registry.py
│   │   └── congress_bills.py
│   ├── processing/            # Cleaning, tagging, scoring
│   │   ├── federal_registry_processor.py
│   │   ├── congress_bills_processor.py
│   │   ├── feature_engineering.py
│   │   ├── geography.py
│   │   ├── tagging.py
│   │   └── scoring.py
│   ├── data/
│   │   └── merge_sources.py   # Combines sources into top_opportunities.csv
│   ├── utils/
│   ├── logger.py
│   └── exception.py
├── notebooks/
├── models/
├── tests/
└── logs/
```

## Setup

1. Create and activate a virtual environment (one is already present at `venv/`):

   ```bash
   source venv/bin/activate
   ```

   Or create fresh:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure API keys in `.env` (required for ingestion scripts):

   ```
   CONGRESS_API_KEY=your_key_here
   FEDERAL_REGISTER_API_KEY=your_key_here
   ```

## Quick Start

Run everything (pipeline + dashboard) with a single command:

```bash
python main.py
```

### Other `main.py` options

```bash
python main.py --pipeline      # run data pipeline only
python main.py --dashboard     # launch dashboard only
python main.py --step ingest   # run just ingestion
python main.py --step process  # run just processing
python main.py --step merge    # run just the merge step
```

## Running Stages Manually

```bash
# 1. Ingest raw data from APIs
python -m src.ingestion.federal_registry
python -m src.ingestion.congress_bills

# 2. Process, tag, and score
python -m src.processing.federal_registry_processor
python -m src.processing.congress_bills_processor

# 3. Merge into the final opportunities table
python -m src.data.merge_sources
```

This produces `data/processed/top_opportunities.csv`, which the dashboard reads.

## Running the Dashboard Directly

```bash
streamlit run app.py
```

Open the URL Streamlit prints (usually http://localhost:8501).

The dashboard provides:
- Filters by source, policy stage, industry tags, and minimum opportunity score
- Summary metrics (total, average, max score)
- Top 10 opportunities table
- Full filtered table
- Charts: source distribution, policy stage distribution, score distribution

## Tests

```bash
pytest tests/
```
