"""FastAPI 애플리케이션 진입점."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import count

# Backend/app/main.py 기준으로 두 단계 위가 프로젝트 루트, 그 아래 Frontend 폴더를 서빙한다.
FRONTEND_DIR = Path(__file__).resolve().parent.parent.parent / "Frontend"

app = FastAPI(title="텍스트카운트웹")

app.include_router(count.router)

app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
