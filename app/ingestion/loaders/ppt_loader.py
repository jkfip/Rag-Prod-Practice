"""
Production PPT Loader
"""

from langchain_community.document_loaders import UnstructuredPowerPointLoader

from app.ingestion.extractors.image_extractor import ImageExtractor
from app.ingestion.extractors.table_extractor import TableExtractor
from app.ingestion.extractors.metadata_extractor import MetadataExtractor


class PPTLoader:

    def __init__(self):

        self.images = ImageExtractor()

        self.tables = TableExtractor()

        self.metadata = MetadataExtractor()

    def load(self, file_path):

        loader = UnstructuredPowerPointLoader(file_path)

        documents = loader.load()

        return {

            "text": documents,

            "tables": self.tables.extract(file_path),

            "images": self.images.extract(file_path),

            "metadata": self.metadata.extract(file_path)

        }