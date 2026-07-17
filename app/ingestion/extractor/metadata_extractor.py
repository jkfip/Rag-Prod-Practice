"""
Metadata Extractor
"""

from pathlib import Path
import os
from datetime import datetime


class MetadataExtractor:

    def extract(self, file_path):

        file = Path(file_path)

        stat = os.stat(file_path)

        return {

            "filename": file.name,

            "extension": file.suffix,

            "size": stat.st_size,

            "created": datetime.fromtimestamp(stat.st_ctime),

            "modified": datetime.fromtimestamp(stat.st_mtime),

        }