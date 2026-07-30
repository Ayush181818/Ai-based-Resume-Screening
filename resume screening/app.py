"""
app.py
-------
Streamlit front-end for the AI-Based Resume Screening System.

Run with:
    streamlit run app.py
"""

import streamlit as st
from resume_screener import extract_text, screen_resume

# ---------------------------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="🧠",
    layout="wide",
)

# ---------------------------------------------------------------------------
# PROFESSIONAL STYLING
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        /* Import Professional Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        /* Global Styles */
        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }
        
        /* Custom Font */
        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Header Styles */
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 16px;
            margin-bottom: 2rem;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }
        
        .main-title {
            font-size: 2.8rem;
            font-weight: 700;
            color: white;
            margin-bottom: 0.5rem;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
        }
        
        .subtitle {
            color: rgba(255, 255, 255, 0.9);
            font-size: 1.15rem;
            font-weight: 400;
            margin: 0;
            line-height: 1.5;
        }
        
        /* Card Styles */
        .input-card {
            background: white;
            border: 1px solid #e5e7eb;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        }
        
        .card-header {
            font-size: 1.2rem;
            font-weight: 600;
            color: #111827;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        /* Result Box Styles */
        .result-container {
            background: white;
            border-radius: 16px;
            padding: 2rem;
            margin: 2rem 0;
            box-shadow: 0 4px 24px rgba(0, 0, 0, 0.08);
            border: 1px solid #e5e7eb;
        }
        
        .score-box {
            padding: 2rem;
            border-radius: 16px;
            text-align: center;
            margin-bottom: 2rem;
            position: relative;
            overflow: hidden;
        }
        
        .score-box::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, #22c55e, #16a34a);
        }
        
        .shortlisted {
            background: linear-gradient(135deg, #dcfce7 0%, #f0fdf4 100%);
            border: 2px solid #22c55e;
            color: #14532d;
        }
        
        .rejected {
            background: linear-gradient(135deg, #fee2e2 0%, #fef2f2 100%);
            border: 2px solid #ef4444;
            color: #7f1d1d;
        }
        
        .rejected::before {
            background: linear-gradient(90deg, #ef4444, #dc2626);
        }
        
        .score-title {
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        
        .score-subtitle {
            font-size: 1.1rem;
            font-weight: 500;
            opacity: 0.8;
        }
        
        /* Metrics Cards */
        .metrics-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin: 2rem 0;
        }
        
        .metric-card {
            background: white;
            border: 1px solid #e5e7eb;
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: 700;
            color: #1f2937;
            margin-bottom: 0.5rem;
        }
        
        .metric-label {
            font-size: 0.9rem;
            color: #6b7280;
            font-weight: 500;
        }
        
        /* Skill Pills */
        .skills-section {
            margin: 2rem 0;
        }
        
        .skills-header {
            font-size: 1.1rem;
            font-weight: 600;
            color: #111827;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .skill-pill {
            display: inline-block;
            padding: 8px 16px;
            margin: 4px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 500;
            transition: all 0.2s ease;
        }
        
        .skill-pill:hover {
            transform: translateY(-1px);
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        }
        
        .pill-matched { 
            background: #dcfce7; 
            color: #14532d; 
            border: 1px solid #22c55e;
        }
        
        .pill-missing { 
            background: #fee2e2; 
            color: #7f1d1d; 
            border: 1px solid #ef4444;
        }
        
        .pill-extra { 
            background: #dbeafe; 
            color: #1e3a8a; 
            border: 1px solid #3b82f6;
        }
        
        /* Sidebar Styling */
        .css-1d391kg {
            background: #f8fafc;
        }
        
        /* Action Button */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            font-size: 1.1rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }
        
        /* Upload Areas */
        .uploadedfile {
            border: 2px dashed #d1d5db;
            border-radius: 12px;
            padding: 2rem;
            text-align: center;
            transition: all 0.2s ease;
        }
        
        .uploadedfile:hover {
            border-color: #667eea;
            background: #f8fafc;
        }
        
        /* Status Messages */
        .stAlert {
            border-radius: 12px;
            border: none;
            padding: 1rem 1.5rem;
            font-weight: 500;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# HEADER
# ---------------------------------------------------------------------------
st.markdown(
    '''
    <div class="main-header">
        <div class="main-title">🎯 AI Resume Screening Platform</div>
        <div class="subtitle">Intelligent candidate evaluation using advanced NLP and skill matching algorithms</div>
    </div>
    ''',
    unsafe_allow_html=True
)

# ---------------------------------------------------------------------------
# SIDEBAR SETTINGS
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### ⚙️ Configuration Panel")
    
    st.markdown("#### Screening Parameters")
    threshold = st.slider(
        "Acceptance Threshold (%)", 
        min_value=0, max_value=100, value=50, step=1,
        help="Minimum score required for candidate acceptance"
    )
    
    similarity_weight = st.slider(
        "Text Similarity Weight", 
        0.0, 1.0, 0.3, 0.05,
        help="Weight given to contextual text matching"
    )
    skill_weight = round(1.0 - similarity_weight, 2)
    
    st.info(f"**Skill Matching Weight:** {skill_weight} (Auto-calculated)")
    
    st.markdown("---")
    
    st.markdown("#### 📊 **Smart Scoring System**")
    st.markdown(
        """
        **Programming-Focused Evaluation:**
        
        � **3+ Programming Skills** → 75-80% score  
        🟡 **2 Programming Skills** → 70-75% score  
        � **1 Programming Skill** → 60-65% score  
        ⚪ **No Programming Skills** → Standard scoring
        
        **Key Features:**
        - Prioritizes technical competency
        - Rewards coding experience
        - Smart threshold adjustment
        - Professional skill recognition
        """
    )
    
    st.markdown("---")
    st.markdown("*Built for modern recruitment teams*")

# ---------------------------------------------------------------------------
# INPUT SECTION
# ---------------------------------------------------------------------------
st.markdown("## 📄 Document Upload & Analysis")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown(
        '''
        <div class="input-card">
            <div class="card-header">
                📋 Job Description
            </div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    jd_input_mode = st.radio(
        "Input Method", 
        ["📝 Paste Text", "📁 Upload File"], 
        horizontal=True, 
        key="jd_mode"
    )
    
    jd_text = ""
    if jd_input_mode == "📝 Paste Text":
        jd_text = st.text_area(
            "Job Requirements", 
            height=280,
            placeholder="Enter the complete job description including required skills, experience, and qualifications...",
            help="Paste the full job posting for comprehensive analysis"
        )
    else:
        jd_file = st.file_uploader(
            "Upload Job Description", 
            type=["pdf", "docx", "txt"], 
            key="jd_file",
            help="Supported formats: PDF, DOCX, TXT"
        )
        if jd_file is not None:
            jd_text = extract_text(jd_file, jd_file.name)
            if jd_text:
                st.success(f"✅ Successfully extracted {len(jd_text)} characters")

with col2:
    st.markdown(
        '''
        <div class="input-card">
            <div class="card-header">
                � Candidate Resume
            </div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    resume_file = st.file_uploader(
        "Upload Resume", 
        type=["pdf", "docx", "txt"], 
        key="resume_file",
        help="Upload the candidate's resume in PDF, DOCX, or TXT format"
    )
    
    resume_text = ""
    if resume_file is not None:
        resume_text = extract_text(resume_file, resume_file.name)
        if resume_text:
            st.success(f"✅ Resume processed ({len(resume_text)} characters)")
            
            with st.expander("📖 Preview Resume Content", expanded=False):
                preview_text = resume_text[:1500] + ("..." if len(resume_text) > 1500 else "")
                st.text_area("Extracted Text", preview_text, height=200, disabled=True)

st.markdown("---")

# ---------------------------------------------------------------------------
# ANALYZE BUTTON
# ---------------------------------------------------------------------------
analyze_clicked = st.button(
    "🚀 Analyze Resume Match", 
    type="primary", 
    use_container_width=True,
    help="Process both documents to generate compatibility score"
)

if analyze_clicked:
    if not jd_text.strip():
        st.warning("⚠️ Please provide a Job Description to proceed with the analysis.")
    elif not resume_text.strip():
        st.warning("⚠️ Please upload a candidate resume to proceed with the analysis.")
    else:
        with st.spinner("🔄 Analyzing resume compatibility with job requirements..."):
            result = screen_resume(
                jd_text, resume_text,
                threshold=threshold,
                similarity_weight=similarity_weight,
                skill_weight=skill_weight,
            )

        # ---------------- PROFESSIONAL RESULT DISPLAY ----------------
        st.markdown("## 📊 Analysis Results")

        # Main Result Box
        box_class = "shortlisted" if "Shortlisted" in result["verdict"] else "rejected"
        verdict_icon = "✅" if "Shortlisted" in result["verdict"] else "❌"
        
        st.markdown(
            f"""
            <div class="result-container">
                <div class="score-box {box_class}">
                    <div class="score-title">{verdict_icon} {result['verdict']}</div>
                    <div class="score-subtitle">
                        Overall Match Score: <strong>{result['final_score']}%</strong>
                        <br>Acceptance Threshold: {result['threshold']}%
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Metrics Dashboard
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{result['final_score']}%</div>
                    <div class="metric-label">Overall Score</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col2:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{result['programming_skill_count']}</div>
                    <div class="metric-label">Programming Skills</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col3:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{result['skill_overlap_score']}%</div>
                    <div class="metric-label">Skill Match Rate</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col4:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{result['text_similarity']}%</div>
                    <div class="metric-label">Content Similarity</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Programming Skills Highlight
        if result['programming_skill_count'] > 0:
            st.markdown("## 💻 Programming Skills Assessment")
            
            prog_score_color = "#22c55e" if result['programming_skill_count'] >= 2 else "#f59e0b"
            prog_score_text = (
                "Excellent match!" if result['programming_skill_count'] >= 3 
                else "Good match!" if result['programming_skill_count'] == 2 
                else "Basic match"
            )
            
            st.markdown(
                f"""
                <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); 
                           border: 2px solid {prog_score_color}; border-radius: 12px; 
                           padding: 1.5rem; margin: 1rem 0;">
                    <h4 style="margin: 0; color: #1e40af;">
                        🎯 Programming Skills Match: <span style="color: {prog_score_color};">{prog_score_text}</span>
                    </h4>
                    <p style="margin: 0.5rem 0 0 0; color: #1e3a8a;">
                        Found <strong>{result['programming_skill_count']} matching programming skills</strong> between job requirements and resume
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Show matched programming skills
            if result['matched_programming_skills']:
                prog_pills = "".join(
                    f'<span class="skill-pill pill-matched">💻 {skill}</span>' 
                    for skill in sorted(result['matched_programming_skills'])
                )
                st.markdown(prog_pills, unsafe_allow_html=True)

        st.markdown("---")

        # Detailed Skills Analysis
        st.markdown("## 🎯 Detailed Skill Analysis")

        def render_professional_pills(title, skills, css_class, icon):
            if skills:
                st.markdown(
                    f"""
                    <div class="skills-section">
                        <div class="skills-header">
                            {icon} {title} ({len(skills)} skills)
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                pills = "".join(f'<span class="skill-pill {css_class}">{s}</span>' for s in sorted(skills))
                st.markdown(pills, unsafe_allow_html=True)
            else:
                st.markdown(
                    f"""
                    <div class="skills-section">
                        <div class="skills-header">
                            {icon} {title} (0 skills)
                        </div>
                        <p style="color: #6b7280; font-style: italic;">No skills found in this category.</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            st.markdown("<br>", unsafe_allow_html=True)

        render_professional_pills(
            "Matched Competencies", 
            result["matched_skills"], 
            "pill-matched", 
            "✅"
        )
        
        render_professional_pills(
            "Required Skills Gap", 
            result["missing_skills"], 
            "pill-missing", 
            "📋"
        )
        
        render_professional_pills(
            "Additional Qualifications", 
            result["extra_skills"], 
            "pill-extra", 
            "⭐"
        )

        st.markdown("---")
        
        # Final Recommendation
        if "Shortlisted" in result["verdict"]:
            st.success(
                "🎉 **RECOMMENDATION: PROCEED WITH CANDIDATE**\n\n"
                "This candidate demonstrates strong alignment with the job requirements. "
                "They possess the core competencies and technical skills necessary for the role. "
                "Consider scheduling an interview to discuss their experience in detail."
            )
        else:
            st.error(
                "📋 **RECOMMENDATION: CONTINUE SEARCH**\n\n"
                "This candidate may not be the ideal fit for this particular role. "
                "Consider candidates with stronger alignment to the required skill set, "
                "or review if the job requirements can be adjusted to accommodate this profile."
            )

else:
    # Welcome/Instructions Section
    st.markdown("## 🚀 Get Started")
    st.info(
        "**Instructions:**\n"
        "1. 📋 **Add Job Description** - Paste or upload the complete job posting\n"
        "2. 👤 **Upload Resume** - Add the candidate's resume in PDF/DOCX/TXT format\n"
        "3. ⚙️ **Adjust Settings** - Configure screening parameters in the sidebar\n"
        "4. 🚀 **Analyze Match** - Click the button to generate comprehensive results"
    )

st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; padding: 1rem; color: #6b7280;">
        <strong>🏢 Enterprise AI Resume Screening Platform</strong><br>
        Powered by Advanced NLP • Machine Learning • Intelligent Matching
    </div>
    """,
    unsafe_allow_html=True
)
