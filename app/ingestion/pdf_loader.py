import fitz

def load_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

pdf_text=load_pdf(r"C:\Users\ASUS\OneDrive\Desktop\Project\Rag-Prod-Practice\sample.pdf")
print(pdf_text) 