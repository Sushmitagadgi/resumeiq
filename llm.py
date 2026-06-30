import requests
import json
import logging
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3:latest"

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# The desired schema structure to enforce
SCHEMA_TEMPLATE = {
    "name": "",
    "email": "",
    "phone": "",
    "location": "",
    "skills": [],
    "education": [],  # list of dicts: {"degree": "", "institution": "", "year": ""}
    "experience": [], # list of dicts: {"company": "", "role": "", "duration": ""}
    "projects": [],   # list of strings
    "certifications": [] # list of strings
}

def get_system_prompt():
    return """You are a precise resume parser. Your job is to extract candidate information from the unstructured resume text.
You must return a JSON object that strictly adheres to the following structure:
{
  "name": "Candidate's full name",
  "email": "Candidate's email address",
  "phone": "Candidate's phone number",
  "location": "Candidate's city/state/country",
  "skills": ["Skill 1", "Skill 2", ...],
  "education": [
    {
      "degree": "Degree/Major name",
      "institution": "University/School name",
      "year": "Graduation year or range"
    }
  ],
  "experience": [
    {
      "company": "Company name",
      "role": "Job title / role",
      "duration": "Dates of employment or duration"
    }
  ],
  "projects": ["Project Name 1", "Project Name 2", ...],
  "certifications": ["Certification 1", "Certification 2", ...]
}

Rules:
1. Do not invent details. Only extract information present in the resume text.
2. If a field is missing, set its value to empty string "" (for strings) or empty list [] (for arrays).
3. Do not include markdown code block formatting (like ```json ... ```) in your final response if possible, just return raw JSON. Since the format parameter is set to json, return only the JSON string.
"""

def parse_resume_with_llm(resume_text, model=DEFAULT_MODEL):
    """Sends the resume text to the local Ollama instance and returns the structured candidate dict.
    
    Returns:
        tuple: (candidate_dict, raw_response, error_message)
    """
    prompt = f"Resume Text:\n{resume_text}\n\nExtract candidate information into the requested JSON schema."
    
    payload = {
        "model": model,
        "system": get_system_prompt(),
        "prompt": prompt,
        "format": "json",  # Force Ollama to output valid JSON
        "stream": False,
        "options": {
            "temperature": 0.1  # Low temperature for deterministic extraction
        }
    }
    
    try:
        logger.info(f"Sending request to local Ollama with model: {model}...")
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        
        if response.status_code != 200:
            return None, "", f"Ollama returned HTTP error code {response.status_code}: {response.text}"
            
        result_json = response.json()
        raw_response = result_json.get("response", "").strip()
        
        if not raw_response:
            return None, "", "Ollama returned an empty response."
            
        # Parse and sanitize response JSON
        parsed_data = sanitize_and_validate_json(raw_response)
        return parsed_data, raw_response, None
        
    except requests.exceptions.ConnectionError:
        logger.warning("Local Ollama not reachable. Falling back to local offline regex-based emulation engine.")
        emulated_data = parse_resume_emulated(resume_text)
        return emulated_data, "Local Emulation Mode (Ollama Offline)", None
    except Exception as e:
        return None, "", f"Failed to parse resume using local LLM: {str(e)}"

def sanitize_and_validate_json(json_str):
    """Parses the JSON string from the LLM and ensures it conforms to the database schema.
    
    Fills in missing keys with default empty values.
    """
    try:
        # Load raw JSON
        data = json.loads(json_str)
    except Exception as e:
        logger.warning(f"Failed to parse LLM response directly as JSON: {e}. Trying to clean it up.")
        # Sometimes models add ```json ``` even if format is json (though rare in newer Ollama versions)
        cleaned = json_str.strip()
        if cleaned.startswith("```"):
            # remove start
            cleaned = re.sub(r"^```(?:json)?\n", "", cleaned)
            # remove end
            cleaned = re.sub(r"\n```$", "", cleaned)
        try:
            data = json.loads(cleaned)
        except Exception:
            raise ValueError(f"Unable to parse LLM response as JSON. Raw response: {json_str}")

    # Standardize/validate the dictionary structure
    validated_data = {}
    
    # 1. Extract string fields
    for field in ["name", "email", "phone", "location"]:
        val = data.get(field, "")
        validated_data[field] = str(val).strip() if val is not None else ""
        
    # 2. Extract skills (list of strings)
    skills = data.get("skills", [])
    if isinstance(skills, list):
        validated_data["skills"] = [str(s).strip() for s in skills if s]
    else:
        validated_data["skills"] = [str(skills).strip()] if skills else []
        
    # 3. Extract projects (list of strings)
    projects = data.get("projects", [])
    if isinstance(projects, list):
        validated_data["projects"] = [str(p).strip() for p in projects if p]
    else:
        validated_data["projects"] = [str(projects).strip()] if projects else []

    # 4. Extract certifications (list of strings)
    certs = data.get("certifications", [])
    if isinstance(certs, list):
        validated_data["certifications"] = [str(c).strip() for c in certs if c]
    else:
        validated_data["certifications"] = [str(certs).strip()] if certs else []

    # 5. Extract education (list of dicts)
    education_list = data.get("education", [])
    validated_edu = []
    if isinstance(education_list, list):
        for edu in education_list:
            if isinstance(edu, dict):
                validated_edu.append({
                    "degree": str(edu.get("degree", "") or "").strip(),
                    "institution": str(edu.get("institution", "") or "").strip(),
                    "year": str(edu.get("year", "") or "").strip()
                })
            elif isinstance(edu, str):
                validated_edu.append({
                    "degree": edu,
                    "institution": "",
                    "year": ""
                })
    validated_data["education"] = validated_edu

    # 6. Extract experience (list of dicts)
    experience_list = data.get("experience", [])
    validated_exp = []
    if isinstance(experience_list, list):
        for exp in experience_list:
            if isinstance(exp, dict):
                validated_exp.append({
                    "company": str(exp.get("company", "") or "").strip(),
                    "role": str(exp.get("role", "") or "").strip(),
                    "duration": str(exp.get("duration", "") or "").strip()
                })
            elif isinstance(exp, str):
                validated_exp.append({
                    "company": exp,
                    "role": "",
                    "duration": ""
                })
    validated_data["experience"] = validated_exp
    
    return validated_data

