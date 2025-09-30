# FastAPI SOLID Architecture - Development Guide

## 🏗️ Architecture Principles

This boilerplate implements **Clean Architecture** with **SOLID principles**:

### SOLID Principles Implementation

1. **Single Responsibility Principle (SRP)**
   - Each class has one reason to change
   - Use cases handle single business operations
   - Repositories handle single data access concerns

2. **Open/Closed Principle (OCP)**
   - Open for extension, closed for modification
   - Add new entities without changing existing code
   - Extend functionality through interfaces

3. **Liskov Substitution Principle (LSP)**
   - Derived classes must be substitutable for base classes
   - Protocol implementations are interchangeable
   - Sync/async repositories follow same interface

4. **Interface Segregation Principle (ISP)**
   - Clients shouldn't depend on unused interfaces
   - Small, focused repository interfaces
   - Specific use case interfaces

5. **Dependency Inversion Principle (DIP)**
   - Depend on abstractions, not concretions
   - Domain layer depends on protocols, not implementations
   - Dependency injection through DI container

## 🎯 Adding New Features

### 1. Domain Entity

```python
# src/domain/entities/product.py
from dataclasses import dataclass
from typing import Optional
from decimal import Decimal

@dataclass(slots=True)
class Product:
    id: Optional[int]
    name: str
    description: str
    price: Decimal
    category_id: int
    is_active: bool = True
    created_at: Optional[datetime] = None
```

### 2. Repository Interface

```python
# src/domain/ports/product_repo.py
from typing import Protocol, Optional, List
from domain.entities.product import Product

class IProductRepository(Protocol):
    def create(self, product: Product) -> Product: ...
    def get_by_id(self, id: int) -> Optional[Product]: ...
    def list_by_category(self, category_id: int) -> List[Product]: ...
    def update(self, product: Product) -> Product: ...
    def delete(self, id: int) -> bool: ...
```

### 3. Use Case

```python
# src/domain/use_cases/products.py
from pydantic import BaseModel
from domain.entities.product import Product
from domain.ports.product_repo import IProductRepository
from domain.ports.uow import IUnitOfWork
from core.exceptions.errors import NotFoundError

class CreateProductInput(BaseModel):
    name: str
    description: str
    price: Decimal
    category_id: int

class CreateProductUC:
    def __init__(self, uow: IUnitOfWork, repo: IProductRepository):
        self.uow = uow
        self.repo = repo

    def execute(self, args: CreateProductInput) -> Product:
        with self.uow:
            product = Product(
                id=None,
                name=args.name,
                description=args.description,
                price=args.price,
                category_id=args.category_id
            )
            created = self.repo.create(product)
            self.uow.commit()
            return created
```

### 4. Infrastructure Implementation

```python
# src/infrastructure/models/product.py
from sqlalchemy import Integer, String, Numeric, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from .base import Base

class ProductORM(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(1000))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
```

```python
# src/infrastructure/repositories/sync/products.py
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.orm import Session
from domain.entities.product import Product
from domain.ports.product_repo import IProductRepository
from infrastructure.models.product import ProductORM
from ._base import CrudRepository

class SyncProductRepository(CrudRepository[ProductORM], IProductRepository):
    orm_model = ProductORM

    def __init__(self, session: Session):
        super().__init__(session)

    def _to_entity(self, row: ProductORM) -> Product:
        return Product(
            id=row.id,
            name=row.name,
            description=row.description,
            price=row.price,
            category_id=row.category_id,
            is_active=row.is_active
        )

    def create(self, product: Product) -> Product:
        row = ProductORM(
            name=product.name,
            description=product.description,
            price=product.price,
            category_id=product.category_id,
            is_active=product.is_active
        )
        created = self.add(row)
        return self._to_entity(created)

    def get_by_id(self, id: int) -> Optional[Product]:
        row = self.session.execute(select(ProductORM).where(ProductORM.id == id)).scalar_one_or_none()
        return self._to_entity(row) if row else None

    def list_by_category(self, category_id: int) -> List[Product]:
        rows = self.session.execute(
            select(ProductORM).where(ProductORM.category_id == category_id)
        ).scalars().all()
        return [self._to_entity(r) for r in rows]
```

### 5. API Layer

```python
# src/presentation/http/products_schemas.py
from pydantic import BaseModel
from decimal import Decimal

class ProductCreate(BaseModel):
    name: str
    description: str
    price: Decimal
    category_id: int

class ProductOut(BaseModel):
    id: int
    name: str
    description: str
    price: Decimal
    category_id: int
    is_active: bool
    model_config = {"from_attributes": True}
```

```python
# src/presentation/http/products_router.py
from fastapi import APIRouter, Depends
from infrastructure.db.sync_session import SessionLocal
from core.di import get_uow
from domain.use_cases.products import CreateProductUC, CreateProductInput
from presentation.http.products_schemas import ProductCreate, ProductOut

router = APIRouter()

def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ProductOut, status_code=201)
def create_product(payload: ProductCreate, session = Depends(get_session)):
    uow = get_uow()
    product_repo = get_product_repository(session)  # Add to DI
    uc = CreateProductUC(uow=uow, repo=product_repo)
    return uc.execute(CreateProductInput(**payload.model_dump()))
```

