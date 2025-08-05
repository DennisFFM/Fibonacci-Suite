# Makefile for Fibo Suite

.PHONY: help install test lint clean run docs

# Default target
help:
	@echo "Fibo Suite - Available commands:"
	@echo "  install    - Install dependencies"
	@echo "  test       - Run tests"
	@echo "  lint       - Run linting"
	@echo "  clean      - Clean up generated files"
	@echo "  run        - Run the application"
	@echo "  docs       - Generate documentation"
	@echo "  package    - Create distribution package"

# Install dependencies
install:
	pip install -r requirements.txt

# Install development dependencies
install-dev:
	pip install -r requirements-dev.txt

# Run tests
test:
	python -m pytest tests/ -v

# Run linting
lint:
	flake8 fibosuite.py
	black --check fibosuite.py
	isort --check-only fibosuite.py

# Format code
format:
	black fibosuite.py
	isort fibosuite.py

# Clean up generated files
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.log" -delete
	find . -type f -name "fibonacci_*" -delete
	find . -type f -name "*.png" -delete
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/

# Run the application
run:
	python fibosuite.py

# Generate documentation
docs:
	sphinx-build -b html docs/ docs/_build/html

# Create distribution package
package:
	python setup.py sdist bdist_wheel

# Install in development mode
install-dev-mode:
	pip install -e .

# Run with specific options
run-standard:
	python fibosuite.py --standard --count 100

run-custom:
	python fibosuite.py --custom --start 8 --count 50

run-analyze:
	python fibosuite.py --analyze --count 500

# Performance test
perf-test:
	python fibosuite.py --performance --count 10000

# Export test
export-test:
	python fibosuite.py --export json --count 100 --output test_export.json

# Check code quality
check:
	@echo "Running code quality checks..."
	make lint
	make test
	@echo "All checks passed!"

# Setup development environment
setup-dev: install install-dev install-dev-mode
	@echo "Development environment setup complete!"

# Quick start
quick-start: install run 