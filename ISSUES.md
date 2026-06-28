# ResumeIQ Issues

This issue list tracks implementation work for the offline ResumeIQ resume maker and parser project.

| Issue ID | Task | Assignee | Estimate | Due Date | Priority | Status |
| -------- | ---- | -------- | -------- | -------- | -------- | ------ |
| RI-01 | Create backend project structure with FastAPI entry point | Backend Developer | 4 hours | Day 1 | High | Todo |
| RI-02 | Implement PDF upload endpoint with file validation | Backend Developer | 5 hours | Day 1 | High | Todo |
| RI-03 | Build text extraction service using PyMuPDF/pdfplumber | Backend Developer | 6 hours | Day 2 | High | Todo |
| RI-04 | Add scanned PDF detection logic | Backend Developer | 4 hours | Day 2 | High | Todo |
| RI-05 | Integrate Tesseract OCR for scanned resumes | AI/OCR Developer | 8 hours | Day 3 | High | Todo |
| RI-06 | Implement text cleanup and normalization pipeline | AI/OCR Developer | 4 hours | Day 3 | Medium | Todo |
| RI-07 | Create local LLM wrapper for llama.cpp GGUF inference | AI/OCR Developer | 8 hours | Day 4 | High | Todo |
| RI-08 | Design extraction prompt for structured resume JSON | AI/OCR Developer | 5 hours | Day 4 | High | Todo |
| RI-09 | Add Pydantic schema validation for candidate profiles | Backend Developer | 4 hours | Day 4 | High | Todo |
| RI-10 | Implement SQLite database schema and insert operations | Backend Developer | 5 hours | Day 5 | High | Todo |
| RI-11 | Implement candidate search API by name, skill, education, and experience | Backend Developer | 6 hours | Day 5 | High | Todo |
| RI-12 | Create React upload screen for resume PDFs | Frontend Developer | 6 hours | Day 5 | High | Todo |
| RI-13 | Create candidate profile view for extracted JSON | Frontend Developer | 6 hours | Day 6 | High | Todo |
| RI-14 | Create searchable candidate dashboard | Frontend Developer | 8 hours | Day 6 | High | Todo |
| RI-15 | Add offline resume maker form for manual candidate profile creation | Frontend Developer | 8 hours | Day 7 | Medium | Todo |
| RI-16 | Add export option for structured candidate data | Frontend Developer | 4 hours | Day 7 | Medium | Todo |
| RI-17 | Test with text-based, scanned, empty, and corrupted PDF files | QA/Documentation Lead | 8 hours | Day 8 | High | Todo |
| RI-18 | Verify CPU-only and offline execution | QA/Documentation Lead | 4 hours | Day 8 | High | Todo |
| RI-19 | Write setup, model placement, and demo instructions | QA/Documentation Lead | 5 hours | Day 9 | Medium | Todo |
| RI-20 | Prepare final demo flow and screenshots | QA/Documentation Lead | 5 hours | Day 9 | Medium | Todo |
| RI-21 | Prepare working demo with real resume records | QA/Documentation Lead | 4 hours | Before lunch break | Critical | Todo |
| RI-22 | Publish Web/PWA live URL or local demo URL | Frontend Developer | 4 hours | Before lunch break | Critical | Todo |
| RI-23 | Prepare APK release if mobile packaging is selected | Frontend Developer | 6 hours | Before lunch break | Medium | Todo |
| RI-24 | Prepare CLI build version if CLI fallback is selected | Backend Developer | 4 hours | Before lunch break | High | Todo |
| RI-25 | Create submission notes with chosen artifact link/version | QA/Documentation Lead | 2 hours | Before lunch break | Critical | Todo |

## Milestone Grouping

| Milestone | Issues | Goal |
| --------- | ------ | ---- |
| Backend Foundation | RI-01 to RI-04 | Local API accepts and extracts resume text |
| AI and OCR Pipeline | RI-05 to RI-09 | Scanned and text resumes produce validated JSON |
| Storage and Search | RI-10 to RI-11 | Candidate data is stored and searchable |
| Frontend Experience | RI-12 to RI-16 | Users can upload, view, search, create, and export profiles |
| Testing and Demo | RI-17 to RI-20 | Project is verified offline and ready to present |
| Submission | RI-21 to RI-25 | Working demo is submitted before lunch break |
