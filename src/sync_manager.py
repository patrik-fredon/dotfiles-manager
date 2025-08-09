"""
Sync manager for dotfiles using stow
"""
import logging
import subprocess
import os

class SyncManager:
    def __init__(self, config):
        self.config = config
        self.stow_source = config['sync']['stow_source']

    def sync_dotfiles(self):
        """Sync dotfiles using stow"""
        try:
            logging.info("Starting dotfiles sync process")

            # Check if stow_source exists
            if not os.path.exists(self.stow_source):
                raise Exception(f"Stow source directory does not exist: {self.stow_source}")

            # Run stow command
            cmd = ['stow', '--dir', self.stow_source, '--target', os.path.expanduser('~'), '.']

            result = subprocess.run(
                cmd,
                cwd=self.stow_source,
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                logging.warning(f"Stow command had issues: {result.stderr}")
                print(f"Warning: Stow sync had issues: {result.stderr}")
                return False
            else:
                logging.info("Dotfiles synced successfully with stow")
                print("Dotfiles synced successfully")
                return True

        except Exception as e:
            logging.error(f"Dotfiles sync failed: {e}")
            print(f"Error: Dotfiles sync failed: {e}")
            raise
