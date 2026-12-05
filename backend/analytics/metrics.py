"""Descriptive metrics over caller-supplied real observations.

No market data is fetched or generated here. Callers must preserve provenance
and must not pass synthetic series as observed market data.
"""
from __future__ import annotations

from math import sqrt
from statistics import mean, pstdev
from typing import Sequence


def simple_returns(prices: Sequence[float]) -> list[float]:
    """Compute adjacent simple returns; reject invalid/non-positive prices."""
    values = [float(x) for x in prices]
    if len(values) < 2:
        return []
    if any(x <= 0 for x in values):
        raise ValueError("prices must be positive")
    return [(b / a) - 1.0 for a, b in zip(values, values[1:])]


def realized_volatility(returns: Sequence[float], periods_per_year: int = 252) -> float:
    """Annualized population volatility of supplied returns."""
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive")
    values = [float(x) for x in returns]
    if len(values) < 2:
        raise ValueError("at least two returns are required")
    return pstdev(values) * sqrt(periods_per_year)


def rolling_volatility(
    returns: Sequence[float], window: int, periods_per_year: int = 252
) -> list[float | None]:
    """Rolling annualized volatility; leading windows are None, never imputed."""
    if window < 2:
        raise ValueError("window must be at least 2")
    values = [float(x) for x in returns]
    output: list[float | None] = [None] * len(values)
    for end in range(window, len(values) + 1):
        output[end - 1] = realized_volatility(values[end - window:end], periods_per_year)
    return output


def volatility_clustering_series(returns: Sequence[float]) -> list[float]:
    """Absolute returns, a descriptive volatility-clustering diagnostic."""
    return [abs(float(x)) for x in returns]


def portfolio_period_return(weights: Sequence[float], asset_returns: Sequence[Sequence[float]]) -> list[float]:
    """Compute period portfolio returns for aligned observations and fixed weights.

    This is arithmetic analysis only; it does not suggest or optimize weights.
    """
    w = [float(x) for x in weights]
    if not w or len(w) != len(asset_returns):
        raise ValueError("weights and asset series must have the same non-zero length")
    if not asset_returns or len({len(series) for series in asset_returns}) != 1:
        raise ValueError("asset return series must be non-empty and aligned")
    return [
        sum(wi * float(asset_returns[j][i]) for j, wi in enumerate(w))
        for i in range(len(asset_returns[0]))
    ]


def covariance_matrix(asset_returns: Sequence[Sequence[float]]) -> list[list[float]]:
    """Sample covariance matrix for aligned return series."""
    series = [[float(x) for x in row] for row in asset_returns]
    if not series or len({len(row) for row in series}) != 1 or len(series[0]) < 2:
        raise ValueError("at least two aligned observations per asset are required")
    n = len(series[0])
    means = [mean(row) for row in series]
    return [
        [
            sum((series[i][k] - means[i]) * (series[j][k] - means[j]) for k in range(n)) / (n - 1)
            for j in range(len(series))
        ]
        for i in range(len(series))
    ]
