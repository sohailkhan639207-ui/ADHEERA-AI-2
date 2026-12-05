# Market-data integrity policy

1. Never generate, interpolate or seed synthetic values and present them as market data.
2. Every returned quote/bar must retain provider name, venue/instrument identity, source timestamp, retrieval timestamp and currency where supplied.
3. Distinguish real-time, delayed, end-of-day and historical entitlements. Do not label delayed data as live.
4. Report coverage by venue, instrument, interval and date range. Missing periods remain gaps; do not silently fill them.
5. Respect provider licensing, redistribution limits, rate limits and account entitlements.
6. Keep credentials server-side in environment variables or a secret manager.
7. This application is a research workspace. Broker execution and live trading are not part of this repository's scope.
