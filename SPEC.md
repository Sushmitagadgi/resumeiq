# SPEC.md

# ResumeIQ - Technical Specification

**Project Name:** ResumeIQ – Offline AI Resume Parser

**Version:** 1.0

**Hackathon:** CPU-First Offline AI Hackathon

---

# 1. Project Overview

ResumeIQ is an offline-first, CPU-optimized AI application that extracts structured candidate information from unstructured PDF resumes.

The application supports both text-based and scanned PDF resumes. Text is extracted locally using PDF parsing and OCR, then processed by a local Small Language Model (SLM) to generate structured JSON. The extracted data is stored in a local SQLite database for searching and retrieval.

The application operates completely offline and performs all inference on the user's CPU.

---

# 2. Objectives

The project aims to:

* Parse PDF resumes locally
* Extract structured candidate information
* Store extracted information in SQLite
* Ensure complete offline functionality
* Perform AI inference without cloud APIs
* Optimize execution for CPU-only devices
* Preserve user privacy by keeping all data local

---

# 3. Problem Statement

Recruiters spend significant time manually reviewing resumes.

Traditional resume parsing systems often depend on cloud services, raising privacy concerns and requiring internet connectivity.

ResumeIQ provides a fully offline solution that automatically converts resumes into structured data while ensuring privacy and low hardware requirements.

---

# 4. Scope

## In Scope

* Upload PDF resumes
* Detect scanned and text-based PDFs
* OCR scanned resumes
* Extract candidate information
* Generate structured JSON
* Store data in SQLite
* Search candidate profiles

## Out of Scope

* Online resume ranking
* Cloud synchronization
* Email notifications
* ATS integration
* Automatic hiring recommendations

---

# 5. Functional Requirements

### FR-1

The user shall be able to upload PDF resumes.

### FR-2

The system shall detect whether OCR is required.

### FR-3

The system shall extract resume text.

### FR-4

The system shall process extracted text using a local Small Language Model.

### FR-5

The system shall generate structured JSON.

### FR-6

The system shall validate the generated JSON.

### FR-7

The system shall store candidate data inside SQLite.

### FR-8

The system shall allow searching candidates.

### FR-9

The system shall display extracted candidate profiles.

---

# 6. Non-Functional Requirements

* Offline-first operation
* CPU-only execution
* Low memory consumption
* Fast processing
* Privacy-preserving
* Modular architecture
* Reliable JSON generation
* Open-source implementation

---

# 7. Input Specification

## Supported Formats

* PDF
* Scanned PDF

## Maximum File Size

20 MB

## Input Source

Local file upload

---

# 8. Output Specification

The system generates structured JSON.

Example:

```json
{
  "name": "",
  "email": "",
  "phone": "",
  "location": "",
  "skills": [],
  "education": [],
  "experience": [],
  "projects": [],
  "certifications": []
}
```

---

# 9. System Workflow

```
User Uploads Resume

↓

PDF Parser

↓

Check if PDF is Scanned

↓

Yes -------------------- No
 |                         |
OCR                  Extract Text
 |                         |
 ----------- Merge ---------
            |
            ▼
      Clean Text
            |
            ▼
      Local AI Model
            |
            ▼
     Structured JSON
            |
            ▼
      SQLite Database
            |
            ▼
     Search Dashboard
```

---

# 10. System Architecture

```
Frontend (React)

        │

        ▼

FastAPI Backend

        │

        ▼

PDF Processing Module

        │

        ▼

OCR Module

        │

        ▼

Local LLM (llama.cpp)

        │

        ▼

JSON Validation

        │

        ▼

SQLite Database

        │

        ▼

Dashboard
```

---

# 11. Technology Stack

| Component            | Technology                                  |
| -------------------- | ------------------------------------------- |
| Frontend             | React                                       |
| Backend              | FastAPI                                     |
| Programming Language | Python                                      |
| PDF Processing       | PyMuPDF, pdfplumber                         |
| OCR                  | Tesseract OCR                               |
| AI Runtime           | llama.cpp                                   |
| AI Model             | Phi-3 Mini GGUF (or TinyLlama/Qwen2.5 GGUF) |
| Database             | SQLite                                      |
| Data Validation      | Pydantic                                    |

---

# 12. Database Design

## Candidate Table

| Field          | Type    |
| -------------- | ------- |
| id             | INTEGER |
| name           | TEXT    |
| email          | TEXT    |
| phone          | TEXT    |
| location       | TEXT    |
| skills         | TEXT    |
| education      | TEXT    |
| experience     | TEXT    |
| projects       | TEXT    |
| certifications | TEXT    |

