"""
Advanced usage examples for the Document Converter
"""

from pathlib import Path
import sys
import logging

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converter import DocxToMarkdownConverter
from src.logger import get_logger
from src.exceptions import ConversionError, FileNotFoundError


def example_with_error_handling():
    """Demonstrate proper error handling"""
    print("Example: Error Handling")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter()
    
    files_to_convert = [
        "existing_file.docx",
        "non_existent_file.docx",
        "another_file.docx"
    ]
    
    successful = []
    failed = []
    
    for file_path in files_to_convert:
        try:
            output = converter.convert_file(file_path)
            successful.append(output)
            print(f"✓ Converted: {file_path}")
        except FileNotFoundError as e:
            failed.append((file_path, "File not found"))
            print(f"✗ Failed: {file_path} - {e}")
        except ConversionError as e:
            failed.append((file_path, "Conversion error"))
            print(f"✗ Failed: {file_path} - {e}")
        except Exception as e:
            failed.append((file_path, "Unknown error"))
            print(f"✗ Failed: {file_path} - {e}")
    
    print(f"\nSummary: {len(successful)} successful, {len(failed)} failed")
    print()


def example_with_custom_logging():
    """Demonstrate custom logging configuration"""
    print("Example: Custom Logging")
    print("-" * 50)
    
    # Configure custom logger
    logger = get_logger(
        __name__,
        level=logging.DEBUG,
        log_file="logs/converter.log"
    )
    
    logger.info("Starting conversion with custom logging")
    
    converter = DocxToMarkdownConverter(output_dir="output")
    
    try:
        output = converter.convert_file("example.docx")
        logger.info(f"Conversion successful: {output}")
    except Exception as e:
        logger.error(f"Conversion failed: {e}")
    
    print()


def example_programmatic_workflow():
    """Demonstrate a complete programmatic workflow"""
    print("Example: Complete Workflow")
    print("-" * 50)
    
    # 1. Initialize converter with configuration
    converter = DocxToMarkdownConverter(output_dir="final_output")
    
    # 2. Process input directory
    input_dir = Path("input_documents")
    
    if not input_dir.exists():
        print(f"Creating input directory: {input_dir}")
        input_dir.mkdir(parents=True, exist_ok=True)
    
    # 3. Convert all files
    try:
        print(f"Scanning directory: {input_dir}")
        converted = converter.convert_batch(
            input_dir=input_dir,
            pattern="*.docx",
            recursive=True
        )
        
        # 4. Post-process results
        print(f"\nConversion complete!")
        print(f"Total files converted: {len(converted)}")
        
        # 5. Generate report
        report = []
        report.append("# Conversion Report\n")
        report.append(f"Total files: {len(converted)}\n")
        report.append("\n## Converted Files:\n")
        
        for file in converted:
            report.append(f"- {file}\n")
        
        # Save report
        report_path = Path("final_output/report.md")
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text("".join(report), encoding="utf-8")
        
        print(f"Report saved to: {report_path}")
        
    except Exception as e:
        print(f"Error during workflow: {e}")
    
    print()


def example_filtering_files():
    """Demonstrate file filtering during batch conversion"""
    print("Example: File Filtering")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter(output_dir="filtered_output")
    
    input_dir = Path("documents")
    
    # Get all DOCX files
    all_files = list(input_dir.glob("*.docx")) if input_dir.exists() else []
    
    # Filter files based on criteria (e.g., filename, size, etc.)
    filtered_files = [
        f for f in all_files 
        if not f.name.startswith("~")  # Skip temporary files
        and f.stat().st_size > 0  # Skip empty files
    ]
    
    print(f"Found {len(all_files)} files, processing {len(filtered_files)} after filtering")
    
    # Convert filtered files
    for file_path in filtered_files:
        try:
            output = converter.convert_file(file_path)
            print(f"✓ Converted: {file_path.name}")
        except Exception as e:
            print(f"✗ Failed: {file_path.name} - {e}")
    
    print()


if __name__ == "__main__":
    print("=" * 50)
    print("Document Converter - Advanced Examples")
    print("=" * 50)
    print()
    
    example_with_error_handling()
    example_with_custom_logging()
    example_programmatic_workflow()
    example_filtering_files()
    
    print("=" * 50)
