"""Guarded Databento historical adapter.

This module never makes a request unless the adult account-holder approval
gate is explicitly enabled and an API key is present. It does not enable live
streaming or broker execution.
"""
from datetime import datetime
import json
import os
from typing import Any

from .base import MarketDataProvider


class DatabentoApprovalRequired(RuntimeError):
    pass


class DatabentoProvider(MarketDataProvider):
    name = "databento"

    def __init__(self, api_key: str | None = None, adult_approved: bool | None = None):
        self.api_key = api_key if api_key is not None else os.getenv("DATABENTO_API_KEY", "")
        raw_approval = os.getenv("DATABENTO_ADULT_APPROVED", "false").lower() == "true"
        self.adult_approved = raw_approval if adult_approved is None else adult_approved

    def _require_approval(self) -> None:
        if not self.adult_approved:
            raise DatabentoApprovalRequired(
                "Historical data requests are locked pending adult account-holder approval."
            )
        if not self.api_key:
            raise DatabentoApprovalRequired(
                "Databento API key is not configured; no request was made."
            )

    async def get_quote(self, symbol: str) -> dict[str, Any]:
        raise NotImplementedError(
            "Databento live streaming is not enabled in this milestone."
        )

    async def get_history(
        self, symbol: str, interval: str, start: datetime, end: datetime
    ) -> dict[str, Any]:
        self._require_approval()
        import databento as db

        client = db.Historical(self.api_key)
        data = client.timeseries.get_range(
            dataset=os.getenv("DATABENTO_DATASET", "GLBX.MDP3"),
            symbols=[symbol],
            schema=interval,
            start=start.isoformat(),
            end=end.isoformat(),
        )
        frame = data.to_df()
        records = json.loads(frame.to_json(orient="records", date_format="iso"))
        return {
            "symbol": symbol,
            "interval": interval,
            "provider": self.name,
            "dataset": os.getenv("DATABENTO_DATASET", "GLBX.MDP3"),
            "source": "Databento historical API",
            "requested_start": start.isoformat(),
            "requested_end": end.isoformat(),
            "bar_count": len(records),
            "bars": records,
            "live": False,
        }
