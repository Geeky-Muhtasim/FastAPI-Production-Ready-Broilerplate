# Development Commands

.PHONY: help install test lint format type-check clean docker-up docker-down migrate

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

install-dev: ## Install development dependencies
	pip install -r requirements-dev.txt

test: ## Run tests
	pytest

test-cov: ## Run tests with coverage
	pytest --cov=src --cov-report=html --cov-report=term

test-watch: ## Run tests in watch mode
	pytest-watch

lint: ## Run linter
	ruff check src/ tests/

lint-fix: ## Fix linting issues
	ruff check --fix src/ tests/

format: ## Format code
	black src/ tests/
	isort src/ tests/

type-check: ## Run type checker
	mypy src/

check-all: lint type-check test ## Run all checks

clean: ## Clean up temporary files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/

docker-up: ## Start Docker services
	docker-compose up -d

docker-down: ## Stop Docker services
	docker-compose down

docker-logs: ## View Docker logs
	docker-compose logs -f

migrate: ## Run database migrations
	alembic upgrade head

migrate-create: ## Create new migration
	alembic revision --autogenerate -m "$(MSG)"

migrate-downgrade: ## Downgrade database
	alembic downgrade -1

dev: ## Start development server
	uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

prod: ## Start production server
	uvicorn src.main:app --host 0.0.0.0 --port 8000

shell: ## Start Python shell with app context
	python -c "from src.main import app; import IPython; IPython.embed()"

db-shell: ## Start database shell
	psql $(shell grep DATABASE_URL .env | cut -d '=' -f2)

pre-commit-install: ## Install pre-commit hooks
	pre-commit install

pre-commit-run: ## Run pre-commit hooks
	pre-commit run --all-files

setup: install pre-commit-install ## Setup development environment
	@echo "Development environment setup complete!"
	@echo "Copy env.example to .env and configure your environment variables"
	@echo "Run 'make migrate' to setup the database"
	@echo "Run 'make dev' to start the development server"
