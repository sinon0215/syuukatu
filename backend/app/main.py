from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

import app.models  # ORMモデルをすべて登録する
from app.routers import (
    auth,
    admin_users,
    classes,
    companies,
    applications,
    students,
    teacher_dashboard,
)

app = FastAPI(
    title="jsmsystem API",
    description="就職活動管理システム API",
    version="1.0.0",
)

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"

app.mount("/css", StaticFiles(directory=FRONTEND_DIR / "css"), name="css")
app.mount("/js", StaticFiles(directory=FRONTEND_DIR / "js"), name="js")
app.mount("/images", StaticFiles(directory=FRONTEND_DIR / "images"), name="images")

app.include_router(auth.router)
app.include_router(admin_users.router)
app.include_router(classes.admin_router)
app.include_router(classes.teacher_router)
app.include_router(companies.router)
app.include_router(applications.router)
app.include_router(applications.events_router)
app.include_router(applications.memos_router)
app.include_router(students.router)
app.include_router(teacher_dashboard.router)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    if isinstance(exc.detail, str):
        message = exc.detail
        data = None
    else:
        message = "リクエストを処理できませんでした"
        data = exc.detail
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={"success": False, "message": message, "data": data},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "入力内容が正しくありません",
            "data": exc.errors(),
        },
    )


@app.get("/", include_in_schema=False)
def root():
    return FileResponse(FRONTEND_DIR / "pages" / "index.html")



@app.get("/teacher/class-select", include_in_schema=False)
def teacher_class_select_page():
    return FileResponse(FRONTEND_DIR / "pages" / "teacher-class-select.html")


@app.get("/teacher/dashboard", include_in_schema=False)
def teacher_dashboard_page():
    return FileResponse(FRONTEND_DIR / "pages" / "teacher-dashboard.html")

@app.get("/api/health")
def health_check():
    return {"success": True, "message": "API is running", "data": {"status": "healthy"}}
