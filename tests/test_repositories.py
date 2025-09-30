import pytest
from sqlalchemy.orm import Session
from src.domain.entities.user import User
from src.domain.entities.todo import Todo
from src.infrastructure.repositories.sync.users import SyncUserRepository
from src.infrastructure.repositories.sync.todos import SyncTodoRepository
from src.infrastructure.models.user import UserORM
from src.infrastructure.models.todo import TodoORM
from src.auth.security import get_password_hash

class TestSyncUserRepository:
    """Test sync user repository."""
    
    def test_create_user(self, db_session: Session):
        """Test user creation."""
        repo = SyncUserRepository(db_session)
        user = User(id=None, email="test@example.com", full_name="Test User")
        password_hash = get_password_hash("password123")
        
        created_user = repo.create(user, password_hash)
        
        assert created_user.id is not None
        assert created_user.email == "test@example.com"
        assert created_user.full_name == "Test User"
        assert created_user.is_active is True
    
    def test_get_by_email(self, db_session: Session):
        """Test getting user by email."""
        repo = SyncUserRepository(db_session)
        
        # Create user
        user = User(id=None, email="test@example.com", full_name="Test User")
        password_hash = get_password_hash("password123")
        repo.create(user, password_hash)
        
        # Get by email
        found_user = repo.get_by_email("test@example.com")
        
        assert found_user is not None
        assert found_user.email == "test@example.com"
        assert found_user.full_name == "Test User"
    
    def test_get_by_email_not_found(self, db_session: Session):
        """Test getting user by non-existent email."""
        repo = SyncUserRepository(db_session)
        
        found_user = repo.get_by_email("nonexistent@example.com")
        
        assert found_user is None

class TestSyncTodoRepository:
    """Test sync todo repository."""
    
    def test_create_todo(self, db_session: Session):
        """Test todo creation."""
        repo = SyncTodoRepository(db_session)
        todo = Todo(id=None, owner_id=1, title="Test Todo")
        
        created_todo = repo.create(todo)
        
        assert created_todo.id is not None
        assert created_todo.owner_id == 1
        assert created_todo.title == "Test Todo"
        assert created_todo.completed is False
    
    def test_list_by_owner(self, db_session: Session):
        """Test listing todos by owner."""
        repo = SyncTodoRepository(db_session)
        
        # Create multiple todos
        todo1 = Todo(id=None, owner_id=1, title="Todo 1")
        todo2 = Todo(id=None, owner_id=1, title="Todo 2")
        todo3 = Todo(id=None, owner_id=2, title="Todo 3")
        
        repo.create(todo1)
        repo.create(todo2)
        repo.create(todo3)
        
        # List todos for owner 1
        todos = repo.list_by_owner(1)
        
        assert len(todos) == 2
        assert all(todo.owner_id == 1 for todo in todos)
        assert todos[0].title in ["Todo 1", "Todo 2"]
        assert todos[1].title in ["Todo 1", "Todo 2"]
