from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from pathlib import Path

from backend.providers.registry import get_provider

app = FastAPI(
    title="ADHEERA AI",
    description="Global market intelligence and read-only trading research workspace.",
    version="0.3.0",
)
ROOT = Path(__file__).resolve().parent.parent

MARKET_UNIVERSE = [
    {"id": "equities", "label": "Equities", "groups": ["India: NSE/BSE", "United States", "Europe", "Asia-Pacific"]},
    {"id": "indices", "label": "Indices", "groups": ["India", "US", "Europe", "Asia-Pacific", "Global"]},
    {"id": "futures", "label": "Futures", "groups": ["Equity index", "Rates", "Energy", "Metals", "Agriculture"]},
    {"id": "options", "label": "F&O / Options", "groups": ["Index options", "Equity options", "Futures options"]},
    {"id": "fx", "label": "Foreign exchange", "groups": ["Spot FX", "Currency futures"]},
    {"id": "commodities", "label": "Commodities", "groups": ["Energy", "Precious metals", "Industrial metals", "Agriculture"]},
    {"id": "digital_assets", "label": "Digital assets", "groups": ["Spot market data", "Derivatives market data"]},
    {"id": "fixed_income", "label": "Fixed income & rates", "groups": ["Government bonds", "Credit", "Yield curves", "Rates"]},
]

ANALYSIS_PANELS = [
    {"id": "order-flow", "name": "Order Flow", "group": "Market Microstructure", "inputs": "Timestamped trades, quotes, depth and venue data", "status": "awaiting_entitled_feed"},
    {"id": "quantitative", "name": "Quantitative Research", "group": "Quant", "inputs": "Real historical prices, returns and reference data", "status": "analytics_available"},
    {"id": "global-macro", "name": "Global Macro", "group": "Macro", "inputs": "Licensed macro releases, rates, FX, commodities and calendars", "status": "awaiting_sources"},
    {"id": "algorithmic-research", "name": "Algorithmic Research", "group": "Systematic", "inputs": "Versioned historical data and reproducible research", "status": "research_only"},
    {"id": "price-action", "name": "Price Action & Trend Following", "group": "Technical", "inputs": "Timestamped OHLCV bars", "status": "awaiting_entitled_feed"},
    {"id": "defensive-trading", "name": "Defensive Trading", "group": "Risk", "inputs": "Exposure, volatility, liquidity and drawdown observations", "status": "specification_only"},
    {"id": "systematic-macro", "name": "Systematic Macro Trading", "group": "Macro", "inputs": "Macro time series and market observations", "status": "awaiting_sources"},
    {"id": "turtle-trend", "name": "Trend Following (Turtle)", "group": "Systematic", "inputs": "Historical OHLCV and contract metadata", "status": "research_only"},
    {"id": "top-down-macro", "name": "Top-Down Macro", "group": "Macro", "inputs": "Global macro, sector and instrument datasets", "status": "awaiting_sources"},
    {"id": "smc-ict", "name": "SMC + ICT", "group": "Price Structure", "inputs": "OHLCV with session/timezone metadata", "status": "research_only"},
    {"id": "crt-tbs", "name": "CRT + TBS", "group": "Price Structure", "inputs": "OHLCV and explicit user-defined methodology", "status": "methodology_review"},
    {"id": "volume", "name": "Market Volume", "group": "Market Activity", "inputs": "Exchange-reported volume and trade records", "status": "awaiting_entitled_feed"},
    {"id": "supply-demand", "name": "Demand & Supply", "group": "Price Structure", "inputs": "Historical OHLCV and documented zone rules", "status": "research_only"},
    {"id": "market-structure", "name": "Market Structure", "group": "Price Structure", "inputs": "OHLCV and swing/structure definitions", "status": "research_only"},
    {"id": "trends-phases", "name": "Trends & Phases", "group": "Price Structure", "inputs": "OHLCV and documented regime rules", "status": "research_only"},
    {"id": "fundamental", "name": "Fundamental Analysis", "group": "Company Research", "inputs": "Licensed filings, financial statements and corporate actions", "status": "awaiting_sources"},
    {"id": "technical", "name": "Technical Analysis", "group": "Technical", "inputs": "Provider-sourced OHLCV", "status": "research_only"},
    {"id": "intraday", "name": "Intraday Research", "group": "Time Horizon", "inputs": "Intraday bars/trades and exchange calendar", "status": "awaiting_entitled_feed"},
    {"id": "scalping", "name": "Scalping Research", "group": "Time Horizon", "inputs": "Low-latency trades/quotes and realistic fees", "status": "awaiting_entitled_feed"},
    {"id": "swing", "name": "Swing Research", "group": "Time Horizon", "inputs": "Daily/intraday OHLCV", "status": "research_only"},
    {"id": "positional", "name": "Positional Research", "group": "Time Horizon", "inputs": "Daily/weekly OHLCV and fundamentals", "status": "research_only"},
    {"id": "momentum", "name": "Momentum Analysis", "group": "Technical", "inputs": "Historical prices and volume", "status": "research_only"},
    {"id": "delivery", "name": "Delivery / Cash Market", "group": "Market Activity", "inputs": "Exchange delivery statistics where published/licensed", "status": "awaiting_sources"},
    {"id": "risk", "name": "Risk Management", "group": "Risk", "inputs": "Observed positions/exposures and market history", "status": "specification_only"},
    {"id": "stop-loss", "name": "Stop-Loss Concepts", "group": "Risk", "inputs": "Educational risk-rule parameters", "status": "educational_only"},
    {"id": "leverage", "name": "Leverage & Margin Risk", "group": "Risk", "inputs": "Exchange/broker published margin rules", "status": "educational_only"},
    {"id": "markowitz", "name": "Modern Portfolio Theory", "group": "Quant", "inputs": "Aligned real historical returns", "status": "analytics_available"},
    {"id": "volatility-clustering", "name": "Volatility Clustering", "group": "Quant", "inputs": "Real historical return observations", "status": "analytics_available"},
    {"id": "implied-volatility", "name": "Implied Volatility Surface", "group": "Options", "inputs": "Observed option chain, quotes, expiry and underlying price", "status": "specification_only"},
]

