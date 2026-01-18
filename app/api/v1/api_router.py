from fastapi import APIRouter
from app.api.v1.routes import resume, health

api_router = APIRouter()
api_router.include_router(resume.router, prefix="/resume", tags=["Resume"])
api_router.include_router(health.router, prefix="/health", tags=["Health"])
