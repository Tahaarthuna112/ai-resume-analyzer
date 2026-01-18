from fastapi import FastAPI
from app.api.v1.api_router import api_router

app = FastAPI(title="AI Resume Analyzer")

app.include_router(api_router)
