import pytest
from src.domain.use_cases.register_user import RegisterUserUC, RegisterUserInput
from src.domain.use_cases.todos import CreateTodoUC, ListTodosUC, CreateTodoInput
from src.core.exceptions.errors import ConflictError
from tests.conftest import db_session

class TestRegisterUserUC:
    """Test register user use case."""
    
    def test_execute_success(self, db_session):
        """Test successful user registration."""
        from src.infrastructure.repositories.sync.users import SyncUserRepository
        from src.infrastructure.uow.sync_uow import SyncUnitOfWork
        
        # Mock session factory
        def session_factory():
            return db_session
        
        uow = SyncUnitOfWork(session_factory)
        user_repo = SyncUserRepository(db_session)
        
        uc = RegisterUserUC(uow=uow, user_repo=user_repo)
        
        input_data = RegisterUserInput(
            email="test@example.com",
            full_name="Test User",
            password="password123"
        )
        
        result = uc.execute(input_data)
        
        assert result.email == "test@example.com"
        assert result.full_name == "Test User"
        assert result.is_active is True
        assert result.id is not None
    
    def test_execute_duplicate_email(self, db_session):
        """Test registration with duplicate email."""
        from src.infrastructure.repositories.sync.users import SyncUserRepository
        from src.infrastructure.uow.sync_uow import SyncUnitOfWork
        
        def session_factory():
            return db_session
        
        uow = SyncUnitOfWork(session_factory)
        user_repo = SyncUserRepository(db_session)
        
        uc = RegisterUserUC(uow=uow, user_repo=user_repo)
        
        input_data = RegisterUserInput(
            email="test@example.com",
            full_name="Test User",
            password="password123"
        )
        
        # First registration
        uc.execute(input_data)
        
        # Second registration should fail
        with pytest.raises(ConflictError, match="Email already registered"):
            uc.execute(input_data)

class TestCreateTodoUC:
    """Test create todo use case."""
    
    def test_execute_success(self, db_session):
        """Test successful todo creation."""
        from src.infrastructure.repositories.sync.todos import SyncTodoRepository
        from src.infrastructure.uow.sync_uow import SyncUnitOfWork
        
        def session_factory():
            return db_session
        
        uow = SyncUnitOfWork(session_factory)
        todo_repo = SyncTodoRepository(db_session)
        
        uc = CreateTodoUC(uow=uow, repo=todo_repo)
        
        input_data = CreateTodoInput(
            owner_id=1,
            title="Test Todo"
        )
        
        result = uc.execute(input_data)
        
        assert result.owner_id == 1
        assert result.title == "Test Todo"
        assert result.completed is False
        assert result.id is not None

class TestListTodosUC:
    """Test list todos use case."""
    
    def test_execute_success(self, db_session):
        """Test successful todo listing."""
        from src.infrastructure.repositories.sync.todos import SyncTodoRepository
        from src.infrastructure.uow.sync_uow import SyncUnitOfWork
        
        def session_factory():
            return db_session
        
        uow = SyncUnitOfWork(session_factory)
        todo_repo = SyncTodoRepository(db_session)
        
        # Create some todos first
        create_uc = CreateTodoUC(uow=uow, repo=todo_repo)
        create_uc.execute(CreateTodoInput(owner_id=1, title="Todo 1"))
        create_uc.execute(CreateTodoInput(owner_id=1, title="Todo 2"))
        create_uc.execute(CreateTodoInput(owner_id=2, title="Todo 3"))
        
        # List todos for owner 1
        list_uc = ListTodosUC(uow=uow, repo=todo_repo)
        result = list_uc.execute(owner_id=1)
        
        assert len(result) == 2
        assert all(todo.owner_id == 1 for todo in result)
        assert result[0].title in ["Todo 1", "Todo 2"]
        assert result[1].title in ["Todo 1", "Todo 2"]
