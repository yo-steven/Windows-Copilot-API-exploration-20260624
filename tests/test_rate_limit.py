"""Tests for rate limit behavior of the server."""

from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from server.api import app


@pytest.fixture
def client():
    return TestClient(app)


def test_rate_limit_exceeded(client):
    """When rate limit is exceeded, return 429 with proper error body."""
    # Patch the rate limiter to always indicate limit exceeded.
    with patch('server.api._rate_limiter.try_acquire', return_value=(False, 10.0)):
        response = client.post("/v1/chat/completions", json={
            "model": "copilot",
            "messages": [{"role": "user", "content": "test"}]
        })
    assert response.status_code == 429
    data = response.json()
    assert "error" in data
    assert data["error"]["type"] == "rate_limit_error"
    assert data["error"]["code"] == "rate_limit_exceeded"
    assert "Rate limit exceeded" in data["error"]["message"]
    assert "Retry-After" in response.headers
    # Check that limit and burst are present in error body (non-standard but helpful)
    assert "limit" in data["error"]
    assert "burst" in data["error"]
