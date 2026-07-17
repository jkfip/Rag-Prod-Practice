"""
Hash Utility
"""

import hashlib


class HashUtils:

    @staticmethod
    def sha256(file_path: str):

        sha = hashlib.sha256()

        with open(file_path, "rb") as file:

            while chunk := file.read(8192):

                sha.update(chunk)

        return sha.hexdigest()

    @staticmethod
    def md5(file_path: str):

        md5 = hashlib.md5()

        with open(file_path, "rb") as file:

            while chunk := file.read(8192):

                md5.update(chunk)

        return md5.hexdigest()