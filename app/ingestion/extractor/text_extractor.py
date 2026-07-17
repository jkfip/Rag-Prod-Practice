"""
Text Extractor
"""

import re


class TextExtractor:

    def extract(self, documents):

        text = "\n".join(
            doc.page_content
            for doc in documents
        )

        text = re.sub(r"\s+", " ", text)

        return text.strip()