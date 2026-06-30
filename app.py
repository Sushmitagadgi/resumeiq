import streamlit as st
import json
import pandas as pd

# Import local modules
import database
import parser
import llm

# Page configuration
st.set_page_config(
    page_title="ResumeIQ - Offline AI Resume Parser",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
database.init_db()

# Custom Premium Styling
def inject_custom_css():
    st.markdown("""
        <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
        
        /* Apply fonts */
        html, body, [class*="css"], .stMarkdown {
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', sans-serif;
            font-weight: 700;
        }
        
        /* Main App Header Gradient */
        .header-container {
            background: linear-gradient(135deg, #1e1b4b 0%, #311042 50%, #030712 100%);
            padding: 2.5rem;
            border-radius: 16px;
            margin-bottom: 2rem;
            border: 1px solid #3730a3;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            text-align: center;
        }
        .header-title {
            color: #ffffff;
            font-size: 2.8rem;
            font-weight: 800;
            letter-spacing: -0.05rem;
            margin-bottom: 0.2rem;
            background: linear-gradient(90deg, #a5b4fc, #f472b6, #38bdf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .header-subtitle {
            color: #9ca3af;
            font-size: 1.1rem;
            font-weight: 400;
        }
        
        /* Metric Cards */
        .metric-card {
            background: rgba(17, 24, 39, 0.7);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
            transition: transform 0.2s ease, border-color 0.2s ease;
        }
        .metric-card:hover {
            transform: translateY(-2px);
            border-color: rgba(99, 102, 241, 0.4);
        }
        .metric-val {
            font-size: 2.2rem;
            font-weight: 700;
            color: #6366f1;
            margin-bottom: 0.1rem;
        }
        .metric-label {
            font-size: 0.9rem;
            color: #9ca3af;
            text-transform: uppercase;
            letter-spacing: 0.05rem;
        }
        
        /* Glassmorphic Candidate Cards */
        .candidate-card {
            background: rgba(17, 24, 39, 0.6);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 1.8rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }
        .candidate-card:hover {
            border-color: rgba(99, 102, 241, 0.4);
            transform: translateY(-3px);
            box-shadow: 0 12px 40px rgba(99, 102, 241, 0.15);
        }
        .candidate-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
            padding-bottom: 1rem;
            margin-bottom: 1rem;
        }
        .candidate-name {
            font-size: 1.6rem;
            font-weight: 700;
            color: #ffffff;
        }
        .candidate-location {
            font-size: 0.95rem;
            color: #9ca3af;
            margin-top: 0.2rem;
        }
        .contact-info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.8rem;
            margin-bottom: 1.2rem;
            background: rgba(255, 255, 255, 0.03);
            padding: 0.8rem 1.2rem;
            border-radius: 8px;
        }
        .contact-item {
            font-size: 0.9rem;
            color: #d1d5db;
        }
        .contact-label {
            font-weight: 600;
            color: #818cf8;
            margin-right: 0.3rem;
        }
        
        /* Skill tags */
        .skill-tag-container {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1.2rem;
        }
        .skill-tag {
            background: rgba(99, 102, 241, 0.15);
            color: #a5b4fc;
            border: 1px solid rgba(99, 102, 241, 0.3);
            border-radius: 20px;
            padding: 0.25rem 0.8rem;
            font-size: 0.8rem;
            font-weight: 500;
        }
        
        /* Details layout cards */
        .details-section {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 1.2rem;
            margin-bottom: 1rem;
        }
        .details-section-title {
            font-size: 1.1rem;
            font-weight: 600;
            color: #f472b6;
            margin-bottom: 0.8rem;
            border-bottom: 1px solid rgba(244, 114, 182, 0.2);
            padding-bottom: 0.3rem;
        }
        
        /* Custom Stepper */
        .step-container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin: 1.5rem 0;
            padding: 1rem;
            background: rgba(255, 255, 255, 0.03);
            border-radius: 8px;
        }
        .step-item {
            text-align: center;
            flex: 1;
            position: relative;
        }
        .step-number {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background: #374151;
            color: #9ca3af;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 0.5rem auto;
            font-weight: 700;
            border: 2px solid #4b5563;
        }
        .step-number.active {
            background: #4f46e5;
            color: #ffffff;
            border-color: #818cf8;
            box-shadow: 0 0 12px rgba(99, 102, 241, 0.5);
        }
        .step-number.done {
            background: #10b981;
            color: #ffffff;
            border-color: #34d399;
        }
        .step-label {
            font-size: 0.8rem;
            color: #9ca3af;
            font-weight: 500;
        }
        .step-label.active {
            color: #ffffff;
            font-weight: 600;
        }
        
        </style>
    """, unsafe_allow_html=True)

inject_custom_css()

# App Header
st.markdown("""
    <div class="header-container">
        <div class="header-title">ResumeIQ</div>
        <div class="header-subtitle">Offline AI-Powered Candidate Profile Engine & Resume Parser</div>
    </div>
""", unsafe_allow_html=True)

# Navigation Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/isometric-line/100/resume.png", width=70)
    st.markdown("### 🎛️ Navigation")
    menu_selection = st.radio(
        "Choose an action:",
        ["🔍 Candidate Dashboard", "📤 Upload & Parse Resumes", "✍️ Manual Resume Builder"],
        label_visibility="collapsed"
    )
    
    st.divider()
    
    st.markdown("### ⚙️ System Status")
    st.success("🔌 Database: Connected (resumes.db)")
    
    # Check LLM connection status dynamically
    import requests
    ollama_active = False
    try:
        r = requests.get("http://localhost:11434/", timeout=1)
        if r.status_code == 200:
            ollama_active = True
    except Exception:
        pass

    # Check Tesseract status dynamically
    import shutil
    tesseract_active = shutil.which("tesseract") is not None
    
    if ollama_active:
        st.success("🧠 LLM: Ollama (llama3:latest)")
    else:
        st.warning("🧠 LLM: Emulation (Ollama Offline)")
        
    if tesseract_active:
        st.success("🖼️ OCR: Tesseract (Active)")
    else:
        st.warning("🖼️ OCR: Fallback (Tesseract Offline)")
        
    st.info("🌐 Environment: 100% Offline (Local)")
    
    st.divider()
    st.markdown("<p style='font-size: 0.8rem; color: #6b7280; text-align: center;'>ResumeIQ v1.0 • CPU-First AI Hackathon</p>", unsafe_allow_html=True)

# Candidate Dashboard Module
if menu_selection == "🔍 Candidate Dashboard":
    st.markdown("## 🔍 Candidate Dashboard")
    
    # Metrics
    candidates = database.list_candidates()
    total_candidates = len(candidates)
    
    # Calculate top skills
    all_skills = []
    for c in candidates:
        all_skills.extend(c["skills"])
    unique_skills = set(all_skills)
    
    # Find unique locations
    locations = set([c["location"] for c in candidates if c["location"]])
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{total_candidates}</div>
                <div class="metric-label">Total Candidates</div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{len(unique_skills)}</div>
                <div class="metric-label">Identified Unique Skills</div>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{len(locations)}</div>
                <div class="metric-label">Locations Represented</div>
            </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Search and Filtering Section
    search_col, filter_col = st.columns([3, 1])
    with search_col:
        search_query = st.text_input("🔍 Search candidates by name, email, skills, experience, or raw text...", placeholder="Type to search...")
    with filter_col:
        # Get unique skills to populate a dropdown multi-select filter
        sorted_skills = sorted(list(unique_skills))
        selected_skills_filter = st.multiselect("Filter by Skills:", sorted_skills)

    # Filter candidates based on search query and skills selection
    filtered_candidates = []
    if search_query:
        # Use DB search for text matching
        db_filtered = database.search_candidates(search_query)
        # Apply skills multiselect filter if needed
        for c in db_filtered:
            if selected_skills_filter:
                # Candidate must have all selected skills
                if all(skill in c["skills"] for skill in selected_skills_filter):
                    filtered_candidates.append(c)
            else:
                filtered_candidates.append(c)
    else:
        # Start with all candidates
        for c in candidates:
            if selected_skills_filter:
                if all(skill in c["skills"] for skill in selected_skills_filter):
                    filtered_candidates.append(c)
            else:
                filtered_candidates.append(c)
                
    st.markdown(f"**Showing {len(filtered_candidates)} of {total_candidates} candidates**")
    
    if not filtered_candidates:
        st.warning("No candidates found matching the criteria.")
    else:
        # Layout: Master-Detail view
        # Sidebar/Left column lists names, clicking one loads detailed profile in the right column
        list_col, detail_col = st.columns([1, 2])
        
        with list_col:
            st.markdown("### 📋 Candidate List")
            # Create a selection list
            candidate_options = {f"{c['name'] or 'Unnamed Candidate'} ({c['email'] or 'No Email'})": c["id"] for c in filtered_candidates}
            selected_label = st.radio(
                "Select a candidate to view details:",
                options=list(candidate_options.keys()),
                label_visibility="collapsed"
            )
            selected_id = candidate_options[selected_label]
            
        with detail_col:
            # Load candidate details
            candidate_details = database.get_candidate(selected_id)
            if candidate_details:
                # Render candidate profile card
                skills_html = "".join([f"<span class='skill-tag'>{s}</span>" for s in candidate_details["skills"]])
                if not skills_html:
                    skills_html = "<span style='color: #6b7280; font-style: italic;'>No skills listed</span>"
                    
                st.markdown(f"""
                    <div class="candidate-card">
                        <div class="candidate-header">
                            <div>
                                <div class="candidate-name">{candidate_details["name"] or "Unknown Name"}</div>
                                <div class="candidate-location">📍 {candidate_details["location"] or "No Location Data"}</div>
                            </div>
                            <div style="font-size: 0.8rem; color: #6b7280;">ID: #{candidate_details["id"]} • Added: {candidate_details["created_at"][:10]}</div>
                        </div>
                        <div class="contact-info-grid">
                            <div class="contact-item"><span class="contact-label">📧 Email:</span>{candidate_details["email"] or "N/A"}</div>
                            <div class="contact-item"><span class="contact-label">📞 Phone:</span>{candidate_details["phone"] or "N/A"}</div>
                        </div>
                        <div style="font-weight: 600; color: #ffffff; margin-bottom: 0.5rem; font-size: 1rem;">Core Skills:</div>
                        <div class="skill-tag-container">
                            {skills_html}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                # Tab navigation for further candidate details
                tab_edu, tab_exp, tab_proj, tab_cert, tab_raw, tab_actions = st.tabs([
                    "🎓 Education", "💼 Experience", "🚀 Projects", "🏆 Certifications", "📄 Raw Text", "⚙️ Actions"
                ])
                
                with tab_edu:
                    st.markdown("### Education History")
                    education = candidate_details["education"]
                    if not education:
                        st.info("No education details recorded.")
                    else:
                        for edu in education:
                            st.markdown(f"""
                                <div class="details-section">
                                    <div style="font-size: 1.1rem; font-weight: 700; color: #ffffff;">{edu.get("degree", "Degree N/A")}</div>
                                    <div style="color: #818cf8; font-weight: 500;">{edu.get("institution", "Institution N/A")}</div>
                                    <div style="font-size: 0.9rem; color: #9ca3af; margin-top: 0.2rem;">Year: {edu.get("year", "N/A")}</div>
                                </div>
                            """, unsafe_allow_html=True)
                            
                with tab_exp:
                    st.markdown("### Experience History")
                    experience = candidate_details["experience"]
                    if not experience:
                        st.info("No work experience details recorded.")
                    else:
                        for exp in experience:
                            st.markdown(f"""
                                <div class="details-section">
                                    <div style="font-size: 1.1rem; font-weight: 700; color: #ffffff;">{exp.get("role", "Role N/A")}</div>
                                    <div style="color: #f472b6; font-weight: 500;">{exp.get("company", "Company N/A")}</div>
                                    <div style="font-size: 0.9rem; color: #9ca3af; margin-top: 0.2rem;">Duration: {exp.get("duration", "N/A")}</div>
                                </div>
                            """, unsafe_allow_html=True)
                            
                with tab_proj:
                    st.markdown("### Key Projects")
                    projects = candidate_details["projects"]
                    if not projects:
                        st.info("No projects listed.")
                    else:
                        for proj in projects:
                            st.markdown(f"- **{proj}**")
                            
                with tab_cert:
                    st.markdown("### Certifications")
                    certs = candidate_details["certifications"]
                    if not certs:
                        st.info("No certifications listed.")
                    else:
                        for cert in certs:
                            st.markdown(f"- 🏅 **{cert}**")
                            
                with tab_raw:
                    st.markdown("### Raw Extracted Resume Text")
                    st.text_area("Full text:", value=candidate_details["raw_text"], height=300, disabled=True)
                    
                with tab_actions:
                    st.markdown("### Profile Management")
                    
                    # 1. Edit Profile Form
                    # We toggle the edit view in the session state
                    if st.button("✏️ Edit Candidate Details", key=f"edit_btn_{selected_id}"):
                        st.session_state["editing_candidate_id"] = selected_id
                        st.session_state["show_edit_form"] = True
                        
                    # 2. Export Candidate Data
                    st.markdown("#### Export Candidate Profile")
                    
                    # Prepare export formats
                    clean_detail = {k: v for k, v in candidate_details.items() if k != "id" and k != "created_at"}
                    json_str = json.dumps(clean_detail, indent=2)
                    
                    csv_data = pd.DataFrame([{
                        "Name": candidate_details["name"],
                        "Email": candidate_details["email"],
                        "Phone": candidate_details["phone"],
                        "Location": candidate_details["location"],
                        "Skills": ", ".join(candidate_details["skills"]),
                        "Education": json.dumps(candidate_details["education"]),
                        "Experience": json.dumps(candidate_details["experience"]),
                        "Projects": ", ".join(candidate_details["projects"]),
                        "Certifications": ", ".join(candidate_details["certifications"])
                    }]).to_csv(index=False)
                    
                    col_json, col_csv = st.columns(2)
                    with col_json:
                        st.download_button(
                            label="📥 Download JSON Profile",
                            data=json_str,
                            file_name=f"{candidate_details['name'].replace(' ', '_')}_profile.json",
                            mime="application/json"
                        )
                    with col_csv:
                        st.download_button(
                            label="📥 Download CSV Profile",
                            data=csv_data,
                            file_name=f"{candidate_details['name'].replace(' ', '_')}_profile.csv",
                            mime="text/csv"
                        )
                    
                    st.divider()
                    
                    # 3. Delete Candidate
                    st.markdown("#### Danger Zone")
                    if st.button("🗑️ Permanently Delete Candidate Record", type="primary", key=f"del_btn_{selected_id}"):
                        database.delete_candidate(selected_id)
                        st.success(f"Candidate {candidate_details['name']} deleted successfully!")
                        st.rerun()

        # If editing mode is toggled, display the edit form below the columns
        if st.session_state.get("show_edit_form") and st.session_state.get("editing_candidate_id") == selected_id:
            st.divider()
            st.markdown(f"### ✏️ Edit Profile: {candidate_details['name']}")
            
            with st.form("edit_candidate_form"):
                edit_name = st.text_input("Name", value=candidate_details["name"])
                edit_email = st.text_input("Email", value=candidate_details["email"])
                edit_phone = st.text_input("Phone", value=candidate_details["phone"])
                edit_location = st.text_input("Location", value=candidate_details["location"])
                
                # Skills as text input (comma-separated)
                edit_skills_str = st.text_area("Skills (comma-separated)", value=", ".join(candidate_details["skills"]))
                
                # Projects and Certs as comma-separated text
                edit_projects_str = st.text_area("Projects (comma-separated)", value=", ".join(candidate_details["projects"]))
                edit_certs_str = st.text_area("Certifications (comma-separated)", value=", ".join(candidate_details["certifications"]))
                
                # Education and experience as JSON inputs for simplicity in edit view,
                # or a simple help notice. We can display them in json code inputs
                edit_edu_json = st.text_area("Education JSON", value=json.dumps(candidate_details["education"], indent=2))
                edit_exp_json = st.text_area("Experience JSON", value=json.dumps(candidate_details["experience"], indent=2))
                
                col_save, col_cancel = st.columns(2)
                with col_save:
                    submitted = st.form_submit_button("💾 Save Changes", type="primary")
                with col_cancel:
                    cancel_btn = st.form_submit_button("Cancel")
                    
                if submitted:
                    try:
                        updated_skills = [s.strip() for s in edit_skills_str.split(",") if s.strip()]
                        updated_projects = [p.strip() for p in edit_projects_str.split(",") if p.strip()]
                        updated_certs = [c.strip() for c in edit_certs_str.split(",") if c.strip()]
                        
                        updated_edu = json.loads(edit_edu_json)
                        updated_exp = json.loads(edit_exp_json)
                        
                        updated_data = {
                            "name": edit_name,
                            "email": edit_email,
                            "phone": edit_phone,
                            "location": edit_location,
                            "skills": updated_skills,
                            "projects": updated_projects,
                            "certifications": updated_certs,
                            "education": updated_edu,
                            "experience": updated_exp
                        }
                        
                        database.update_candidate(selected_id, updated_data)
                        st.session_state["show_edit_form"] = False
                        st.success("Candidate profile updated successfully!")
                        st.rerun()
                    except json.JSONDecodeError:
                        st.error("Error parsing Education or Experience JSON. Please verify JSON format is correct.")
                    except Exception as e:
                        st.error(f"Error saving changes: {e}")
                
                if cancel_btn:
                    st.session_state["show_edit_form"] = False
                    st.rerun()

# Upload and Parse Resume Module
elif menu_selection == "📤 Upload & Parse Resumes":
    st.markdown("## 📤 Upload & Parse Resume")
    st.info("Upload one or more resume PDF files. The application will automatically detect whether each PDF is digital or scanned, perform text extraction (using Tesseract OCR for scanned files), and query the local Llama 3 model offline to structure candidate details.")
    
    uploaded_files = st.file_uploader("Choose resume PDF files:", type=["pdf"], accept_multiple_files=True)
    
    if uploaded_files:
        if st.button("🚀 Process Resumes Offline", type="primary"):
            for idx, uploaded_file in enumerate(uploaded_files):
                st.markdown(f"### Processing: `{uploaded_file.name}`")
                
                # Visual Stepper Placeholder
                stepper_placeholder = st.empty()
                log_placeholder = st.expander("🛠️ View Extraction Pipeline Logs", expanded=True)
                
                # Step 1: Read PDF bytes
                stepper_placeholder.markdown("""
                    <div class="step-container">
                        <div class="step-item"><div class="step-number active">1</div><div class="step-label active">Reading PDF</div></div>
                        <div class="step-item"><div class="step-number">2</div><div class="step-label">Scanned Check</div></div>
                        <div class="step-item"><div class="step-number">3</div><div class="step-label">OCR / Text Extraction</div></div>
                        <div class="step-item"><div class="step-number">4</div><div class="step-label">Local LLM Extract</div></div>
                        <div class="step-item"><div class="step-number">5</div><div class="step-label">SQLite Save</div></div>
                    </div>
                """, unsafe_allow_html=True)
                
                with log_placeholder:
                    st.write("📖 Reading PDF file into memory...")
                
                pdf_bytes = uploaded_file.read()
                
                # Step 2: Scanned Check & Text Extraction
                stepper_placeholder.markdown("""
                    <div class="step-container">
                        <div class="step-item"><div class="step-number done">1</div><div class="step-label">Reading PDF</div></div>
                        <div class="step-item"><div class="step-number active">2</div><div class="step-label active">Scanned Check</div></div>
                        <div class="step-item"><div class="step-number">3</div><div class="step-label">OCR / Text Extraction</div></div>
                        <div class="step-item"><div class="step-number">4</div><div class="step-label">Local LLM Extract</div></div>
                        <div class="step-item"><div class="step-number">5</div><div class="step-label">SQLite Save</div></div>
                    </div>
                """, unsafe_allow_html=True)
                
                with log_placeholder:
                    st.write("🔍 Inspecting PDF page structure...")
                
                # Step 3: OCR / Text Extraction
                stepper_placeholder.markdown("""
                    <div class="step-container">
                        <div class="step-item"><div class="step-number done">1</div><div class="step-label">Reading PDF</div></div>
                        <div class="step-item"><div class="step-number done">2</div><div class="step-label">Scanned Check</div></div>
                        <div class="step-item"><div class="step-number active">3</div><div class="step-label active">OCR / Text Extraction</div></div>
                        <div class="step-item"><div class="step-number">4</div><div class="step-label">Local LLM Extract</div></div>
                        <div class="step-item"><div class="step-number">5</div><div class="step-label">SQLite Save</div></div>
                    </div>
                """, unsafe_allow_html=True)
                
                with st.spinner("Extracting text and performing OCR if scanned (this may take a few seconds)..."):
                    extracted_text, is_scanned, ocr_log = parser.extract_text_from_pdf_bytes(pdf_bytes)
                
                with log_placeholder:
                    for log_line in ocr_log:
                        st.write(f"⚙️ {log_line}")
                    if is_scanned:
                        st.success("✅ OCR complete.")
                    else:
                        st.success("✅ Digital text extracted directly.")
                        
                if not extracted_text.strip():
                    st.error(f"❌ Failed to extract any text from `{uploaded_file.name}`. The file might be corrupted or empty.")
                    continue
                
                # Step 4: Local LLM Extract
                stepper_placeholder.markdown("""
                    <div class="step-container">
                        <div class="step-item"><div class="step-number done">1</div><div class="step-label">Reading PDF</div></div>
                        <div class="step-item"><div class="step-number done">2</div><div class="step-label">Scanned Check</div></div>
                        <div class="step-item"><div class="step-number done">3</div><div class="step-label">OCR / Text Extraction</div></div>
                        <div class="step-item"><div class="step-number active">4</div><div class="step-label active">Local LLM Extract</div></div>
                        <div class="step-item"><div class="step-number">5</div><div class="step-label">SQLite Save</div></div>
                    </div>
                """, unsafe_allow_html=True)
                
                with log_placeholder:
                    st.write("🧠 Querying local Llama 3 model (Ollama) to extract structured candidate details...")
                
                with st.spinner("Running local AI inference on CPU..."):
                    candidate_data, raw_llm_resp, err = llm.parse_resume_with_llm(extracted_text)
                    
                if err:
                    st.error(f"❌ Local AI extraction failed: {err}")
                    with log_placeholder:
                        st.write(f"❌ Error during AI query: {err}")
                    continue
                
                if raw_llm_resp and "Emulation" in raw_llm_resp:
                    st.warning("⚠️ Running in Emulation Mode: local Ollama not detected. Parsing emulated offline via local regex heuristics.")
                
                with log_placeholder:
                    st.success("✅ Information extraction complete.")
                    
                # Step 5: SQLite Save
                stepper_placeholder.markdown("""
                    <div class="step-container">
                        <div class="step-item"><div class="step-number done">1</div><div class="step-label">Reading PDF</div></div>
                        <div class="step-item"><div class="step-number done">2</div><div class="step-label">Scanned Check</div></div>
                        <div class="step-item"><div class="step-number done">3</div><div class="step-label">OCR / Text Extraction</div></div>
                        <div class="step-item"><div class="step-number done">4</div><div class="step-label">Local LLM Extract</div></div>
                        <div class="step-item"><div class="step-number active">5</div><div class="step-label active">SQLite Save</div></div>
                    </div>
                """, unsafe_allow_html=True)
                
                with log_placeholder:
                    st.write("💾 Storing candidate profile in local database...")
                
                candidate_id = database.save_candidate(candidate_data, extracted_text)
                
                stepper_placeholder.markdown("""
                    <div class="step-container">
                        <div class="step-item"><div class="step-number done">1</div><div class="step-label">Reading PDF</div></div>
                        <div class="step-item"><div class="step-number done">2</div><div class="step-label">Scanned Check</div></div>
                        <div class="step-item"><div class="step-number done">3</div><div class="step-label">OCR / Text Extraction</div></div>
                        <div class="step-item"><div class="step-number done">4</div><div class="step-label">Local LLM Extract</div></div>
                        <div class="step-item"><div class="step-number done">5</div><div class="step-label">SQLite Save</div></div>
                    </div>
                """, unsafe_allow_html=True)
                
                with log_placeholder:
                    st.success(f"🎉 Success! Candidate `{candidate_data['name']}` saved with ID: #{candidate_id}")
                
                st.success(f"Successfully processed `{uploaded_file.name}` and created candidate profile.")
                
                # Show Preview of Extracted Data side by side with raw text
                preview_col1, preview_col2 = st.columns(2)
                with preview_col1:
                    st.markdown("#### Structured Profile Preview")
                    st.json(candidate_data)
                with preview_col2:
                    st.markdown("#### Raw Extracted Text Preview")
                    st.text_area(f"Extracted Text from {uploaded_file.name}", value=extracted_text, height=400, disabled=True, key=f"preview_raw_{idx}")
                
                st.divider()

# Manual Resume Builder Module
elif menu_selection == "✍️ Manual Resume Builder":
    st.markdown("## ✍️ Manual Candidate Profile Builder")
    st.info("Input a candidate's information manually to create a structured profile in the SQLite database without uploading a resume file.")
    
    # Initialize list structure in session state if not existing
    if "manual_edu" not in st.session_state:
        st.session_state["manual_edu"] = [{"degree": "", "institution": "", "year": ""}]
    if "manual_exp" not in st.session_state:
        st.session_state["manual_exp"] = [{"company": "", "role": "", "duration": ""}]
        
    with st.form("manual_builder_form"):
        st.markdown("### 👤 Personal Details")
        col_name, col_email = st.columns(2)
        with col_name:
            name = st.text_input("Full Name *", placeholder="John Doe")
        with col_email:
            email = st.text_input("Email Address", placeholder="john.doe@example.com")
            
        col_phone, col_loc = st.columns(2)
        with col_phone:
            phone = st.text_input("Phone Number", placeholder="+91-XXXXXXXXXX")
        with col_loc:
            location = st.text_input("Location", placeholder="Hyderabad, India")
            
        st.divider()
        
        st.markdown("### 🛠️ Skills & Experience Summaries")
        skills_str = st.text_area("Skills (comma-separated)", placeholder="Python, SQLite, Machine Learning, Streamlit")
        projects_str = st.text_area("Projects (comma-separated)", placeholder="ResumeIQ Local Parser, Sales Dashboard")
        certs_str = st.text_area("Certifications (comma-separated)", placeholder="AWS Cloud Practitioner, Python for Data Science")
        
        st.divider()
        
        # Display Education items
        st.markdown("### 🎓 Education History")
        st.write("Add degrees/institutions below. (Tip: To add/remove items, click the buttons below the form before saving).")
        
        for i, edu in enumerate(st.session_state["manual_edu"]):
            st.markdown(f"**Education Item #{i+1}**")
            c1, c2, c3 = st.columns(3)
            with c1:
                st.session_state["manual_edu"][i]["degree"] = st.text_input(f"Degree/Major (Item {i+1})", value=edu["degree"], key=f"edu_deg_{i}")
            with c2:
                st.session_state["manual_edu"][i]["institution"] = st.text_input(f"Institution (Item {i+1})", value=edu["institution"], key=f"edu_inst_{i}")
            with c3:
                st.session_state["manual_edu"][i]["year"] = st.text_input(f"Year (Item {i+1})", value=edu["year"], key=f"edu_yr_{i}")
                
        st.divider()
        
        # Display Experience items
        st.markdown("### 💼 Experience History")
        st.write("Add work history below.")
        
        for i, exp in enumerate(st.session_state["manual_exp"]):
            st.markdown(f"**Experience Item #{i+1}**")
            c1, c2, c3 = st.columns(3)
            with c1:
                st.session_state["manual_exp"][i]["company"] = st.text_input(f"Company (Item {i+1})", value=exp["company"], key=f"exp_comp_{i}")
            with c2:
                st.session_state["manual_exp"][i]["role"] = st.text_input(f"Role/Title (Item {i+1})", value=exp["role"], key=f"exp_role_{i}")
            with c3:
                st.session_state["manual_exp"][i]["duration"] = st.text_input(f"Duration (Item {i+1})", value=exp["duration"], key=f"exp_dur_{i}")
                
        st.divider()
        
        submit_btn = st.form_submit_button("💾 Save Profile to Database", type="primary")

    # Add/Remove Education and Experience buttons (placed outside the form so they trigger reruns immediately)
    col_btn1, col_btn2, col_btn3, col_btn4 = st.columns(4)
    with col_btn1:
        if st.button("➕ Add Education Row"):
            st.session_state["manual_edu"].append({"degree": "", "institution": "", "year": ""})
            st.rerun()
    with col_btn2:
        if st.button("➖ Remove Education Row") and len(st.session_state["manual_edu"]) > 1:
            st.session_state["manual_edu"].pop()
            st.rerun()
    with col_btn3:
        if st.button("➕ Add Experience Row"):
            st.session_state["manual_exp"].append({"company": "", "role": "", "duration": ""})
            st.rerun()
    with col_btn4:
        if st.button("➖ Remove Experience Row") and len(st.session_state["manual_exp"]) > 1:
            st.session_state["manual_exp"].pop()
            st.rerun()

    # Form Submission Handler
    if submit_btn:
        if not name:
            st.error("Candidate Name is a required field.")
        else:
            # Parse comma-separated fields
            skills = [s.strip() for s in skills_str.split(",") if s.strip()]
            projects = [p.strip() for p in projects_str.split(",") if p.strip()]
            certifications = [c.strip() for c in certs_str.split(",") if c.strip()]
            
            # Clean up empty items from education and experience lists
            education = [edu for edu in st.session_state["manual_edu"] if edu["degree"] or edu["institution"]]
            experience = [exp for exp in st.session_state["manual_exp"] if exp["company"] or exp["role"]]
            
            candidate_dict = {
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
            
            # Save candidate
            candidate_id = database.save_candidate(candidate_dict, "Manually entered candidate profile.")
            st.success(f"🎉 Candidate profile for `{name}` created successfully with ID: #{candidate_id}!")
            
            # Clear state
            st.session_state["manual_edu"] = [{"degree": "", "institution": "", "year": ""}]
            st.session_state["manual_exp"] = [{"company": "", "role": "", "duration": ""}]
