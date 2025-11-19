import numpy as np
import pandas as pd
from src.data_loader import load_prices, load_fama_french
from src.factor_model import run_ff_regressions
from src.portfolio_opt import min_variance_portfolio, tangency_portfolio, efficient_frontier
import matplotlib.pyplot as plt

TICKERS = [
    "AAPL","MSFT","AMZN","META","GOOG","NVDA","TSLA","NFLX","DIS","CSCO",
    "ORCL","IBM","INTC","ADBE","CRM","V","MA","JPM","BAC","WFC",
    "XOM","CVX","COP","JNJ","PFE","MRK","PG","KO","PEP","WMT"
]

START = "2015-01-01"
END = "2025-01-01"

prices = load_prices(TICKERS, START, END)
ff = load_fama_french(START, END)

rets = prices.pct_change().dropna()

idx = rets.index.intersection(ff.index)
rets = rets.loc[idx]
ff = ff.loc[idx]

excess = rets.sub(ff["RF"], axis=0)

loadings = run_ff_regressions(excess, ff)
print("\nFama-French Loadings:\n", loadings)

mu = rets.mean()
Sigma = rets.cov()

rf = ff["RF"].mean()
mu_excess = mu - rf

w_min = min_variance_portfolio(mu, Sigma)
print("\nMinimum Variance Portfolio:\n", w_min)

w_tan = tangency_portfolio(mu_excess, Sigma)
print("\nTangency Portfolio:\n", w_tan)

targets, risks, frontier = efficient_frontier(mu, Sigma)

plt.figure(figsize=(8,5))
plt.plot(risks, frontier, label="Efficient Frontier")
plt.scatter(np.sqrt(w_min.T @ Sigma @ w_min), mu @ w_min, label="Min Var")
plt.scatter(np.sqrt(w_tan.T @ Sigma @ w_tan), mu @ w_tan, label="Tangency", marker="*")
plt.xlabel("Volatility (Monthly)")
plt.ylabel("Return (Monthly)")
plt.legend()
plt.grid(True)
plt.show()
