This project:

-Downloads monthly price data for 30 US stocks

-Loads Fama–French 3-factor data from a local CSV file

-Calculates monthly returns

-Runs the Fama–French factor model to get alpha and beta values

-Computes expected returns and the covariance matrix

-Builds the minimum-variance portfolio

-Builds the tangency (maximum Sharpe) portfolio

-Generates the efficient frontier

-Plots the results

Project Structure:
factor_models_portfolio_opt/
│
├── data/                     # Local factor data (CSV)
│
├── src/                      # Python modules
│     data_loader.py
│     factor_model.py
│     portfolio_opt.py
│
├── main.py                   # Main script
├── requirements.txt
└── README.md

Activate the virtual environment:
source venv/bin/activate

Methodology:
Fama–French 3-Factor Regression::

For each stock, I calculate monthly excess returns and run:

Market factor (Mkt-RF)

Size factor (SMB)

Value factor (HML)

This gives me:

alpha (intercept)

beta values (exposures to the factors)

Expected Returns and Risk::

Expected return (μ) = average monthly return

Risk (Σ) = covariance matrix showing how stocks move together

These two values are the main ingredients for portfolio optimization.

Minimum-Variance Portfolio::

This portfolio has the lowest possible volatility.
It only uses the covariance matrix and does not care about returns.

It is the lowest point on the efficient frontier.

Tangency Portfolio (Maximum Sharpe Ratio)::

This portfolio gives the best risk-adjusted return.
It uses both expected returns and the covariance matrix.

This is the point where the Sharpe ratio is the highest.

Efficient Frontier::

I calculate a range of portfolios with different return targets.
For each target return, the code finds the lowest-risk portfolio.

When plotted, these points form the efficient frontier curve.