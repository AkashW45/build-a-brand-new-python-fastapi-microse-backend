import sys
import os
import time
import logging

# Ensure the app module can be imported from the sibling currency-converter-api directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'currency-converter-api'))

import pytest
from fastapi.testclient import TestClient
from app.main import app

# Add request logging middleware
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("uvicorn")

@app.middleware("http")
async def log_requests(request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    logger.info(
        f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}, Method: {request.method}, Path: {request.url.path}, Status: {response.status_code}, Response Time: {process_time:.0f}ms"
    )
    return response

client = TestClient(app)


def test_convert_with_valid_usd():
    """Happy path: convert a positive USD amount to INR."""
    response = client.get("/convert", params={"usd": 10})
    assert response.status_code == 200
    data = response.json()
    assert data["usd"] == 10.0
    assert data["inr"] == 830.0


def test_convert_with_zero_usd():
    """Error path: zero USD should be rejected by FastAPI's validation (gt=0)."""
    response = client.get("/convert", params={"usd": 0})
    assert response.status_code == 422  # Unprocessable Entity
    detail = response.json()
    assert detail["detail"][0]["msg"] == "ensure this value is greater than 0"


def test_convert_with_negative_usd():
    """Error path: negative USD should be rejected by FastAPI's validation (gt=0)."""
    response = client.get("/convert", params={"usd": -5})
    assert response.status_code == 422
    detail = response.json()
    assert detail["detail"][0]["msg"] == "ensure this value is greater than 0"


def test_convert_missing_usd():
    """Error path: missing required query parameter returns a validation error."""
    response = client.get("/convert")
    assert response.status_code == 422
    detail = response.json()
    assert any("field required" in err["msg"] for err in detail["detail"])


def test_convert_large_usd():
    """Edge case: very large USD amount still converts correctly."""
    large_value = 1e9
    response = client.get("/convert", params={"usd": large_value})
    assert response.status_code == 200
    data = response.json()
    assert data["usd"] == large_value
    assert data["inr"] == large_value * 83.0


def test_health_check():
    """Happy path: health endpoint returns healthy status."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}