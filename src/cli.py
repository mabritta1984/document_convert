"""
Command-line interface for the document converter
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

from .converter import DocxToMarkdownConverter
from .logger import get_logger
from .exceptions import DocumentConverterError

logger = get_logger(__name__)


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Convert DOCX files to Markdown using Docling',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert a single file
  python -m src.cli input.docx
  
  # Convert with custom output path
  python -m src.cli input.docx -o output.md
  
  # Convert all DOCX files in a directory
  python -m src.cli --batch ./documents
  
  # Convert recursively with custom output directory
  python -m src.cli --batch ./documents -r --output-dir ./markdown
        """
    )
    
    parser.add_argument(
        'input',
        type=str,
        help='Input DOCX file or directory (with --batch)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output Markdown file path (for single file conversion)'
    )
    
    parser.add_argument(
        '--output-dir',
        type=str,
        help='Output directory for converted files'
    )
    
    parser.add_argument(
        '--batch',
        action='store_true',
        help='Batch convert all DOCX files in the input directory'
    )
    
    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        help='Search for files recursively (only with --batch)'
    )
    
    parser.add_argument(
        '--pattern',
        type=str,
        default='*.docx',
        help='File pattern for batch conversion (default: *.docx)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='Document Converter 1.0.0'
    )
    
    args = parser.parse_args()
    
    # Configure logging
    if args.verbose:
        import logging
        logger.setLevel(logging.DEBUG)
    
    try:
        # Initialize converter
        converter = DocxToMarkdownConverter(output_dir=args.output_dir)
        
        if args.batch:
            # Batch conversion
            logger.info(f"Starting batch conversion from: {args.input}")
            converted_files = converter.convert_batch(
                input_dir=args.input,
                pattern=args.pattern,
                recursive=args.recursive
            )
            
            print(f"\n✓ Successfully converted {len(converted_files)} files")
            if args.verbose:
                for file in converted_files:
                    print(f"  - {file}")
        
        else:
            # Single file conversion
            logger.info(f"Converting file: {args.input}")
            output_path = converter.convert_file(
                input_path=args.input,
                output_path=args.output
            )
            
            print(f"\n✓ Successfully converted to: {output_path}")
        
        return 0
    
    except DocumentConverterError as e:
        print(f"\n✗ Error: {str(e)}", file=sys.stderr)
        return 1
    
    except KeyboardInterrupt:
        print("\n\n✗ Conversion interrupted by user", file=sys.stderr)
        return 130
    
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
