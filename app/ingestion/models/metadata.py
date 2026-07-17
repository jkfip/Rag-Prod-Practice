"""
Metadata Model
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class Metadata(BaseModel):

    filename: str

    extension: str

    mime_type: Optional[str] = None

    file_size: int = 0

    language: Optional[str] = None

    author: Optional[str] = None

    title: Optional[str] = None

    subject: Optional[str] = None

    keywords: Optional[list[str]] = []

    created_at: Optional[datetime] = None

    modified_at: Optional[datetime] = None