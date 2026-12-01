# Python CI/CD Demo – Task Manager API

A Python REST API project demonstrating an automated Continuous Integration and Continuous Deployment (CI/CD) pipeline using GitHub Actions, Docker, GitHub Container Registry (GHCR), and Render.

## Project Overview

This project demonstrates how to develop, test, package, and automatically deploy a Python application using modern DevOps practices.

The application is a simple Task Manager API built with FastAPI. It supports creating, retrieving, updating, and deleting tasks.

Every push to the `main` branch triggers an automated pipeline that:

1. Runs code quality checks using Ruff.
2. Executes automated tests using Pytest.
3. Builds a Docker image.
4. Publishes the image to GitHub Container Registry.
5. Triggers deployment to Render.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| FastAPI | REST API framework |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Ruff | Code quality and formatting |
| Docker | Application containerization |
| GitHub Actions | CI/CD automation |
| GitHub Container Registry | Docker image storage |
| Render | Application hosting |
| Git | Version control |

## Live Application

**Base URL:** https://python-cicd-demo-latest.onrender.com

**API Documentation (Swagger):** https://python-cicd-demo-latest.onrender.com/docs

**Health Check:** https://python-cicd-demo-latest.onrender.com/health

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Application health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a specific task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/arnoldazeem2008/python-cicd-demo.git
cd python-cicd-demo
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python -m uvicorn app.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

Run Ruff linting:

```bash
python -m ruff check .
```

Check code formatting:

```bash
python -m ruff format --check .
```

## CI/CD Pipeline

The GitHub Actions workflow is located at:

`.github/workflows/ci.yml`

The pipeline performs the following steps:

1. Checks out the source code.
2. Sets up Python 3.11.
3. Installs project dependencies.
4. Runs Ruff linting and formatting checks.
5. Executes automated tests.
6. Builds and publishes the Docker image to GHCR.
7. Triggers a Render deployment after successful image publication.

The Docker image is published to:

`ghcr.io/arnoldazeem2008/python-cicd-demo`

The Render Deploy Hook is stored securely as a GitHub Actions repository secret.

## Project Structure

```text
python-cicd-demo/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_main.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .dockerignore
├── Dockerfile
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Learning Objectives

This project demonstrates practical experience with:

- Python REST API development.
- Automated software testing.
- Code quality enforcement.
- Docker image creation.
- CI/CD pipeline design.
- GitHub Actions workflow automation.
- Container registry management.
- Cloud application deployment.
- Secure management of deployment secrets.

## Future Improvements

- Add persistent database storage.
- Introduce authentication and authorization.
- Add integration test coverage.
- Improve monitoring and logging.
- Add deployment notifications.

---

**Author:** [arnoldazeem2008](https://github.com/arnoldazeem2008)