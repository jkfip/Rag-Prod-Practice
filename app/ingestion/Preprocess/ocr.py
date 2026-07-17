"""
OCR Processor
"""

import pytesseract

from PIL import Image

import fitz


class OCRProcessor:

    def process_image(
        self,
        image_path: str
    ) -> str:

        image = Image.open(image_path)

        return pytesseract.image_to_string(image)

    def process_pdf(
        self,
        pdf_path: str
    ):

        pdf = fitz.open(pdf_path)

        pages = []

        for page in pdf:

            pix = page.get_pixmap()

            image = Image.frombytes(

                "RGB",

                [pix.width, pix.height],

                pix.samples

            )

            pages.append(

                pytesseract.image_to_string(image)

            )

        return pages