# Mini Pipeline

OOP Python exercise: Mini Data Pipeline Framework

## Overview

This project demonstrates a simple data processing pipeline using object-oriented programming principles. It includes a comprehensive development setup with Docker-based CI/CD, code formatting, linting, and testing.

## Features

- **Data Pipeline Framework**: Load, process, and write data using pluggable components
- **Docker CI/CD**: Local development and testing with Docker
- **Code Quality**: Automated formatting with Black and Ruff
- **Testing**: Comprehensive test suite with pytest
- **Pre-commit Hooks**: Automated code quality checks

## Quick Start

### Local Development

1. **Clone and setup**:

   ```bash
   git clone <repository-url>
   cd mini_pipeline
   python3 -m venv .venv
   source .venv/bin/activate
   make install-dev
   ```

2. **Run the pipeline**:

   ``` bash
   python src/pipeline/main.py
   ```

3. **Run tests**:

   ```bash
   make test
   ```

### Docker Development

1. **Build the Docker image**:

   ```bash
   make docker-build
   ```

2. **Run the demo**:

   ```bash
   ./demo.sh
   ```

3. **Run specific commands**:

   ```bash
   make docker-test    # Run tests
   make docker-lint    # Run linting
   make docker-format  # Run formatting
   make docker-ci      # Run full CI pipeline
   ```

## Development Commands

### Local Commands

- `make install-dev` - Install development dependencies
- `make format` - Format code with Black and Ruff
- `make lint` - Lint code with Ruff
- `make test` - Run tests with pytest
- `make test-cov` - Run tests with coverage
- `make clean` - Clean build artifacts

### Docker Commands

- `make docker-build` - Build Docker image
- `make docker-test` - Run tests in Docker
- `make docker-lint` - Run linting in Docker
- `make docker-format` - Run formatting in Docker
- `make docker-ci` - Run full CI pipeline in Docker

### Docker Compose Commands

- `docker-compose run --rm test` - Run tests
- `docker-compose run --rm lint` - Run linting
- `docker-compose run --rm format` - Run formatting
- `docker-compose run --rm ci` - Run full CI pipeline

## Project Structure

``` text
mini_pipeline/
├── src/pipeline/          # Main pipeline code
│   ├── __init__.py       # Package exports
│   ├── base.py           # Abstract base classes
│   ├── csv_loader.py     # CSV data loader
│   ├── processors.py     # Data processors
│   ├── writer.py         # Output writers
│   └── pipeline.py       # Main pipeline class
├── tests/                # Test suite
│   └── test_pipeline.py  # Pipeline tests
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose services
├── Makefile             # Development commands
├── pyproject.toml       # Project configuration
├── .pre-commit-config.yaml # Pre-commit hooks
└── demo.sh              # Docker CI/CD demo script
```

## Code Quality

This project uses several tools to maintain code quality:

- **Ruff**: Fast Python linter and formatter
- **Black**: Python code formatter
- **pytest**: Testing framework
- **Pre-commit**: Git hooks for code quality
- **Docker**: Containerized development environment

## CI/CD Pipeline

The project includes a local Docker-based CI/CD pipeline that:

1. **Lints** code with Ruff
2. **Formats** code with Black and Ruff
3. **Tests** code with pytest
4. **Reports** results with clear success/failure indicators

Run the full pipeline:

```bash
./demo.sh
```

## Architecture

The pipeline follows a simple but extensible architecture:

- **Loader**: Abstract base class for data loading
- **Processor**: Abstract base class for data transformation
- **Writer**: Abstract base class for data output
- **Pipeline**: Orchestrates the data flow

### Example Usage

```python
from src.pipeline import CSVLoader, FilterHighValueCustomers, PointsMultiplier, ConsoleWriter, Pipeline

# Create components
loader = CSVLoader()
processors = [
    FilterHighValueCustomers(),
    PointsMultiplier(multiplier=2)
]
writer = ConsoleWriter()

# Create and run pipeline
pipeline = Pipeline(loader=loader, processors=processors, writer=writer)
pipeline.run()
```

## Contributing

1. Install development dependencies: `make install-dev`
2. Format code: `make format`
3. Run tests: `make test`
4. Run linting: `make lint`

## License

This project is part of a learning exercise and is available for educational purposes.
