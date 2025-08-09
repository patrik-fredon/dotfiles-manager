"""
GitHub manager for dotfiles repository
"""

import logging
import os
from git import Repo, GitCommandError
from datetime import datetime


class GitHubManager:
    def __init__(self, config):
        self.config = config
        self.repo_path = config["github"]["repo_path"]
        self.commit_prefix = config["github"]["commit_prefix"]

        # Verify repository exists
        try:
            self.repo = Repo(self.repo_path)
        except Exception as e:
            logging.error(f"Failed to access git repository at {self.repo_path}: {e}")
            raise

    def commit_and_push(self):
        """Add all changes, commit and push to GitHub"""
        try:
            logging.info("Starting GitHub sync process")

            # Add all changes
            self.repo.git.add(A=True)
            logging.info("Added all changes to git")

            # Check if there are changes to commit
            if not self.repo.is_dirty(untracked_files=True):
                logging.info("No changes to commit")
                return False

            # Create commit message with timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            commit_message = f"{self.commit_prefix} - {timestamp}"

            # Commit changes
            self.repo.index.commit(commit_message)
            logging.info(f"Committed changes: {commit_message}")

            # Push to remote
            origin = self.repo.remote(name="origin")
            origin.push()
            logging.info("Pushed changes to GitHub")

            return True

        except GitCommandError as e:
            logging.error(f"Git command failed: {e}")
            raise
        except Exception as e:
            logging.error(f"GitHub sync process failed: {e}")
            raise
