# Build roadmap

## Milestone 1 — foundation
- [x] Repository bootstrap, API health and honest unconfigured-provider behavior
- [x] Dark dashboard shell and data-integrity policy
- [ ] Verify CI and all automated tests

## Milestone 2 — provider and coverage
- [x] Databento adapter scaffold and approval guard
- [ ] Wire provider only after adult account-holder approval, secure credentials and entitlement review
- [ ] Audit venue/dataset/symbol/schema coverage, latency methodology, license and cost
- [ ] Add provider-neutral instrument mapping and freshness monitoring

## Milestone 3 — historical research data
- [x] Document 16-year one-minute target and pre-download audit requirements
- [ ] Metadata-only coverage report before any bulk request
- [ ] Adult-approved acquisition only; no paid downloads without approval
- [ ] Incremental ingestion, deduplication, gap reports, Parquet and CSV exports

## Milestone 4 — research analytics
- [x] Descriptive portfolio return/covariance metrics
- [x] Rolling volatility and volatility-clustering diagnostics
- [x] Implied-volatility surface data specification
- [x] Monte Carlo simulation disabled by project policy
- [ ] Build chart UI with provenance, date range and missing-data disclosure
- [ ] Add research adapters for Qlib, Kronos, vectorbt, LEAN and NautilusTrader after license/security review

## Permanent exclusions
- [x] No synthetic market-data fallback
- [x] No broker order routing or live trade execution
