# Contributing to FastAPI SOLID Boilerplate

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL 13+
- Docker (optional)
- Git

### Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/your-username/fastapi-solid-boilerplate.git
   cd fastapi-solid-boilerplate
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   make install-dev
   ```

4. **Setup pre-commit hooks**
   ```bash
   make pre-commit-install
   ```

5. **Setup environment**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

6. **Run database migrations**
   ```bash
   make migrate
   ```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
make test

# Run tests with coverage
make test-cov

# Run specific test file
pytest tests/test_users.py

# Run tests in watch mode
make test-watch
```

### Test Coverage

We aim for high test coverage. Please ensure new features include appropriate tests:

- **Unit tests**: Test individual functions and classes
- **Integration tests**: Test component interactions
- **API tests**: Test HTTP endpoints

## 📝 Code Style

### Formatting

We use automated code formatting tools:

```bash
# Format code
make format

# Check formatting
make lint
```

### Type Hints

All new code should include type hints:

```python
def example_function(param: str) -> int:
    """Example function with type hints."""
    return len(param)
```

### Documentation

- Use docstrings for all public functions and classes
- Follow Google docstring format
- Include type information in docstrings

## 🏗️ Architecture Guidelines

### SOLID Principles

When adding new features, ensure they follow SOLID principles:

1. **Single Responsibility**: Each class should have one reason to change
2. **Open/Closed**: Open for extension, closed for modification
3. **Liskov Substitution**: Derived classes must be substitutable
4. **Interface Segregation**: Clients shouldn't depend on unused interfaces
5. **Dependency Inversion**: Depend on abstractions, not concretions

### Adding New Features

1. **Domain Layer First**
   - Create entities in `src/domain/entities/`
   - Define ports (interfaces) in `src/domain/ports/`
   - Implement use cases in `src/domain/use_cases/`

2. **Infrastructure Layer**
   - Create ORM models in `src/infrastructure/models/`
   - Implement repositories in `src/infrastructure/repositories/`

3. **Presentation Layer**
   - Create schemas in `src/presentation/http/`
   - Create routers in `src/presentation/http/`

4. **Update DI Container**
   - Add new dependencies to `src/core/di.py`

### Example: Adding a New Entity

```python
# 1. Domain Entity
# src/domain/entities/product.py
@dataclass(slots=True)
class Product:
    id: Optional[int]
    name: str
    price: Decimal

# 2. Repository Interface
# src/domain/ports/product_repo.py
class IProductRepository(Protocol):
    def create(self, product: Product) -> Product: ...

# 3. Use Case
# src/domain/use_cases/products.py
class CreateProductUC:
    def __init__(self, uow: IUnitOfWork, repo: IProductRepository):
        # Implementation
        pass

# 4. ORM Model
# src/infrastructure/models/product.py
class ProductORM(Base):
    __tablename__ = "products"
    # Fields

# 5. Repository Implementation
# src/infrastructure/repositories/sync/products.py
class SyncProductRepository(CrudRepository[ProductORM], IProductRepository):
    # Implementation
    pass

# 6. API Schemas
# src/presentation/http/products_schemas.py
class ProductCreate(BaseModel):
    name: str
    price: Decimal

# 7. API Router
# src/presentation/http/products_router.py
@router.post("/", response_model=ProductOut)
def create_product(payload: ProductCreate):
    # Implementation
    pass
```

## 🔄 Pull Request Process

### Before Submitting

1. **Run all checks**
   ```bash
   make check-all
   ```

2. **Ensure tests pass**
   ```bash
   make test
   ```

3. **Update documentation** if needed

4. **Add/update tests** for new features

### Pull Request Guidelines

1. **Clear title and description**
   - Use conventional commit format: `feat: add product management`
   - Describe what changes and why

2. **Small, focused changes**
   - One feature/fix per PR
   - Keep PRs manageable for review

3. **Include tests**
   - New features must include tests
   - Bug fixes should include regression tests

4. **Update documentation**
   - Update README if needed
   - Add/update docstrings
   - Update API documentation

### Review Process

1. **Automated checks** must pass
2. **Code review** by maintainers
3. **Approval** from at least one maintainer
4. **Merge** after approval

## 🐛 Bug Reports

### Before Reporting

1. Check existing issues
2. Ensure you're using the latest version
3. Try to reproduce the issue

### Bug Report Template

```markdown
## Bug Description
Brief description of the bug

## Steps to Reproduce
1. Step one
2. Step two
3. Step three

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: [e.g., Windows 10]
- Python version: [e.g., 3.11.0]
- FastAPI version: [e.g., 0.115.0]

## Additional Context
Any other relevant information
```

## 💡 Feature Requests

### Before Requesting

1. Check existing issues and discussions
2. Consider if it fits the project's scope
3. Think about implementation approach

### Feature Request Template

```markdown
## Feature Description
Brief description of the feature

## Use Case
Why is this feature needed?

## Proposed Solution
How should this be implemented?

## Alternatives Considered
Other approaches you've considered

## Additional Context
Any other relevant information
```

## 📚 Documentation

### Contributing to Documentation

1. **README updates**: For major changes
2. **Code comments**: For complex logic
3. **API docs**: Auto-generated from docstrings
4. **Examples**: Add usage examples

### Documentation Standards

- Use clear, concise language
- Include code examples
- Keep documentation up-to-date
- Use proper markdown formatting

## 🔧 Development Tools

### Available Commands

```bash
make help              # Show all available commands
make install           # Install dependencies
make install-dev       # Install development dependencies
make test             # Run tests
make test-cov         # Run tests with coverage
make lint             # Run linter
make format           # Format code
make type-check       # Run type checker
make check-all        # Run all checks
make docker-up        # Start Docker services
make docker-down      # Stop Docker services
make migrate          # Run database migrations
make dev              # Start development server
```

### IDE Setup

#### VS Code

Recommended extensions:
- Python
- Pylance
- Black Formatter
- isort
- GitLens

#### PyCharm

Recommended plugins:
- Python
- Database Tools
- Docker

## 🏷️ Release Process

### Versioning

We follow [Semantic Versioning](https://semver.org/):
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

### Release Checklist

1. Update version in `pyproject.toml`
2. Update CHANGELOG.md
3. Run full test suite
4. Update documentation
5. Create release tag
6. Publish to PyPI (if applicable)

## 🤝 Community Guidelines

### Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Follow the golden rule

### Communication

- Use GitHub issues for bugs and features
- Use discussions for questions and ideas
- Be patient with responses
- Help others when you can

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and ideas
- **Documentation**: Check the README and docs/
- **Examples**: Look at existing code patterns

## 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to FastAPI SOLID Boilerplate! 🚀
