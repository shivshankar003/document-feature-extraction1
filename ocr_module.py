import pytesseract
from PIL import Image
import pdfplumber

def extract_text_with_ocr(file_path: str) -> str:
    text = ""

    if file_path.lower().endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                img = page.to_image(resolution=300).original
                text += pytesseract.image_to_string(img)
    else:
        img = Image.open(file_path)
        text = pytesseract.image_to_string(img)

    return text
