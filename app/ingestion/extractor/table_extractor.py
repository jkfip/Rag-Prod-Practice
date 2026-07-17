"""
Production Table Extractor
"""

import pdfplumber
import pandas as pd
from docx import Document
from pptx import Presentation
from openpyxl import load_workbook


class TableExtractor:

    def extract(self, file_path):

        extension = file_path.lower().split(".")[-1]

        if extension == "pdf":
            return self._pdf_tables(file_path)

        elif extension == "docx":
            return self._docx_tables(file_path)

        elif extension == "pptx":
            return self._ppt_tables(file_path)

        elif extension in ["xlsx", "xls"]:
            return self._excel_tables(file_path)

        return []

    def _pdf_tables(self, file_path):

        tables = []

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                extracted = page.extract_tables()

                tables.extend(extracted)

        return tables

    def _docx_tables(self, file_path):

        doc = Document(file_path)

        data = []

        for table in doc.tables:

            rows = []

            for row in table.rows:

                rows.append(
                    [cell.text for cell in row.cells]
                )

            data.append(rows)

        return data

    def _ppt_tables(self, file_path):

        prs = Presentation(file_path)

        tables = []

        for slide in prs.slides:

            for shape in slide.shapes:

                if shape.has_table:

                    table = []

                    for row in shape.table.rows:

                        table.append(
                            [cell.text for cell in row.cells]
                        )

                    tables.append(table)

        return tables

    def _excel_tables(self, file_path):

        workbook = load_workbook(file_path)

        tables = []

        for sheet in workbook:

            rows = []

            for row in sheet.iter_rows(values_only=True):

                rows.append(row)

            tables.append(rows)

        return tables