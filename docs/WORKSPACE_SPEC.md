# ADHEERA AI — Market Intelligence Workspace v0.3

## Product scope
A Bloomberg-terminal-inspired, multi-asset, read-only market intelligence and analysis application. It is not a broker terminal and does not execute trades.

## User-requested analysis coverage
Order Flow; Quantitative Research; Global Macro; Algorithmic Research; Price Action & Trend Following; Defensive Trading; Systematic Macro; Turtle-style trend research; Top-Down Macro; SMC + ICT; CRT + TBS; Market Volume; Demand & Supply; Market Structure; Trends & Phases; F&O; Technical and Fundamental Analysis; Intraday, Scalping, Swing and Positional research; Momentum; Delivery; Risk Management; Stop-Loss concepts; Leverage and Margin risk; Markowitz portfolio analytics; Volatility Clustering; Implied Volatility Surface.

## Market universe target
India and global equities, indices, futures, options, FX, commodities, digital assets and fixed income. This is a target taxonomy, not a claim of current feed availability.

## Data contract
Every displayed observation must include provider, dataset, venue, instrument, event timestamp, retrieval timestamp, currency/unit, interval, entitlement/quality status and correction/adjustment policy where available. Show stale, delayed, missing and unavailable distinctly. Never synthesize missing market observations.

## Live market data
Live feed is a separate entitlement from historical data. It remains disconnected until a provider implementation, secure server-side credentials, dataset/venue subscription and licensing are verified. Databento adapter scaffold is not yet wired into the runtime registry. No paid request or download has been started.

## Research policies
- Order flow requires trade/quote/depth data, not candle-only approximation.
- Implied volatility requires observed option quotes and expiry/strike metadata.
- Macro requires licensed series, release calendars and revision/vintage handling.
- Fundamental analysis requires filings/financial statements and corporate-action normalization.
- Scalping research requires suitable timestamp precision, market depth, fees and latency disclosures.
- SMC/ICT/CRT/TBS must expose their exact methodology rules and avoid presenting subjective labels as exchange facts.
- Algorithmic research must be reproducible, versioned and use point-in-time data to avoid look-ahead bias.
- Defensive risk views are educational analytics, not individualized investment instructions.

## Exclusions
No live broker connection, order routing, trade execution, leverage activation, autonomous trading or synthetic market prices. Monte Carlo paths remain disabled per project instruction.
