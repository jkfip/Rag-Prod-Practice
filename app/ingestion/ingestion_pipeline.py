"""
Production Ingestion Pipeline
"""

from app.ingestion.document_loader import DocumentLoader

from app.ingestion.preprocess.file_validator import (
    FileValidator,
)

from app.ingestion.preprocess.mime_detector import (
    MimeDetector,
)

from app.ingestion.preprocess.duplicate_detector import (
    DuplicateDetector,
)

from app.ingestion.preprocess.content_cleaner import (
    ContentCleaner,
)

from app.ingestion.preprocess.language_detector import (
    LanguageDetector,
)


class IngestionPipeline:

    def __init__(self):

        self.validator = FileValidator()

        self.mime = MimeDetector()

        self.duplicate = DuplicateDetector()

        self.loader = DocumentLoader()

        self.cleaner = ContentCleaner()

        self.language = LanguageDetector()

    def ingest(self, file_path: str):

        # ----------------------
        # Validate
        # ----------------------

        self.validator.validate(file_path)

        # ----------------------
        # MIME Detection
        # ----------------------

        mime_type = self.mime.detect(file_path)

        # ----------------------
        # Duplicate Check
        # ----------------------

        self.duplicate.check(file_path)

        # ----------------------
        # Load
        # ----------------------

        document = self.loader.load(file_path)

        # ----------------------
        # Clean Text
        # ----------------------

        if "text" in document:

            cleaned = self.cleaner.clean(

                document["text"]

            )

            document["text"] = cleaned

        # ----------------------
        # Language Detection
        # ----------------------

        language = self.language.detect(

            document["text"]

        )

        document["language"] = language

        document["mime_type"] = mime_type

        return document