"""
Comprehensive unit tests following TDD and best practices.
"""

import unittest
from pathlib import Path
import tempfile
import shutil
from unittest.mock import Mock, patch, MagicMock

from src.config import ConverterConfig, ConversionResult, BatchConversionResult, LogLevel
from src.converter import DocxToMarkdownConverter
from src.validators import (
    FileExistsValidator,
    FileExtensionValidator,
    ValidatorFactory
)
from src.strategies import ConversionStrategyFactory
from src.file_processor import FileDiscovery, OutputPathResolver, FileSizeCalculator
from src.progress import ConsoleProgressReporter, SilentProgressReporter
from src.exceptions import ConversionError


class TestConverterConfig(unittest.TestCase):
    """Test configuration object"""
    
    def test_default_configuration(self):
        """Test default configuration values"""
        config = ConverterConfig()
        
        self.assertIsNone(config.output_dir)
        self.assertTrue(config.preserve_formatting)
        self.assertEqual(config.max_workers, 4)
        self.assertFalse(config.overwrite_existing)
    
    def test_custom_configuration(self):
        """Test custom configuration"""
        config = ConverterConfig(
            output_dir=Path("output"),
            max_workers=8,
            overwrite_existing=True
        )
        
        self.assertEqual(config.output_dir, Path("output"))
        self.assertEqual(config.max_workers, 8)
        self.assertTrue(config.overwrite_existing)
    
    def test_invalid_configuration(self):
        """Test configuration validation"""
        with self.assertRaises(ValueError):
            ConverterConfig(max_workers=0)
        
        with self.assertRaises(ValueError):
            ConverterConfig(batch_size=-1)
    
    def test_immutable_configuration(self):
        """Test that configuration is immutable"""
        config = ConverterConfig()
        
        with self.assertRaises(Exception):
            config.max_workers = 10


class TestConversionResult(unittest.TestCase):
    """Test conversion result object"""
    
    def test_successful_result(self):
        """Test successful conversion result"""
        result = ConversionResult(
            input_path=Path("test.docx"),
            output_path=Path("test.md"),
            success=True,
            processing_time=1.5,
            file_size=1024
        )
        
        self.assertTrue(result.is_success)
        self.assertFalse(result.is_failure)
        self.assertEqual(result.processing_time, 1.5)
        self.assertEqual(result.file_size, 1024)
    
    def test_failed_result(self):
        """Test failed conversion result"""
        result = ConversionResult(
            input_path=Path("test.docx"),
            success=False,
            error_message="Conversion failed"
        )
        
        self.assertFalse(result.is_success)
        self.assertTrue(result.is_failure)
        self.assertEqual(result.error_message, "Conversion failed")


class TestBatchConversionResult(unittest.TestCase):
    """Test batch conversion result"""
    
    def test_empty_batch(self):
        """Test empty batch result"""
        result = BatchConversionResult()
        
        self.assertEqual(result.total_files, 0)
        self.assertEqual(result.successful_conversions, 0)
        self.assertEqual(result.failed_conversions, 0)
        self.assertEqual(result.success_rate, 0.0)
    
    def test_batch_statistics(self):
        """Test batch statistics calculation"""
        results = [
            ConversionResult(Path("1.docx"), Path("1.md"), True),
            ConversionResult(Path("2.docx"), Path("2.md"), True),
            ConversionResult(Path("3.docx"), success=False, error_message="Error"),
        ]
        
        batch = BatchConversionResult(results=results)
        
        self.assertEqual(batch.total_files, 3)
        self.assertEqual(batch.successful_conversions, 2)
        self.assertEqual(batch.failed_conversions, 1)
        self.assertAlmostEqual(batch.success_rate, 66.67, places=1)
    
    def test_filtered_results(self):
        """Test filtering successful and failed results"""
        results = [
            ConversionResult(Path("1.docx"), Path("1.md"), True),
            ConversionResult(Path("2.docx"), success=False, error_message="Error"),
        ]
        
        batch = BatchConversionResult(results=results)
        
        self.assertEqual(len(batch.successful_results), 1)
        self.assertEqual(len(batch.failed_results), 1)


