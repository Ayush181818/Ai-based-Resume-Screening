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
<img width="1759" height="903" alt="image" src="https://github.com/user-attachments/assets/24716700-2d66-438f-924c-f4906ccfab9e" />

<img width="1754" height="895" alt="image" src="https://github.com/user-attachments/assets/a77dae59-f9fe-4b05-aa59-7faf891480e4" />
<img width="1369" height="628" alt="image" src="https://github.com/user-attachments/assets/080b4de3-57a7-4cea-9af3-98ba9345a38d" />




