import os
import json
from parser import extract_text_from_pdf_path
from llm import parse_resume_with_llm
from database import init_db, save_candidate, list_candidates, get_candidate

def test_pipeline():
    print("Initializing SQLite Database...")
    init_db()
    
    # 1. Test Digital Resume
    digital_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_resumes", "digital_resume.pdf")
    print(f"\n--- Testing Digital Resume: {digital_path} ---")
    
    print("Extracting text...")
    text, is_scanned, log = extract_text_from_pdf_path(digital_path)
    print(f"Is Scanned: {is_scanned}")
    print("Extraction Log:")
    for line in log:
        print(f"  {line}")
    print(f"Text preview (first 150 chars):\n{text[:150]}...")
    
    print("Calling local Ollama (llama3:latest)...")
    candidate, raw, err = parse_resume_with_llm(text)
    if err:
        print(f"Error: {err}")
        return
        
    print("Extracted Candidate Dict:")
    print(json.dumps(candidate, indent=2))
    
    print("Saving to database...")
    candidate_id = save_candidate(candidate, text)
    print(f"Saved Candidate ID: {candidate_id}")
    
    db_candidate = get_candidate(candidate_id)
    print("Fetched Candidate from DB:")
    print(json.dumps(db_candidate, indent=2))
    
    # 2. Test Scanned Resume
    scanned_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_resumes", "scanned_resume.pdf")
    print(f"\n--- Testing Scanned Resume: {scanned_path} ---")
    
    print("Extracting text via OCR...")
    text_ocr, is_scanned_ocr, log_ocr = extract_text_from_pdf_path(scanned_path)
    print(f"Is Scanned: {is_scanned_ocr}")
    print("Extraction Log:")
    for line in log_ocr:
        print(f"  {line}")
    print(f"OCR Text preview (first 150 chars):\n{text_ocr[:150]}...")
    
    print("Calling local Ollama (llama3:latest)...")
    candidate_ocr, raw_ocr, err_ocr = parse_resume_with_llm(text_ocr)
    if err_ocr:
        print(f"Error: {err_ocr}")
        return
        
    print("Extracted Candidate Dict (OCR):")
    print(json.dumps(candidate_ocr, indent=2))
    
    print("Saving to database...")
    candidate_id_ocr = save_candidate(candidate_ocr, text_ocr)
    print(f"Saved Candidate ID: {candidate_id_ocr}")

if __name__ == "__main__":
    test_pipeline()
