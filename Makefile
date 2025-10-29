# Makefile for Document Converter
# Simplifies common development tasks

.PHONY: help install install-dev test test-cov test-professional lint format clean run example \
        convert-basic convert-advanced convert-premium convert-ultra convert-faithful convert-pdf \
        convert-universal convert-all example-basic example-advanced build docs docs-open verify \
        status setup check

# Default target
help:
	@echo "Document Converter - Available Commands:"
	@echo ""
	@echo "INSTALLATION:"
	@echo "  make install        - Install production dependencies"
	@echo "  make install-dev    - Install development dependencies"
	@echo ""
	@echo "TESTING:"
	@echo "  make test           - Run all tests"
	@echo "  make test-cov       - Run tests with coverage report"
	@echo "  make test-professional - Run professional tests"
	@echo ""
	@echo "CODE QUALITY:"
	@echo "  make lint           - Run linters (flake8, mypy, pylint)"
	@echo "  make format         - Format code with black"
	@echo "  make check          - Run format + lint + test"
	@echo ""
	@echo "CONVERSION:"
	@echo "  make convert-basic     - Run basic converter"
	@echo "  make convert-advanced  - Run advanced converter"
	@echo "  make convert-premium   - Run premium converter"
	@echo "  make convert-ultra     - Run ultra-faithful converter"
	@echo "  make convert-pdf       - Run PDF converter"
	@echo "  make convert-universal - Run universal converter"
	@echo "  make convert-all       - Run all converters"
	@echo ""
	@echo "EXAMPLES:"
	@echo "  make example        - Run example scripts"
	@echo "  make run            - Run CLI example"
	@echo ""
	@echo "MAINTENANCE:"
	@echo "  make clean          - Remove cache and build files"
	@echo "  make docs           - Show documentation info"
	@echo "  make status         - Show project status"
	@echo "  make build          - Build distribution packages"
	@echo ""
	@echo "  make docs           - Show documentation info"
	@echo "  make build          - Build distribution packages"
	@echo ""

# Installation
install:
	pip install -r requirements.txt
	pip install -e .

install-dev:
	pip install -r requirements.txt
	pip install pytest pytest-cov black flake8 mypy pylint
	pip install -e .

# Testing
test:
	pytest tests/ -v

test-cov:
	pytest tests/ --cov=src --cov-report=html --cov-report=term
	@echo ""
	@echo "Coverage report generated in htmlcov/index.html"

test-professional:
	pytest tests/test_professional.py -v

# Code Quality
lint:
	@echo "Running flake8..."
	flake8 src/ tests/ converters/ scripts/ --max-line-length=100 --ignore=E501,W503
	@echo ""
	@echo "Running mypy..."
	mypy src/ --ignore-missing-imports
	@echo ""
	@echo "Running pylint..."
	pylint src/ --max-line-length=100
	@echo "Running pylint..."
	pylint src/ --max-line-length=100

format:
	black src/ tests/ examples/ converters/ scripts/ --line-length=100
	@echo "Code formatted with black"

# Cleaning
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name ".coverage" -delete
	rm -rf build/ dist/
	@echo "Cleaned cache and build files"

# Running
run:
	python -m src.cli --help

# Conversion Commands
convert-basic:
	@echo "🔄 Running basic converter..."
	python converters/convert_fallback.py

convert-advanced:
	@echo "🎨 Running advanced converter (80% fidelidade + imagens)..."
	python converters/advanced_markdown_converter.py

convert-premium:
	@echo "🏆 Running premium converter (90% fidelidade + galeria)..."
	python converters/premium_markdown_converter.py

convert-ultra:
	@echo "🎯 Running ultra-faithful converter (95%+ fidelidade)..."
	python converters/ultra_faithful_markdown_converter.py

convert-faithful:
	@echo "🎯 Running faithful converter (85% fidelidade)..."
	python converters/faithful_markdown_converter.py

convert-pdf:
	@echo "📄 Running PDF converter..."
	python converters/convert_to_pdf.py

convert-universal:
	@echo "🔄 Running universal converter..."
	python converters/universal_converter.py

convert-all:
	@echo "🚀 Running all converters in sequence..."
	@echo "1/6 Basic..."
	@make convert-basic
	@echo ""
	@echo "2/6 Advanced..."  
	@make convert-advanced
	@echo ""
	@echo "3/6 Premium..."
	@make convert-premium
	@echo ""
	@echo "4/6 Ultra-Faithful..."
	@make convert-ultra
	@echo ""
	@echo "5/6 PDF..."
	@make convert-pdf
	@echo ""
	@echo "6/6 Universal..."
	@make convert-universal
	@echo ""
	@echo "✅ All conversions completed!"

# Examples
example:
	python examples/professional_usage.py

example-basic:
	python examples/basic_usage.py

example-advanced:
	python examples/advanced_usage.py

# Build
build:
	python setup.py sdist bdist_wheel

# Documentation
docs:
	@echo "📚 Documentation files:"
	@echo ""
	@echo "📁 docs/"
	@echo "  📄 README.md           - Documentação principal"
	@echo "  📄 ARCHITECTURE.md     - Arquitetura do sistema"
	@echo "  📄 CONTRIBUTING.md     - Guia de contribuição"
	@echo "  📄 CHANGELOG.md        - Histórico de mudanças"
	@echo "  📄 QUICKSTART.md       - Guia de início rápido"
	@echo "  📄 PROJECT_SUMMARY.md  - Resumo do projeto"
	@echo "  📄 FOLDER_STRUCTURE.md - Estrutura de pastas"
	@echo ""
	@echo "📁 docs/source-files/   - Arquivos originais"
	@echo "📁 docs/converted/      - Arquivos convertidos"
	@echo ""
	@echo "📁 converters/          - 6 conversores especializados"
	@echo "📁 reports/             - Relatórios de conversão"

docs-open:
	@echo "📖 Opening main documentation..."
	@start docs/README.md 2>/dev/null || open docs/README.md 2>/dev/null || echo "Please open docs/README.md manually"

# Verification
verify:
	@echo "🔍 Verifying project structure..."
	python scripts/verify_project.py

# Check everything
check: format lint test
	@echo ""
	@echo "✅ All checks passed!"

# Project status
status:
	@echo "Document Converter - Project Status"
	@echo ""
	@echo "Structure:"
	@echo "  Documentation files: Check docs/ folder"
	@echo "  Converter files: Check converters/ folder"
	@echo "  Source files: Check src/ folder"
	@echo "  Test files: Check tests/ folder"
	@echo ""
	@echo "Available Conversions:"
	@echo "  1. Basic (70% fidelidade)"
	@echo "  2. Advanced (80% fidelidade + imagens)"  
	@echo "  3. Premium (90% fidelidade + galeria)"
	@echo "  4. Ultra-Faithful (95%+ fidelidade)"
	@echo "  5. Faithful (85% fidelidade)"
	@echo "  6. PDF (múltiplas estratégias)"
	@echo "  7. Universal (multi-formato)"
	@echo ""

# Setup help
setup:
	@echo "🔧 Document Converter Setup"
	@echo ""
	@echo "1. Install Python dependencies:"
	@echo "   make install"
	@echo ""
	@echo "2. Run a test conversion:"
	@echo "   make convert-premium"
	@echo ""
	@echo "3. View documentation:"
	@echo "   make docs"
	@echo ""
	@echo "4. Run all tests:"
	@echo "   make test"
	@echo ""
