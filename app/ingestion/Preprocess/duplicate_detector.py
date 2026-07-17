"""
Duplicate Detector
"""

import hashlib


class DuplicateDetector:

    def checksum(
        self,
        file_path: str
    ):

        sha = hashlib.sha256()

        with open(file_path, "rb") as file:

            while chunk := file.read(8192):

                sha.update(chunk)

        return sha.hexdigest()

    def check(
        self,
        file_path: str
    ):

        checksum = self.checksum(file_path)

        # Future:
        # Check checksum in PostgreSQL / Redis

        return checksum