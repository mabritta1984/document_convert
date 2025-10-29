"""
Progress reporting implementations.
Provides feedback to users during long-running operations.
"""

import sys
from typing import Optional

from .interfaces import IProgressReporter


class ConsoleProgressReporter(IProgressReporter):
    """Console-based progress reporter with progress bar"""
    
    def __init__(self, enable: bool = True):
        self._enable = enable
        self._total = 0
        self._current = 0
    
    def start(self, total: int) -> None:
        """Start progress tracking"""
        self._total = total
        self._current = 0
        if self._enable and total > 0:
            print(f"\n🚀 Starting conversion of {total} file(s)...")
            print("─" * 50)
    
    def update(self, current: int, message: str = "") -> None:
        """Update progress with optional message"""
        self._current = current
        
        if not self._enable or self._total == 0:
            return
        
        percentage = (current / self._total) * 100
        filled = int(percentage / 2)
        bar = "█" * filled + "░" * (50 - filled)
        
        sys.stdout.write(f"\r[{bar}] {percentage:.1f}% | {current}/{self._total}")
        
        if message:
            sys.stdout.write(f" | {message}")
        
        sys.stdout.flush()
    
    def complete(self) -> None:
        """Mark progress as complete"""
        if self._enable and self._total > 0:
            print("\n" + "─" * 50)
            print(f"✓ Completed: {self._current}/{self._total} files\n")


class SilentProgressReporter(IProgressReporter):
    """Silent progress reporter that does nothing"""
    
    def start(self, total: int) -> None:
        pass
    
    def update(self, current: int, message: str = "") -> None:
        pass
    
    def complete(self) -> None:
        pass


class LoggingProgressReporter(IProgressReporter):
    """Progress reporter that logs to logger"""
    
    def __init__(self, logger):
        self._logger = logger
        self._total = 0
    
    def start(self, total: int) -> None:
        self._total = total
        self._logger.info(f"Starting conversion of {total} file(s)")
    
    def update(self, current: int, message: str = "") -> None:
        percentage = (current / self._total * 100) if self._total > 0 else 0
        self._logger.info(f"Progress: {percentage:.1f}% ({current}/{self._total}) {message}")
    
    def complete(self) -> None:
        self._logger.info(f"Conversion complete: {self._total} file(s)")
