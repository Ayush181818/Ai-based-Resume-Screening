# 🧠 AI-Based Resume Screening System

An NLP-powered web application that automatically screens candidate resumes against a
Job Description (JD). It computes a **match score** using text similarity and
**skill-gap analysis**, then returns a clear **Shortlisted / Rejected** verdict —
helping recruiters (or applicants testing their own resume) instantly see how well a
resume aligns with a role.

---

## 📌 Problem Statement

Recruiters manually screening hundreds of resumes against a JD is slow, inconsistent,
and prone to human bias. This project automates the first-pass screening step using
Natural Language Processing, so only resumes that genuinely match the role's
requirements move forward.

---

## ✨ Features

- 📋 Accepts Job Description as **pasted text** or an uploaded **PDF / DOCX / TXT** file
- 📄 Accepts candidate resume as **PDF / DOCX / TXT**
- 🔍 **TF-IDF + Cosine Similarity** for contextual/semantic text matching
- 🧩 **Skill-gap analysis** against a curated taxonomy of 70+ technical & soft skills
- 📊 Weighted **final match score**, combining text similarity and skill overlap
- ⚙️ Configurable **shortlisting threshold** and scoring weights (via sidebar)
- ✅ / ❌ Instant **Shortlisted / Rejected** verdict
- 🎨 Clean, responsive Streamlit UI with matched/missing/extra skill tags

---

## 🏗️ How It Works (Architecture)

```
                ┌─────────────────────┐        ┌─────────────────────┐
                │   Job Description   │        │       Resume        │
                │ (text / PDF / DOCX) │        │ (PDF / DOCX / TXT)  │
                └──────────┬──────────┘        └──────────┬──────────┘
                           │                               │
                           ▼                               ▼
                   ┌───────────────────────────────────────────┐
                   │        Text Extraction & Cleaning          │
                   │   (PyPDF2 / python-docx, regex cleanup)    │
                   └──────────────────────┬──────────────────────┘
                                          │
                       ┌──────────────────┴──────────────────┐
                       ▼                                     ▼
          ┌─────────────────────────┐          ┌───────────────────────────┐
          │   TF-IDF Vectorization  │          │   Skill Taxonomy Matching │
          │  + Cosine Similarity    │          │  (curated skill keyword   │
          │                         │          │   list, regex matching)   │
          └────────────┬────────────┘          └─────────────┬─────────────┘
                       │                                     │
                       └──────────────────┬──────────────────┘
                                          ▼
                         ┌───────────────────────────────┐
                         │  Weighted Final Match Score    │
                         │  (score >= threshold?)         │
                         └───────────────┬─────────────────┘
                                         ▼
                         ┌───────────────────────────────┐
                         │   Verdict: Shortlisted / Rejected  │
                         └───────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Layer               | Technology                                  |
|---------------------|----------------------------------------------|
| Frontend / UI        | Streamlit                                   |
| NLP / ML             | scikit-learn (TF-IDF Vectorizer, Cosine Similarity) |
| File Parsing         | PyPDF2 (PDF), python-docx (DOCX)            |
| Language             | Python 3.9+                                 |

> The matching engine is intentionally built on TF-IDF + cosine similarity rather than
> a heavy transformer model, keeping the app lightweight, fast, and dependency-free of
> GPU/internet requirements — while still being fully NLP/ML-based. It can be swapped
> for sentence-transformer embeddings (e.g. `all-MiniLM-L6-v2`) for even richer
> semantic matching if desired (see **Future Scope**).

---

## 📂 Project Structure

```
resume-screening-ai/
├── app.py                  # Streamlit front-end (UI)
├── resume_screener.py       # Core NLP engine (extraction, scoring, matching)
├── requirements.txt          # Python dependencies
├── sample_data/
│   ├── sample_jd.txt         # Example job description
│   └── sample_resume.txt     # Example resume
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone / download the project
```bash
cd resume-screening-ai
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

### 4. Try it out
Use the files in `sample_data/` to test the app immediately:
- Paste or upload `sample_data/sample_jd.txt` as the Job Description
- Upload `sample_data/sample_resume.txt` as the Resume

---

## 📈 Scoring Logic

```
final_score = (text_similarity × similarity_weight) + (skill_overlap × skill_weight)

verdict = "Shortlisted" if final_score >= threshold else "Rejected"
```

- **text_similarity** — Cosine similarity between TF-IDF vectors of the JD and resume (0–100%)
- **skill_overlap** — % of JD-required skills found in the resume (0–100%)
- Both **weights** and the **threshold** are adjustable in the UI sidebar, so the tool
  can be tuned per role (e.g. a highly technical role might weight skill overlap higher).

---

## 🔮 Future Scope

- Replace TF-IDF with sentence-embedding models (e.g. Sentence-BERT) for deeper semantic matching
- Add support for batch screening (upload multiple resumes against one JD, ranked output)
- Add named-entity recognition (spaCy) to extract candidate name, experience (years), and education level
- Export screening reports as PDF/CSV
- Add authentication and a recruiter dashboard with applicant tracking

---

## 📝 How to Describe This Project on Your Resume

> **AI-Based Resume Screening System** — Built an NLP-powered Streamlit application
> that parses resumes (PDF/DOCX) and job descriptions, computes a weighted match score
> using TF-IDF cosine similarity and skill-gap analysis across a 70+ skill taxonomy,
> and automatically classifies candidates as Shortlisted or Rejected based on a
> configurable threshold.

---

## 📄 License

This project is open-source and free to use for learning and portfolio purposes.
