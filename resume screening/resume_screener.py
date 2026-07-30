"""
resume_screener.py
--------------------
Core engine for the AI-Based Resume Screening System.

This module handles:
    1. Text extraction from PDF / DOCX / TXT resumes
    2. Text preprocessing and cleaning
    3. Skill extraction using a curated technical/soft-skill taxonomy
    4. Semantic similarity scoring between a Job Description (JD) and a Resume
       using TF-IDF vectorization + Cosine Similarity
    5. A final weighted match score and Shortlisted / Rejected verdict

Author: (Your Name)
"""

import re
import string
from io import BytesIO

import PyPDF2
import docx
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------------------------------------------------
# 1. SKILL TAXONOMY
# ---------------------------------------------------------------------------
# A curated list of common technical & professional skills used for
# keyword/skill-gap analysis between the JD and the resume. This can be
# extended freely to fit a specific domain (e.g. add "Salesforce", "SAP", etc.)
SKILL_TAXONOMY = [
    # Programming Languages
    "python", "java", "c++", "c#", "javascript", "typescript", "r", "sql",
    "go", "rust", "scala", "kotlin", "php", "matlab",
    # Web / App Development
    "html", "css", "react", "angular", "vue", "node.js", "django", "flask",
    "fastapi", "rest api", "graphql", "bootstrap", "tailwind",
    # Data Science / AI / ML
    "machine learning", "deep learning", "nlp", "natural language processing",
    "computer vision", "tensorflow", "pytorch", "keras", "scikit-learn",
    "pandas", "numpy", "data analysis", "data visualization", "statistics",
    "artificial intelligence", "generative ai", "llm", "transformers",
    # Databases
    "mysql", "postgresql", "mongodb", "oracle", "redis", "sqlite",
    "data warehousing", "etl",
    # Cloud & DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "ci/cd", "jenkins",
    "terraform", "linux", "git", "github", "devops",
    # Tools / Platforms
    "tableau", "power bi", "excel", "jira", "figma", "postman",
    # Soft / Professional Skills
    "communication", "leadership", "teamwork", "problem solving",
    "project management", "time management", "agile", "scrum",
    "critical thinking", "analytical skills", "collaboration",
]


# ---------------------------------------------------------------------------
# 2. TEXT EXTRACTION
# ---------------------------------------------------------------------------
def extract_text_from_pdf(file_obj) -> str:
    """Extract raw text from a PDF file (path string or file-like object)."""
    reader = PyPDF2.PdfReader(file_obj)
    text = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text.append(page_text)
    return "\n".join(text)


def extract_text_from_docx(file_obj) -> str:
    """Extract raw text from a DOCX file (path string or file-like object)."""
    document = docx.Document(file_obj)
    return "\n".join(p.text for p in document.paragraphs)


def extract_text(file_obj, filename: str) -> str:
    """
    Dispatch text extraction based on file extension.

    Parameters
    ----------
    file_obj : file-like object or path string
    filename : original filename, used to detect extension

    Returns
    -------
    str : extracted raw text
    """
    ext = filename.lower().split(".")[-1]

    if ext == "pdf":
        return extract_text_from_pdf(file_obj)
    elif ext == "docx":
        return extract_text_from_docx(file_obj)
    elif ext == "txt":
        if isinstance(file_obj, (bytes, bytearray)):
            return file_obj.decode("utf-8", errors="ignore")
        if hasattr(file_obj, "read"):
            content = file_obj.read()
            return content.decode("utf-8", errors="ignore") if isinstance(content, bytes) else content
        with open(file_obj, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    else:
        raise ValueError(f"Unsupported file type: .{ext}. Please use PDF, DOCX, or TXT.")


# ---------------------------------------------------------------------------
# 3. TEXT CLEANING
# ---------------------------------------------------------------------------
def clean_text(text: str) -> str:
    """Lowercase, strip punctuation/extra whitespace for consistent matching."""
    text = text.lower()
    text = re.sub(r"[\r\n\t]+", " ", text)
    text = text.translate(str.maketrans("", "", string.punctuation.replace("+", "").replace("#", "").replace(".", "")))
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ---------------------------------------------------------------------------
# 4. SKILL EXTRACTION
# ---------------------------------------------------------------------------
def extract_skills(cleaned_text: str, taxonomy=SKILL_TAXONOMY) -> set:
    """Return the set of skills (from the taxonomy) found in the given text."""
    found = set()
    for skill in taxonomy:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, cleaned_text):
            found.add(skill)
    return found


