# FastAPI Basics Practice

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-orange)

A simple FastAPI application built to practice backend fundamentals with Python.

## Project Purpose
This project was created to learn FastAPI basics: creating routes, handling GET and POST requests, working with path and query parameters, and building JSON responses.

## Key Features
- Root endpoint with a welcome message
- GET endpoints with path and query parameters
- POST endpoint to add items in memory
- JSON request and response handling
- Interactive API documentation at `/docs`

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/anushka746/fastapi_basics.git
cd fastapi_basics
```

### 2. Set up a virtual environment and install dependencies
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Run the FastAPI server
```bash
uvicorn createanapp:app --reload
```

### 4. Open your browser
Go to `http://127.0.0.1:8000` and explore the API docs at `/docs`.

## Technologies Used
- Python 3.8+
- FastAPI
- Uvicorn (ASGI server)

## Future Improvements
- Persist data using a database
- Add input validation and error handling
- Implement authentication
- Expand API endpoints
- Connect with a frontend interface

## Project Structure
```text
fastapi_basics/
├── createanapp.py
├── requirements.txt
└── README.md
```

## Author
Anushka Khare – Learning FastAPI and sharing progress on GitHub

 
