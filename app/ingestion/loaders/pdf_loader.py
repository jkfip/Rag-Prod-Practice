"""
Production PDF Loader
"""

from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader

from app.ingestion.extractors.table_extractor import TableExtractor
from app.ingestion.extractors.image_extractor import ImageExtractor
from app.ingestion.extractors.metadata_extractor import MetadataExtractor
from app.ingestion.preprocess.ocr import OCRProcessor


class PDFLoader:

    def __init__(self):

        self.table_extractor = TableExtractor()

        self.image_extractor = ImageExtractor()

        self.metadata_extractor = MetadataExtractor()

        self.ocr = OCRProcessor()

    def load(self, pdf_path: str):

        loader = PyMuPDFLoader(pdf_path)

        pages = loader.load()

        tables = self.table_extractor.extract(pdf_path)

        images = self.image_extractor.extract(pdf_path)

        metadata = self.metadata_extractor.extract(pdf_path)

        if not "".join([p.page_content for p in pages]).strip():

            pages = self.ocr.process_pdf(pdf_path)

        return {

            "text": pages,

            "tables": tables,

            "images": images,

            "metadata": metadata

        }