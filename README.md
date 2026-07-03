# FastAPI Products CRUD REST API

This repository contains a simple, production-ready REST API for managing a "Products" resource. It is built using FastAPI, SQLAlchemy, SQLite, and Pydantic v2.

## Setup and Installation

### 1. Prerequisites
- Python 3.8+ installed on your system.

### 2. Virtual Environment Setup
Create and activate a virtual environment to isolate the project dependencies.

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On macOS / Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Package Installation
Install the required packages:
```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

## Running the Application

Start the local server using `uvicorn`:
```bash
uvicorn app.main:app --reload
```

The application will be accessible at:
- API endpoints: http://127.0.0.1:8000/items
- Interactive API Docs (Swagger UI): http://127.0.0.1:8000/docs

## Example Requests

### Create a Product (POST)
To create a new product, run the following raw `curl` command:

**Raw `curl` request:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/items' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Smartphone X",
  "description": "High-end smartphone with OLED display",
  "price": 999.99,
  "in_stock": true
}'
```

**Expected JSON Response:**
```json
{
  "name": "Smartphone X",
  "description": "High-end smartphone with OLED display",
  "price": 999.99,
  "in_stock": true,
  "id": 1
}
```

## Project Directory Structure

```text
fastapi-crud/
├── app/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── main.py
├── product_api_collection.json
└── README.md
```
