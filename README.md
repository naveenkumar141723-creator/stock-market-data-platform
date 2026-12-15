# Stock Market Data Engineering & Analytics Platform

An end-to-end stock market data engineering and analytics platform built using Python, Alpha Vantage API, Databricks, PySpark, Delta Lake, and Power BI.

The project demonstrates automated data ingestion, incremental processing, data quality validation, Medallion Architecture, and interactive financial analytics.

## Project Overview

This platform collects daily stock market data, processes it through a multi-layer data architecture, and transforms it into analytical datasets for visualization.

**Stocks monitored:**
- Apple (AAPL)
- Microsoft (MSFT)
- NVIDIA (NVDA)
- Amazon (AMZN)
- Alphabet (GOOGL)

## Architecture

```text
Alpha Vantage API
        |
        v
Python Data Ingestion
        |
        v
Raw CSV Files
        |
        v
Databricks + Delta Lake
        |
        v
+----------------------+
|   Bronze Layer       |
|   Raw Stock Data     |
+----------------------+
        |
        v
+----------------------+
|   Silver Layer       |
| Cleaning & Validation|
| Deduplication        |
+----------------------+
        |
        v
+----------------------+
|   Gold Layer         |
| Financial Metrics    |
| Analytical Data      |
+----------------------+
        |
        v
Power BI Dashboard
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Source | Alpha Vantage API |
| Data Processing | PySpark |
| Data Platform | Databricks |
| Storage | Delta Lake |
| Architecture | Medallion Architecture |
| Data Quality | PySpark validation |
| Version Control | Git, GitHub |
| Visualization | Power BI, Deneb |

## Data Engineering Pipeline

### 1. Data Ingestion

Python retrieves daily stock market data through the Alpha Vantage API.

Key features:
- Multiple stock symbol ingestion.
- API response handling.
- Batch ID generation.
- Ingestion timestamp tracking.
- CSV-based raw data storage.

### 2. Bronze Layer

Stores ingested stock market records in a Delta table.

**Table:** `workspace.stock_market.bronze_stock_prices`

### 3. Silver Layer

Performs data cleaning and validation.

Key operations:
- Data type casting.
- Symbol standardization.
- Null value validation.
- Price and volume validation.
- OHLC consistency checks.
- Duplicate detection.
- Quarantine of invalid records.
- Delta MERGE for incremental updates.

**Tables:**
- `workspace.stock_market.silver_stock_prices`
- `workspace.stock_market.quarantine_stock_prices`

### 4. Gold Layer

Creates analytical financial metrics from validated Silver data.

Metrics include:
- Daily price changes.
- Daily returns.
- 20-day moving average.
- 50-day moving average.
- 20-day rolling volatility.
- Cumulative returns.

**Table:** `workspace.stock_market.gold_stock_metrics`

### 5. Data Visualization

Power BI connects to the Gold Delta table to provide an interactive stock market dashboard.

Dashboard features:
- Stock-specific filtering.
- Candlestick price charts.
- 20-day and 50-day moving averages.
- Daily trading volume.
- Latest stock price.
- Daily return.
- Rolling volatility.
- Cumulative return.

## Databricks Workflow

The pipeline is orchestrated through a Databricks Job containing three notebook tasks:

1. Bronze ingestion
2. Silver transformation
3. Gold analytics

The tasks execute in dependency order.

## Repository Structure

```text
stock-market-data-platform/
│
├── ingestion/
│   └── fetch_stock_data.py
│
├── notebooks/
│   ├── 01_bronze_ingestion.ipynb
│   ├── 02_silver_transformation.ipynb
│   └── 03_gold_analytics.ipynb
│
├── src/
├── tests/
├── sql/
├── powerbi/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python
- Git
- Alpha Vantage API key
- Databricks workspace
- Power BI Desktop

### 1. Clone the repository

```bash
git clone https://github.com/naveenkumar141723-creator/stock-market-data-platform.git

cd stock-market-data-platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```env
ALPHA_VANTAGE_API_KEY=your_api_key_here
```

Never commit your `.env` file or API credentials to GitHub.

### 5. Run the ingestion script

```bash
python ingestion/fetch_stock_data.py
```

The retrieved CSV files are saved in the `data/raw/` directory.

### 6. Run the Databricks pipeline

Import the notebooks from the `notebooks/` directory into your Databricks workspace.

Configure the required Unity Catalog schema and volume, upload the raw CSV files, and execute the Bronze, Silver, and Gold notebooks in sequence.

## Data Processing Approach

The current implementation uses:
- Bronze append with batch-level replay protection.
- Silver Delta MERGE using stock symbol and trading date.
- Gold analytical table refresh using the complete Silver dataset.

## Future Improvements

- Automated API ingestion and scheduling.
- Fully automated cloud-to-Databricks ingestion.
- Incremental Gold processing.
- Expanded unit and integration testing.
- GitHub Actions CI/CD.
- Databricks Asset Bundles.
- Advanced financial analytics and dashboard enhancements.

## Author

**Naveenkumar Gunasekaran**

M.S. Digital Engineering | Data Science

GitHub: [naveenkumar141723-creator](https://github.com/naveenkumar141723-creator)

---

*This project is developed as a hands-on demonstration of modern data engineering and analytics technologies.*
