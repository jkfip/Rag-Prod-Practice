"""
Custom Exceptions for Ingestion
"""


class IngestionException(Exception):
    """Base Exception"""

    pass


class UnsupportedFileTypeError(IngestionException):

    def __init__(self, extension: str):

        super().__init__(
            f"Unsupported file type: {extension}"
        )


class InvalidFileError(IngestionException):

    def __init__(self, message="Invalid file"):

        super().__init__(message)


class DuplicateDocumentError(IngestionException):

    def __init__(self):

        super().__init__(
            "Duplicate document detected."
        )


class OCRException(IngestionException):

    def __init__(self, message):

        super().__init__(message)