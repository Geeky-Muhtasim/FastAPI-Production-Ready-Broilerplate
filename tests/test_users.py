import pytest
from fastapi import status
from tests.conftest import client, test_user_data

class TestUserRegistration:
    """Test user registration endpoints."""
    
    def test_register_user_success(self, client, test_user_data):
        """Test successful user registration."""
        response = client.post("/api/users/", json=test_user_data)
        
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["email"] == test_user_data["email"]
        assert data["full_name"] == test_user_data["full_name"]
        assert data["is_active"] is True
        assert "id" in data
    
    def test_register_user_duplicate_email(self, client, test_user_data):
        """Test registration with duplicate email."""
        # First registration
        client.post("/api/users/", json=test_user_data)
        
        # Second registration with same email
        response = client.post("/api/users/", json=test_user_data)
        
        assert response.status_code == status.HTTP_409_CONFLICT
        assert "Email already registered" in response.json()["detail"]
    
    def test_register_user_invalid_email(self, client):
        """Test registration with invalid email."""
        invalid_data = {
            "email": "invalid-email",
            "full_name": "Test User",
            "password": "testpassword123"
        }
        
        response = client.post("/api/users/", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_register_user_missing_fields(self, client):
        """Test registration with missing required fields."""
        incomplete_data = {
            "email": "test@example.com"
            # Missing full_name and password
        }
        
        response = client.post("/api/users/", json=incomplete_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

class TestUserLogin:
    """Test user login endpoints."""
    
    def test_login_success(self, client, test_user_data):
        """Test successful login."""
        # Register user first
        client.post("/api/users/", json=test_user_data)
        
        # Login
        response = client.post("/api/users/login", json=test_user_data)
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
    
    def test_login_nonexistent_user(self, client):
        """Test login with non-existent user."""
        login_data = {
            "email": "nonexistent@example.com",
            "password": "password123"
        }
        
        response = client.post("/api/users/login", json=login_data)
        assert response.status_code == status.HTTP_200_OK  # Creates user if not exists