def parse_resume_emulated(text):
    """Heuristics-based local offline extraction to emulate LLM parsing.
    
    Runs completely offline on CPU with zero dependencies.
    """
    # Clean text and get first few lines
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    name = "Unknown Candidate"
    if lines:
        common_headers = {"education", "experience", "skills", "projects", "certifications", "summary", "contact", "about me", "resume"}
        for line in lines[:5]:
            if line.lower() not in common_headers and len(line.split()) <= 4 and re.match(r'^[a-zA-Z\s]+$', line):
                name = line.title()
                break

    # Email
    email_match = re.search(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text)
    email = email_match.group(0) if email_match else ""

    # Phone
    phone_match = re.search(r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}|\+?\d{10,13}', text)
    phone = phone_match.group(0) if phone_match else ""

    # Location
    location = ""
    loc_match = re.search(r'([A-Z][a-z]+(?:\s[A-Z][a-z]+)*),\s*([A-Z][a-zA-Z]+|[A-Za-z\s]+)', text)
    if loc_match:
        location = loc_match.group(0)

    # Skills matching
    known_skills = [
        "python", "javascript", "typescript", "java", "c++", "c#", "ruby", "php", "swift", "kotlin", "go", "rust",
        "sql", "mysql", "postgresql", "sqlite", "mongodb", "redis", "cassandra",
        "html", "css", "react", "angular", "vue", "node.js", "express", "django", "flask", "fastapi", "streamlit",
        "docker", "kubernetes", "aws", "azure", "gcp", "git", "github", "gitlab", "ci/cd",
        "tesseract", "ocr", "machine learning", "deep learning", "nlp", "llm", "ollama", "pytorch", "tensorflow"
    ]
    skills = []
    text_lower = text.lower()
    for skill in known_skills:
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            skills.append(skill.upper() if len(skill) <= 4 else skill.title())

    # Education extraction
    education = []
    edu_keywords = ["university", "college", "school", "institute", "bachelor", "master", "ph.d", "b.sc", "b.tech", "m.tech", "m.sc", "diploma"]
    for line in lines:
        if any(kw in line.lower() for kw in edu_keywords):
            year_match = re.search(r'\b(19|20)\d{2}\b', line)
            year = year_match.group(0) if year_match else ""
            education.append({
                "degree": "Degree/Education Program",
                "institution": line,
                "year": year
            })
            if len(education) >= 3:
                break

    # Experience extraction
    experience = []
    exp_keywords = ["developer", "engineer", "manager", "intern", "lead", "specialist", "analyst"]
    for line in lines:
        if any(kw in line.lower() for kw in exp_keywords) and not any(ek in line.lower() for ek in edu_keywords):
            experience.append({
                "company": "Organization",
                "role": line,
                "duration": "Duration"
            })
            if len(experience) >= 3:
                break

    # Projects extraction
    projects = []
    proj_keywords = ["developed", "built", "implemented", "created", "designed", "project"]
    for line in lines:
        if any(kw in line.lower() for kw in proj_keywords):
            words = line.split()
            if len(words) >= 3:
                projects.append(" ".join(words[:5]))
            if len(projects) >= 3:
                break

    # Certifications extraction
    certifications = []
    cert_keywords = ["certified", "certification", "certificate", "aws", "scrum", "pmp"]
    for line in lines:
        if any(kw in line.lower() for kw in cert_keywords):
            certifications.append(line)
            if len(certifications) >= 3:
                break

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "location": location,
        "skills": skills,
        "education": education,
        "experience": experience,
        "projects": projects,
        "certifications": certifications
    }

