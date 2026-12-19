# Financial Stock Market Data Analysis Dashboard

A Python-based interactive dashboard for retrieving, analysing, comparing, and visualising stock market data.

This project was developed as a hands-on learning project to explore financial data analysis, API integration, Python data processing, and interactive dashboard development.

## Features

- **Stock Search:** Retrieve stock market data using ticker symbols.
- **Stock Overview:** Display key stock information and latest market metrics.
- **Historical Data Analysis:** Explore historical stock prices across daily, weekly, and monthly intervals.
- **Financial Calculations:** Calculate daily returns, cumulative returns, moving averages, and other financial metrics.
- **Stock Comparison:** Compare multiple stocks using normalised returns.
- **Risk Analysis:** Evaluate volatility, maximum drawdown, annualised returns, and Sharpe ratio.
- **Interactive Visualisations:** Display stock price movements, candlestick charts, and trading volume using Plotly.

## Technologies Used

- Python
- Alpha Vantage API
- Requests
- Pandas
- Streamlit
- Plotly

## Project Structure

```text
Financial-Stock-Market-Data-Analysis-Dashboard/
│
├── app.py
├── api_client.py
├── config.py
├── data_processor.py
├── analysis.py
├── requirements.txt
├── README.md
├── Results/
│   ├── image.png
│   ├── image-1.png
│   ├── image-2.png
│   ├── image-3.png
│   └── image-4.png
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SreeCodesZone/Financial-Stock-Market-Data-Analysis-Dashboard.git
```

### 2. Navigate to the project directory

```bash
cd Financial-Stock-Market-Data-Analysis-Dashboard
```

### 3. Create and activate a virtual environment

```bash
python -m venv .venv
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Alpha Vantage API key

Obtain an API key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key).

Set the API key as an environment variable in Windows PowerShell:

```powershell
$env:ALPHA_VANTAGE_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your actual API key. Do not share or commit your API key.

### 6. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

## Financial Metrics

The dashboard explores several financial indicators:

- **Daily Return:** Percentage change in closing price between consecutive trading days.
- **Cumulative Return:** Overall price return over the selected period.
- **Simple Moving Average (SMA):** Average closing price over a specified number of trading periods.
- **Annualised Return:** Compounded yearly equivalent of the observed return.
- **Volatility:** Measures the variability of stock returns.
- **Maximum Drawdown:** Measures the largest peak-to-trough decline.
- **Sharpe Ratio:** Evaluates excess return relative to volatility.

## Application Preview

- Stock Overview
![alt text](Results/image.png)
![alt text](Results/image-1.png)

 - Historical Data
 ![alt text](Results/image-2.png)

 - Stock Comparison
 ![alt text](Results/image-3.png)

 - About 
 ![alt text](Results/image-4.png)

## API and Data Source

Stock market data is retrieved using the [Alpha Vantage API](https://www.alphavantage.co/documentation/).

API availability, request limits, and data access depend on the provider's current plans and restrictions.

## Limitations

- Data availability depends on the Alpha Vantage API and the selected API plan.
- API request limits may restrict how frequently stock data can be retrieved.
- Financial calculations are based on the available historical price data.
- Returns calculated from stock prices do not necessarily include dividends, taxes, or transaction costs.

## Disclaimer

This project is intended for educational and learning purposes only. It is not intended to provide financial or investment advice. Always conduct independent research before making investment decisions.

## Learning Outcomes

Through this project, I explored:

- Integrating external APIs using Python Requests.
- Handling HTTP responses and JSON data.
- Processing and analysing financial datasets using Pandas.
- Building interactive web applications using Streamlit.
- Creating financial charts and visualisations using Plotly.
- Implementing stock comparison and basic risk-analysis calculations.
