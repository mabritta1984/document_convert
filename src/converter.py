"""
Main converter module for DOCX to Markdown conversion using Docling.
Refactored following SOLID principles and Clean Code practices.
"""

import time
from pathlib import Path
from typing import Optional, Union
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging

from .config import ConverterConfig, ConversionResult, BatchConversionResult
from .interfaces import IConversionStrategy, IProgressReporter
from .validators import ValidatorFactory, IFileValidator
from .strategies import ConversionStrategyFactory
from .progress import ConsoleProgressReporter, SilentProgressReporter
from .file_processor import FileDiscovery, OutputPathResolver, FileWriter, FileSizeCalculator
from .exceptions import ConversionError, FileNotFoundError as CustomFileNotFoundError
from .logger import get_logger

logger = get_logger(__name__)


class DocxToMarkdownConverter:
    """
    Professional document converter following Clean Architecture principles.
    
    This class orchestrates the conversion process using dependency injection,
    strategy pattern, and clear separation of concerns.
    
    Example:
        >>> config = ConverterConfig(output_dir=Path("output"))
        >>> converter = DocxToMarkdownConverter(config)
        >>> result = converter.convert_file(Path("input.docx"))
        >>> print(result.is_success)
    """

    def __init__(
        self,
        config: Optional[ConverterConfig] = None,
        strategy: Optional[IConversionStrategy] = None,
        validator: Optional[IFileValidator] = None,
        progress_reporter: Optional[IProgressReporter] = None
    ):
        """
        Initialize the converter with dependency injection.

        Args:
            config: Configuration object (uses defaults if None)
            strategy: Conversion strategy (uses Docling if None)
            validator: File validator (uses default chain if None)
            progress_reporter: Progress reporter (uses console if None)
        """
        # Use default config if not provided
        self._config = config or ConverterConfig()
        
        # Inject dependencies (Strategy Pattern + Dependency Injection)
        self._strategy = strategy or ConversionStrategyFactory.create_strategy('docling')
        self._validator = validator or ValidatorFactory.create_docx_validator(
            skip_temp_files=self._config.skip_temporary_files
        )
        self._progress_reporter = progress_reporter or ConsoleProgressReporter()
        
        # Helper components following SRP
        self._file_discovery = FileDiscovery(logger)
        self._path_resolver = OutputPathResolver(self._config.output_dir)
        self._file_writer = FileWriter()
        
        logger.info("DocxToMarkdownConverter initialized with professional architecture")

    def convert_file(
        self,
        input_path: Union[str, Path],
        output_path: Optional[Union[str, Path]] = None
    ) -> ConversionResult:
        """
        Convert a single DOCX file to Markdown with comprehensive error handling.
        
        This method follows the Template Method pattern and uses Strategy pattern
        for the actual conversion logic.

        Args:
            input_path: Path to the input DOCX file
            output_path: Path for the output Markdown file (optional)

        Returns:
            ConversionResult object with detailed conversion information

        Example:
            >>> result = converter.convert_file("document.docx")
            >>> if result.is_success:
            ...     print(f"Saved to: {result.output_path}")
        """
        input_path = Path(input_path)
        start_time = time.time()
        
        # Step 1: Validate input file (Chain of Responsibility)
        is_valid, error_message = self._validator.validate(input_path)
        if not is_valid:
            logger.warning(f"Validation failed: {error_message}")
            return ConversionResult(
                input_path=input_path,
                success=False,
                error_message=error_message,
                processing_time=time.time() - start_time
            )

        logger.info(f"Starting conversion: {input_path}")

        try:
            # Step 2: Convert document using strategy
            markdown_content = self._strategy.convert(input_path)
            
            # Step 3: Resolve output path
            resolved_output_path = self._path_resolver.resolve(
                input_path=input_path,
                output_path=Path(output_path) if output_path else None
            )
            
            # Step 4: Write to file
            self._path_resolver.ensure_output_directory(resolved_output_path)
            write_success = self._file_writer.write(
                content=markdown_content,
                output_path=resolved_output_path,
                overwrite=self._config.overwrite_existing
            )
            
            if not write_success:
                raise ConversionError("Failed to write output file")
            
            # Step 5: Build success result
            processing_time = time.time() - start_time
            file_size = FileSizeCalculator.get_size_bytes(resolved_output_path)
            
            logger.info(
                f"Conversion successful: {input_path.name} -> {resolved_output_path.name} "
                f"({processing_time:.2f}s)"
            )
            
            return ConversionResult(
                input_path=input_path,
                output_path=resolved_output_path,
                success=True,
                processing_time=processing_time,
                file_size=file_size
            )

        except Exception as e:
            processing_time = time.time() - start_time
            error_msg = f"Failed to convert {input_path.name}: {str(e)}"
            logger.error(error_msg)
            
            return ConversionResult(
                input_path=input_path,
                success=False,
                error_message=error_msg,
                processing_time=processing_time
            )

    def convert_batch(
        self,
        input_dir: Union[str, Path],
        pattern: str = "*.docx",
        recursive: bool = False,
        parallel: bool = True
    ) -> BatchConversionResult:
        """
        Convert multiple DOCX files with parallel processing support.
        
        Uses ThreadPoolExecutor for improved performance on I/O bound operations.
        Progress is reported in real-time using the injected progress reporter.

        Args:
            input_dir: Directory containing DOCX files
            pattern: Glob pattern for file matching (default: "*.docx")
            recursive: Whether to search subdirectories recursively
            parallel: Whether to use parallel processing

        Returns:
            BatchConversionResult with detailed statistics

        Example:
            >>> result = converter.convert_batch("documents/", recursive=True)
            >>> print(f"Success rate: {result.success_rate:.1f}%")
        """
        input_dir = Path(input_dir)
        batch_start_time = time.time()
        
        # Validate input directory
        if not input_dir.exists() or not input_dir.is_dir():
            raise CustomFileNotFoundError(f"Input directory not found: {input_dir}")

        # Discover files
        files = self._file_discovery.discover_files(
            directory=input_dir,
            pattern=pattern,
            recursive=recursive
        )
        
        if not files:
            logger.warning(f"No files found matching pattern: {pattern}")
            return BatchConversionResult(total_processing_time=0.0)
        
        logger.info(f"Found {len(files)} file(s) to convert")
        
        # Start progress reporting
        self._progress_reporter.start(len(files))
        
        # Choose processing method
        if parallel and len(files) > 1:
            results = self._convert_parallel(files)
        else:
            results = self._convert_sequential(files)
        
        # Complete progress reporting
        self._progress_reporter.complete()
        
        # Calculate total time
        total_time = time.time() - batch_start_time
        
        # Build batch result
        batch_result = BatchConversionResult(
            results=results,
            total_processing_time=total_time
        )
        
        # Log summary
        logger.info(
            f"Batch conversion complete: {batch_result.successful_conversions} successful, "
            f"{batch_result.failed_conversions} failed "
            f"({batch_result.success_rate:.1f}% success rate, {total_time:.2f}s total)"
        )
        
        return batch_result
    
    def _convert_sequential(self, files: list[Path]) -> list[ConversionResult]:
        """Convert files sequentially"""
        results = []
        
        for idx, file_path in enumerate(files, 1):
            result = self.convert_file(file_path)
            results.append(result)
            
            status = "✓" if result.is_success else "✗"
            self._progress_reporter.update(idx, f"{status} {file_path.name}")
        
        return results
    
    def _convert_parallel(self, files: list[Path]) -> list[ConversionResult]:
        """Convert files in parallel using ThreadPoolExecutor"""
        results = []
        completed = 0
        
        with ThreadPoolExecutor(max_workers=self._config.max_workers) as executor:
            # Submit all tasks
            future_to_file = {
                executor.submit(self.convert_file, file_path): file_path
                for file_path in files
            }
            
            # Process completed tasks
            for future in as_completed(future_to_file):
                file_path = future_to_file[future]
                completed += 1
                
                try:
                    result = future.result()
                    results.append(result)
                    
                    status = "✓" if result.is_success else "✗"
                    self._progress_reporter.update(completed, f"{status} {file_path.name}")
                    
                except Exception as e:
                    logger.error(f"Unexpected error processing {file_path}: {e}")
                    results.append(ConversionResult(
                        input_path=file_path,
                        success=False,
                        error_message=str(e)
                    ))
                    self._progress_reporter.update(completed, f"✗ {file_path.name}")
        
        return results

    def get_statistics(self, result: BatchConversionResult) -> dict:
        """
        Get detailed statistics from batch conversion result.
        
        Args:
            result: BatchConversionResult to analyze
            
        Returns:
            Dictionary with detailed statistics
        """
        total_size = sum(r.file_size for r in result.successful_results)
        avg_time = (
            sum(r.processing_time for r in result.results) / len(result.results)
            if result.results else 0
        )
        
        return {
            'total_files': result.total_files,
            'successful': result.successful_conversions,
            'failed': result.failed_conversions,
            'success_rate_percent': result.success_rate,
            'total_processing_time_seconds': result.total_processing_time,
            'average_time_per_file_seconds': avg_time,
            'total_output_size_bytes': total_size,
            'total_output_size_formatted': FileSizeCalculator.format_size(total_size)
        }
    
    @property
    def config(self) -> ConverterConfig:
        """Get current configuration"""
        return self._config
