.PHONY: install install-dev format lint test clean docker-build docker-test docker-lint docker-format help

# Default target
help:
	@echo "Available commands:"
	@echo "  install      - Install the package"
	@echo "  install-dev  - Install the package with development dependencies"
	@echo "  format       - Format code with Black and Ruff"
	@echo "  lint         - Lint code with Ruff"
	@echo "  test         - Run tests with pytest"
	@echo "  clean        - Clean build artifacts"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-test  - Run tests in Docker"
	@echo "  docker-lint  - Run linting in Docker"
	@echo "  docker-format - Run formatting in Docker"
	@echo "  docker-ci    - Run full CI pipeline in Docker"

# Installation commands
install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"
	pre-commit install

# Code formatting
format:
	ruff format .
	black .

# Code linting
lint:
	ruff check . --fix
	ruff format --check .

# Testing
test:
	pytest tests/ -v

test-cov:
	pytest tests/ -v --cov=src --cov-report=html --cov-report=term

# Cleanup
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .ruff_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete

# Docker commands
docker-build:
	docker build -t mini-pipeline .

docker-test:
	docker run --rm -v $(PWD):/app -w /app mini-pipeline make test

docker-lint:
	docker run --rm -v $(PWD):/app -w /app mini-pipeline make lint

docker-format:
	docker run --rm -v $(PWD):/app -w /app mini-pipeline make format

docker-ci:
	docker run --rm mini-pipeline make lint test

# Development workflow
dev-setup: install-dev
	@echo "Development environment setup complete!"
	@echo "Run 'make format' to format code"
	@echo "Run 'make lint' to check code quality"
	@echo "Run 'make test' to run tests"
