.PHONY: help install install-dev clean test test-cov lint format type-check run run-dev clean-output clean-memory clean-all

# Default target
help:
	@echo "Stock Picker - Development Commands"
	@echo "=================================="
	@echo ""
	@echo "Installation:"
	@echo "  install      Install production dependencies"
	@echo "  install-dev  Install development dependencies"
	@echo ""
	@echo "Development:"
	@echo "  test         Run tests"
	@echo "  test-cov     Run tests with coverage"
	@echo "  lint         Run linting checks"
	@echo "  format       Format code with black and isort"
	@echo "  type-check   Run type checking with mypy"
	@echo ""
	@echo "Running:"
	@echo "  run          Run stock picker (production)"
	@echo "  run-dev      Run stock picker with verbose logging"
	@echo ""
	@echo "Cleaning:"
	@echo "  clean        Clean Python cache files"
	@echo "  clean-output Clean output files"
	@echo "  clean-memory Clean memory files"
	@echo "  clean-all    Clean all generated files"
	@echo ""
	@echo "Example:"
	@echo "  make install-dev test run-dev"

# Installation
install:
	uv sync

install-dev:
	uv sync --group dev

# Development tasks
test:
	uv run pytest

test-cov:
	uv run pytest --cov=src/stock_picker --cov-report=html

lint:
	uv run flake8 src/ tests/
	uv run black --check src/ tests/
	uv run isort --check-only src/ tests/

format:
	uv run black src/ tests/
	uv run isort src/ tests/

type-check:
	uv run mypy src/

# Running the application
run:
	uv run stock-picker

run-dev:
	uv run stock-picker --verbose

# Cleaning tasks
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete
	find . -type f -name ".coverage" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +

clean-output:
	rm -rf output/*
	rm -f *.log

clean-memory:
	rm -rf memory/*
	rm -f memory/.gitkeep

clean-all: clean clean-output clean-memory

# Pre-commit hooks
install-hooks:
	uv run pre-commit install

# Docker (if needed in the future)
docker-build:
	docker build -t stock-picker .

docker-run:
	docker run --env-file .env stock-picker

# Release tasks
bump-patch:
	uv run bump2version patch

bump-minor:
	uv run bump2version minor

bump-major:
	uv run bump2version major

# Documentation
docs:
	uv run pdoc --html src/stock_picker --output-dir docs/

# Security
security-check:
	uv run safety check
	uv run bandit -r src/
