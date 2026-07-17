"""
Table Model
"""

from pydantic import BaseModel


class TableData(BaseModel):

    page_number: int

    rows: list[list[str]]