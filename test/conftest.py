
import pytest
from fastapi.testclient import TestClient

from app.main import app, reset_tasks


@pytest.fixture
def client():
    # Prepare a clean environment
    reset_tasks()

    # Create the test client
    with TestClient(app) as test_client:
        yield test_client

    # Clean up after the test
    reset_tasks()
