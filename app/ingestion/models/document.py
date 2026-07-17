"""
Document Model
"""

from pydantic import BaseModel

from app.ingestion.models.metadata import Metadata

from app.ingestion.models.page import Page

from app.ingestion.models.table import TableData

from app.ingestion.models.image import ImageData


class Document(BaseModel):

    file_name: str

    file_type: str

    text: str

    clean_text: str | None = None

    metadata: Metadata

    pages: list[Page] = []

    tables: list[TableData] = []

    images: list[ImageData] = []