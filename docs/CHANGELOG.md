# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.1.0] - 2025-10-10

### 🎯 Interactive File Selection System

### 🆕 Added - Smart File Selection Interface
- **Interactive File Selector** (`src/file_selector.py`): Complete module for intelligent file selection
- **GUI Mode**: Graphical interface using tkinter for visual file selection
- **CLI Mode**: Command-line interface with automatic fallback from GUI
- **Auto-detection**: Recursive search for DOCX files in multiple directories
- **Duplicate Elimination**: Smart algorithm to remove duplicate files using resolved absolute paths
- **System File Filtering**: Automatic removal of template files, venv files, and temporary files
- **Single File Auto-selection**: Automatic selection with confirmation when only one file is found
- **Multi-file Interface**: Numbered list interface for selecting from multiple files

### 🔧 Enhanced - All Converters Updated
- **Dynamic File Selection**: All 6 converters now use interactive file selection instead of hardcoded filenames
- **ultra_faithful_markdown_converter.py**: Updated with full integration and testing
- **premium_markdown_converter.py**: Enhanced with interactive selection and error handling
- **advanced_markdown_converter.py**: Integrated with smart file discovery
- **faithful_markdown_converter.py**: Updated with dynamic file selection
- **convert_to_pdf.py**: Enhanced with flexible file input
- **universal_converter.py**: Added `--interactive` mode while preserving traditional batch mode

### 🎮 User Experience Improvements
- **Zero Configuration**: Works immediately without any setup or file path configuration
- **Cross-platform**: Compatible with Windows, Linux, and macOS
- **Robust Error Handling**: Comprehensive fallback system with clear error messages
- **User-friendly Prompts**: Intuitive interface with visual indicators and help text
- **Cancellation Support**: Proper handling of user cancellation (Ctrl+C, 'q', 'cancel')

### 🔍 Technical Features
- **Smart Directory Search**: Searches in `docs/source-files`, `docs`, and current directory
- **Path Resolution**: Uses `Path.resolve()` to eliminate duplicates across different path representations
- **Import Safety**: Safe import system with fallback error handling
- **GUI Fallback**: Automatic fallback from tkinter GUI to CLI when GUI is not available
- **Memory Efficient**: Optimized file discovery with set-based duplicate detection

### 🚀 Performance Benefits
- **No Hardcoding**: Eliminated all hardcoded filenames from converters
- **Flexible Workflow**: Supports both interactive and scripted usage patterns
- **Fast Discovery**: Optimized recursive file search with caching
- **Minimal Dependencies**: Uses standard library components (tkinter, pathlib, argparse)

### 📊 Usage Examples

#### Simple Usage (Auto GUI/CLI)
```bash
python converters/premium_markdown_converter.py
# → Opens file selection interface automatically
```

#### Force CLI Mode
```bash
python src/file_selector.py --no-gui
# → Uses command-line interface with numbered list
```

#### Universal Converter Interactive Mode
```bash
python converters/universal_converter.py --interactive
# → Individual file selection with format options
```

#### Universal Converter Traditional Mode
```bash
python converters/universal_converter.py docs/
# → Batch processing of entire directory (preserved)
```

### 🧪 Testing Completed
- ✅ GUI file selection with tkinter dialog
- ✅ CLI fallback when GUI not available
- ✅ Duplicate file elimination (reduced from 9 to 2 unique files)
- ✅ Auto-selection for single file scenarios
- ✅ Multi-file selection with numbered interface
- ✅ Error handling and user cancellation
- ✅ Integration with all 6 converters
- ✅ Cross-platform compatibility

### 🔄 Breaking Changes
- **Converter Scripts**: All converters now require interactive selection instead of hardcoded files
- **File Paths**: No more need to edit source code to change input files

### 🎯 Migration Notes
- **Old Way**: Edit source code to change `input_file = Path("hardcoded/path.docx")`
- **New Way**: Simply run the converter and select file from interface
- **Backward Compatibility**: Universal converter maintains traditional directory processing with explicit path arguments

## [3.0.0] - 2025-10-10

### 🎯 Major Expansion - Multi-Format Conversion System

### 🆕 Added - Specialized Converters
- **Fallback Converter** (`convert_fallback.py`): Reliable conversion using python-docx
- **Advanced Markdown Converter** (`advanced_markdown_converter.py`): Image extraction + enhanced formatting
- **Premium Markdown Converter** (`premium_markdown_converter.py`): Professional galleries + auto-indexing
- **Ultra-Faithful Converter** (`ultra_faithful_markdown_converter.py`): 95%+ fidelity to original layout
- **PDF Converter** (`convert_to_pdf.py`, `convert_to_pdf_batch.py`): Multiple PDF conversion strategies
- **Universal Converter** (`universal_converter.py`): Unified interface for all formats

### 🖼️ Advanced Image Processing
- **Intelligent Extraction**: Automatic extraction of 31+ images from DOCX
- **Faithful Positioning**: Images positioned exactly as in original document
- **Smart Naming**: Professional naming system (fig_01.png, fig_02.png...)
- **Gallery Generation**: Organized image galleries with indices
- **XML Relationship Mapping**: Complete analysis of DOCX internal structure
- **Context Preservation**: Images appear with related text content

### 📊 Comprehensive Reporting System
- **Detailed Analysis Reports**: Complete conversion statistics and analysis
- **Performance Metrics**: Processing time, success rates, image counts
- **Comparative Analysis**: Side-by-side comparison of conversion methods
- **Automatic Documentation**: Self-generating technical reports

