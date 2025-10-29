"""
Custom exceptions for the document converter
"""


class DocumentConverterError(Exception):
    """Base exception for document converter errors"""
    pass


class ConversionError(DocumentConverterError):
    """Raised when document conversion fails"""
    pass


class FileNotFoundError(DocumentConverterError):
    """Raised when input file or directory is not found"""
    pass


class InvalidFormatError(DocumentConverterError):
    """Raised when file format is not supported"""
    pass


class ConfigurationError(DocumentConverterError):
    """Raised when configuration is invalid"""
    pass
