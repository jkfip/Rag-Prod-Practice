import pytesseract
from PIL import Image

def extract_text_from_image(image_path):
    # Open the image file
    image = Image.open(image_path)
    
    # Use pytesseract to do OCR on the image
    text = pytesseract.image_to_string(image)
    
    return text