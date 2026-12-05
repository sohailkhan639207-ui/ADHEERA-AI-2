# ADHEERA AI

Research-first market intelligence workspace for equities, futures, FX, commodities and digital assets.

## Product principles
- Real provider data only. If a provider is missing, endpoints return an explicit `not_configured` status; no synthetic prices or fabricated live indicators.
- Live and historical data are separate capabilities and expose their source, timestamp, freshness and entitlement status.
- Research and analytics only. Broker order placement and live trading execution are intentionally out of scope.
- API keys belong in environment variables or a secret manager, never in source control or browser code.

## Initial architecture
- `backend/`: FastAPI service, provider contracts, health and market-data endpoints.
- `frontend/`: lightweight dark command-center interface.
- `docs/`: architecture, provider onboarding and data-quality policy.
- `tests/`: automated contract tests.

## Quick start
```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```
Open http://127.0.0.1:8000 for the API and http://127.0.0.1:8000/docs for API documentation.

## Configuration
Copy `.env.example` to `.env` and configure only providers for which you have legitimate access. The initial release ships with no provider credentials and therefore will not claim to have live data.

## Status
Bootstrap release: repository structure and provider-safe API contracts. Provider integrations, historical ingestion and coverage audits are subsequent milestones.