---

# 13. JSON Schema

Each parsed resume will contain:

* Name
* Email
* Phone
* Location
* Skills
* Education
* Experience
* Projects
* Certifications

---

# 14. AI Pipeline

```
Resume PDF

↓

Extract Text

↓

Normalize Text

↓

Prompt Construction

↓

Local Small Language Model

↓

Structured JSON

↓

Schema Validation

↓

SQLite Storage
```

---

# 15. OCR Pipeline

```
Scanned Resume

↓

Image Extraction

↓

Tesseract OCR

↓

Plain Text

↓

AI Processing
```

---

# 16. Data Flow

```
Resume

↓

Text Extraction

↓

AI Processing

↓

JSON

↓

SQLite

↓

Dashboard
```

---

# 17. Error Handling

| Error                   | System Response                 |
| ----------------------- | ------------------------------- |
| Invalid PDF             | Reject upload with message      |
| Corrupted File          | Display error                   |
| OCR Failure             | Notify user                     |
| Empty Resume            | Request another file            |
| JSON Validation Failure | Re-run extraction or flag error |

---

# 18. Security

* No internet required
* No cloud storage
* Local database only
* User-controlled file uploads
* Offline AI inference

---

# 19. Performance Goals

| Metric         | Target                                 |
| -------------- | -------------------------------------- |
| Resume Parsing | Under 10 seconds (typical text PDF)    |
| OCR            | Under 15 seconds (typical scanned PDF) |
| CPU Usage      | Optimized for consumer laptops         |
| Memory Usage   | Suitable for quantized local models    |
| Internet Usage | None during normal operation           |

---

# 20. Testing Plan

The application will be tested using:

* Text-based PDF resumes
* Scanned PDF resumes
* Corrupted PDF files
* Empty PDF files
* Multiple resume formats

Validation includes:

* JSON correctness
* Database insertion
* Search functionality
* Offline execution
* CPU-only execution

---

# 21. Future Enhancements

* Batch resume processing
* Resume ranking
* Job description matching
* Skill-gap analysis
* Duplicate resume detection
* Resume quality scoring
* CSV and Excel export

---

# 22. Hackathon Rule Compliance

| Requirement        | Compliance                                                                       |
| ------------------ | -------------------------------------------------------------------------------- |
| Offline-first      | All processing is performed locally after setup.                                 |
| CPU-first          | Uses quantized models executed on CPU via llama.cpp.                             |
| Local AI inference | No external AI APIs are used.                                                    |
| Structured output  | Resume data is converted into validated JSON and stored in SQLite.               |
| Local storage      | SQLite is used for persistence.                                                  |
| Open Source        | Built with open-source libraries and intended for a GPL-3.0 licensed repository. |

---

# 23. Deliverables

* README.md
* SPEC.md
* Source Code
* Local AI Model Configuration
* SQLite Database
* Sample Resume Dataset
* Documentation
* GitLab CI Configuration

---

# 24. Success Criteria

The project will be considered successful if it:

* Runs completely offline
* Performs all AI inference locally
* Successfully extracts structured data from resumes
* Stores extracted data in SQLite
* Allows searching candidate records
* Meets the CPU-first requirements of the hackathon
* Demonstrates a complete end-to-end workflow during the final presentation

---

# 25. Issues, Assignees, Estimates, and Due Dates

This issue plan converts the ResumeIQ specification into trackable implementation tasks for an offline resume maker and resume parser project.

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

---

# 26. Work-Division Plan

The work is divided across four roles so that backend, AI/OCR, frontend, and testing can progress in parallel while keeping the application fully offline.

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

## Submission Targets

| Target | Required Artifact | Due |
| ------ | ----------------- | --- |
| Web/PWA | Live URL or PWA URL | Before lunch break |
| Mobile | APK uploaded in Releases | Before lunch break |
| CLI | CLI build version and usage notes | Before lunch break |

The project should prioritize a Web/PWA submission because ResumeIQ is specified as a React and FastAPI application. A CLI build can be used as a fallback if the live web demo is blocked.

## Integration Checkpoints

* Backend and AI/OCR integration is complete when a resume PDF returns validated JSON.
* Backend and database integration is complete when parsed JSON is stored and searchable.
* Frontend and backend integration is complete when upload, profile display, and search work from the UI.
* Offline validation is complete when the full demo runs without internet access after dependencies and model files are installed.
* Submission is complete when a working demo using real records is available before lunch break as a Web/PWA link, APK release, or CLI build version.
