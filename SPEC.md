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
