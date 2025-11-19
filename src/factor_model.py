import statsmodels.api as sm
import pandas as pd

def run_ff_regressions(excess_returns, factors):
    X = sm.add_constant(factors[["Mkt-RF", "SMB", "HML"]])
    
    results = []
    for ticker in excess_returns.columns:
        y = excess_returns[ticker]
        model = sm.OLS(y, X).fit()
        results.append({
            "ticker": ticker,
            "alpha": model.params["const"],
            "beta_mkt": model.params["Mkt-RF"],
            "beta_smb": model.params["SMB"],
            "beta_hml": model.params["HML"],
            "r2": model.rsquared
        })
    
    return pd.DataFrame(results).set_index("ticker")
