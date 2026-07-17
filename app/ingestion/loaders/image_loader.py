"""
Production Image Loader
"""

from langchain_community.document_loaders import UnstructuredImageLoader

from app.ingestion.preprocess.ocr import OCRProcessor
from app.ingestion.extractors.metadata_extractor import MetadataExtractor


class ImageLoader:

    def __init__(self):

        self.ocr = OCRProcessor()

        self.metadata = MetadataExtractor()

    def load(self, image_path):

        loader = UnstructuredImageLoader(image_path)

        documents = loader.load()

        if not documents:

            documents = self.ocr.process_image(image_path)

        return {

            "text": documents,

            "metadata": self.metadata.extract(image_path)

        }