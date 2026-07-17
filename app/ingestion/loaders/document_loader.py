"""
Document Loader

Routes uploaded files
to appropriate loader.
"""

from pathlib import Path

from app.ingestion.loaders.pdf_loader import PDFLoader
from app.ingestion.loaders.docx_loader import DocxLoader
from app.ingestion.loaders.ppt_loader import PPTLoader
from app.ingestion.loaders.excel_loader import ExcelLoader
from app.ingestion.loaders.image_loader import ImageLoader

from app.ingestion.exceptions import (
    UnsupportedFileTypeError,
)


class DocumentLoader:

    def __init__(self):

        self.loaders = {

            ".pdf": PDFLoader(),

            ".docx": DocxLoader(),

            ".pptx": PPTLoader(),

            ".xlsx": ExcelLoader(),

            ".xls": ExcelLoader(),

            ".png": ImageLoader(),

            ".jpg": ImageLoader(),

            ".jpeg": ImageLoader(),

            ".tiff": ImageLoader(),

            ".bmp": ImageLoader(),

        }

    def load(self, file_path: str):

        extension = Path(file_path).suffix.lower()

        loader = self.loaders.get(extension)

        if loader is None:

            raise UnsupportedFileTypeError(extension)

        return loader.load(file_path)