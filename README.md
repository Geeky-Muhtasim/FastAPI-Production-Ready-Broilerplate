# FastAPI SOLID Architecture Boilerplate

A production-ready FastAPI boilerplate implementing **SOLID principles** and **Clean Architecture** patterns. Perfect for building scalable, maintainable backend applications including ERP systems, SaaS platforms, and enterprise solutions.

## 🏗️ Architecture Overview

This boilerplate follows **Ports & Adapters (Hexagonal Architecture)** with clear separation of concerns:

- **Domain Layer**: Pure business logic, framework-independent
- **Infrastructure Layer**: External concerns (database, external APIs)
- **Presentation Layer**: Thin API layer (FastAPI routers)
- **Core Layer**: Shared utilities and cross-cutting concerns

## ✨ Key Features

- ✅ **SOLID Principles**: SRP, OCP, LSP, ISP, DIP implementation
- ✅ **Clean Architecture**: Domain-driven design with ports & adapters
- ✅ **Unit of Work**: Transaction management with automatic rollback
- ✅ **Dual Database Support**: Sync (default) and Async (opt-in) adapters
- ✅ **Comprehensive Testing**: Unit, integration, and API tests
- ✅ **Security**: JWT authentication, password hashing, CORS
- ✅ **Monitoring**: Request ID tracking, structured logging, rate limiting
- ✅ **Docker Support**: Containerization with Docker Compose
- ✅ **CI/CD**: GitHub Actions for automated testing and deployment
- ✅ **Development Tools**: Pre-commit hooks, linting, formatting

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 13+
- Docker (optional)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd fastapi-solid-boilerplate
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

6. **Start the application**
   ```bash
   uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
   ```

7. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc
   - Health Check: http://localhost:8000/health

## 🧪 Testing

Run the complete test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_users.py

# Run with verbose output
pytest -v
```

## 🐳 Docker Support

### Development with Docker

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Docker

```bash
# Build production image
docker build -f Dockerfile.prod -t fastapi-solid-app .

# Run production container
docker run -p 8000:8000 fastapi-solid-app
```

## 📁 Project Structure

```
src/
├── auth/                    # Authentication & authorization
│   ├── deps.py             # Dependency injection for auth
│   └── security.py         # Password hashing, JWT tokens
├── core/                    # Core utilities & cross-cutting concerns
│   ├── config.py           # Application configuration
│   ├── di.py               # Dependency injection container
│   ├── exceptions/          # Error handling
│   │   ├── errors.py       # Custom exception classes
│   │   └── handlers.py     # Exception handlers
│   ├── logging/            # Logging configuration
│   │   └── logger.py       # Structured logging setup
│   ├── middleware/         # Custom middleware
│   │   └── request_id.py   # Request ID tracking
│   └── rate_limit/         # Rate limiting
│       └── limiter.py      # Rate limiter configuration
├── domain/                  # Business logic (framework-free)
│   ├── entities/           # Domain entities (dataclasses)
│   │   ├── todo.py         # Todo entity
│   │   └── user.py         # User entity
│   ├── ports/              # Repository interfaces (Protocols)
│   │   ├── todo_repo.py    # Todo repository interface
│   │   ├── uow.py          # Unit of Work interface
│   │   └── user_repo.py    # User repository interface
│   └── use_cases/          # Business use cases
│       ├── register_user.py # User registration logic
│       └── todos.py        # Todo management logic
├── infrastructure/         # External concerns
│   ├── db/                 # Database configuration
│   │   ├── async_session.py # Async database session
│   │   └── sync_session.py  # Sync database session
│   ├── models/             # SQLAlchemy ORM models
│   │   ├── base.py         # Base model class
│   │   ├── todo.py         # Todo ORM model
│   │   └── user.py         # User ORM model
│   ├── repositories/       # Repository implementations
│   │   ├── asyncio/       # Async repository implementations
│   │   └── sync/          # Sync repository implementations
│   └── uow/               # Unit of Work implementations
│       ├── async_uow.py   # Async UoW
│       └── sync_uow.py    # Sync UoW
├── presentation/          # API layer
│   ├── api.py            # Router composition
│   └── http/             # FastAPI routers & DTOs
│       ├── todos_router.py # Todo endpoints
│       ├── todos_schemas.py # Todo DTOs
│       ├── users_router.py # User endpoints
│       └── users_schemas.py # User DTOs
└── main.py               # Application entry point

