"""
Conversion strategies implementing Strategy pattern.
Each strategy encapsulates a different conversion algorithm.
"""

from pathlib import Path
from typing import Optional
import logging

from docling.document_converter import DocumentConverter

from .interfaces import IConversionStrategy
from .exceptions import ConversionError


class DoclingConversionStrategy(IConversionStrategy):
    """
    Strategy for converting documents using Docling library.
    Implements the Strategy pattern for flexible conversion methods.
    """
    
    def __init__(self, preserve_formatting: bool = True):
        self._preserve_formatting = preserve_formatting
        self._converter = DocumentConverter()
        self._logger = logging.getLogger(self.__class__.__name__)
    
    def convert(self, input_path: Path) -> str:
        """
        Convert document to markdown using Docling.
        
        Args:
            input_path: Path to input document
            
        Returns:
            Converted markdown content
            
        Raises:
            ConversionError: If conversion fails
        """
        try:
            self._logger.debug(f"Converting with Docling: {input_path}")
            
            # Convert document
            result = self._converter.convert(str(input_path))
            
            # Export to markdown
            markdown_content = result.document.export_to_markdown()
            
            if not markdown_content:
                raise ConversionError("Conversion resulted in empty content")
            
            return markdown_content
            
        except Exception as e:
            self._logger.error(f"Docling conversion failed: {e}")
            raise ConversionError(f"Failed to convert {input_path.name}: {str(e)}")
    
    def get_supported_extensions(self) -> list[str]:
        """Get supported file extensions"""
        return ['.docx', '.doc', '.pdf', '.pptx']


class FallbackConversionStrategy(IConversionStrategy):
    """
    Fallback strategy when primary strategy fails.
    Can be used as a backup conversion method.
    """
    
    def convert(self, input_path: Path) -> str:
        """Simple fallback conversion"""
        return f"# {input_path.stem}\n\nFallback conversion - original content not available."
    
    def get_supported_extensions(self) -> list[str]:
        """Get supported file extensions"""
        return ['.docx', '.doc']


class ConversionStrategyFactory:
    """
    Factory for creating conversion strategies.
    Centralizes strategy creation and selection logic.
    """
    
    @staticmethod
    def create_strategy(
        strategy_name: str = "docling",
        **kwargs
    ) -> IConversionStrategy:
        """
        Create a conversion strategy by name.
        
        Args:
            strategy_name: Name of the strategy to create
            **kwargs: Additional arguments for strategy initialization
            
        Returns:
            IConversionStrategy instance
            
        Raises:
            ValueError: If strategy name is not recognized
        """
        strategies = {
            'docling': DoclingConversionStrategy,
            'fallback': FallbackConversionStrategy,
        }
        
        strategy_class = strategies.get(strategy_name.lower())
        if not strategy_class:
            raise ValueError(
                f"Unknown strategy: {strategy_name}. "
                f"Available: {list(strategies.keys())}"
            )
        
        return strategy_class(**kwargs)
