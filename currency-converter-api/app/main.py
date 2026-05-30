"""
Currency Converter API

A FastAPI microservice that converts USD to INR using a hardcoded multiplier of 83.
"""

import logging
import time
from fastapi import FastAPI, Query, HTTPException, Request
from pydantic import BaseModel, Field

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = FastAPI(
    title="Currency Converter API",
    description="Converts USD to INR using a fixed multiplier of 83.",
    version="1.0.0",
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = int((time.time() - start_time) * 1000)
    logging.info(f"{request.method} {request.url.path} {response.status_code} {duration}ms")
    return response


class ConversionResponse(BaseModel):
    usd: float = Field(..., description="Amount in US Dollars")
    inr: float = Field(..., description="Equivalent amount in Indian Rupees")



@app.get("/convert", response_model=ConversionResponse, summary="Convert USD to INR")
async def convert_currency(
    usd: float = Query(..., gt=0, description="Amount in USD (must be positive)")
):
    """
    Converts the given USD amount to INR using a hardcoded multiplier of 83.

    - **usd**: Amount in US Dollars (positive float)

    Returns JSON with `usd` and `inr` fields.
    """
    if usd <= 0:
        raise HTTPException(status_code=400, detail="USD amount must be positive")
    inr = usd * 83.0
    return ConversionResponse(usd=usd, inr=inr)


@app.get("/health", summary="Health check")
async def health():
    return {"status": "healthy"}
