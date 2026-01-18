from typing import Dict, List, Set

# Role-based skill weights
ROLE_SKILL_WEIGHTS: Dict[str, Dict[str, float]] = {
    "python_full_stack": {
        "python": 3,
        "fastapi": 3,
        "django": 2.5,
        "flask": 2,
        "javascript": 2.5,
        "react": 2.5,
        "sql": 2,
        "git": 1.5,
        "docker": 2,
        "jwt": 1.5,
        "oauth": 1,
        "system design": 1.5,
        "microservices": 1.5,
        "aws": 1.5,
        "azure": 1,
        "gcp": 1,
        "machine learning": 0.5,
        "nlp": 0.5,
        "streamlit": 0.5,
    },

    "python_backend": {
        "python": 3,
        "fastapi": 3,
        "django": 3,
        "flask": 2,
        "sql": 2,
        "git": 1.5,
        "docker": 2,
        "jwt": 2,
        "oauth": 1.5,
        "system design": 2,
        "microservices": 2,
        "aws": 2,
        "azure": 1,
        "gcp": 1,
    },

    "ai_ml_engineer": {
        "python": 3,
        "machine learning": 3,
        "nlp": 2.5,
        "tensorflow": 2,
        "pytorch": 2,
        "sql": 1,
        "git": 1.5,
        "streamlit": 1,
        "docker": 1,
    },
}


def score_resume(
    resume_skills: Set[str],
    jd_skills: Set[str],
    role: str = "python_full_stack"
) -> Dict:
    """
    Calculate weighted ATS-style resume score.
    """

    role_weights = ROLE_SKILL_WEIGHTS.get(role, {})
    total_weight = 0.0
    matched_weight = 0.0

    strengths: List[str] = []
    critical_gaps: List[str] = []
    recommendations: List[str] = []

    for skill in jd_skills:
        weight = role_weights.get(skill, 1)
        total_weight += weight

        if skill in resume_skills:
            matched_weight += weight
            strengths.append(skill)
        else:
            critical_gaps.append(skill)

    score = round((matched_weight / total_weight) * 100, 2) if total_weight else 0.0

    # ATS-style recommendations
    for skill in critical_gaps:
        if role_weights.get(skill, 0) >= 2:
            recommendations.append(
                f"Add hands-on experience or mention projects using '{skill}' to improve ATS match."
            )
        else:
            recommendations.append(
                f"Consider mentioning basic familiarity with '{skill}'."
            )

    return {
        "role": role,
        "match_score": score,
        "strengths": sorted(strengths),
        "critical_gaps": sorted(critical_gaps),
        "recommendations": recommendations[:5],  # limit noise
    }