tests/                    # Test suite
├── conftest.py          # Test configuration & fixtures
├── test_repositories.py # Repository tests
├── test_todos.py       # Todo API tests
├── test_use_cases.py   # Use case tests
└── test_users.py       # User API tests

# Configuration files
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore rules
├── .pre-commit-config.yaml # Pre-commit hooks
├── alembic.ini         # Database migration config
├── docker-compose.yml  # Docker Compose configuration
├── Dockerfile          # Development Docker image
├── Dockerfile.prod     # Production Docker image
├── Makefile           # Development commands
├── pyproject.toml     # Project configuration
└── requirements.txt   # Python dependencies
```

## 🔧 Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Application
APP_NAME="FastAPI SOLID Boilerplate"
ENV=development
DEBUG=true

# Security
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Database
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASS=postgres
DB_NAME=app_db
DB_ASYNC=false

# CORS
CORS_ORIGINS=["http://localhost:3000"]

# Rate Limiting
RATE_LIMIT_DEFAULT=60/minute
```

### Database Configuration

The boilerplate supports both sync and async database operations:

- **Sync (Default)**: Uses `psycopg` with SQLAlchemy ORM
- **Async (Optional)**: Set `DB_ASYNC=true` to enable async adapters

## 🏢 Extending for ERP Applications

This boilerplate is perfect for ERP systems. Here's how to add new modules:

### 1. Add New Entity

```python
# src/domain/entities/customer.py
@dataclass(slots=True)
class Customer:
    id: Optional[int]
    company_name: str
    contact_person: str
    email: str
    phone: str
    billing_address: str
    credit_limit: float
    is_active: bool = True
```

### 2. Define Repository Interface

```python
# src/domain/ports/customer_repo.py
class ICustomerRepository(Protocol):
    def create(self, customer: Customer) -> Customer: ...
    def get_by_id(self, id: int) -> Optional[Customer]: ...
    def list_by_company(self, company_name: str) -> list[Customer]: ...
```

### 3. Implement Repository

```python
# src/infrastructure/repositories/sync/customers.py
class SyncCustomerRepository(CrudRepository[CustomerORM], ICustomerRepository):
    def create(self, customer: Customer) -> Customer:
        # Implementation follows same pattern
        pass
```

### 4. Create Use Cases

```python
# src/domain/use_cases/customers.py
class CreateCustomerUC:
    def __init__(self, uow: IUnitOfWork, repo: ICustomerRepository):
        self.uow = uow
        self.repo = repo
    
    def execute(self, args: CreateCustomerInput) -> Customer:
        with self.uow:
            customer = Customer(**args.model_dump())
            created = self.repo.create(customer)
            self.uow.commit()
            return created
```

### 5. Add API Endpoints

```python
# src/presentation/http/customers_router.py
@router.post("/", response_model=CustomerOut)
def create_customer(payload: CustomerCreate, session = Depends(get_session)):
    uow = get_uow()
    customer_repo = get_customer_repository(session)
    uc = CreateCustomerUC(uow=uow, repo=customer_repo)
    return uc.execute(CreateCustomerInput(**payload.model_dump()))
```

## 🔒 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: Bcrypt password hashing
- **CORS Protection**: Configurable CORS policies
- **Rate Limiting**: Request rate limiting
- **Request ID Tracking**: Request tracing for security audits

## 📊 Monitoring & Observability

- **Structured Logging**: JSON-formatted logs with request IDs
- **Health Checks**: Application health monitoring
- **Request Tracing**: End-to-end request tracking
- **Error Handling**: Centralized error handling and reporting

## 🚀 Deployment

### Production Checklist

- [ ] Set `DEBUG=false` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Configure production database
- [ ] Set up proper CORS origins
- [ ] Enable rate limiting
- [ ] Configure logging levels
- [ ] Set up monitoring and alerting

### Docker Production

```bash
# Build production image
docker build -f Dockerfile.prod -t your-app:latest .

# Run with environment variables
docker run -d \
  -p 8000:8000 \
  -e DEBUG=false \
  -e SECRET_KEY=your-production-secret \
  -e DB_HOST=your-db-host \
  your-app:latest
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- FastAPI team for the excellent framework
- SQLAlchemy team for the ORM
- All contributors who helped improve this boilerplate

## 📞 Support

- 📧 Email: support@yourcompany.com
- 💬 Discord: [Join our community](https://discord.gg/your-server)
- 📖 Documentation: [Full documentation](https://docs.yourcompany.com)
- 🐛 Issues: [GitHub Issues](https://github.com/your-username/fastapi-solid-boilerplate/issues)