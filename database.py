import sqlite3
import json
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resumes.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database and creates the resumes table if it doesn't exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            location TEXT,
            skills TEXT,          -- JSON string
            education TEXT,       -- JSON string
            experience TEXT,      -- JSON string
            projects TEXT,        -- JSON string
            certifications TEXT,  -- JSON string
            raw_text TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def _serialize_json(data):
    """Safely serializes data to a JSON string."""
    if data is None:
        return "[]"
    if isinstance(data, (list, dict)):
        return json.dumps(data)
    return str(data)

def _deserialize_json(data_str, default_type=list):
    """Safely deserializes a JSON string, fallback to default_type."""
    if not data_str:
        return default_type()
    try:
        return json.loads(data_str)
    except Exception:
        return default_type()

def save_candidate(data, raw_text=""):
    """Saves a new candidate to the database.
    
    data: dict containing name, email, phone, location, skills, education, experience, projects, certifications
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    skills = _serialize_json(data.get("skills", []))
    education = _serialize_json(data.get("education", []))
    experience = _serialize_json(data.get("experience", []))
    projects = _serialize_json(data.get("projects", []))
    certifications = _serialize_json(data.get("certifications", []))
    
    cursor.execute("""
        INSERT INTO resumes (name, email, phone, location, skills, education, experience, projects, certifications, raw_text)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("name", ""),
        data.get("email", ""),
        data.get("phone", ""),
        data.get("location", ""),
        skills,
        education,
        experience,
        projects,
        certifications,
        raw_text
    ))
    conn.commit()
    candidate_id = cursor.lastrowid
    conn.close()
    return candidate_id

def update_candidate(candidate_id, data):
    """Updates an existing candidate in the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    skills = _serialize_json(data.get("skills", []))
    education = _serialize_json(data.get("education", []))
    experience = _serialize_json(data.get("experience", []))
    projects = _serialize_json(data.get("projects", []))
    certifications = _serialize_json(data.get("certifications", []))
    
    cursor.execute("""
        UPDATE resumes
        SET name = ?, email = ?, phone = ?, location = ?, skills = ?, education = ?, experience = ?, projects = ?, certifications = ?
        WHERE id = ?
    """, (
        data.get("name", ""),
        data.get("email", ""),
        data.get("phone", ""),
        data.get("location", ""),
        skills,
        education,
        experience,
        projects,
        certifications,
        candidate_id
    ))
    conn.commit()
    conn.close()

def delete_candidate(candidate_id):
    """Deletes a candidate from the database by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM resumes WHERE id = ?", (candidate_id,))
    conn.commit()
    conn.close()

def get_candidate(candidate_id):
    """Fetches a single candidate by ID and returns it as a parsed dictionary."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resumes WHERE id = ?", (candidate_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row is None:
        return None
        
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "phone": row["phone"],
        "location": row["location"],
        "skills": _deserialize_json(row["skills"], list),
        "education": _deserialize_json(row["education"], list),
        "experience": _deserialize_json(row["experience"], list),
        "projects": _deserialize_json(row["projects"], list),
        "certifications": _deserialize_json(row["certifications"], list),
        "raw_text": row["raw_text"],
        "created_at": row["created_at"]
    }

def list_candidates():
    """Returns a list of all candidate profiles in the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resumes ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    
    candidates = []
    for row in rows:
        candidates.append({
            "id": row["id"],
            "name": row["name"],
            "email": row["email"],
            "phone": row["phone"],
            "location": row["location"],
            "skills": _deserialize_json(row["skills"], list),
            "education": _deserialize_json(row["education"], list),
            "experience": _deserialize_json(row["experience"], list),
            "projects": _deserialize_json(row["projects"], list),
            "certifications": _deserialize_json(row["certifications"], list),
            "raw_text": row["raw_text"],
            "created_at": row["created_at"]
        })
    return candidates

def search_candidates(search_query):
    """Searches candidates by name, location, skills, education, experience, etc.
    
    search_query: string to search across multiple fields
    """
    if not search_query:
        return list_candidates()
        
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # We will search name, email, location, raw_text, or specific JSON strings (like skills) using SQL LIKE
    like_query = f"%{search_query}%"
    cursor.execute("""
        SELECT * FROM resumes 
        WHERE name LIKE ? 
           OR email LIKE ? 
           OR location LIKE ? 
           OR skills LIKE ? 
           OR education LIKE ? 
           OR experience LIKE ? 
           OR projects LIKE ? 
           OR certifications LIKE ?
           OR raw_text LIKE ?
        ORDER BY created_at DESC
    """, (like_query, like_query, like_query, like_query, like_query, like_query, like_query, like_query, like_query))
    
    rows = cursor.fetchall()
    conn.close()
    
    candidates = []
    for row in rows:
        candidates.append({
            "id": row["id"],
            "name": row["name"],
            "email": row["email"],
            "phone": row["phone"],
            "location": row["location"],
            "skills": _deserialize_json(row["skills"], list),
            "education": _deserialize_json(row["education"], list),
            "experience": _deserialize_json(row["experience"], list),
            "projects": _deserialize_json(row["projects"], list),
            "certifications": _deserialize_json(row["certifications"], list),
            "raw_text": row["raw_text"],
            "created_at": row["created_at"]
        })
    return candidates
