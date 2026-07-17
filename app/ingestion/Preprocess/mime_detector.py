"""
Mime Detector
"""

import magic


class MimeDetector:

    def detect(
        self,
        file_path: str
    ):

        mime = magic.Magic(

            mime=True

        )

        return mime.from_file(file_path)