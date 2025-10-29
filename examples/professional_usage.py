"""
Professional usage examples demonstrating Clean Code principles.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converter import DocxToMarkdownConverter
from src.config import ConverterConfig, LogLevel
from src.progress import ConsoleProgressReporter, SilentProgressReporter


def example_1_basic_conversion():
    """Example 1: Basic conversion with default settings"""
    print("=" * 60)
    print("Example 1: Basic Conversion")
    print("=" * 60)
    
    # Simple usage with defaults
    converter = DocxToMarkdownConverter()
    result = converter.convert_file("example.docx")
    
    if result.is_success:
        print(f"✓ Success: {result.output_path}")
        print(f"  Processing time: {result.processing_time:.2f}s")
    else:
        print(f"✗ Failed: {result.error_message}")
    
    print()


def example_2_with_configuration():
    """Example 2: Using configuration object"""
    print("=" * 60)
    print("Example 2: With Configuration")
    print("=" * 60)
    
    # Create custom configuration
    config = ConverterConfig(
        output_dir=Path("output/markdown"),
        preserve_formatting=True,
        overwrite_existing=True,
        log_level=LogLevel.DEBUG
    )
    
    # Create converter with configuration
    converter = DocxToMarkdownConverter(config=config)
    result = converter.convert_file("example.docx")
    
    print(f"Configuration:")
    print(f"  Output dir: {config.output_dir}")
    print(f"  Overwrite: {config.overwrite_existing}")
    print(f"Result: {result}")
    print()


def example_3_batch_conversion():
    """Example 3: Batch conversion with statistics"""
    print("=" * 60)
    print("Example 3: Batch Conversion")
    print("=" * 60)
    
    config = ConverterConfig(
        output_dir=Path("output/batch"),
        max_workers=4  # Parallel processing
    )
    
    converter = DocxToMarkdownConverter(config=config)
    
    # Convert all files in directory
    batch_result = converter.convert_batch(
        input_dir="documents",
        pattern="*.docx",
        recursive=True,
        parallel=True
    )
    
    # Get statistics
    stats = converter.get_statistics(batch_result)
    
    print("\n📊 Statistics:")
    print(f"  Total files: {stats['total_files']}")
    print(f"  Successful: {stats['successful']}")
    print(f"  Failed: {stats['failed']}")
    print(f"  Success rate: {stats['success_rate_percent']:.1f}%")
    print(f"  Total time: {stats['total_processing_time_seconds']:.2f}s")
    print(f"  Average time: {stats['average_time_per_file_seconds']:.2f}s")
    print(f"  Output size: {stats['total_output_size_formatted']}")
    print()


def example_4_custom_strategy():
    """Example 4: Using custom conversion strategy"""
    print("=" * 60)
    print("Example 4: Custom Strategy")
    print("=" * 60)
    
    from src.strategies import ConversionStrategyFactory
    
    # Create custom strategy
    strategy = ConversionStrategyFactory.create_strategy(
        'docling',
        preserve_formatting=True
    )
    
    # Create converter with custom strategy
    converter = DocxToMarkdownConverter(strategy=strategy)
    result = converter.convert_file("example.docx")
    
    print(f"Using strategy: {strategy.__class__.__name__}")
    print(f"Result: {result}")
    print()


def example_5_error_handling():
    """Example 5: Proper error handling"""
    print("=" * 60)
    print("Example 5: Error Handling")
    print("=" * 60)
    
    converter = DocxToMarkdownConverter()
    
    files = ["file1.docx", "non_existent.docx", "file2.docx"]
    
    successful = []
    failed = []
    
    for file in files:
        result = converter.convert_file(file)
        
        if result.is_success:
            successful.append(result)
            print(f"✓ {file}: Success")
        else:
            failed.append(result)
            print(f"✗ {file}: {result.error_message}")
    
    print(f"\nSummary: {len(successful)} successful, {len(failed)} failed")
    print()


def example_6_silent_mode():
    """Example 6: Silent mode without progress output"""
    print("=" * 60)
    print("Example 6: Silent Mode")
    print("=" * 60)
    
    config = ConverterConfig(output_dir=Path("output/silent"))
    
    # Use silent progress reporter
    converter = DocxToMarkdownConverter(
        config=config,
        progress_reporter=SilentProgressReporter()
    )
    
    batch_result = converter.convert_batch("documents")
    
    print(f"Processed {batch_result.total_files} files silently")
    print(f"Success rate: {batch_result.success_rate:.1f}%")
    print()


def example_7_detailed_results():
    """Example 7: Working with detailed results"""
    print("=" * 60)
    print("Example 7: Detailed Results")
    print("=" * 60)
    
    converter = DocxToMarkdownConverter()
    batch_result = converter.convert_batch("documents")
    
    # Successful conversions
    print("\n✓ Successful conversions:")
    for result in batch_result.successful_results:
        from src.file_processor import FileSizeCalculator
        size = FileSizeCalculator.format_size(result.file_size)
        print(f"  {result.input_path.name} -> {result.output_path.name}")
        print(f"    Size: {size}, Time: {result.processing_time:.2f}s")
    
    # Failed conversions
    if batch_result.failed_results:
        print("\n✗ Failed conversions:")
        for result in batch_result.failed_results:
            print(f"  {result.input_path.name}: {result.error_message}")
    
    print()


def example_8_configuration_builder():
    """Example 8: Building complex configurations"""
    print("=" * 60)
    print("Example 8: Configuration Builder")
    print("=" * 60)
    
    # Build configuration for production use
    config = ConverterConfig(
        output_dir=Path("production/output"),
        preserve_formatting=True,
        preserve_images=True,
        preserve_tables=True,
        log_level=LogLevel.INFO,
        log_file=Path("logs/converter.log"),
        max_workers=8,
        batch_size=20,
        skip_empty_files=True,
        skip_temporary_files=True,
        overwrite_existing=False
    )
    
    converter = DocxToMarkdownConverter(config=config)
    
    print("Production configuration:")
    print(f"  Workers: {config.max_workers}")
    print(f"  Batch size: {config.batch_size}")
    print(f"  Log level: {config.log_level.value}")
    print(f"  Overwrite: {config.overwrite_existing}")
    print()


if __name__ == "__main__":
    print("\n" + "█" * 60)
    print("  DOCUMENT CONVERTER - PROFESSIONAL EXAMPLES")
    print("█" * 60 + "\n")
    
    examples = [
        example_1_basic_conversion,
        example_2_with_configuration,
        example_3_batch_conversion,
        example_4_custom_strategy,
        example_5_error_handling,
        example_6_silent_mode,
        example_7_detailed_results,
        example_8_configuration_builder,
    ]
    
    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"Example error (expected without real files): {e}\n")
    
    print("█" * 60)
    print("  END OF EXAMPLES")
    print("█" * 60 + "\n")
    
    print("💡 Note: These examples demonstrate the API.")
    print("   Create actual DOCX files to see real conversions!")
