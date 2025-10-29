# Document Converter - PowerShell Build Script
# Equivalente ao Makefile para Windows PowerShell

param(
    [Parameter(Position=0)]
    [string]$Command = "help"
)

function Show-Help {
    Write-Host "Document Converter - Available Commands:" -ForegroundColor Green
    Write-Host ""
    Write-Host "INSTALLATION:" -ForegroundColor Cyan
    Write-Host "  .\make.ps1 install        - Install production dependencies"
    Write-Host "  .\make.ps1 install-dev    - Install development dependencies"
    Write-Host ""
    Write-Host "TESTING:" -ForegroundColor Cyan
    Write-Host "  .\make.ps1 test           - Run all tests"
    Write-Host "  .\make.ps1 test-cov       - Run tests with coverage report"
    Write-Host ""
    Write-Host "CODE QUALITY:" -ForegroundColor Cyan
    Write-Host "  .\make.ps1 lint           - Run linters"
    Write-Host "  .\make.ps1 format         - Format code with black"
    Write-Host "  .\make.ps1 check          - Run format + lint + test"
    Write-Host ""
    Write-Host "CONVERSION:" -ForegroundColor Cyan
    Write-Host "  .\make.ps1 convert-basic     - Run basic converter"
    Write-Host "  .\make.ps1 convert-advanced  - Run advanced converter"
    Write-Host "  .\make.ps1 convert-premium   - Run premium converter"
    Write-Host "  .\make.ps1 convert-ultra     - Run ultra-faithful converter"
    Write-Host "  .\make.ps1 convert-pdf       - Run PDF converter"
    Write-Host "  .\make.ps1 convert-all       - Run all converters"
    Write-Host ""
    Write-Host "MAINTENANCE:" -ForegroundColor Cyan
    Write-Host "  .\make.ps1 clean          - Remove cache and build files"
    Write-Host "  .\make.ps1 docs           - Show documentation info"
    Write-Host "  .\make.ps1 status         - Show project status"
    Write-Host ""
}

function Run-Converter {
    param($Type)
    
    switch ($Type) {
        "basic" {
            Write-Host "Running basic converter..." -ForegroundColor Yellow
            python converters/convert_fallback.py
        }
        "advanced" {
            Write-Host "Running advanced converter..." -ForegroundColor Yellow
            python converters/advanced_markdown_converter.py
        }
        "premium" {
            Write-Host "Running premium converter..." -ForegroundColor Yellow
            python converters/premium_markdown_converter.py
        }
        "ultra" {
            Write-Host "Running ultra-faithful converter..." -ForegroundColor Yellow
            python converters/ultra_faithful_markdown_converter.py
        }
        "pdf" {
            Write-Host "Running PDF converter..." -ForegroundColor Yellow
            python converters/convert_to_pdf.py
        }
        "all" {
            Write-Host "Running all converters..." -ForegroundColor Yellow
            Run-Converter "basic"
            Run-Converter "advanced"
            Run-Converter "premium"
            Run-Converter "ultra"
            Run-Converter "pdf"
            Write-Host "All conversions completed!" -ForegroundColor Green
        }
    }
}

function Show-Status {
    Write-Host "Document Converter - Project Status" -ForegroundColor Green
    Write-Host ""
    Write-Host "Structure:" -ForegroundColor Cyan
    $docCount = (Get-ChildItem -Path "docs\" -Filter "*.md" -Recurse -ErrorAction SilentlyContinue).Count
    $convCount = (Get-ChildItem -Path "converters\" -Filter "*.py" -Recurse -ErrorAction SilentlyContinue).Count
    $srcCount = (Get-ChildItem -Path "src\" -Filter "*.py" -Recurse -ErrorAction SilentlyContinue).Count
    
    Write-Host "  Documentation files: $docCount"
    Write-Host "  Converter files: $convCount"
    Write-Host "  Source files: $srcCount"
    Write-Host ""
    Write-Host "Available Conversions:" -ForegroundColor Cyan
    Write-Host "  1. Basic (70% fidelidade)"
    Write-Host "  2. Advanced (80% fidelidade + imagens)"
    Write-Host "  3. Premium (90% fidelidade + galeria)"
    Write-Host "  4. Ultra-Faithful (95%+ fidelidade)"
    Write-Host "  5. PDF (multiplas estrategias)"
    Write-Host ""
}

# Main command dispatcher
switch ($Command.ToLower()) {
    "help" { Show-Help }
    "install" { 
        Write-Host "Installing dependencies..." -ForegroundColor Yellow
        pip install -r requirements.txt
        pip install -e .
    }
    "install-dev" { 
        Write-Host "Installing dev dependencies..." -ForegroundColor Yellow
        pip install -r requirements.txt
        pip install pytest pytest-cov black flake8
        pip install -e .
    }
    "test" { 
        Write-Host "Running tests..." -ForegroundColor Yellow
        pytest tests/ -v
    }
    "test-cov" { 
        Write-Host "Running tests with coverage..." -ForegroundColor Yellow
        pytest tests/ --cov=src --cov-report=html --cov-report=term
    }
    "clean" { 
        Write-Host "Cleaning cache files..." -ForegroundColor Yellow
        Get-ChildItem -Path . -Recurse -Directory -Name "__pycache__" | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
        Get-ChildItem -Path . -Recurse -File -Name "*.pyc" | Remove-Item -Force -ErrorAction SilentlyContinue
        Write-Host "Cache cleaned!" -ForegroundColor Green
    }
    "convert-basic" { Run-Converter "basic" }
    "convert-advanced" { Run-Converter "advanced" }
    "convert-premium" { Run-Converter "premium" }
    "convert-ultra" { Run-Converter "ultra" }
    "convert-pdf" { Run-Converter "pdf" }
    "convert-all" { Run-Converter "all" }
    "status" { Show-Status }
    "docs" { 
        Write-Host "Documentation files located in docs/ folder" -ForegroundColor Green
        Write-Host "Main docs: README.md, ARCHITECTURE.md, QUICKSTART.md" -ForegroundColor Cyan
    }
    default { 
        Write-Host "Unknown command: $Command" -ForegroundColor Red
        Write-Host ""
        Show-Help
    }
}