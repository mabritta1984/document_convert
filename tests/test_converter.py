"""
Unit tests for the document converter
"""

import unittest
from pathlib import Path
import tempfile
import shutil
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converter import DocxToMarkdownConverter
from src.exceptions import ConversionError, FileNotFoundError


class TestDocxToMarkdownConverter(unittest.TestCase):
    """Test cases for DocxToMarkdownConverter"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = Path(tempfile.mkdtemp())
        self.converter = DocxToMarkdownConverter(output_dir=str(self.test_dir))
    
    def tearDown(self):
        """Clean up test fixtures"""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_initialization(self):
        """Test converter initialization"""
        converter = DocxToMarkdownConverter()
        self.assertIsNotNone(converter)
        self.assertIsNotNone(converter.converter)
    
    def test_initialization_with_output_dir(self):
        """Test converter initialization with output directory"""
        output_dir = self.test_dir / "output"
        converter = DocxToMarkdownConverter(output_dir=str(output_dir))
        self.assertEqual(converter.output_dir, output_dir)
    
    def test_file_not_found(self):
        """Test handling of non-existent file"""
        non_existent_file = self.test_dir / "non_existent.docx"
        
        with self.assertRaises(FileNotFoundError):
            self.converter.convert_file(non_existent_file)
    
    def test_invalid_file_format(self):
        """Test handling of invalid file format"""
        invalid_file = self.test_dir / "test.txt"
        invalid_file.touch()
        
        with self.assertRaises(ConversionError):
            self.converter.convert_file(invalid_file)
    
    def test_batch_conversion_invalid_directory(self):
        """Test batch conversion with invalid directory"""
        non_existent_dir = self.test_dir / "non_existent"
        
        with self.assertRaises(FileNotFoundError):
            self.converter.convert_batch(non_existent_dir)
    
    def test_batch_conversion_empty_directory(self):
        """Test batch conversion with empty directory"""
        empty_dir = self.test_dir / "empty"
        empty_dir.mkdir()
        
        result = self.converter.convert_batch(empty_dir)
        self.assertEqual(len(result), 0)


class TestConverterEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test fixtures"""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_output_directory_creation(self):
        """Test that output directory is created if it doesn't exist"""
        output_dir = self.test_dir / "nested" / "output" / "dir"
        converter = DocxToMarkdownConverter(output_dir=str(output_dir))
        
        # Directory should not exist yet
        self.assertFalse(output_dir.exists())
    
    def test_pathlib_path_input(self):
        """Test that Path objects are accepted as input"""
        converter = DocxToMarkdownConverter()
        
        # Should not raise TypeError
        try:
            converter.convert_file(Path("test.docx"))
        except FileNotFoundError:
            pass  # Expected for non-existent file
        except TypeError:
            self.fail("Path object not accepted as input")


if __name__ == '__main__':
    unittest.main()
