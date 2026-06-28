import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import os
import re

# Set Tesseract CMD path explicitly if it exists at the homebrew path
TESSERACT_BREW_PATH = "/opt/homebrew/bin/tesseract"
if os.path.exists(TESSERACT_BREW_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_BREW_PATH

def clean_text(text):
    """Cleans up and normalizes the extracted text."""
    if not text:
        return ""
    # Replace multiple spaces with a single space
    text = re.sub(r'[ \t]+', ' ', text)
    # Replace more than two consecutive newlines with two newlines
    text = re.sub(r'\n{3,}', '\n\n', text)
    # Remove null characters
    text = text.replace('\x00', '')
    return text.strip()

def extract_text_from_pdf_bytes(pdf_bytes):
    """Extracts text from PDF bytes.
    
    Returns:
        tuple: (extracted_text, is_scanned_flag, ocr_log)
    """
    ocr_log = []
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    except Exception as e:
        return "", False, [f"Failed to open PDF file: {str(e)}"]

    total_pages = len(doc)
    text_content = []
    
    # Try direct text extraction first
    for i in range(total_pages):
        page = doc[i]
        page_text = page.get_text()
        text_content.append(page_text)
    
    combined_text = "".join(text_content)
    clean_combined = clean_text(combined_text)
    
    # If text is too short or empty, treat as scanned PDF
    # Also, if any page has 0 characters, it might be a mixed scanned PDF,
    # but a threshold of 200 characters across the whole document is a solid heuristic.
    is_scanned = len(clean_combined.strip()) < 200
    
    if is_scanned:
        ocr_log.append("Detected scanned PDF (low character count). Commencing Tesseract OCR...")
        ocr_text_content = []
        for i in range(total_pages):
            page = doc[i]
            ocr_log.append(f"Performing OCR on page {i+1}/{total_pages}...")
            try:
                # Get high quality image of the page
                # 2.0 matrix scale corresponds to 144 DPI (double the default 72)
                pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0))
                img_data = pix.tobytes("png")
                img = Image.open(io.BytesIO(img_data))
                
                # Run OCR
                page_ocr_text = pytesseract.image_to_string(img)
                ocr_text_content.append(page_ocr_text)
            except Exception as ocr_err:
                ocr_log.append(f"OCR Error on page {i+1}: {str(ocr_err)}")
                
        ocr_combined = "".join(ocr_text_content)
        clean_combined = clean_text(ocr_combined)
    else:
        ocr_log.append("Detected text-based PDF. Extracted text directly.")
        
    doc.close()
    return clean_combined, is_scanned, ocr_log

def extract_text_from_pdf_path(pdf_path):
    """Helper to read from a file path and extract text."""
    if not os.path.exists(pdf_path):
        return "", False, [f"File path does not exist: {pdf_path}"]
    with open(pdf_path, "rb") as f:
        return extract_text_from_pdf_bytes(f.read())
