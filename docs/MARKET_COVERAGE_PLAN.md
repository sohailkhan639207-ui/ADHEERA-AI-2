# Market Coverage and Historical Data Plan

## Requested target

The requested target is broad coverage across India and global markets, live plus historical data, and a 16-year one-minute history where the selected provider actually offers it. This is a target, not a claim that all instruments or venues are available.

## Research domains

- Equities: India (NSE/BSE) and global exchanges (for example NYSE/Nasdaq), subject to provider coverage.
- Indices: index values and constituent data only where licensed.
- Futures: exchange and contract-specific coverage.
- Options: equity/index/futures options, including observed chains and implied-volatility inputs where available.
- FX: spot and/or futures must be distinguished.
- Commodities: spot/futures distinctions and exchange coverage must be explicit.
- Digital assets: exchange-specific public market data; provider coverage must be confirmed.
- Fixed income: bonds, rates and yield curves only through a source with suitable rights.

## Required coverage audit per dataset

Record dataset, publisher, exchange/venue, asset class, symbols/instruments, schema, interval, earliest/latest available event time, timezone, session calendar, corrections policy, entitlement, licensing/redistribution, rate limits, latency methodology, price, and known gaps.

## 16-year one-minute history

Do not assume 16 years exists for every symbol, venue, schema or asset class. Before any download, run metadata/coverage and cost estimates. The earlier requested date target was Dec 2010 through Dec 2026; actual availability must be returned by the provider and is not guaranteed. Preserve Parquet as the primary analytical format and CSV as an optional interchange export. Keep manifests, checksums, request IDs and gap reports.

## Databento status

A provider adapter scaffold and approval guard exist. The adapter is not yet wired into the application registry, no live stream is enabled, and no paid request/download has been made. Historical access remains blocked unless the adult account-holder approval and valid credentials are supplied through the server's secure configuration process.

## Honest status labels

not_configured, metadata_only, delayed, live_entitled, historical_entitled, coverage_partial, coverage_verified, license_review_required, approval_required, provider_error.

Never infer live status from a successful API health check.
