"""
Page Model
"""

from pydantic import BaseModel

from app.ingestion.models.table import TableData

from app.ingestion.models.image import ImageData


class Page(BaseModel):

    page_number: int

    text: str

    tables: list[TableData] = []

    images: list[ImageData] = []

    layout: list = []