"""
Logger utility for the automation framework.
Provides centralized logging functionality with different log levels.
"""

import logging
import os
from datetime import datetime
from config.config import Config


class Logger:
    """Logger utility class for framework-wide logging."""
    
    def __init__(self, name: str = __name__, level: str = None):
        """
        Initialize logger with specified name and level.
        
        Args:
            name (str): Logger name
            level (str): Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        self.logger = logging.getLogger(name)
        self.level = level or Config.LOG_LEVEL
        
        # Set log level
        numeric_level = getattr(logging, self.level, logging.INFO)
        self.logger.setLevel(numeric_level)
        
        # Avoid adding multiple handlers
        if not self.logger.handlers:
            self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup console and file handlers for logging."""
        # Create logs directory if it doesn't exist
        logs_dir = os.path.join(Config.PROJECT_ROOT, 'logs')
        os.makedirs(logs_dir, exist_ok=True)
        
        # Create formatters
        detailed_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
        )
        simple_formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        )
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(simple_formatter)
        
        # File handler for all logs
        log_filename = f"test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        file_handler = logging.FileHandler(os.path.join(logs_dir, log_filename))
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(detailed_formatter)
        
        # Error file handler
        error_filename = f"errors_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        error_handler = logging.FileHandler(os.path.join(logs_dir, error_filename))
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(detailed_formatter)
        
        # Add handlers to logger
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
        self.logger.addHandler(error_handler)
    
    def debug(self, message: str):
        """Log debug message."""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message."""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message."""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Log error message."""
        self.logger.error(message)
    
    def critical(self, message: str):
        """Log critical message."""
        self.logger.critical(message)


# Create a global logger instance
log = Logger(__name__)


def get_logger(name: str = __name__, level: str = None) -> Logger:
    """
    Get a logger instance.
    
    Args:
        name (str): Logger name
        level (str): Log level
        
    Returns:
        Logger: Logger instance
    """
    return Logger(name, level)
