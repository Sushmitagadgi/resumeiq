# ResumeIQ – Offline AI Resume Parser

## 📌 Project Overview

**ResumeIQ** is an **offline-first, CPU-optimized AI application** that converts unstructured resume PDFs into structured, searchable candidate profiles.

The application processes resumes locally without relying on cloud APIs, making it privacy-friendly, secure, and suitable for environments with limited or no internet connectivity.

This project is developed as part of the **CPU-First Offline AI Hackathon**, demonstrating that modern AI applications can run efficiently on commodity hardware without GPUs or online services.

---

# 🎯 Problem Statement

Recruiters spend significant time manually reviewing resumes to identify suitable candidates.

ResumeIQ automates this process by:

- Extracting resume content
- Understanding candidate information using a local Small Language Model (SLM)
- Converting the information into structured JSON
- Storing it inside a local SQLite database

Everything runs **100% offline**.

---

# 🚀 Features

- Upload PDF resumes
- Support both text-based and scanned PDFs
- OCR for scanned resumes
- Offline AI-based information extraction
- Automatic JSON generation
- SQLite database storage
- Search candidate records
- Export structured data
- CPU-only inference
- No cloud APIs

---

# 🏗️ System Architecture

```text
                 Resume PDF
                     │
                     ▼
            PDF Text Extraction
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
 Text PDF                   Scanned PDF
                                │
                                ▼
                           OCR Engine
                                │
                                ▼
                     Extracted Resume Text
                                │
                                ▼
                  Local Small Language Model
                                │
                                ▼
                      Structured JSON Output
                                │
                                ▼
                         SQLite Database
                                │
                                ▼
                      Search & View Dashboard
```

---

# ⚙️ Tech Stack

## Frontend

- React.js
- HTML5
- CSS3
- JavaScript

## Backend

- Python
- FastAPI

## AI Runtime

- llama.cpp
- GGUF Quantized Models

## Local AI Model

- Phi-3 Mini GGUF *(Recommended)*
- TinyLlama GGUF *(Alternative)*

## OCR

- Tesseract OCR

## PDF Processing

- PyMuPDF
- pdfplumber

## Database

- SQLite

---

# 📂 Folder Structure

```text
ResumeIQ/

├── backend/
│   ├── app.py
│   ├── parser.py
│   ├── ocr.py
│   ├── llm.py
│   ├── database.py
│   ├── schema.py
│   ├── requirements.txt
│   └── resumes.db
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── models/
│   └── phi3-mini.gguf
│
├── sample_resumes/
│
├── docs/
│
├── screenshots/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
└── .gitignore
```

---

# 🔄 Application Workflow

1. Upload Resume PDF
2. Detect whether the PDF contains selectable text
3. If scanned, perform OCR using Tesseract
4. Extract clean text
5. Send text to the Local Small Language Model
6. Convert resume into structured JSON
7. Validate JSON schema
8. Store data in SQLite
9. Display structured candidate profile

---

# 📄 Sample JSON Output

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+91XXXXXXXXXX",
  "location": "Hyderabad",
  "skills": [
    "Python",
    "SQL",
    "Power BI"
  ],
  "education": [
    {
      "degree": "B.Tech",
      "institution": "XYZ University",
      "year": "2026"
    }
  ],
  "experience": [
    {
      "company": "ABC Pvt Ltd",
      "role": "Data Analyst Intern",
      "duration": "6 Months"
    }
  ],
  "projects": [
    "Sales Dashboard",
    "Customer Churn Prediction"
  ],
  "certifications": [
    "Google Data Analytics"
  ]
}
```

---

# 💾 Database Schema

| Field | Type |
|------|------|
| id | INTEGER |
| name | TEXT |
| email | TEXT |
| phone | TEXT |
| location | TEXT |
| skills | TEXT (JSON) |
| education | TEXT (JSON) |
| experience | TEXT (JSON) |
| projects | TEXT (JSON) |
| certifications | TEXT (JSON) |

---

# 📊 Functional Modules

## Resume Upload Module

Accepts PDF resumes from users.

---

## PDF Parser

Extracts text from digital PDF resumes.

---

## OCR Engine

Processes scanned resumes using Tesseract OCR.

---

## AI Extraction Module

Uses a locally running Small Language Model to identify candidate information.

---

## JSON Validator

Ensures every extracted resume follows a predefined schema.

---

## Database Module

Stores extracted information inside SQLite.

---

## Search Module

Allows users to search candidates by:

- Name
- Skill
- Education
- Experience
- Certification

---

# 🔒 Offline-First Design

All processing is performed locally.

No internet connection is required.

No cloud APIs are used.

Components running offline:

- PDF Parsing
- OCR
- AI Inference
- JSON Generation
- SQLite Storage

---

# 🖥 CPU-First Design

The application is optimized for CPU execution.

- Quantized GGUF models
- llama.cpp runtime
- Low memory usage
- No CUDA
- No GPU dependency

---

# 📦 Installation

## Clone Repository

```bash
git clone https://gitlab.com/your-team/resumeiq.git
```

## Navigate to Project

```bash
cd ResumeIQ
```

## Install Backend Dependencies

```bash
pip install -r backend/requirements.txt
```

## Install Frontend Dependencies

```bash
cd frontend
npm install
```

## Download Model

Download a compatible GGUF model (e.g., Phi-3 Mini) and place it inside:

```
models/
```

## Run Backend

```bash
python app.py
```

## Run Frontend

```bash
npm start
```

---

# ✅ Hackathon Requirements Compliance

| Requirement | Status |
|------------|--------|
| Offline-first | ✅ |
| CPU-only AI | ✅ |
| Local Inference | ✅ |
| SQLite Storage | ✅ |
| No Cloud APIs | ✅ |
| JSON Output | ✅ |
| Open Source Libraries | ✅ |

---

# 📈 Future Enhancements

- Batch Resume Processing
- Resume Ranking
- Job Description Matching
- Candidate Recommendation
- Duplicate Resume Detection
- Resume Quality Score
- CSV Export
- Excel Export

---

# 👥 Team Members

| Name | Role |
|------|------|
| Member 1 | Backend Development |
| Member 2 | AI & LLM Integration |
| Member 3 | Frontend Development |
| Member 4 | Testing & Documentation |

---

# 📜 License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**.

---

# 🙏 Acknowledgements

- FastAPI
- React
- SQLite
- llama.cpp
- Tesseract OCR
- PyMuPDF
- pdfplumber
- Python Open Source Community

---

# 📷 Demo Flow

```
Upload Resume
      │
      ▼
Extract Text
      │
      ▼
OCR (If Needed)
      │
      ▼
Local AI Model
      │
      ▼
Structured JSON
      │
      ▼
SQLite Database
      │
      ▼
Dashboard
```

---

# 📌 Project Status

**Phase 1:** Planning & Specification ✅

### Upcoming Milestones

- Backend Development
- OCR Integration
- Local AI Integration
- Database Implementation
- Frontend Dashboard
- Testing
- Offline Validation
- Final Demo

---

# Phase 3 Repo Audit

Phase 3 submission target: all repository metadata and audit checks must pass before 3 PM.

Local audit command:

```bash
python scripts/repo_audit.py --all
```

Current audit scope:

1. Required files presence
2. README metadata and security posture
3. Contributing workflow and semantic commit types
4. Version sections in CHANGELOG
5. GPL-3.0 declaration in LICENSE
6. Artifact ignore rules in .gitignore
7. Pre-commit hooks and GitLab CI local runner setup
8. Issue tracking and work-division plans
9. Demo submission target formats
10. Markdown formatting and secrets inspection

Expected result:

```text
10/10 checks passed
```
