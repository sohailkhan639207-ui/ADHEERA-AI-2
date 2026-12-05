"""Provider registry; intentionally empty until a real provider is configured."""
from .base import MarketDataProvider

_provider: MarketDataProvider | None = None


def set_provider(provider: MarketDataProvider | None) -> None:
    global _provider
    _provider = provider


def get_provider() -> MarketDataProvider | None:
    return _provider
