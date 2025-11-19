import yfinance as yf
import pandas as pd


def load_prices(tickers, start, end):
    """
    Download adjusted prices from Yahoo and return monthly last prices.
    """
    # auto_adjust=True -> "Close" is already adjusted for splits/dividends
    data = yf.download(tickers, start=start, end=end, auto_adjust=True)

    # If multiple tickers, yfinance gives a MultiIndex: ('Close', 'AAPL'), etc.
    if isinstance(data.columns, pd.MultiIndex):
        prices = data["Close"]          # take only the Close level
    else:
        prices = data["Close"]

    if isinstance(prices, pd.Series):
        prices = prices.to_frame()

    monthly = prices.resample("M").last()
    return monthly


def load_fama_french(start, end):
    """
    Load local Fama–French 3-factor data that you already cleaned.
    Must live at: data/ff3_monthly_clean.csv
    """
    ff = pd.read_csv("data/ff3_monthly_clean.csv", parse_dates=["date"])
    ff = ff.set_index("date")
    ff = ff.loc[start:end]
    return ff
