"""Provider contracts. Implementations must return source metadata and real provider data."""
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any


class MarketDataProvider(ABC):
    name: str

    @abstractmethod
    async def get_quote(self, symbol: str) -> dict[str, Any]:
        """Return a provider-sourced quote or raise a provider-specific exception."""
        raise NotImplementedError

    @abstractmethod
    async def get_history(
        self, symbol: str, interval: str, start: datetime, end: datetime
    ) -> dict[str, Any]:
        """Return provider-sourced historical bars and coverage metadata."""
        raise NotImplementedError
