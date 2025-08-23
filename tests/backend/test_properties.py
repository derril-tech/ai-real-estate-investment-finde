"""
Backend tests for Properties API endpoints
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "service" in data
    assert "version" in data

def test_properties_search():
    """Test properties search endpoint"""
    response = client.get("/api/v1/properties/search")
    assert response.status_code == 200
    data = response.json()
    assert "properties" in data
    assert "pagination" in data

def test_properties_search_with_filters():
    """Test properties search with filters"""
    params = {
        "location": "Austin, TX",
        "property_type": "residential",
        "price_min": 200000,
        "price_max": 500000,
        "page": 1,
        "limit": 10
    }
    response = client.get("/api/v1/properties/search", params=params)
    assert response.status_code == 200
    data = response.json()
    assert "properties" in data
    assert "pagination" in data

def test_property_details():
    """Test property details endpoint"""
    # This would need a valid property ID from the database
    property_id = "test-property-id"
    response = client.get(f"/api/v1/properties/{property_id}")
    # Should return 404 for non-existent property
    assert response.status_code == 404

def test_underwriting_endpoints():
    """Test underwriting endpoints"""
    response = client.get("/api/v1/underwriting")
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
