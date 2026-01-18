from pydantic import BaseModel
from typing import List


class ResumeAnalysisResponse(BaseModel):
    role: str
    match_score: float

    matched_skills: List[str]
    missing_skills: List[str]

    strengths: List[str]
    critical_gaps: List[str]
    recommendations: List[str]
