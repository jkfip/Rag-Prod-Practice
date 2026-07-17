"""
PDF Utility
"""

import fitz


class PDFUtils:

    @staticmethod
    def page_count(file_path: str):

        pdf = fitz.open(file_path)

        return len(pdf)

    @staticmethod
    def encrypted(file_path: str):

        pdf = fitz.open(file_path)

        return pdf.is_encrypted

    @staticmethod
    def page_size(file_path: str):

        pdf = fitz.open(file_path)

        sizes = []

        for page in pdf:

            sizes.append(page.rect)

        return sizes