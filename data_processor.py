import pandas as pd
from datetime import datetime

def valid(record):
    required = ["date", "open", "high", "low", "close", "volume"]

    for field in required:
        if field not in record:
            raise ValueError(f"Missing required field: {field}")
    try:
        record["open"] = float(record["open"])
        record["high"] = float(record["high"])
        record["low"] = float(record["low"])
        record["close"] = float(record["close"])
        record["volume"] = int(record["volume"])

    except (ValueError, TypeError) as e:
        raise ValueError("Invalid data type for stock prices or volume") from e

    if min(record["high"], record["low"], record["open"], record["close"]) <= 0:
        raise ValueError("Stock prices must be positive ")
    if record.get("high") < max(record.get("low"), record.get("open"), record.get("close")):
        raise ValueError("Invalid high price")
    if record.get("low") > min(record.get("high"), record.get("open"), record.get("close")):
        raise ValueError("Invalid low price")
    if record.get("volume") < 0:
        raise ValueError("Volume value must be a non-negative integer")

    return True


def process_stock_data(data):

    time_series = data.get("Time Series (Daily)")

    if not isinstance(time_series, dict):
        raise ValueError("Unexpected time series type")

    elif not time_series:
        raise ValueError("Time series data is empty")

    records=[]

    for date, daily_data in time_series.items():
        date_set = datetime.strptime(date, "%Y-%m-%d").date()
        record = {
            "date": date_set,
            "open": float(daily_data.get("1. open")),
            "high": float(daily_data.get("2. high")),
            "low": float(daily_data.get("3. low")),
            "close": float(daily_data.get("4. close")),
            "volume": int(daily_data.get("5. volume"))
        }

        records.append(record)

    valid_records = []
    for record in records:
        if valid(record):
            valid_records.append(record)

    df = pd.DataFrame(valid_records)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(by="date").set_index("date")

    return df

def get_metadata(data):
    metadata = data.get("Meta Data")

    if not isinstance(metadata,dict):
        raise ValueError("Metadata is invalid")

    return {
        "symbol" : metadata.get("2. Symbol"),
        "last_refreshed" : metadata.get("3. Last Refreshed"),
        "timezone": metadata.get("5. Time Zone")
    }
