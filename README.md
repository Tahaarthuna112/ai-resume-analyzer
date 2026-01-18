# AI Resume Analyzer (ATS‑Style Resume Matcher)

A **production‑grade AI Resume Analyzer** that evaluates resumes against job descriptions using **ATS‑style logic**, **role‑based weighted scoring**, and **actionable recommendations**.

This project goes beyond simple keyword matching and simulates how modern Applicant Tracking Systems (ATS) evaluate resumes for different roles.

---

## 🚀 Features

* 📄 Resume parsing (PDF)
* 🧠 Intelligent skill extraction
* 🎯 Role‑based weighted scoring
* 📊 Realistic ATS match score
* ✅ Strengths & ❌ critical gaps detection
* 🛠 Actionable resume improvement suggestions
* 🔁 Backend (FastAPI) + Frontend (Streamlit)

---

## 🧠 Supported Roles

| Role                | Description                         |
| ------------------- | ----------------------------------- |
| `python_full_stack` | Backend + frontend weighted scoring |
| `python_backend`    | Backend‑heavy ATS logic             |
| `ai_ml_engineer`    | ML / NLP‑focused scoring            |

Each role applies **different skill weights**, just like real recruiters do.

---

## 🏗 Tech Stack

### Backend

* **Python**
* **FastAPI**
* **Pydantic**
* **pdfplumber** (robust PDF parsing)

### Frontend

* **Streamlit**

### Core Logic

* Regex‑based skill extraction
* Role‑based scoring engine
* ATS‑style recommendations

---

## 📁 Project Structure

```
resume-ai-analyzer/
│
├── app/
│   ├── api/v1/routes/
│   │   └── resume.py
│   ├── schemas/
│   │   └── resume.py
│   ├── services/
│   │   ├── resume_parser.py
│   │   └── scorer.py
│   ├── utils/
│   │   └── skills.py
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## 🔌 Backend Usage (Swagger)

Start backend:

```bash
uvicorn app.main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

### Endpoint

```
POST /resume/analyze
```

### Parameters

* `resume` → PDF file
* `job_description` → text
* `role` → `python_full_stack | python_backend | ai_ml_engineer`

---

## 🧪 Sample API Response

```json
{
  "role": "python_full_stack",
  "match_score": 46.03,
  "matched_skills": ["python", "fastapi", "sql"],
  "missing_skills": ["docker", "aws", "react"],
  "strengths": ["python", "fastapi", "sql"],
  "critical_gaps": ["docker", "aws", "react"],
  "recommendations": [
    "Add hands-on experience or mention projects using 'docker' to improve ATS match."
  ]
}
```

---

## 🎨 Frontend Usage (Streamlit)

Start frontend:

```bash
streamlit run frontend/app.py
```

Frontend will:

* Upload resume
* Accept job description
* Select role
* Display score, strengths, gaps & recommendations

⚠️ **Since backend contract is stable, frontend will now work correctly without changes.**

---

## 🧠 How This Mimics Real ATS Systems

* Not all skills are equal (weighted scoring)
* Role‑specific evaluation
* Keyword presence matters
* Resume improvement suggestions are explicit

This mirrors how recruiters screen resumes at scale.

---

## 📈 Future Improvements

* DOCX resume support
* OCR for scanned PDFs
* Skill confidence levels
* Resume rewrite suggestions
* Authentication & history tracking

---

## 🎤 Interview Pitch

> “I built an ATS‑style resume analyzer using FastAPI and Python. It parses resumes, applies role‑based weighted scoring, and generates actionable feedback to improve job‑match probability.”

---

## 👤 Author

**Taha Karbalai**
Python | Backend | AI/ML

---

⭐ If you find this project useful, consider starring it on GitHub!
