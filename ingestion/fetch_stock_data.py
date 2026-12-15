
import os
import requests
import time
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from uuid import uuid4
from datetime import datetime, timezone




PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

BASE_URL = "https://www.alphavantage.co/query"

STOCK_SYMBOLS = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]

OUTPUT_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)



def fetch_stock_data(symbol, batch_id):

    if not API_KEY:
        raise ValueError("Alpha Vantage API key is missing.")

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "outputsize": "compact",
        "apikey": API_KEY
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if "Error Message" in data:
        raise ValueError(data["Error Message"])

    if "Note" in data or "Information" in data:
        raise RuntimeError(
            data.get("Note") or data["Information"]
        )

    time_series = data.get("Time Series (Daily)")

    if not time_series:
        raise ValueError(
            f"No daily stock data returned for {symbol}"
        )


    df = pd.DataFrame.from_dict(
        time_series,
        orient="index"
    )

    df.index.name = "date"
    df = df.reset_index()

    df = df.rename(columns={
        "1. open": "open",
        "2. high": "high",
        "3. low": "low",
        "4. close": "close",
        "5. volume": "volume"
    })

    df["symbol"] = symbol


    df["date"] = pd.to_datetime(df["date"])

    for column in ["open", "high", "low", "close", "volume"]:
        df[column] = pd.to_numeric(
            df[column],
            errors="raise"
        )


    df["batch_id"] = batch_id

    df["ingestion_timestamp"] = datetime.now(
        timezone.utc
    )


    df = df[
        [
            "date",
            "symbol",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "batch_id",
            "ingestion_timestamp"
        ]
    ]

    df = df.sort_values("date")


    output_file = OUTPUT_DIR / f"{symbol}.csv"

    df.to_csv(output_file, index=False)

    print(
        f"{symbol}: {len(df)} records saved | "
        f"Batch ID: {batch_id}"
    )

    return df




if __name__ == "__main__":


    batch_id = str(uuid4())

    print("=" * 60)
    print("STOCK MARKET DATA INGESTION STARTED")
    print(f"Batch ID: {batch_id}")
    print("=" * 60)

    successful_stocks = []
    failed_stocks = []

    for index, symbol in enumerate(STOCK_SYMBOLS):

        try:
            fetch_stock_data(symbol, batch_id)
            successful_stocks.append(symbol)

        except Exception as error:
            print(f"Failed to fetch {symbol}: {error}")
            failed_stocks.append(symbol)


        finally:
            if index < len(STOCK_SYMBOLS) - 1:
                time.sleep(1.5)

    print("\n" + "=" * 60)
    print("INGESTION SUMMARY")
    print("=" * 60)

    print(f"Batch ID: {batch_id}")
    print(f"Successful stocks: {successful_stocks}")
    print(f"Failed stocks: {failed_stocks}")

    print(
        f"Successful: {len(successful_stocks)} / "
        f"{len(STOCK_SYMBOLS)}"
    )

    print("INGESTION COMPLETED")
    print("=" * 60)