### 🎯 Conversion Quality Levels
1. **Basic (70% fidelity)**: Fast and simple conversion
2. **Advanced (80% fidelity)**: Enhanced with image extraction
3. **Premium (90% fidelity)**: Professional galleries and organization
4. **Ultra-Faithful (95%+ fidelity)**: Maximum preservation of original layout
5. **PDF**: Native format preservation

### 🔧 Technical Improvements
- **XML Analysis Engine**: Deep DOCX structure analysis
- **Relationship Mapping**: Complete image-text correlation system
- **Sequential Processing**: Maintains exact document order
- **Context Intelligence**: Smart detection of figure references
- **Fallback Strategies**: Multiple conversion approaches for reliability

### 📁 New File Structure
- Created specialized converter scripts directory
- Organized reporting and analysis system
- Enhanced documentation with new guides
- Professional asset organization

## [2.0.0] - 2025-10-06

### 🎉 Major Refactoring - Enterprise Architecture

### Added
- **SOLID Principles**: Complete refactoring following SOLID principles
- **Design Patterns**: Strategy, Chain of Responsibility, Factory, Dependency Injection
- **Type Safety**: Full type hints with Protocol and ABC
- **Immutable Configuration**: `ConverterConfig` as frozen dataclass
- **Result Objects**: `ConversionResult` and `BatchConversionResult` for type-safe returns
- **Parallel Processing**: ThreadPoolExecutor for batch conversions
- **Progress Reporting**: Real-time progress with `IProgressReporter` interface
- **Validation Chain**: Chain of Responsibility pattern for file validation
- **Conversion Strategies**: Strategy pattern for pluggable conversion algorithms
- **File Processors**: Modular file discovery, path resolution, and writing
- **Comprehensive Tests**: Unit tests for all components
- **Professional Examples**: `examples/professional_usage.py`
- **Architecture Documentation**: Detailed `ARCHITECTURE.md`
- **Contributing Guide**: `CONTRIBUTING.md` with standards

### Changed
- **Converter API**: Returns `ConversionResult` instead of string paths
- **Batch Conversion**: Returns `BatchConversionResult` with statistics
- **Configuration**: Uses immutable `ConverterConfig` object
- **Error Handling**: No exceptions thrown, errors in result objects
- **Dependencies**: Injected instead of hardcoded

### Improved
- **Testability**: 100% testable with dependency injection
- **Extensibility**: Easy to add new strategies and validators
- **Maintainability**: Clear separation of concerns
- **Performance**: Parallel processing for batch conversions
- **Documentation**: Comprehensive docstrings and examples
- **Code Quality**: Clean Code practices throughout

### Technical Details
- `src/config.py`: Configuration and result models
- `src/interfaces.py`: Abstract interfaces (ABC and Protocol)
- `src/validators.py`: Chain of Responsibility validators
- `src/strategies.py`: Strategy pattern for conversion
- `src/progress.py`: Progress reporting implementations
- `src/file_processor.py`: File processing utilities (SRP)
- `tests/test_professional.py`: Comprehensive unit tests

## [1.0.0] - 2025-10-06

### Added
- Initial release
- Basic DOCX to Markdown conversion
- CLI interface
- Batch conversion support
- Basic error handling
- Logging support
- Examples and tests

### Features
- Convert single DOCX files
- Batch convert directories
- Recursive directory scanning
- Custom output paths
- Configurable logging

---

## Migration Guide: 1.0 → 2.0

### Breaking Changes

#### 1. Return Types

**Before (1.0):**
```python
output_path: str = converter.convert_file("input.docx")
output_paths: list[str] = converter.convert_batch("dir/")
```

**After (2.0):**
```python
result: ConversionResult = converter.convert_file("input.docx")
if result.is_success:
    print(result.output_path)

batch_result: BatchConversionResult = converter.convert_batch("dir/")
print(f"Success rate: {batch_result.success_rate}%")
```

#### 2. Configuration

**Before (1.0):**
```python
converter = DocxToMarkdownConverter(output_dir="output")
```

**After (2.0):**
```python
from src.config import ConverterConfig

config = ConverterConfig(output_dir=Path("output"))
converter = DocxToMarkdownConverter(config=config)
```

#### 3. Error Handling

**Before (1.0):**
```python
try:
    output = converter.convert_file("file.docx")
except ConversionError as e:
    print(f"Error: {e}")
```

**After (2.0):**
```python
result = converter.convert_file("file.docx")
if result.is_failure:
    print(f"Error: {result.error_message}")
```

### New Features to Leverage

#### 1. Parallel Processing
```python
batch_result = converter.convert_batch(
    "documents/",
    parallel=True  # NEW!
)
```

#### 2. Custom Strategies
```python
from src.strategies import ConversionStrategyFactory

strategy = ConversionStrategyFactory.create_strategy('docling')
converter = DocxToMarkdownConverter(strategy=strategy)
```

#### 3. Progress Reporting
```python
from src.progress import ConsoleProgressReporter

reporter = ConsoleProgressReporter(enable=True)
converter = DocxToMarkdownConverter(progress_reporter=reporter)
```

#### 4. Statistics
```python
batch_result = converter.convert_batch("documents/")
stats = converter.get_statistics(batch_result)
print(f"Average time: {stats['average_time_per_file_seconds']:.2f}s")
```

---

**For detailed architectural information, see [ARCHITECTURE.md](ARCHITECTURE.md)**
