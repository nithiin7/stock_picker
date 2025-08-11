#!/bin/bash

# Stock Picker Deployment Script
# This script sets up the production environment for Stock Picker

set -e  # Exit on any error

echo "🚀 Starting Stock Picker deployment..."

# Check if we're in the right directory
if [ ! -f "pyproject.toml" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

# Check if UV is installed
if ! command -v uv &> /dev/null; then
    echo "❌ Error: UV package manager is not installed"
    echo "Please install UV first: https://docs.astral.sh/uv/getting-started/installation/"
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found"
    echo "Creating .env file from template..."
    if [ -f "env.example" ]; then
        cp env.example .env
        echo "✅ .env file created from template"
        echo "⚠️  Please edit .env file with your actual API keys before running"
        exit 1
    else
        echo "❌ Error: env.example file not found"
        exit 1
    fi
fi

# Install dependencies
echo "📦 Installing dependencies..."
uv sync

# Run tests
echo "🧪 Running tests..."
uv run pytest

# Check if tests passed
if [ $? -eq 0 ]; then
    echo "✅ Tests passed"
else
    echo "❌ Tests failed"
    exit 1
fi

# Run linting
echo "🔍 Running code quality checks..."
uv run black --check src/ tests/
uv run isort --check-only src/ tests/
uv run mypy src/

echo "✅ Code quality checks passed"

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p output memory

# Set proper permissions
chmod 755 output memory

echo "🎉 Deployment completed successfully!"
echo ""
echo "Next steps:"
echo "1. Ensure your .env file contains the correct API keys"
echo "2. Run the application: uv run stock-picker"
echo "3. For development: uv run stock-picker --verbose"
echo ""
echo "For help: uv run stock-picker --help"
