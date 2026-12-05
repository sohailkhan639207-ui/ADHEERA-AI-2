from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from pathlib import Path

from backend.providers.registry import get_provider

app = FastAPI(
    title="ADHEERA AI",
    description="Research-first market intelligence API. No order execution.",
    version="0.1.0",
)

ROOT = Path(__file__).resolve().parent.parent


@app.get("/", include_in_schema=False)
async def dashboard():
    return FileResponse(ROOT / "frontend" / "index.html")


@app.get("/api/health")
async def health():
    provider = get_provider()
    return {
        "status": "ok",
        "service": "ADHEERA AI",
        "environment": "development",
        "market_data": "configured" if provider else "not_configured",
        "provider": provider.name if provider else None,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "execution_enabled": False,
    }


@app.get("/api/markets")
async def markets():
    """Describe supported research domains, not a claim of instrument coverage."""
    return {
        "domains": ["equities", "indices", "futures", "fx", "commodities", "digital_assets"],
        "coverage_status": "provider_dependent",
        "live_data": "not_configured",
        "historical_data": "not_configured",
        "note": "Actual symbols, venues, history depth and latency depend on the connected provider."
    }


@app.get("/api/quote/{symbol}")
async def quote(symbol: str):
    provider = get_provider()
    if provider is None:
        raise HTTPException(
            status_code=503,
            detail={
                "code": "market_data_not_configured",
                "message": "No real market-data provider is configured. No synthetic quote is returned."
            },
        )
    try:
        return await provider.get_quote(symbol.upper())
    except Exception as exc:
        raise HTTPException(status_code=502, detail={"code": "provider_error", "message": str(exc)})


@app.get("/api/history/{symbol}")
async def history(
    symbol: str,
    interval: str = Query(default="1d", min_length=2, max_length=8),
    start: datetime = Query(...),
    end: datetime = Query(...),
):
    if start >= end:
        raise HTTPException(status_code=400, detail="start must be earlier than end")
    provider = get_provider()
    if provider is None:
        raise HTTPException(
            status_code=503,
            detail={
                "code": "market_data_not_configured",
                "message": "No historical-data provider is configured. No synthetic bars are returned."
            },
        )
    try:
        return await provider.get_history(symbol.upper(), interval, start, end)
    except Exception as exc:
        raise HTTPException(status_code=502, detail={"code": "provider_error", "message": str(exc)})
