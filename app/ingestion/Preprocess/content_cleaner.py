"""
Content Cleaner
"""

import re


class ContentCleaner:

    def clean(
        self,
        text: str
    ):

        text = re.sub(

            r"\s+",

            " ",

            text

        )

        text = re.sub(

            r"\n+",

            "\n",

            text

        )

        return text.strip()