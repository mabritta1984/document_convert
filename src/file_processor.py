"""
File processing utilities with Single Responsibility Principle.
Each class has one clear purpose.
"""

from pathlib import Path
from typing import Iterator, Optional
import logging


class FileDiscovery:
    """
    Responsible for discovering files in directories.
    Separates file discovery from conversion logic.
    """
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        self._logger = logger or logging.getLogger(self.__class__.__name__)
    
    def discover_files(
        self,
        directory: Path,
        pattern: str = "*.docx",
        recursive: bool = False
    ) -> list[Path]:
        """
        Discover files matching pattern in directory.
        
        Args:
            directory: Directory to search
            pattern: Glob pattern for matching files
            recursive: Whether to search recursively
            
        Returns:
            List of discovered file paths
        """
        if not directory.exists():
            self._logger.warning(f"Directory does not exist: {directory}")
            return []
        
        if not directory.is_dir():
            self._logger.warning(f"Path is not a directory: {directory}")
            return []
        
        try:
            if recursive:
                files = list(directory.rglob(pattern))
            else:
                files = list(directory.glob(pattern))
            
            self._logger.info(f"Discovered {len(files)} file(s) in {directory}")
            return sorted(files)
            
        except Exception as e:
            self._logger.error(f"Error discovering files: {e}")
            return []


class OutputPathResolver:
    """
    Responsible for resolving output file paths.
    Handles path generation logic with various strategies.
    """
    
    def __init__(self, output_dir: Optional[Path] = None):
        self._output_dir = output_dir
    
    def resolve(
        self,
        input_path: Path,
        output_path: Optional[Path] = None,
        extension: str = ".md"
    ) -> Path:
        """
        Resolve the output path for a given input file.
        
        Args:
            input_path: Input file path
            output_path: Explicit output path (if provided)
            extension: Output file extension
            
        Returns:
            Resolved output path
        """
        # Use explicit output path if provided
        if output_path:
            return Path(output_path)
        
        # Use output directory if configured
        if self._output_dir:
            return self._output_dir / f"{input_path.stem}{extension}"
        
        # Default: same directory as input with new extension
        return input_path.with_suffix(extension)
    
    def ensure_output_directory(self, output_path: Path) -> None:
        """Ensure output directory exists"""
        output_path.parent.mkdir(parents=True, exist_ok=True)


class FileWriter:
    """
    Responsible for writing content to files.
    Handles file I/O operations safely.
    """
    
    def __init__(self, encoding: str = 'utf-8'):
        self._encoding = encoding
        self._logger = logging.getLogger(self.__class__.__name__)
    
    def write(
        self,
        content: str,
        output_path: Path,
        overwrite: bool = True
    ) -> bool:
        """
        Write content to file.
        
        Args:
            content: Content to write
            output_path: Output file path
            overwrite: Whether to overwrite existing files
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Check if file exists and overwrite is disabled
            if output_path.exists() and not overwrite:
                self._logger.warning(f"File exists, skipping: {output_path}")
                return False
            
            # Ensure directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Write content
            output_path.write_text(content, encoding=self._encoding)
            
            self._logger.debug(f"Written to: {output_path}")
            return True
            
        except Exception as e:
            self._logger.error(f"Failed to write file {output_path}: {e}")
            return False


class FileSizeCalculator:
    """Utility for calculating and formatting file sizes"""
    
    @staticmethod
    def get_size_bytes(file_path: Path) -> int:
        """Get file size in bytes"""
        try:
            return file_path.stat().st_size
        except Exception:
            return 0
    
    @staticmethod
    def format_size(size_bytes: int) -> str:
        """Format size in human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"
