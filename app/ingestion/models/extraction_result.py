"""
Extraction Result
"""

from pydantic import BaseModel

from app.ingestion.models.document import Document


class ExtractionResult(BaseModel):

    success: bool

    message: str

    document: Document | None = None