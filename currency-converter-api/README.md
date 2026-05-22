# Currency Converter API

A Python FastAPI microservice that converts USD to INR using a hardcoded multiplier of 83.

## Quick Start

### Prerequisites
- Python 3.12+
- pip

### Installation

bash
pip install -r requirements.txt


### Run Locally

bash
uvicorn app.main:app --reload


Access the API at [http://localhost:8000](http://localhost:8000). Interactive docs at [http://localhost:8000/docs](http://localhost:8000/docs).

### Docker

bash
docker build -t currency-converter-api .
docker run -p 8000:8000 currency-converter-api


## Endpoints

| Method | Path       | Description                          |
|--------|------------|--------------------------------------|
| GET    | `/convert` | Convert USD to INR (query param `usd`) |
| GET    | `/health`  | Health check                         |

### `/convert` Example


GET /convert?usd=100


Response:

{
  "usd": 100.0,
  "inr": 8300.0
}


## ADR Compliance

- **ADR-001**: FastAPI chosen as web framework.
- **ADR-002**: Containerized with Docker.
