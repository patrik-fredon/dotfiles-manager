#!/usr/bin/env python3
"""
Main entry point for the dotfiles manager
"""
import argparse
import logging
import os
import sys
from src.backup_manager import BackupManager
from src.github_manager import GitHubManager
from src.sync_manager import SyncManager
from src.utils import load_config, setup_logging, get_timestamp


def main():
    # Setup argument parser
    parser = argparse.ArgumentParser(description="Dotfiles Manager")
    parser.add_argument(
        "action", choices=["backup", "github", "sync", "all"], help="Action to perform"
    )

    args = parser.parse_args()

    # Load configuration
    config_path = os.path.join(os.path.dirname(__file__), "config", "config.yaml")
    try:
        config = load_config(config_path)
    except Exception as e:
        print(f"Failed to load configuration: {e}")
        sys.exit(1)

    # Setup logging
    try:
        setup_logging(
            config["logging"]["log_file"],
            config["logging"]["max_log_size"],
            config["logging"]["backup_count"],
        )
    except Exception as e:
        print(f"Failed to setup logging: {e}")
        sys.exit(1)

    # Get timestamp for this run
    timestamp = get_timestamp()

    try:
        if args.action in ["backup", "all"]:
            # Run backup
            backup_manager = BackupManager(config)
            backup_manager.run_backup(timestamp)

        if args.action in ["github", "all"]:
            # Run GitHub sync
            github_manager = GitHubManager(config)
            github_manager.commit_and_push()

        if args.action in ["sync", "all"]:
            # Run dotfiles sync
            sync_manager = SyncManager(config)
            sync_manager.sync_dotfiles()

        if args.action == "all":
            print("All operations completed successfully!")

    except Exception as e:
        logging.error(f"Operation failed: {e}")
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
