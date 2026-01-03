.PHONY: help install install-dev compile-deps upgrade-deps test lint format clean run docker-build

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install production dependencies
	pip install -r requirements.txt

install-dev: ## Install development dependencies
	pip install -r requirements-dev.txt

compile-deps: ## Compile requirements files from .in files
	pip-compile requirements.in
	pip-compile requirements-dev.in

upgrade-deps: ## Upgrade all dependencies to latest versions
	pip-compile --upgrade requirements.in
	pip-compile --upgrade requirements-dev.in

sync: ## Sync installed packages with requirements.txt
	pip-sync requirements-dev.txt

test: ## Run tests
	pytest

test-cov: ## Run tests with coverage report
	pytest --cov=. --cov-report=html --cov-report=term

lint: ## Run linters
	flake8 .
	mypy .

format: ## Format code with black and isort
	black .
	isort .

format-check: ## Check code formatting without making changes
	black --check .
	isort --check .

clean: ## Remove build artifacts and cache files
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	find . -type f -name '*.pyo' -delete
	find . -type d -name '*.egg-info' -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
	rm -rf dist
	rm -rf build

run-backend: ## Run backend server
	python main.py

run-frontend: ## Run Reflex frontend
	cd app_reflex && reflex run

docker-build: ## Build Docker image
	docker build -t trackster:latest .

docker-run: ## Run Docker container
	docker run -d -p 8000:8000 -p 3000:3000 --name trackster trackster:latest

migration-create: ## Create a new database migration (usage: make migration-create msg="description")
	alembic revision --autogenerate -m "$(msg)"

migration-upgrade: ## Apply database migrations
	alembic upgrade head

migration-downgrade: ## Rollback last migration
	alembic downgrade -1
