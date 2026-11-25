
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title="jsmsystem API",
    description="就職活動管理システム API",
    version="1.0.0",
)

# プロジェクトのルートディレクトリ
BASE_DIR = Path(__file__).resolve().parents[2]

# フロントエンドのディレクトリ
FRONTEND_DIR = BASE_DIR / "frontend"

# CSS・JavaScript・画像の配信
app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css"),
    name="css",
)

app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js"),
    name="js",
)

app.mount(
    "/images",
    StaticFiles(directory=FRONTEND_DIR / "images"),
    name="images",
)


# トップページ
@app.get("/", include_in_schema=False)
def root():
    return FileResponse(FRONTEND_DIR / "pages" / "index.html")


# API稼働確認
@app.get("/api/health")
def health_check():
    return {
        "success": True,
        "message": "API is running",
        "data": {
            "status": "healthy"
        }
    }
