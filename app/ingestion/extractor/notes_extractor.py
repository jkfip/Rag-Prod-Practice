"""
PowerPoint Notes Extractor
"""

from pptx import Presentation


class NotesExtractor:

    def extract(self, file_path):

        presentation = Presentation(file_path)

        notes = []

        for slide in presentation.slides:

            if slide.has_notes_slide:

                text = ""

                for shape in slide.notes_slide.shapes:

                    if hasattr(shape, "text"):

                        text += shape.text

                notes.append(text)

        return notes