import requests
from config import url,Api_key

def get_stock_data(symbol):

    data_func = "TIME_SERIES_DAILY"
    sym = symbol

    params = {
        "function": data_func,
        "symbol": sym,
        "apikey": Api_key
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Unexpected API response format")

        if "Error Message" in data:
            raise ValueError(data['Error Message'])

        if "Note" in data:
            raise RuntimeError(data['Note'])

        if "Information" in data:
            raise RuntimeError(data['Information'])

        return data
    
    except requests.exceptions.RequestException as e:
        raise RuntimeError("Request failed") from e

    except requests.exceptions.Timeout:
        raise RuntimeError("API request timed out") from e

    except requests.exceptions.HTTPError as e:
        raise RuntimeError("HTTP error occurred") from e

    except requests.exceptions.ConnectionError:
        raise RuntimeError("Connection error occurred") from e

    except ValueError as e:
        raise RuntimeError("API returned invalid data") from e

