from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.routers import auth, admin_users, classes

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


@app.get("/", include_in_schema=False)
def root():
    return FileResponse(FRONTEND_DIR / "pages" / "index.html")


@app.get("/api/health")
def health_check():
    return {"success": True, "message": "API is running", "data": {"status": "healthy"}}
