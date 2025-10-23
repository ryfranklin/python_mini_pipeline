#!/bin/bash

# Demo script for Mini Pipeline Docker CI/CD
echo "🚀 Mini Pipeline Docker CI/CD Demo"
echo "=================================="
echo

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    print_error "Docker is not running. Please start Docker Desktop."
    exit 1
fi

print_status "Docker is running ✓"

# Build the Docker image
print_status "Building Docker image..."
if docker build -t mini-pipeline . > /dev/null 2>&1; then
    print_success "Docker image built successfully"
else
    print_error "Failed to build Docker image"
    exit 1
fi

echo
print_status "Running CI/CD Pipeline in Docker..."
echo "=========================================="

# Run linting
print_status "1. Running code linting..."
if docker run --rm mini-pipeline make lint > /dev/null 2>&1; then
    print_success "✓ Linting passed"
else
    print_error "✗ Linting failed"
    exit 1
fi

# Run tests
print_status "2. Running tests..."
if docker run --rm mini-pipeline make test > /dev/null 2>&1; then
    print_success "✓ All tests passed"
else
    print_error "✗ Tests failed"
    exit 1
fi

# Run formatting check
print_status "3. Checking code formatting..."
if docker run --rm mini-pipeline ruff format --check . > /dev/null 2>&1; then
    print_success "✓ Code formatting is correct"
else
    print_warning "⚠ Code formatting issues found (run 'make format' to fix)"
fi

echo
print_success "🎉 CI/CD Pipeline completed successfully!"
echo
print_status "Available Docker commands:"
echo "  make docker-build  - Build Docker image"
echo "  make docker-test   - Run tests in Docker"
echo "  make docker-lint   - Run linting in Docker"
echo "  make docker-format - Run formatting in Docker"
echo "  make docker-ci     - Run full CI pipeline in Docker"
echo
print_status "Available local commands:"
echo "  make install-dev   - Install development dependencies"
echo "  make format        - Format code with Black and Ruff"
echo "  make lint          - Lint code with Ruff"
echo "  make test          - Run tests with pytest"
echo "  make clean         - Clean build artifacts"
echo
print_status "Docker Compose commands:"
echo "  docker-compose run --rm test    - Run tests"
echo "  docker-compose run --rm lint    - Run linting"
echo "  docker-compose run --rm format  - Run formatting"
echo "  docker-compose run --rm ci      - Run full CI pipeline"
