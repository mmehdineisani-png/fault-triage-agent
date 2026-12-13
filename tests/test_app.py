from types import SimpleNamespace as NS

from fastapi.testclient import TestClient

from app.main import app, get_client
from app.search import search


class FakeClient:
    """Asks for one search, then answers. No API key needed."""

    def __init__(self):
        self.calls = 0
        self.messages = self

    def create(self, **kwargs):
        self.calls += 1
        if self.calls == 1:
            block = NS(type="tool_use", id="t1", input={"query": "signal lamp failure"})
            return NS(stop_reason="tool_use", content=[block])
        return NS(stop_reason="end_turn", content=[NS(type="text", text="Check the fuse.")])


def test_search_finds_section():
    assert search("point machine end position")[0]["title"].startswith("Point machine")


def test_search_no_match():
    assert search("coffee") == []


def test_triage_endpoint():
    app.dependency_overrides[get_client] = FakeClient
    response = TestClient(app).post("/triage", json={"text": "Signal lamp is dark"})
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert "Signal lamp failure" in response.json()["sources"]


def test_short_report_rejected():
    assert TestClient(app).post("/triage", json={"text": "x"}).status_code == 422
