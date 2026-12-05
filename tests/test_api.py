from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)


def test_health_is_explicit_about_unconfigured_data():
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["market_data"] == "not_configured"
    assert body["execution_enabled"] is False


def test_quote_does_not_return_fake_data_without_provider():
    response = client.get("/api/quote/RELIANCE")
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "market_data_not_configured"


def test_markets_reports_provider_dependent_coverage():
    body = client.get("/api/markets").json()
    assert body["coverage_status"] == "provider_dependent"
    assert body["live_data"] == "not_configured"
