"""
Image Model
"""

from pydantic import BaseModel


class ImageData(BaseModel):

    page_number: int

    image_index: int

    width: int

    height: int

    image_path: str | None = None

    caption: str | None = None