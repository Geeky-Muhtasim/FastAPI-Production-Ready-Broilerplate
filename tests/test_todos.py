import pytest
from fastapi import status
from tests.conftest import client, test_user_data, test_todo_data

class TestTodoEndpoints:
    """Test todo CRUD endpoints."""
    
    def test_create_todo_success(self, client, test_user_data, test_todo_data):
        """Test successful todo creation."""
        # Register user and get token
        client.post("/api/users/", json=test_user_data)
        login_response = client.post("/api/users/login", json=test_user_data)
        token = login_response.json()["access_token"]
        
        # Create todo
        headers = {"Authorization": f"Bearer {token}"}
        response = client.post("/api/todos/", json=test_todo_data, headers=headers)
        
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["title"] == test_todo_data["title"]
        assert data["completed"] is False
        assert "id" in data
    
    def test_create_todo_unauthorized(self, client, test_todo_data):
        """Test todo creation without authentication."""
        response = client.post("/api/todos/", json=test_todo_data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_list_todos_success(self, client, test_user_data, test_todo_data):
        """Test successful todo listing."""
        # Register user and get token
        client.post("/api/users/", json=test_user_data)
        login_response = client.post("/api/users/login", json=test_user_data)
        token = login_response.json()["access_token"]
        
        # Create a todo
        headers = {"Authorization": f"Bearer {token}"}
        client.post("/api/todos/", json=test_todo_data, headers=headers)
        
        # List todos
        response = client.get("/api/todos/", headers=headers)
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["title"] == test_todo_data["title"]
    
    def test_list_todos_unauthorized(self, client):
        """Test todo listing without authentication."""
        response = client.get("/api/todos/")
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

class TestHealthEndpoint:
    """Test health check endpoint."""
    
    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get("/health")
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "ok"
