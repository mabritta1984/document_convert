"""
Configuration module for the document converter.
Centralizes all configuration settings following Single Responsibility Principle.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional
from enum import Enum


class LogLevel(Enum):
    """Logging levels enumeration"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class OutputFormat(Enum):
    """Supported output formats"""
    MARKDOWN = "markdown"
    # Future: HTML, PLAIN_TEXT, etc.


@dataclass(frozen=True)
class ConverterConfig:
    """
    Immutable configuration for the document converter.
    Uses dataclass for clean, self-documenting configuration.
    """
    
    output_dir: Optional[Path] = None
    preserve_formatting: bool = True
    preserve_images: bool = True
    preserve_tables: bool = True
    output_format: OutputFormat = OutputFormat.MARKDOWN
    
    # Logging configuration
    log_level: LogLevel = LogLevel.INFO
    log_file: Optional[Path] = None
    
    # Performance settings
    max_workers: int = 4
    batch_size: int = 10
    
    # File processing settings
    skip_empty_files: bool = True
    skip_temporary_files: bool = True
    overwrite_existing: bool = False
    
    def __post_init__(self):
        """Validate configuration after initialization"""
        if self.max_workers < 1:
            raise ValueError("max_workers must be at least 1")
        if self.batch_size < 1:
            raise ValueError("batch_size must be at least 1")


@dataclass
class ConversionResult:
    """
    Result of a conversion operation.
    Encapsulates success/failure state and metadata.
    """
    
    input_path: Path
    output_path: Optional[Path] = None
    success: bool = False
    error_message: Optional[str] = None
    processing_time: float = 0.0
    file_size: int = 0
    
    @property
    def is_success(self) -> bool:
        """Check if conversion was successful"""
        return self.success and self.output_path is not None
    
    @property
    def is_failure(self) -> bool:
        """Check if conversion failed"""
        return not self.success
    
    def __repr__(self) -> str:
        status = "✓" if self.success else "✗"
        return f"{status} {self.input_path.name} -> {self.output_path or 'FAILED'}"


@dataclass
class BatchConversionResult:
    """
    Result of a batch conversion operation.
    Provides statistics and detailed results.
    """
    
    results: list[ConversionResult] = field(default_factory=list)
    total_processing_time: float = 0.0
    
    @property
    def total_files(self) -> int:
        """Total number of files processed"""
        return len(self.results)
    
    @property
    def successful_conversions(self) -> int:
        """Number of successful conversions"""
        return sum(1 for r in self.results if r.is_success)
    
    @property
    def failed_conversions(self) -> int:
        """Number of failed conversions"""
        return sum(1 for r in self.results if r.is_failure)
    
    @property
    def success_rate(self) -> float:
        """Success rate as percentage"""
        if self.total_files == 0:
            return 0.0
        return (self.successful_conversions / self.total_files) * 100
    
    @property
    def successful_results(self) -> list[ConversionResult]:
        """Get only successful results"""
        return [r for r in self.results if r.is_success]
    
    @property
    def failed_results(self) -> list[ConversionResult]:
        """Get only failed results"""
        return [r for r in self.results if r.is_failure]
    
    def __repr__(self) -> str:
        return (
            f"BatchConversionResult("
            f"total={self.total_files}, "
            f"success={self.successful_conversions}, "
            f"failed={self.failed_conversions}, "
            f"rate={self.success_rate:.1f}%)"
        )
