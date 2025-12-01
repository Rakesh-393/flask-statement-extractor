import pytesseract
from PIL import Image
import re

def extract_ocr_data(filepath):
    img = Image.open(filepath)
    text = pytesseract.image_to_string(img)

    # very simple line parsing
    rows = text.split("\n")
    structured = []

    for line in rows:
        parts = re.split(r'\s{2,}', line)
        if len(parts) >= 3:
            structured.append({
                "date": parts[0],
                "description": parts[1],
                "amount": parts[-1]
            })
    
    return structured
