import os
import fitz  # PyMuPDF
from PIL import Image
import io

def generate_samples():
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_resumes")
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Define Resume Content
    resume_text = """
JANE DOE
Hyderabad, India | +91-9876543210 | jane.doe@example.com

PROFESSIONAL SUMMARY
Passionate Software Engineer with experience in developing local AI tools and web applications. Proficient in Python, databases, and modern web frameworks.

SKILLS
* Programming Languages: Python, SQL, JavaScript
* Frameworks & Libraries: Streamlit, FastAPI, PyMuPDF, Pandas
* Databases: SQLite, PostgreSQL
* Tools: Git, Tesseract OCR, Ollama

EDUCATION
Bachelor of Technology in Computer Science
JNTU Hyderabad (2020 - 2024)
GPA: 8.5/10

EXPERIENCE
Software Development Intern
Swecha, Hyderabad (Jan 2024 - June 2024)
- Developed offline-first productivity applications using Python.
- Designed database schemas and optimized local SQL queries.
- Participated in open-source community workshops.

PROJECTS
ResumeIQ - Local AI Resume Parser
- Built a 100% offline desktop/web application to parse and structure resume PDFs.
- Utilized PyMuPDF for digital parsing, Tesseract for scanned PDF OCR, and Ollama/Llama 3 for information extraction.
- Designed SQLite storage and a Streamlit dashboard.

CERTIFICATIONS
- Python for Data Science (NPTEL)
- AWS Certified Cloud Practitioner
"""

    # 2. Create Digital PDF
    print("Creating digital resume...")
    digital_pdf_path = os.path.join(output_dir, "digital_resume.pdf")
    doc_digital = fitz.open()
    page_digital = doc_digital.new_page(width=595, height=842) # A4 size
    rect = fitz.Rect(50, 50, 545, 792)
    # Insert text box
    page_digital.insert_textbox(rect, resume_text, fontsize=11, fontname="helv", align=0)
    doc_digital.save(digital_pdf_path)
    doc_digital.close()
    print(f"Digital resume created at {digital_pdf_path}")
    
    # 3. Create Scanned PDF (Render digital page as image, insert image into new PDF)
    print("Creating scanned resume...")
    scanned_pdf_path = os.path.join(output_dir, "scanned_resume.pdf")
    
    # Re-open digital PDF to render it
    doc_ref = fitz.open(digital_pdf_path)
    page_ref = doc_ref[0]
    pix = page_ref.get_pixmap(matrix=fitz.Matrix(2.0, 2.0)) # 144 DPI
    img_data = pix.tobytes("png")
    doc_ref.close()
    
    # Create new PDF and insert the image
    doc_scanned = fitz.open()
    page_scanned = doc_scanned.new_page(width=595, height=842)
    
    # Insert the image into the page covering the whole A4 size
    img_rect = fitz.Rect(0, 0, 595, 842)
    page_scanned.insert_image(img_rect, stream=img_data)
    doc_scanned.save(scanned_pdf_path)
    doc_scanned.close()
    print(f"Scanned resume created at {scanned_pdf_path}")

if __name__ == "__main__":
    generate_samples()
