# Day 4: Introduction to FastAPI

This repository contains the code for an introductory project using **FastAPI** and **Uvicorn**, created as part of an internship learning module. It demonstrates how to set up and run a modern, fast (high-performance) web framework for building APIs with Python.

## Getting Started

### Prerequisites

To run this project, you need Python installed on your local machine. You will also need to install FastAPI and the ASGI server, Uvicorn.

You can install the required dependencies using `pip`:

```bash
pip install fastapi uvicorn
```
## Clone the repository:
```bash
git clone https://github.com/Arrush5/Intro-to-FastAPI.git
cd Intro-to-FastAPI
```
## Run the development server:
Start the Uvicorn server to run your FastAPI application. From inside your project directory, run:
```bash
uvicorn main:app --reload
```
(Note: If your primary Python file is named something other than main.py, replace main with your filename. Similarly, replace app if your FastAPI instance has a different variable name).

## View the API:
Once the server is running, open your web browser and navigate to the root endpoint:
http://127.0.0.1:8000

### Testing the API:
You can test the API endpoints using FastAPI's built-in tools or external API clients:

1. **Swagger UI** (Built-in): Navigate to http://127.0.0.1:8000/docs to use the interactive auto-generated documentation.

2. **ReDoc** (Built-in): Navigate to http://127.0.0.1:8000/redoc for alternative API documentation.

3. **Postman**:  Open the Postman desktop app or web client.

- - Create a new request and select the appropriate HTTP method (e.g., GET, POST, PUT, DELETE).

- - Enter your endpoint URL (e.g., http://127.0.0.1:8000/your-endpoint).

- - For POST or PUT requests, navigate to the "Body" tab, select "raw" and "JSON", and enter your request payload.

- - Click "Send" to execute the request and view the JSON response.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- Postman (API Testing)