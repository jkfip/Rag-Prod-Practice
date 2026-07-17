"""
Image Extractor
"""

import fitz
from docx import Document
from pptx import Presentation


class ImageExtractor:

    def extract(self, file_path):

        extension = file_path.lower().split(".")[-1]

        if extension == "pdf":
            return self._pdf(file_path)

        elif extension == "docx":
            return self._docx(file_path)

        elif extension == "pptx":
            return self._ppt(file_path)

        return []

    def _pdf(self, file_path):

        pdf = fitz.open(file_path)

        images = []

        for page in pdf:

            images.extend(page.get_images())

        return images

    def _docx(self, file_path):

        doc = Document(file_path)

        return list(doc.inline_shapes)

    def _ppt(self, file_path):

        prs = Presentation(file_path)

        images = []

        for slide in prs.slides:

            for shape in slide.shapes:

                if shape.shape_type == 13:

                    images.append(shape)

        return images