@app.get("/", include_in_schema=False)
async def dashboard():
    return FileResponse(ROOT / "frontend" / "index.html")

@app.get("/api/health")
async def health():
    provider = get_provider()
    return {
        "status": "ok", "service": "ADHEERA AI", "version": "0.3.0",
        "market_data": "configured" if provider else "not_configured",
        "provider": provider.name if provider else None,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "execution_enabled": False, "synthetic_market_data_enabled": False,
    }

@app.get("/api/workspace")
async def workspace():
    provider = get_provider()
    return {
        "name": "ADHEERA AI",
        "mode": "read_only_market_research",
        "market_data_status": "provider_configured_but_entitlement_unverified" if provider else "not_configured",
        "provider": provider.name if provider else None,
        "live_data": "not_connected",
        "historical_data": "not_connected",
        "coverage": MARKET_UNIVERSE,
        "analysis_panels": len(ANALYSIS_PANELS),
        "execution_enabled": False,
        "synthetic_data_enabled": False,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }

@app.get("/api/markets")
async def markets():
    return {
        "domains": MARKET_UNIVERSE,
        "coverage_status": "provider_dependent",
        "live_data": "not_configured",
        "historical_data": "not_configured",
        "requested_history_target": "16_years_1_minute_where_available",
        "storage_targets": ["Parquet", "CSV"],
        "note": "A listed market domain is not proof of live or historical coverage. Verify provider dataset, venue, symbol, interval, entitlement and license.",
    }

@app.get("/api/analysis/panels")
async def analysis_panels():
    return {
        "panels": ANALYSIS_PANELS,
        "count": len(ANALYSIS_PANELS),
        "execution_enabled": False,
        "note": "Panel availability is data- and entitlement-dependent; unavailable feeds are not replaced with generated data.",
    }

@app.get("/api/research/modules")
async def research_modules():
    return {
        "modules": [
            {"id": "markowitz", "name": "Modern Portfolio Theory", "status": "analytics_available", "requires": "aligned real historical price observations"},
            {"id": "volatility-clustering", "name": "Volatility Clustering", "status": "analytics_available", "requires": "real historical return observations"},
            {"id": "implied-volatility-surface", "name": "Implied Volatility Surface", "status": "specification_only", "requires": "licensed observed option-chain data and quote timestamps"},
            {"id": "monte-carlo", "name": "Monte Carlo Simulation", "status": "disabled_by_project_policy", "requires": "not enabled"},
        ],
        "execution_enabled": False, "synthetic_market_data_enabled": False,
    }

@app.get("/api/quote/{symbol}")
async def quote(symbol: str):
    provider = get_provider()
    if provider is None:
        raise HTTPException(status_code=503, detail={"code": "market_data_not_configured", "message": "No real market-data provider is configured. No synthetic quote is returned."})
    try:
        return await provider.get_quote(symbol.upper())
    except Exception as exc:
        raise HTTPException(status_code=502, detail={"code": "provider_error", "message": str(exc)})

@app.get("/api/history/{symbol}")
async def history(symbol: str, interval: str = Query(default="1d", min_length=2, max_length=8), start: datetime = Query(...), end: datetime = Query(...)):
    if start >= end:
        raise HTTPException(status_code=400, detail="start must be earlier than end")
    provider = get_provider()
    if provider is None:
        raise HTTPException(status_code=503, detail={"code": "market_data_not_configured", "message": "No historical-data provider is configured. No synthetic bars are returned."})
    try:
        return await provider.get_history(symbol.upper(), interval, start, end)
    except Exception as exc:
        raise HTTPException(status_code=502, detail={"code": "provider_error", "message": str(exc)})
