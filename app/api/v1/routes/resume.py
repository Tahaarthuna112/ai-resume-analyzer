from fastapi import APIRouter, UploadFile, File, Query
from app.schemas.resume import ResumeAnalysisResponse
from app.services.resume_parser import extract_text_from_pdf
from app.utils.skills import extract_skills
from app.services.scorer import score_resume

router = APIRouter()


@router.post("/analyze", response_model=ResumeAnalysisResponse)
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = "",
    role: str = Query(
        default="python_full_stack",
        description="Role type: python_full_stack | python_backend | ai_ml_engineer"
    )
):
    # 1️⃣ Extract raw resume text
    resume_text = await extract_text_from_pdf(resume.file)

    # Safety fallback
    resume_text = resume_text or ""
    job_description = job_description or ""

    # 2️⃣ Extract skills
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(job_description))

    # 3️⃣ Weighted ATS-style scoring
    scoring_result = score_resume(
        resume_skills=resume_skills,
        jd_skills=jd_skills,
        role=role
    )

    # 4️⃣ Matched & missing (for transparency)
    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)

    return ResumeAnalysisResponse(
        role=scoring_result["role"],
        match_score=scoring_result["match_score"],
        matched_skills=matched,
        missing_skills=missing,
        strengths=scoring_result["strengths"],
        critical_gaps=scoring_result["critical_gaps"],
        recommendations=scoring_result["recommendations"],
    )
