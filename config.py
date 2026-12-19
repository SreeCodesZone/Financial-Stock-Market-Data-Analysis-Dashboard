import os

url = "https://www.alphavantage.co/query"

Api_key= os.getenv("ALPHA_VANTAGE_KEY")

if not Api_key:
    raise RuntimeError("ALPHA_VANTAGE_KEY is missing.")