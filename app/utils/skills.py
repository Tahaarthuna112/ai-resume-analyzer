import re

SKILL_ALIASES = {
    "python": ["python"],
    "fastapi": ["fastapi", "fast api"],
    "django": ["django"],
    "flask": ["flask"],
    "sql": ["sql", "mysql", "postgresql", "postgres"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs"],
    "docker": ["docker"],
    "git": ["git", "github"],
    "streamlit": ["streamlit"],
    "machine learning": ["machine learning", "ml"],
    "nlp": ["nlp", "natural language processing"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
    "system design": ["system design"],
    "microservices": ["microservices", "microservice"],
    "jwt": ["jwt"],
    "oauth": ["oauth", "authorization"],
}


def extract_skills(text: str):
    """
    Extract skills from resume text using robust regex-based matching.
    Handles multi-word skills, abbreviations, and noisy resume formatting.
    """

    # Normalize text
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)   # remove punctuation
    text = re.sub(r"\s+", " ", text)           # normalize spaces

    found_skills = set()

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            # word-boundary safe matching
            pattern = rf"\b{re.escape(alias)}\b"
            if re.search(pattern, text):
                found_skills.add(skill)
                break

    return sorted(found_skills)
