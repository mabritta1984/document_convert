"""
Interfaces and abstract base classes for the document converter.
Follows Interface Segregation Principle and Dependency Inversion Principle.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Protocol, runtime_checkable

from .config import ConversionResult, BatchConversionResult


@runtime_checkable
class IDocumentConverter(Protocol):
    """
    Interface for document converters.
    Any converter implementation must follow this protocol.
    """
    
    def convert_file(self, input_path: Path, output_path: Path) -> ConversionResult:
        """Convert a single document file"""
        ...
    
    def supports_format(self, file_extension: str) -> bool:
        """Check if the converter supports the given file format"""
        ...


class IFileValidator(ABC):
    """Abstract interface for file validation"""
    
    @abstractmethod
    def validate(self, file_path: Path) -> tuple[bool, str]:
        """
        Validate a file.
        Returns (is_valid, error_message)
        """
        pass


class IOutputWriter(ABC):
    """Abstract interface for output writing"""
    
    @abstractmethod
    def write(self, content: str, output_path: Path) -> bool:
        """Write content to output file"""
        pass


class IProgressReporter(ABC):
    """Abstract interface for progress reporting"""
    
    @abstractmethod
    def start(self, total: int) -> None:
        """Start progress tracking"""
        pass
    
    @abstractmethod
    def update(self, current: int, message: str = "") -> None:
        """Update progress"""
        pass
    
    @abstractmethod
    def complete(self) -> None:
        """Mark progress as complete"""
        pass


class IConversionStrategy(ABC):
    """
    Strategy pattern interface for different conversion strategies.
    Allows easy extension with new conversion methods.
    """
    
    @abstractmethod
    def convert(self, input_path: Path) -> str:
        """
        Convert document and return content as string.
        Returns the converted content.
        """
        pass
    
    @abstractmethod
    def get_supported_extensions(self) -> list[str]:
        """Get list of supported file extensions"""
        pass
