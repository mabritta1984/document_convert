"""
File validators implementing Chain of Responsibility pattern.
Each validator can be chained to create complex validation logic.
"""

from pathlib import Path
from typing import Optional

from .interfaces import IFileValidator


class BaseFileValidator(IFileValidator):
    """Base validator implementing Chain of Responsibility"""
    
    def __init__(self, next_validator: Optional[IFileValidator] = None):
        self._next_validator = next_validator
    
    def validate(self, file_path: Path) -> tuple[bool, str]:
        """Validate and pass to next validator if exists"""
        is_valid, message = self._validate_impl(file_path)
        
        if not is_valid:
            return False, message
        
        if self._next_validator:
            return self._next_validator.validate(file_path)
        
        return True, ""
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        """Override in subclasses"""
        return True, ""


class FileExistsValidator(BaseFileValidator):
    """Validates that file exists"""
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        if not file_path.exists():
            return False, f"File does not exist: {file_path}"
        return True, ""


class FileReadableValidator(BaseFileValidator):
    """Validates that file is readable"""
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        if not file_path.is_file():
            return False, f"Path is not a file: {file_path}"
        
        try:
            with open(file_path, 'rb'):
                pass
            return True, ""
        except PermissionError:
            return False, f"Permission denied: {file_path}"
        except Exception as e:
            return False, f"Cannot read file: {e}"


class FileExtensionValidator(BaseFileValidator):
    """Validates file extension"""
    
    def __init__(
        self,
        allowed_extensions: list[str],
        next_validator: Optional[IFileValidator] = None
    ):
        super().__init__(next_validator)
        self._allowed_extensions = [ext.lower() for ext in allowed_extensions]
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        ext = file_path.suffix.lower()
        if ext not in self._allowed_extensions:
            return False, f"Invalid file extension: {ext}. Allowed: {self._allowed_extensions}"
        return True, ""


class FileSizeValidator(BaseFileValidator):
    """Validates file size"""
    
    def __init__(
        self,
        max_size_mb: float = 100,
        next_validator: Optional[IFileValidator] = None
    ):
        super().__init__(next_validator)
        self._max_size_bytes = max_size_mb * 1024 * 1024
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        if not file_path.exists():
            return True, ""  # Let FileExistsValidator handle this
        
        file_size = file_path.stat().st_size
        if file_size > self._max_size_bytes:
            size_mb = file_size / (1024 * 1024)
            max_mb = self._max_size_bytes / (1024 * 1024)
            return False, f"File too large: {size_mb:.2f}MB (max: {max_mb:.2f}MB)"
        
        if file_size == 0:
            return False, "File is empty"
        
        return True, ""


class TemporaryFileValidator(BaseFileValidator):
    """Validates that file is not a temporary file"""
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        filename = file_path.name
        
        # Skip temporary files (Word temp files start with ~$)
        if filename.startswith('~$'):
            return False, f"Temporary file skipped: {filename}"
        
        # Skip hidden files
        if filename.startswith('.') and len(filename) > 1:
            return False, f"Hidden file skipped: {filename}"
        
        return True, ""


class ValidatorFactory:
    """
    Factory for creating validator chains.
    Simplifies validator creation and promotes reusability.
    """
    
    @staticmethod
    def create_docx_validator(
        max_size_mb: float = 100,
        skip_temp_files: bool = True
    ) -> IFileValidator:
        """Create a validator chain for DOCX files"""
        
        # Build chain from end to start
        chain = FileSizeValidator(max_size_mb)
        chain = FileExtensionValidator(['.docx', '.doc'], chain)
        chain = FileReadableValidator(chain)
        chain = FileExistsValidator(chain)
        
        if skip_temp_files:
            chain = TemporaryFileValidator(chain)
        
        return chain
    
    @staticmethod
    def create_basic_validator() -> IFileValidator:
        """Create a basic validator chain"""
        chain = FileReadableValidator()
        chain = FileExistsValidator(chain)
        return chain
