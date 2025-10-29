"""
Basic usage examples for the Document Converter
"""

from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converter import DocxToMarkdownConverter


def example_single_file():
    """Convert a single DOCX file to Markdown"""
    print("Example 1: Converting a single file")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter()
    
    # Convert file (will save as input_file.md in same directory)
    try:
        output_path = converter.convert_file("example.docx")
        print(f"✓ Converted successfully to: {output_path}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_with_output_path():
    """Convert with custom output path"""
    print("Example 2: Converting with custom output path")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter()
    
    try:
        output_path = converter.convert_file(
            input_path="example.docx",
            output_path="output/custom_name.md"
        )
        print(f"✓ Converted successfully to: {output_path}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_with_output_directory():
    """Convert with output directory"""
    print("Example 3: Converting with output directory")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter(output_dir="markdown_files")
    
    try:
        output_path = converter.convert_file("example.docx")
        print(f"✓ Converted successfully to: {output_path}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_batch_conversion():
    """Convert multiple files in a directory"""
    print("Example 4: Batch conversion")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter(output_dir="converted")
    
    try:
        converted_files = converter.convert_batch(
            input_dir="documents",
            pattern="*.docx",
            recursive=False
        )
        print(f"✓ Converted {len(converted_files)} files successfully")
        for file in converted_files:
            print(f"  - {file}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_recursive_batch():
    """Convert files recursively in subdirectories"""
    print("Example 5: Recursive batch conversion")
    print("-" * 50)
    
    converter = DocxToMarkdownConverter(output_dir="all_markdown")
    
    try:
        converted_files = converter.convert_batch(
            input_dir="documents",
            pattern="*.docx",
            recursive=True
        )
        print(f"✓ Converted {len(converted_files)} files successfully")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


if __name__ == "__main__":
    print("=" * 50)
    print("Document Converter - Usage Examples")
    print("=" * 50)
    print()
    
    # Run examples (these will fail without actual files, but demonstrate usage)
    example_single_file()
    example_with_output_path()
    example_with_output_directory()
    example_batch_conversion()
    example_recursive_batch()
    
    print("=" * 50)
    print("Note: Examples will fail without actual DOCX files")
    print("Create some DOCX files to test the converter!")
    print("=" * 50)
