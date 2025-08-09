"""
Utility functions for the dotfiles manager
"""

import logging
import os
import shutil
from datetime import datetime
from logging.handlers import RotatingFileHandler
import yaml


def load_config(config_path):
    """Load configuration from YAML file"""
    try:
        with open(config_path, "r") as file:
            return yaml.safe_load(file)
    except Exception as e:
        logging.error(f"Failed to load config: {e}")
        raise


def setup_logging(log_file, max_size=10485760, backup_count=5):
    """Setup rotating file logger"""
    # Create logs directory if it doesn't exist
    log_dir = os.path.dirname(log_file)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # Setup rotating file handler
    handler = RotatingFileHandler(log_file, maxBytes=max_size, backupCount=backup_count)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)

    return logger


def get_timestamp():
    """Get current timestamp in YYYY-MM-DD_HH-MM-SS format"""
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def clean_old_archives(backup_dir, prefix, max_archives):
    """Remove old archives keeping only the latest max_archives"""
    try:
        # Get all archive files with the prefix
        archives = [
            f
            for f in os.listdir(backup_dir)
            if f.startswith(prefix) and f.endswith((".tar.xz", ".tar"))
        ]

        # Sort by modification time (newest first)
        archives.sort(
            key=lambda x: os.path.getmtime(os.path.join(backup_dir, x)), reverse=True
        )

        # Remove excess archives
        for old_archive in archives[max_archives:]:
            os.remove(os.path.join(backup_dir, old_archive))
            logging.info(f"Removed old archive: {old_archive}")

    except Exception as e:
        logging.error(f"Error cleaning old archives: {e}")
        raise
