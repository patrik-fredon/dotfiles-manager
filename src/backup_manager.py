"""
Backup manager for dotfiles using 7z compression
"""

import logging
import os
import subprocess
from py7zr import SevenZipFile


class BackupManager:
    def __init__(self, config):
        self.config = config
        self.source_dir = config["backup"]["source_dir"]
        self.backup_dir = config["backup"]["backup_dir"]
        self.max_archives = config["backup"]["max_archives"]

        # Create backup directory if it doesn't exist
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)

    def create_tar_archive(self, timestamp):
        """Create tar archive of dotfiles"""
        try:
            tar_filename = f"dotfiles-{timestamp}.tar"
            tar_path = os.path.join(self.backup_dir, tar_filename)

            # Using subprocess to call 7z for tar creation (as in your original command)
            cmd = [
                "7z",
                "a",
                "-ttar",
                "-snl",
                f"-w{self.backup_dir}",
                "-bb0",
                "-bse0",
                "-bsp2",
                tar_path,
                self.source_dir,
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode != 0:
                raise Exception(f"7z tar creation failed: {result.stderr}")

            logging.info(f"Created tar archive: {tar_filename}")
            return tar_path

        except Exception as e:
            logging.error(f"Failed to create tar archive: {e}")
            raise

    def compress_tar_to_xz(self, tar_path, timestamp):
        """Compress tar archive to xz format"""
        try:
            xz_filename = f"dotfiles-{timestamp}.tar.xz"
            xz_path = os.path.join(self.backup_dir, xz_filename)

            # Using subprocess to call 7z for xz compression (as in your original command)
            cmd = [
                "7z",
                "a",
                "-txz",
                "-mmt=on",
                "-mx5",
                "-md=16m",
                "-mfb=32",
                "-ms=4g",
                "-sccUTF-8",
                "-bb0",
                "-bse0",
                "-bsp2",
                f"-w{self.backup_dir}",
                "-snl",
                xz_path,
                tar_path,
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode != 0:
                raise Exception(f"7z xz compression failed: {result.stderr}")

            logging.info(f"Created compressed archive: {xz_filename}")
            return xz_path

        except Exception as e:
            logging.error(f"Failed to compress tar to xz: {e}")
            raise

    def wipe_tar_file(self, tar_path):
        """Securely wipe the temporary tar file"""
        try:
            # Using pea command for wiping (as in your original command)
            cmd = ["pea", "WIPE", "QUICK", tar_path]
            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode != 0:
                logging.warning(f"Pea wipe failed: {result.stderr}")
                # Fallback to simple removal
                if os.path.exists(tar_path):
                    os.remove(tar_path)
                    logging.info(f"Removed temporary tar file: {tar_path}")
            else:
                logging.info(f"Securely wiped temporary tar file: {tar_path}")

        except Exception as e:
            logging.error(f"Failed to wipe tar file: {e}")
            # Fallback to simple removal
            if os.path.exists(tar_path):
                os.remove(tar_path)

    def run_backup(self, timestamp):
        """Run the complete backup process"""
        try:
            logging.info("Starting dotfiles backup process")

            # Step 1: Create tar archive
            tar_path = self.create_tar_archive(timestamp)

            # Step 2: Compress to xz
            xz_path = self.compress_tar_to_xz(tar_path, timestamp)

            # Step 3: Wipe temporary tar file
            self.wipe_tar_file(tar_path)

            # Step 4: Clean old archives
            from src.utils import clean_old_archives

            clean_old_archives(self.backup_dir, "dotfiles-", self.max_archives)

            logging.info("Backup process completed successfully")
            return xz_path

        except Exception as e:
            logging.error(f"Backup process failed: {e}")
            raise
