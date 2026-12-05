# Quant Research Modules — ADHEERA AI

This catalog translates the supplied screenshots into auditable, data-backed research modules. It does not imply that any live feed, exchange entitlement, option chain, or historical dataset is currently connected.

## 1. Modern Portfolio Theory (Markowitz)

Purpose: describe the historical return/risk relationship among a user-selected set of instruments.

Inputs: provider-sourced, timestamped adjusted prices; instrument identifiers; currency; corporate-action policy; aligned observation dates.

Outputs: return series, covariance/correlation matrix, volatility and drawdown summaries, and an optional descriptive efficient-frontier chart. Any chart must state the sample window, return frequency, currency and missing-data treatment. It is educational analysis, not a recommended allocation or a promise of future performance.

Controls: no silently forward-filled prices; no mixing currencies without explicit conversion data; no look-ahead bias; no weights labelled optimal without showing objective and constraints.

## 2. Volatility Clustering

Purpose: examine whether periods of large absolute returns tend to occur near other large absolute returns.

Inputs: actual provider-sourced returns with source and timestamp metadata.

Outputs: rolling realized volatility, absolute/squared-return series, clustering diagnostics and clearly labelled historical charts. This is descriptive; it does not predict a guaranteed future move.

## 3. Implied Volatility Surface

Purpose: visualize observed option implied volatility by expiry and moneyness.

Inputs: actual option-chain observations, option type, strike, expiry, underlying reference price, quote timestamp, bid/ask, venue and the provider's IV field or documented calculation inputs.

Outputs: a surface built only from valid observed points, plus coverage/missing-point metadata. No synthetic surface points are presented as market observations. Stale, crossed or incomplete quotes are flagged.

## 4. Monte Carlo Simulation

The screenshot includes Monte Carlo paths. This runtime module is intentionally excluded because the project instruction is to remove simulated trading/data. The platform will not generate simulated price paths or present scenario paths as observed market data. A future educational scenario-analysis module would require a separate explicit product decision and unmistakable model-scenario labelling.

## Data integrity for every module

- Every observation retains provider, dataset, venue, instrument, event time, retrieval time and entitlement/status where available.
- Missing data remains missing and is reported; no synthetic fallback.
- Historical results disclose sample period, interval, timezone, adjustments and fees/slippage assumptions when relevant.
- No broker connectivity, order routing, trade execution or personalized buy/sell instructions.
