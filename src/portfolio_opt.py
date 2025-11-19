import numpy as np
import pandas as pd

def min_variance_portfolio(mu, Sigma):
    ones = np.ones(len(mu))
    inv = np.linalg.inv(Sigma)
    A = ones @ inv @ ones
    w = (inv @ ones) / A
    return pd.Series(w, index=mu.index)

def tangency_portfolio(mu_excess, Sigma):
    ones = np.ones(len(mu_excess))
    inv = np.linalg.inv(Sigma)
    w_unnorm = inv @ mu_excess.values
    w = w_unnorm / (ones @ w_unnorm)
    return pd.Series(w, index=mu_excess.index)

def efficient_frontier(mu, Sigma, n=100):
    mu_vec = mu.values
    ones = np.ones(len(mu))
    inv = np.linalg.inv(Sigma)

    A = ones @ inv @ ones
    B = ones @ inv @ mu_vec
    C = mu_vec @ inv @ mu_vec
    D = A*C - B*B

    R_min, R_max = mu.min(), mu.max()
    targets = np.linspace(R_min, R_max, n)

    risks, rets = [], []

    for R in targets:
        l1 = (C - B*R) / D
        l2 = (A*R - B) / D
        w = inv @ (l1*ones + l2*mu_vec)
        risks.append(np.sqrt(w @ Sigma @ w))
        rets.append(mu_vec @ w)
    
    return targets, risks, rets
