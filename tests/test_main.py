from fastapi.testclient import TestClient

from app.main import app


def test_context_loads():
    with TestClient(app) as client:
        assert client is not None
