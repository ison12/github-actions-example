import pytest
from django.test import Client
from rest_framework import status


@pytest.mark.django_db
class TestHelloWorldAPI:
    """
    Test cases for Hello World API endpoint.
    """

    def setup_method(self):
        """Set up test client."""
        self.client = Client()

    def test_hello_endpoint_returns_200(self):
        """Test that GET /api/hello returns 200 status code."""
        response = self.client.get("/api/hello")
        assert response.status_code == status.HTTP_200_OK

    def test_hello_endpoint_returns_json(self):
        """Test that GET /api/hello returns JSON response."""
        response = self.client.get("/api/hello")
        assert response["Content-Type"] == "application/json"

    def test_hello_endpoint_message_content(self):
        """Test that GET /api/hello returns correct message."""
        response = self.client.get("/api/hello")
        data = response.json()
        assert "message" in data
        assert data["message"] == "Hello, World!"

    def test_hello_endpoint_only_accepts_get(self):
        """Test that POST request is not allowed."""
        response = self.client.post("/api/hello")
        assert response.status_code in [
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_400_BAD_REQUEST,
        ]