class TestValidators(unittest.TestCase):
    """Test validation chain"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = Path(tempfile.mkdtemp())
        self.test_file = self.test_dir / "test.docx"
        self.test_file.touch()
    
    def tearDown(self):
        """Clean up test fixtures"""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_file_exists_validator(self):
        """Test file existence validation"""
        validator = FileExistsValidator()
        
        # Existing file
        is_valid, message = validator.validate(self.test_file)
        self.assertTrue(is_valid)
        
        # Non-existent file
        is_valid, message = validator.validate(Path("nonexistent.docx"))
        self.assertFalse(is_valid)
        self.assertIn("does not exist", message)
    
    def test_file_extension_validator(self):
        """Test file extension validation"""
        validator = FileExtensionValidator(['.docx', '.doc'])
        
        # Valid extension
        is_valid, message = validator.validate(Path("test.docx"))
        self.assertTrue(is_valid)
        
        # Invalid extension
        is_valid, message = validator.validate(Path("test.txt"))
        self.assertFalse(is_valid)
        self.assertIn("Invalid file extension", message)
    
    def test_validator_chain(self):
        """Test validator chaining"""
        validator = ValidatorFactory.create_docx_validator()
        
        # Valid file
        is_valid, message = validator.validate(self.test_file)
        # Will fail because it's not a real DOCX, but tests the chain
        
        # Non-existent file
        is_valid, message = validator.validate(Path("nonexistent.docx"))
        self.assertFalse(is_valid)


class TestFileProcessors(unittest.TestCase):
    """Test file processing utilities"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test fixtures"""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_file_discovery(self):
        """Test file discovery"""
        # Create test files
        (self.test_dir / "file1.docx").touch()
        (self.test_dir / "file2.docx").touch()
        (self.test_dir / "file3.txt").touch()
        
        discovery = FileDiscovery()
        files = discovery.discover_files(self.test_dir, "*.docx")
        
        self.assertEqual(len(files), 2)
        self.assertTrue(all(f.suffix == '.docx' for f in files))
    
    def test_output_path_resolver(self):
        """Test output path resolution"""
        resolver = OutputPathResolver(output_dir=Path("output"))
        
        input_path = Path("input/test.docx")
        output_path = resolver.resolve(input_path)
        
        self.assertEqual(output_path, Path("output/test.md"))
    
    def test_file_size_calculator(self):
        """Test file size calculation"""
        test_file = self.test_dir / "test.txt"
        test_file.write_text("Hello World" * 100)
        
        size = FileSizeCalculator.get_size_bytes(test_file)
        self.assertGreater(size, 0)
        
        formatted = FileSizeCalculator.format_size(size)
        self.assertIn("B", formatted)
        
        # Test larger sizes
        formatted_kb = FileSizeCalculator.format_size(2048)
        self.assertIn("KB", formatted_kb)


class TestProgressReporters(unittest.TestCase):
    """Test progress reporters"""
    
    def test_console_reporter(self):
        """Test console progress reporter"""
        reporter = ConsoleProgressReporter(enable=False)
        
        # Should not raise errors
        reporter.start(10)
        reporter.update(5, "Processing...")
        reporter.complete()
    
    def test_silent_reporter(self):
        """Test silent progress reporter"""
        reporter = SilentProgressReporter()
        
        # Should not raise errors
        reporter.start(10)
        reporter.update(5)
        reporter.complete()


class TestConversionStrategies(unittest.TestCase):
    """Test conversion strategies"""
    
    def test_strategy_factory(self):
        """Test strategy factory"""
        strategy = ConversionStrategyFactory.create_strategy('docling')
        
        self.assertIsNotNone(strategy)
        self.assertTrue(len(strategy.get_supported_extensions()) > 0)
    
    def test_invalid_strategy(self):
        """Test invalid strategy name"""
        with self.assertRaises(ValueError):
            ConversionStrategyFactory.create_strategy('invalid_strategy')


class TestDocxToMarkdownConverter(unittest.TestCase):
    """Test main converter class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = Path(tempfile.mkdtemp())
        self.config = ConverterConfig(output_dir=self.test_dir)
    
    def tearDown(self):
        """Clean up test fixtures"""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_converter_initialization(self):
        """Test converter initialization"""
        converter = DocxToMarkdownConverter(config=self.config)
        
        self.assertIsNotNone(converter)
        self.assertEqual(converter.config, self.config)
    
    def test_convert_nonexistent_file(self):
        """Test converting non-existent file"""
        converter = DocxToMarkdownConverter(config=self.config)
        result = converter.convert_file(Path("nonexistent.docx"))
        
        self.assertFalse(result.is_success)
        self.assertIsNotNone(result.error_message)
    
    def test_batch_conversion_empty_directory(self):
        """Test batch conversion with empty directory"""
        converter = DocxToMarkdownConverter(config=self.config)
        result = converter.convert_batch(self.test_dir)
        
        self.assertEqual(result.total_files, 0)
    
    def test_get_statistics(self):
        """Test statistics generation"""
        converter = DocxToMarkdownConverter(config=self.config)
        
        batch_result = BatchConversionResult(
            results=[
                ConversionResult(Path("1.docx"), Path("1.md"), True, None, 1.0, 1024),
                ConversionResult(Path("2.docx"), Path("2.md"), True, None, 2.0, 2048),
            ],
            total_processing_time=3.5
        )
        
        stats = converter.get_statistics(batch_result)
        
        self.assertEqual(stats['total_files'], 2)
        self.assertEqual(stats['successful'], 2)
        self.assertEqual(stats['failed'], 0)
        self.assertEqual(stats['success_rate_percent'], 100.0)


def run_tests():
    """Run all tests"""
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(__import__(__name__))
    runner = unittest.TextTestRunner(verbosity=2)
    return runner.run(suite)


if __name__ == '__main__':
    run_tests()
