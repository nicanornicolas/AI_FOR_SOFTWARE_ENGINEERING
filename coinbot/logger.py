# coinbot/logger.py

import logging
import sys

def setup_logger():
    """
    Set up a logger that outputs to both console and a file.
    """
    # Create a logger
    logger = logging.getLogger("CoinBot")
    logger.setLevel(logging.DEBUG)  # Set the lowest level to capture all messages

    # --- Console Handler ---
    # Outputs logs to the standard error stream
    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setLevel(logging.INFO)  # Only show INFO and above on the console
    
    # --- File Handler ---
    # Saves all DEBUG level logs to a file for detailed analysis
    file_handler = logging.FileHandler("coinbot.log")
    file_handler.setLevel(logging.DEBUG)
    
    # --- Formatter ---
    # Defines the format of the log messages
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)
    
    # --- Add Handlers to Logger ---
    # Avoid adding handlers if they already exist (e.g., in a testing scenario)
    if not logger.handlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
    return logger

# Create a logger instance to be used across the application
log = setup_logger()