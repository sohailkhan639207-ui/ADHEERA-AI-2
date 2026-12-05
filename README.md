# ADHEERA AI

Research-first market intelligence workspace for India and global market domains. This repository does not claim universal venue coverage: every dataset, symbol, interval, entitlement and license must be verified with its provider.

## Product principles
- Real provider data only. Missing feeds return an explicit not-configured status; no synthetic prices or fabricated live indicators.
- Live, delayed and historical capabilities are separate and expose source, timestamp, freshness and entitlement status.
- Research and read-only analytics only. Broker order placement and live trading execution are out of scope.
- API keys belong in environment variables or a secret manager, never in source control or browser code.
- Paid subscriptions or bulk downloads require adult account-holder approval.

## Research domains
Equities, indices, futures, options, FX, commodities, digital assets and fixed income, subject to provider-specific availability and licensing.

## Quant research
- Modern Portfolio Theory / Markowitz descriptive risk analytics.
- Volatility clustering and rolling realized-volatility diagnostics.
- Implied-volatility surface specification using observed option-chain data only.
- Monte Carlo path simulation is disabled under the no-simulated-data project instruction.

See docs/QUANT_RESEARCH_CATALOG.md, docs/ENGINEERING_REFERENCE_MAP.md and docs/MARKET_COVERAGE_PLAN.md.

## Reference projects
OpenBB, FinceptTerminal, Kronos, Microsoft Qlib, vectorbt, Backtrader, Freqtrade, Hummingbot, CCXT, FinRL, NautilusTrader, QuantConnect LEAN, LumiBot, skfolio, QuantLib, ML4T, Supabase and OctoBot are catalogued as architecture/research references. They are not automatically bundled or authorized for execution.

## Quick start
```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open http://127.0.0.1:8000 and API docs at http://127.0.0.1:8000/docs.

## Current status
The repository has provider contracts, a Databento adapter scaffold with approval guard, a research module catalog, and initial descriptive analytics. Databento is not yet wired into the runtime provider registry; no live stream, paid request or historical bulk download has been activated. See docs/MARKET_COVERAGE_PLAN.md for the 16-year one-minute target and coverage audit requirements.
