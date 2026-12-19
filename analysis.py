
def calculate_close_average(df):
    close_avg = df["close"].mean()

    return close_avg

def calculate_price_change(df):
    df=df.copy()
    df["price_change"] = df["close"]-df["open"]
    return df

def calculate_percentage_change(df):
    df=df.copy()
    df["percentage_change"] = ((df["close"]-df["open"]) / df["open"]) * 100
    return df

def calculate_daily_return(df):
    df=df.copy()
    df["daily_return_pct"] = df["close"].pct_change() * 100
    return df

def calculate_moving_average(df, window):
    df=df.copy()
    df[f"SMA_{window}"] = df["close"].rolling(window=window).mean()
    return df

def calculate_cumulative_return(df):
    df=df.copy()
    df["cumulative_return"] = (1 + df["close"].pct_change()).cumprod() - 1
    return df

def resample_stock_data(df, freq):
    if df.empty:
        return None

    resampled_df = df.resample(freq).agg({
        "open": "first",
        "high": "max",
        "low": "min",
        "close": "last",
        "volume": "sum"
    }).dropna(subset =["open", "high", "low", "close"])

    return resampled_df

def perform_financial_analysis(df):
    if df.empty:
        return None

    result=df.copy()

    result = calculate_price_change(result)
    result = calculate_percentage_change(result)
    result = calculate_daily_return(result)
    result = calculate_moving_average(result, window=5)  # Example: 5-day moving average
    result = calculate_cumulative_return(result)

    return result