### 6. Update DI Container

```python
# src/core/di.py
def get_product_repository(session):
    return SyncProductRepository(session)
```

### 7. Add to API Router

```python
# src/presentation/api.py
from presentation.http.products_router import router as products_router

api.include_router(products_router, prefix="/products", tags=["products"])
```

## 🧪 Testing New Features

### 1. Repository Tests

```python
# tests/test_product_repository.py
import pytest
from src.infrastructure.repositories.sync.products import SyncProductRepository
from src.domain.entities.product import Product
from decimal import Decimal

class TestSyncProductRepository:
    def test_create_product(self, db_session):
        repo = SyncProductRepository(db_session)
        product = Product(
            id=None,
            name="Test Product",
            description="Test Description",
            price=Decimal("99.99"),
            category_id=1
        )
        
        created = repo.create(product)
        
        assert created.id is not None
        assert created.name == "Test Product"
        assert created.price == Decimal("99.99")
```

### 2. Use Case Tests

```python
# tests/test_product_use_cases.py
import pytest
from src.domain.use_cases.products import CreateProductUC, CreateProductInput
from decimal import Decimal

class TestCreateProductUC:
    def test_execute_success(self, db_session):
        # Setup repositories and UoW
        # Execute use case
        # Assert results
        pass
```

### 3. API Tests

```python
# tests/test_products_api.py
import pytest
from fastapi import status

class TestProductEndpoints:
    def test_create_product_success(self, client):
        product_data = {
            "name": "Test Product",
            "description": "Test Description",
            "price": "99.99",
            "category_id": 1
        }
        
        response = client.post("/api/products/", json=product_data)
        
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "Test Product"
```

## 🔄 Database Migrations

### 1. Create Migration

```bash
alembic revision --autogenerate -m "Add products table"
```

### 2. Review Migration

```python
# alembic/versions/0002_add_products.py
def upgrade():
    op.create_table('products',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('description', sa.String(length=1000), nullable=True),
        sa.Column('price', sa.Numeric(precision=10, scale=2), nullable=False),
        sa.Column('category_id', sa.Integer(), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(['category_id'], ['categories.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_products_id'), 'products', ['id'], unique=False)
```

### 3. Apply Migration

```bash
alembic upgrade head
```

## 🚀 Best Practices

### 1. Error Handling

```python
# Use domain-specific exceptions
from core.exceptions.errors import NotFoundError, ConflictError

def get_product(self, id: int) -> Product:
    product = self.repo.get_by_id(id)
    if not product:
        raise NotFoundError(f"Product with id {id} not found")
    return product
```

### 2. Validation

```python
# Use Pydantic for input validation
class CreateProductInput(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: Decimal = Field(..., gt=0)
    category_id: int = Field(..., gt=0)
```

### 3. Logging

```python
# Add structured logging
from loguru import logger

def execute(self, args: CreateProductInput) -> Product:
    logger.info("Creating product", name=args.name, category_id=args.category_id)
    # ... business logic
    logger.info("Product created successfully", product_id=created.id)
```

### 4. Transaction Management

```python
# Always use Unit of Work for transactions
def execute(self, args: CreateProductInput) -> Product:
    with self.uow:
        # All operations in transaction
        product = self.repo.create(args)
        self.uow.commit()  # Only commit on success
        return product
    # Automatic rollback on exception
```

## 🔧 Development Tools

### Pre-commit Hooks

```bash
# Install pre-commit hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

### Code Formatting

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/
```

### Linting

```bash
# Run linter
ruff check src/ tests/

# Fix issues
ruff check --fix src/ tests/
```

### Type Checking

```bash
# Run type checker
mypy src/
```

## 📊 Performance Considerations

### 1. Database Queries

```python
# Use eager loading for related data
def get_product_with_category(self, id: int) -> Product:
    row = self.session.execute(
        select(ProductORM).options(joinedload(ProductORM.category))
        .where(ProductORM.id == id)
    ).scalar_one_or_none()
```

### 2. Caching

```python
# Add caching layer
class CachedProductRepository:
    def __init__(self, repo: IProductRepository, cache: Cache):
        self.repo = repo
        self.cache = cache
    
    def get_by_id(self, id: int) -> Optional[Product]:
        cached = self.cache.get(f"product:{id}")
        if cached:
            return cached
        
        product = self.repo.get_by_id(id)
        if product:
            self.cache.set(f"product:{id}", product, ttl=3600)
        return product
```

### 3. Pagination

```python
# Implement pagination for large datasets
class PaginatedResult(BaseModel):
    items: List[Product]
    total: int
    page: int
    size: int
    pages: int

def list_products(self, page: int = 1, size: int = 20) -> PaginatedResult:
    offset = (page - 1) * size
    query = select(ProductORM).offset(offset).limit(size)
    # ... implementation
```