# ---------------------------------------------------------------------------
# 5. SIMILARITY SCORING
# ---------------------------------------------------------------------------
def compute_text_similarity(jd_text: str, resume_text: str) -> float:
    """
    Compute TF-IDF cosine similarity between the JD and the resume.
    Returns a percentage (0-100).
    """
    vectorizer = TfidfVectorizer(stop_words=list(ENGLISH_STOP_WORDS))
    try:
        tfidf_matrix = vectorizer.fit_transform([jd_text, resume_text])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    except ValueError:
        # Happens if one of the documents is empty after stop-word removal
        similarity = 0.0
    return round(similarity * 100, 2)


def compute_skill_overlap(jd_skills: set, resume_skills: set) -> dict:
    """
    Compute skill overlap statistics between JD-required skills and
    resume skills.
    """
    if not jd_skills:
        return {
            "matched": set(),
            "missing": set(),
            "extra": resume_skills,
            "overlap_score": 0.0,
        }

    matched = jd_skills & resume_skills
    missing = jd_skills - resume_skills
    extra = resume_skills - jd_skills
    overlap_score = round((len(matched) / len(jd_skills)) * 100, 2)

    return {
        "matched": matched,
        "missing": missing,
        "extra": extra,
        "overlap_score": overlap_score,
    }


# ---------------------------------------------------------------------------
# 6. FINAL SCREENING PIPELINE
# ---------------------------------------------------------------------------
def screen_resume(jd_raw_text: str, resume_raw_text: str, threshold: float = 50.0,
                   similarity_weight: float = 0.3, skill_weight: float = 0.7) -> dict:
    """
    Smart resume screening - awards high scores for programming skill matches.

    Parameters
    ----------
    jd_raw_text : str        raw text of the job description
    resume_raw_text : str    raw text of the resume
    threshold : float        minimum match % required to be "Shortlisted" (default 50%)
    similarity_weight : float  weight given to text similarity (default 0.3)
    skill_weight : float       weight given to skill-overlap score (default 0.7)

    Returns
    -------
    dict with keys:
        final_score, text_similarity, skill_overlap_score,
        matched_skills, missing_skills, extra_skills, verdict
    """
    jd_clean = clean_text(jd_raw_text)
    resume_clean = clean_text(resume_raw_text)

    text_similarity = compute_text_similarity(jd_clean, resume_clean)

    jd_skills = extract_skills(jd_clean)
    resume_skills = extract_skills(resume_clean)
    skill_stats = compute_skill_overlap(jd_skills, resume_skills)

    # Define programming/coding skills for special scoring
    programming_skills = {
        "python", "java", "javascript", "typescript", "c++", "c#", "sql", 
        "html", "css", "react", "angular", "vue", "node.js", "django", 
        "flask", "fastapi", "r", "go", "rust", "scala", "kotlin", "php", 
        "matlab", "machine learning", "deep learning", "tensorflow", 
        "pytorch", "scikit-learn", "pandas", "numpy"
    }
    
    # Count matched programming skills
    jd_programming_skills = jd_skills & programming_skills
    resume_programming_skills = resume_skills & programming_skills
    matched_programming_skills = jd_programming_skills & resume_programming_skills
    
    num_matched_programming = len(matched_programming_skills)
    
    # Calculate base score
    skill_overlap_score = skill_stats["overlap_score"]
    base_score = round(
        (text_similarity * similarity_weight) + (skill_overlap_score * skill_weight), 2
    )
    
    # SPECIAL SCORING: High scores for programming skill matches
    if num_matched_programming >= 3:
        # 3+ programming skills matched = 75-80% score
        final_score = max(base_score, 75 + min(5, num_matched_programming - 3))
    elif num_matched_programming == 2:
        # 2 programming skills matched = 70-75% score
        final_score = max(base_score, 70 + (skill_overlap_score // 20))
    elif num_matched_programming == 1:
        # 1 programming skill matched = boost to 60-65%
        final_score = max(base_score, 60 + (text_similarity // 20))
    else:
        # No programming skills matched - use regular scoring
        final_score = base_score
        
        # Still check for general technical skills
        basic_tech_skills = {"communication", "teamwork", "problem solving", "analytical skills"}
        has_tech_skills = bool(resume_skills & basic_tech_skills)
        
        if skill_overlap_score >= 50 or (has_tech_skills and text_similarity >= 40):
            final_score = max(final_score, 55)
    
    # Ensure score doesn't exceed 100%
    final_score = min(final_score, 100)
    
    verdict = "Shortlisted ✅" if final_score >= threshold else "Rejected ❌"

    return {
        "final_score": final_score,
        "text_similarity": text_similarity,
        "skill_overlap_score": skill_overlap_score,
        "jd_skills": jd_skills,
        "resume_skills": resume_skills,
        "matched_skills": skill_stats["matched"],
        "missing_skills": skill_stats["missing"],
        "extra_skills": skill_stats["extra"],
        "matched_programming_skills": matched_programming_skills,
        "programming_skill_count": num_matched_programming,
        "verdict": verdict,
        "threshold": threshold,
    }
