"""
Ingestion Module

Responsible for:
- Document loading
- Content extraction
- OCR
- Metadata extraction
- Preprocessing
- Preparing documents for chunking
"""

from .document_loader import DocumentLoader
from .ingestion_pipeline import IngestionPipeline

__all__ = [
    "DocumentLoader",
    "IngestionPipeline",
]