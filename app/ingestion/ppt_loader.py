from  pptx import Presentation

def load_pptx(file_path):
    # Load the presentation
    presentation = Presentation(file_path)
    
    # Initialize an empty list to hold the extracted text
    text = []
    
    # Iterate through each slide in the presentation
    for slide in presentation.slides:
        # Iterate through each shape in the slide
        for shape in slide.shapes:
            # Check if the shape has text
            if hasattr(shape, "text"):
                text.append(shape.text)
    
    return "\n".join(text)