"""
File Utility Functions
"""

from pathlib import Path
import shutil
import os


class FileUtils:

    @staticmethod
    def exists(file_path: str) -> bool:
        return Path(file_path).exists()

    @staticmethod
    def extension(file_path: str) -> str:
        return Path(file_path).suffix.lower()

    @staticmethod
    def filename(file_path: str) -> str:
        return Path(file_path).name

    @staticmethod
    def filesize(file_path: str) -> int:
        return os.path.getsize(file_path)

    @staticmethod
    def copy(source: str, destination: str):

        shutil.copy2(source, destination)

    @staticmethod
    def delete(file_path: str):

        if Path(file_path).exists():
            Path(file_path).unlink()