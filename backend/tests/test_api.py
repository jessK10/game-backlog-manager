"""Tests for the Game Backlog Manager API."""

import json
import os
import pytest
from pathlib import Path
from fastapi.testclient import TestClient

# Ensure we use a test data file
from app import storage

# Override the data file path for testing
TEST_DATA_FILE = storage.APP_DIR / "test_data.json"


@pytest.fixture(autouse=True)
def setup_test_data():
    """Set up fresh test data before each test."""
    # Point storage to test file
    original_data_file = storage.DATA_FILE
    storage.DATA_FILE = TEST_DATA_FILE
    
    # Remove existing test data
    if TEST_DATA_FILE.exists():
        TEST_DATA_FILE.unlink()
    
    # Initialize from seed
    storage.initialize_data()
    
    yield
    
    # Cleanup
    if TEST_DATA_FILE.exists():
        TEST_DATA_FILE.unlink()
    
    # Restore original
    storage.DATA_FILE = original_data_file


@pytest.fixture
def client():
    """Create a test client."""
    from app.main import app
    return TestClient(app)


class TestGetTickets:
    """Tests for GET /tickets endpoint."""
    
    def test_returns_list(self, client):
        """GET /tickets should return a list."""
        response = client.get("/tickets")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_includes_seed_items(self, client):
        """GET /tickets should include seed items on first run."""
        response = client.get("/tickets")
        data = response.json()
        
        # Check we have the seed tickets
        ids = [t["id"] for t in data]
        assert 1001 in ids
        assert 1002 in ids
        assert 1003 in ids
        
        # Check first ticket content
        ticket_1001 = next(t for t in data if t["id"] == 1001)
        assert ticket_1001["title"] == "Player sometimes falls through platform"
        assert ticket_1001["type"] == "bug"
        assert ticket_1001["status"] == "open"
        assert ticket_1001["severity"] == "high"


class TestUpdateTicket:
    """Tests for PUT /tickets/{id} endpoint."""
    
    def test_update_success(self, client):
        """PUT /tickets/{id} should update ticket fields."""
        update_data = {
            "status": "done",
            "severity": "low",
            "assignee": "bob"
        }
        response = client.put("/tickets/1001", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1001
        assert data["status"] == "done"
        assert data["severity"] == "low"
        assert data["assignee"] == "bob"
        # Title should be unchanged
        assert data["title"] == "Player sometimes falls through platform"
    
    def test_invalid_status_triggers_validation_error(self, client):
        """PUT with invalid status should return 422."""
        update_data = {
            "status": "invalid_status",
            "severity": "low",
            "assignee": "none"
        }
        response = client.put("/tickets/1001", json=update_data)
        assert response.status_code == 422
    
    def test_invalid_severity_triggers_validation_error(self, client):
        """PUT with invalid severity should return 422."""
        update_data = {
            "status": "open",
            "severity": "critical",  # not allowed
            "assignee": "none"
        }
        response = client.put("/tickets/1001", json=update_data)
        assert response.status_code == 422
    
    def test_unknown_field_triggers_validation_error(self, client):
        """PUT with unknown fields should return 422 (extra=forbid)."""
        update_data = {
            "status": "open",
            "severity": "low",
            "assignee": "none",
            "unknown_field": "value"
        }
        response = client.put("/tickets/1001", json=update_data)
        assert response.status_code == 422
    
    def test_unknown_id_returns_404(self, client):
        """PUT to unknown ticket ID should return 404."""
        update_data = {
            "status": "open",
            "severity": "low",
            "assignee": "none"
        }
        response = client.put("/tickets/9999", json=update_data)
        assert response.status_code == 404


class TestCreateTicket:
    """Tests for POST /tickets endpoint."""
    
    def test_create_returns_201(self, client):
        """POST /tickets should return 201 on success."""
        create_data = {
            "title": "New test ticket",
            "type": "feature"
        }
        response = client.post("/tickets", json=create_data)
        assert response.status_code == 201
    
    def test_create_returns_id_greater_than_max_seed(self, client):
        """POST /tickets should generate ID > max seed ID (1003)."""
        create_data = {
            "title": "New test ticket",
            "type": "bug"
        }
        response = client.post("/tickets", json=create_data)
        data = response.json()
        
        assert data["id"] > 1003
        assert data["title"] == "New test ticket"
        assert data["type"] == "bug"
        # Should have defaults
        assert data["status"] == "open"
        assert data["severity"] == "medium"
        assert data["assignee"] == "none"
    
    def test_create_invalid_type_returns_422(self, client):
        """POST with invalid type should return 422."""
        create_data = {
            "title": "New ticket",
            "type": "enhancement"  # not allowed
        }
        response = client.post("/tickets", json=create_data)
        assert response.status_code == 422
    
    def test_create_missing_title_returns_422(self, client):
        """POST without title should return 422."""
        create_data = {
            "type": "bug"
        }
        response = client.post("/tickets", json=create_data)
        assert response.status_code == 422
