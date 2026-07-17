"""
Production Excel Loader
"""

from langchain_community.document_loaders import UnstructuredExcelLoader

from app.ingestion.extractors.image_extractor import ImageExtractor
from app.ingestion.extractors.metadata_extractor import MetadataExtractor


class ExcelLoader:

    def __init__(self):

        self.images = ImageExtractor()

        self.metadata = MetadataExtractor()

    def load(self, file_path):

        loader = UnstructuredExcelLoader(file_path)

        documents = loader.load()

        return {

            "text": documents,

            "images": self.images.extract(file_path),

            "metadata": self.metadata.extract(file_path)

        }