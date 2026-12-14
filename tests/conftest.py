import pytest
from fastapi.testclient import TestClient

import src.app as app_module


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(
        app_module,
        "activities",
        {
            "Chess Club": {
                "description": "Play chess",
                "schedule": "Fridays",
                "max_participants": 3,
                "participants": ["michael@mergington.edu", "daniel@mergington.edu"],
            },
            "Full Club": {
                "description": "A full activity",
                "schedule": "Mondays",
                "max_participants": 1,
                "participants": ["full@mergington.edu"],
            },
        },
    )
    with TestClient(app_module.app) as test_client:
        yield test_client
