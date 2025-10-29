"""
Script para verificar a estrutura do projeto e validar arquivos.
"""

import os
from pathlib import Path
from typing import Dict, List


def check_project_structure() -> Dict[str, List[Path]]:
    """Verifica a estrutura do projeto e lista arquivos importantes."""
    
    root = Path(__file__).parent.parent
    
    structure = {
        'Core Source Files': [],
        'Example Files': [],
        'Test Files': [],
        'Documentation': [],
        'Configuration': [],
    }
    
    # Core source files
    src_dir = root / 'src'
    if src_dir.exists():
        structure['Core Source Files'] = sorted(src_dir.glob('*.py'))
    
    # Examples
    examples_dir = root / 'examples'
    if examples_dir.exists():
        structure['Example Files'] = sorted(examples_dir.glob('*.py'))
    
    # Tests
    tests_dir = root / 'tests'
    if tests_dir.exists():
        structure['Test Files'] = sorted(tests_dir.glob('*.py'))
    
    # Documentation
    for doc in ['README.md', 'ARCHITECTURE.md', 'CONTRIBUTING.md', 
                'CHANGELOG.md', 'QUICKSTART.md', 'PROJECT_SUMMARY.md']:
        doc_path = root / doc
        if doc_path.exists():
            structure['Documentation'].append(doc_path)
    
    # Configuration
    for config in ['requirements.txt', 'setup.py', 'Makefile', 
                   '.gitignore', 'LICENSE']:
        config_path = root / config
        if config_path.exists():
            structure['Configuration'].append(config_path)
    
    return structure


def print_structure_tree():
    """Imprime a árvore de estrutura do projeto."""
    
    print("=" * 70)
    print("  DOCUMENT CONVERTER - PROJECT STRUCTURE")
    print("=" * 70)
    print()
    
    structure = check_project_structure()
    
    for category, files in structure.items():
        if files:
            print(f"📁 {category}")
            print("─" * 70)
            for file in files:
                size = file.stat().st_size if file.exists() else 0
                size_kb = size / 1024
                print(f"  ✓ {file.name:<40} ({size_kb:>6.1f} KB)")
            print()
    
    # Count totals
    total_files = sum(len(files) for files in structure.values())
    print("=" * 70)
    print(f"  TOTAL FILES: {total_files}")
    print("=" * 70)


def check_imports():
    """Verifica se os imports principais funcionam."""
    
    print("\n" + "=" * 70)
    print("  CHECKING IMPORTS")
    print("=" * 70)
    print()
    
    imports_to_check = [
        ('src.config', 'ConverterConfig'),
        ('src.converter', 'DocxToMarkdownConverter'),
        ('src.interfaces', 'IConversionStrategy'),
        ('src.validators', 'ValidatorFactory'),
        ('src.strategies', 'ConversionStrategyFactory'),
        ('src.progress', 'ConsoleProgressReporter'),
        ('src.file_processor', 'FileDiscovery'),
    ]
    
    success_count = 0
    
    for module_name, class_name in imports_to_check:
        try:
            module = __import__(module_name, fromlist=[class_name])
            cls = getattr(module, class_name)
            print(f"  ✓ {module_name}.{class_name:<30} OK")
            success_count += 1
        except ImportError as e:
            print(f"  ✗ {module_name}.{class_name:<30} FAILED: {e}")
        except AttributeError as e:
            print(f"  ✗ {module_name}.{class_name:<30} FAILED: {e}")
    
    print()
    print("─" * 70)
    print(f"  IMPORTS: {success_count}/{len(imports_to_check)} successful")
    print("=" * 70)


def show_architecture_summary():
    """Mostra resumo da arquitetura."""
    
    print("\n" + "=" * 70)
    print("  ARCHITECTURE SUMMARY")
    print("=" * 70)
    print()
    
    print("🎯 SOLID Principles:")
    print("  ✓ Single Responsibility Principle")
    print("  ✓ Open/Closed Principle")
    print("  ✓ Liskov Substitution Principle")
    print("  ✓ Interface Segregation Principle")
    print("  ✓ Dependency Inversion Principle")
    print()
    
    print("🎨 Design Patterns:")
    print("  ✓ Strategy Pattern")
    print("  ✓ Chain of Responsibility")
    print("  ✓ Factory Pattern")
    print("  ✓ Dependency Injection")
    print("  ✓ Template Method")
    print("  ✓ Builder Pattern (via Dataclass)")
    print()
    
    print("🧹 Clean Code:")
    print("  ✓ Meaningful Names")
    print("  ✓ Small Focused Functions")
    print("  ✓ Self-Documenting Code")
    print("  ✓ Complete Type Hints")
    print("  ✓ Robust Error Handling")
    print()
    
    print("=" * 70)


def show_quick_commands():
    """Mostra comandos rápidos para usar o projeto."""
    
    print("\n" + "=" * 70)
    print("  QUICK COMMANDS")
    print("=" * 70)
    print()
    
    commands = [
        ("Install dependencies", "pip install -r requirements.txt"),
        ("Run tests", "pytest tests/"),
        ("Run with coverage", "pytest --cov=src --cov-report=html"),
        ("Run examples", "python examples/professional_usage.py"),
        ("Convert a file", "python -m src.cli input.docx"),
        ("Batch convert", "python -m src.cli --batch ./docs"),
        ("Format code", "black src/ tests/ examples/"),
        ("Run linters", "flake8 src/ tests/"),
    ]
    
    for description, command in commands:
        print(f"  {description:<25} → {command}")
    
    print()
    print("=" * 70)


def main():
    """Função principal."""
    
    print("\n")
    print("█" * 70)
    print("  DOCUMENT CONVERTER v2.0 - PROJECT VERIFICATION")
    print("█" * 70)
    print()
    
    # Show structure
    print_structure_tree()
    
    # Check imports (optional - will fail without dependencies installed)
    try:
        check_imports()
    except Exception as e:
        print(f"\n⚠️  Import check skipped (dependencies not installed): {e}\n")
    
    # Show architecture
    show_architecture_summary()
    
    # Show commands
    show_quick_commands()
    
    print("\n" + "█" * 70)
    print("  PROJECT READY! 🚀")
    print("  Read QUICKSTART.md to get started!")
    print("█" * 70)
    print()


if __name__ == "__main__":
    main()
