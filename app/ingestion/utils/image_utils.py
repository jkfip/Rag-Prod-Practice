"""
Image Utility
"""

from PIL import Image


class ImageUtils:

    @staticmethod
    def size(image_path: str):

        image = Image.open(image_path)

        return image.size

    @staticmethod
    def format(image_path: str):

        image = Image.open(image_path)

        return image.format

    @staticmethod
    def rgb(image_path: str):

        image = Image.open(image_path)

        return image.convert("RGB")