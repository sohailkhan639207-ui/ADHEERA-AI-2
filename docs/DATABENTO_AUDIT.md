# Databento integration audit (Phase 2)

Audit date: 2026-12-05. This is a documentation and architecture audit, not a purchase approval or data download.

## Coverage findings

Databento's catalog is dataset/venue-specific, not a universal global-market entitlement.

- US equities: multiple venue datasets and consolidated/derived offerings are documented.
- US listed options: OPRA coverage is documented.
- Futures: the published pricing page lists CME, CBOT, NYMEX and COMEX, with 650,000+ symbols and 16+ years shown for selected futures coverage.
- Other venues and asset classes: must be verified individually in the live catalog and the account's entitlements before being represented as supported.
- Digital assets: Databento's stock product FAQ says it does not currently support cryptocurrencies/digital assets.
- FX: do not assume coverage; verify a specific dataset and instrument list before enabling.

The application must show provider-verified coverage, not a generic "all markets" claim.

## Latency

Databento advertises nanosecond-resolution event timestamps and describes up-to-590-microsecond 90th-percentile latency over internet in a particular published setup. These are vendor-reported figures, not an end-to-end guarantee for this application. Actual delivery depends on venue, network path, region, host and client processing. Record exchange/event timestamp and local receive timestamp separately.

## Licensing

Historical, live and reference services have distinct access and licensing models. Redistribution rights depend on the originating dataset/publisher. Personal use, commercial use, display and redistribution are not interchangeable. No redistribution or public display is enabled by this bootstrap integration. A responsible account holder must review the applicable dataset license and user/device terms.

## Cost

Databento publishes usage-based historical pricing and subscription tiers. Its pricing page currently displays Standard at $199/month, Plus at $1,750/month and Unlimited at $4,500/month, with annual-contract terms on higher tiers; prices and entitlements can change. Usage-based charges depend on dataset, schema, symbols, date range and data volume. No cost estimate is approved until those inputs are specified and the provider's estimator is checked.

## Safety and spending gate

- No paid downloads, historical requests, live subscriptions or account purchases are initiated by this repository.
- The adapter requires both an API key and an explicit adult-account-holder approval setting before historical requests can run.
- Approval is not a purchase authorization; the adult account holder must independently verify price, licensing and account entitlements.
- Live streaming is deliberately not enabled in this milestone.
- Never commit API keys. Keep credentials server-side.

## Official references

- https://databento.com/pricing
- https://databento.com/docs/quickstart
- https://databento.com/docs/quickstart/choose-service
- https://databento.com/live
- https://databento.com/equities
- https://databento.com/options

## Decision

Proceed with a guarded historical adapter and provider metadata. Keep live streaming disabled pending a separate review of dataset coverage, latency requirements, licensing and recurring cost.
