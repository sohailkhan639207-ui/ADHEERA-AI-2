import pytest

from backend.analytics.metrics import (
    covariance_matrix,
    portfolio_period_return,
    realized_volatility,
    rolling_volatility,
    simple_returns,
    volatility_clustering_series,
)


def test_simple_returns_uses_supplied_prices():
    assert simple_returns([100, 110, 99]) == pytest.approx([0.1, -0.1])


def test_simple_returns_rejects_non_positive_prices():
    with pytest.raises(ValueError):
        simple_returns([10, 0, 5])


def test_rolling_volatility_keeps_warmup_missing():
    result = rolling_volatility([0.01, -0.02, 0.03], window=2)
    assert result[0] is None
    assert result[1] is not None
    assert result[2] is not None


def test_volatility_clustering_is_absolute_return_series():
    assert volatility_clustering_series([-0.02, 0.01]) == [0.02, 0.01]


def test_covariance_requires_aligned_data():
    with pytest.raises(ValueError):
        covariance_matrix([[0.1, 0.2], [0.1]])


def test_portfolio_period_return_is_descriptive():
    assert portfolio_period_return([0.5, 0.5], [[0.1, 0.0], [0.0, 0.2]]) == pytest.approx([0.05, 0.1])
