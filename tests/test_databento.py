import pytest
from backend.providers.databento import DatabentoProvider, DatabentoApprovalRequired


def test_databento_history_is_locked_without_adult_approval():
    provider = DatabentoProvider(api_key="not-a-real-key", adult_approved=False)
    with pytest.raises(DatabentoApprovalRequired):
        provider._require_approval()


def test_databento_history_is_locked_without_api_key():
    provider = DatabentoProvider(api_key="", adult_approved=True)
    with pytest.raises(DatabentoApprovalRequired):
        provider._require_approval()


def test_databento_live_quotes_are_not_enabled():
    provider = DatabentoProvider(api_key="", adult_approved=False)
    with pytest.raises(NotImplementedError):
        import asyncio
        asyncio.run(provider.get_quote("ES"))
