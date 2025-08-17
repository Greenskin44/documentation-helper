"""
LangChain Documentation Helper - Logging Configuration

Centralized logging configuration for the application.
"""

import logging
import os
from datetime import datetime

def setup_logging(log_level: str = "INFO") -> logging.Logger:
    """
    Set up logging configuration for the application.
    
    Args:
        log_level: The logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        
    Returns:
        Configured logger instance
    """
    # Create logs directory if it doesn't exist
    logs_dir = "logs"
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)
    
    # Configure logging format
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        handlers=[
            logging.FileHandler(
                f"logs/langchain_helper_{datetime.now().strftime('%Y%m%d')}.log"
            ),
            logging.StreamHandler()
        ]
    )
    
    # Get logger for the application
    logger = logging.getLogger("langchain_helper")
    
    return logger


# Default logger instance
logger = setup_logging()
