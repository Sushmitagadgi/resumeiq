# ResumeIQ Work-Division Plan

This plan divides the offline ResumeIQ resume maker and parser project across four roles.

## Backend Developer

Primary responsibility: FastAPI services, persistence, validation, and search.

Tasks:

* Set up backend folder structure and FastAPI application
* Build secure local PDF upload handling
* Implement PDF text extraction for digital resumes
* Add scanned PDF detection support
* Create Pydantic schemas for structured candidate data
* Implement SQLite tables and database access functions
* Build APIs for upload, parse, candidate listing, candidate detail, and search
* Connect backend responses to frontend requirements

Deliverables:

* Running FastAPI backend
* Resume parsing API
* SQLite persistence
* Search API
* Backend setup instructions

## AI/OCR Developer

Primary responsibility: OCR, local model inference, prompt design, and JSON extraction quality.

Tasks:

* Configure Tesseract OCR for offline scanned resume processing
* Build OCR pipeline for image-based PDF pages
* Normalize extracted text before AI processing
* Configure llama.cpp with a quantized GGUF model
* Design prompts for consistent structured JSON output
* Handle local model failures and invalid JSON responses
* Tune extraction for name, email, phone, location, skills, education, experience, projects, and certifications

Deliverables:

* OCR module
* Local LLM inference wrapper
* Resume extraction prompt
* JSON cleanup and retry strategy
* CPU-only model configuration notes

## Frontend Developer

Primary responsibility: React user interface for upload, parsing results, search, and manual resume maker flow.

Tasks:

* Create resume upload interface
* Show parsing progress and error states
* Display extracted candidate profile data
* Build searchable candidate dashboard
* Add offline resume maker form for manually creating candidate profiles
* Add edit and export-ready views for structured candidate data
* Ensure the UI remains usable without internet access

Deliverables:

* React upload page
* Candidate profile page
* Search dashboard
* Offline resume maker form
* Frontend setup instructions

## QA and Documentation Lead

Primary responsibility: test coverage, offline validation, documentation, and demo readiness.

Tasks:

* Prepare sample text-based resumes
* Prepare sample scanned resumes
* Test invalid, corrupted, and empty PDF cases
* Verify JSON schema correctness
* Verify SQLite insertion and search behavior
* Confirm the app works with internet disabled after setup
* Confirm inference runs on CPU without cloud APIs
* Update README and demo documentation
* Capture screenshots for final submission

Deliverables:

* Test checklist
* Sample resume dataset
* Offline validation report
* Final demo script
* Updated project documentation

## Suggested Build Timeline

| Day | Focus Area | Expected Outcome |
| --- | ---------- | ---------------- |
| Day 1 | Backend setup and upload flow | FastAPI app accepts local PDF uploads |
| Day 2 | PDF extraction and scan detection | Text resumes can be parsed locally |
| Day 3 | OCR integration | Scanned resumes produce usable text |
| Day 4 | Local LLM and schema validation | Extracted text becomes validated JSON |
| Day 5 | SQLite and search APIs | Candidate records are stored and searchable |
| Day 6 | Frontend dashboard | Users can upload, view, and search profiles |
| Day 7 | Offline resume maker and export flow | Manual profile creation and export are available |
| Day 8 | Testing and offline verification | Core workflows are tested offline on CPU |
| Day 9 | Documentation and demo preparation | Project is ready for final presentation |

## Submission Plan

| Track | Owner | Artifact | Due |
| ----- | ----- | -------- | --- |
| Web/PWA | Frontend Developer | Live URL or PWA URL | Before lunch break |
| Mobile | Frontend Developer | APK uploaded in Releases | Before lunch break |
| CLI | Backend Developer | CLI build version and usage notes | Before lunch break |
| Demo Records | QA/Documentation Lead | Real or realistic resume records loaded for demo | Before lunch break |
| Final Submission | QA/Documentation Lead | Submission notes with artifact link/version | Before lunch break |

The recommended ResumeIQ submission path is Web/PWA because the planned architecture already uses React and FastAPI. CLI should be kept as the fallback if deployment is blocked.

## Integration Checkpoints

* Backend and AI/OCR integration is complete when a resume PDF returns validated JSON.
* Backend and database integration is complete when parsed JSON is stored and searchable.
* Frontend and backend integration is complete when upload, profile display, and search work from the UI.
* Offline validation is complete when the full demo runs without internet access after dependencies and model files are installed.
* Submission is complete when a working demo using real records is available before lunch break as a Web/PWA link, APK release, or CLI build version.
