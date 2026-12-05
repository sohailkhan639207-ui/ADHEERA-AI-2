# Engineering Reference Map

The following repositories were supplied across the ADHEERA AI build discussions and screenshots. They are reference projects, not bundled dependencies. Each integration must be reviewed for license, maintenance, security, supported asset classes and API compatibility before code is adopted.

| Reference | Intended role in ADHEERA | Boundary |
|---|---|---|
| [OpenBB](https://github.com/OpenBB-finance/OpenBB) | Market/fundamental data platform and research integration reference | Provider entitlements and licensing remain separate |
| [FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal) | Terminal UX and multi-source research reference | Rebuild only needed UI patterns; audit license |
| [Kronos](https://github.com/shiyu-coder/Kronos) | Time-series foundation-model research adapter | Offline research only; validate model/data requirements |
| [Microsoft Qlib](https://github.com/microsoft/qlib) | Quant research, data handlers and experiment workflows | Research only; no execution |
| [vectorbt](https://github.com/polakowo/vectorbt) | Vectorized time-series analysis and historical strategy evaluation reference | Keep historical evaluation separate from live data |
| [Backtrader](https://github.com/mementum/backtrader) | Event-driven historical analysis reference | No broker execution integration |
| [Freqtrade](https://github.com/freqtrade/freqtrade) | Candle ingestion, research and strategy-analysis reference | Do not enable trading/exchange execution functions |
| [Hummingbot](https://github.com/hummingbot/hummingbot) | Connector architecture reference | Do not enable order placement or market-making |
| [CCXT](https://github.com/ccxt/ccxt) | Exchange market-data API abstraction reference | Public market data only; trading methods excluded |
| [FinRL](https://github.com/AI4Finance-Foundation/FinRL) | Financial ML research reference | No autonomous trading or live execution |
| [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | Rust-native event-driven engine and market-data architecture reference | Use data/research components only; execution disabled |
| [QuantConnect LEAN](https://github.com/QuantConnect/Lean) | Algorithmic research engine and data normalization reference | Brokerage and live trading features excluded |
| [LumiBot](https://github.com/Lumiwealth/lumibot) | Backtesting/research framework reference | No live broker adapters |
| [skfolio](https://github.com/skfolio/skfolio) | Portfolio risk and allocation research reference | Descriptive educational analytics only; no personal recommendations |
| [QuantLib](https://github.com/lballabio/QuantLib) | Derivatives and options mathematics reference | Model outputs must be distinguished from observed quotes |
| [ML4T](https://github.com/stefan-jansen/machine-learning-for-trading) | Learning/research workflow reference | Educational source, not a production data feed |
| [Supabase](https://github.com/supabase/supabase) | Optional application database/auth infrastructure | No secrets in client code; access controls required |
| [OctoBot](https://github.com/Drakkar-Software/OctoBot) | Modular market-data and analytics architecture reference | Trading and automation functions excluded |

## Screenshot-derived modules

- Modern Portfolio Theory / Markowitz efficient frontier — descriptive portfolio risk analytics.
- Volatility clustering — historical return diagnostics.
- Implied volatility surface — visualization of observed option-chain IV.
- Monte Carlo paths — intentionally not implemented because synthetic/simulated trading output was explicitly rejected.
- Freqtrade, vectorbt, QuantConnect LEAN and NautilusTrader — architecture references, not permission to activate execution.

## Integration order

1. Keep the provider-neutral MarketDataProvider contract.
2. Build canonical instrument IDs and provider/venue mappings.
3. Add data-quality, entitlement, freshness and coverage checks.
4. Add read-only analytics modules against real historical observations.
5. Add individual research adapters behind optional extras and feature flags.
6. Test every adapter with fixtures clearly labelled as test fixtures; never expose fixtures as live market data.

## Explicit exclusions

- No broker credentials, order endpoints, exchange trading keys, live execution or automated order placement.
- No synthetic quote/bar fallback.
- No paid data purchase or bulk download without adult account-holder approval.
- No assumption that one provider covers all global markets.
