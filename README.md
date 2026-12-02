# Smart Server Health Diagnostics API

## Description
This project checks system health using Python.
It collects CPU, RAM and disk usage and uses
AI to generate a diagnostic summary.

## Technologies
- Python
- FastAPI
- Psutil
- Gemini API

## Installation
Install dependencies:

pip install -r requirements.txt

## Configuration
Add your Gemini API key in the .env file.

## Run
uvicorn main:app --reload

## API Endpoint
GET /api/health-report

## Testing
Open http://127.0.0.1:8000/docs
and test the endpoint.