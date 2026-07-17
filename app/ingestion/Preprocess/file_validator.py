"""
File Validator
"""

from pathlib import Path

from app.ingestion.exceptions import InvalidFileError


class FileValidator:

    MAX_FILE_SIZE = 100 * 1024 * 1024

    SUPPORTED_EXTENSIONS = {

        ".pdf",

        ".docx",

        ".pptx",

        ".xlsx",

        ".xls",

        ".png",

        ".jpg",

        ".jpeg",

        ".bmp",

        ".tiff",

    }

    def validate(
        self,
        file_path: str
    ):

        file = Path(file_path)

        if not file.exists():

            raise InvalidFileError(

                "File not found."

            )

        if file.suffix.lower() not in self.SUPPORTED_EXTENSIONS:

            raise InvalidFileError(

                "Unsupported extension."

            )

        if file.stat().st_size > self.MAX_FILE_SIZE:

            raise InvalidFileError(

                "File too large."

            )

        return True