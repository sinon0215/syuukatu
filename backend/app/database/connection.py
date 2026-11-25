
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# プロジェクトのルートディレクトリ
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

# .envファイルを読み込む
load_dotenv(os.path.join(BASE_DIR, ".env"))

# DB接続情報
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

# 必須設定の確認
if not all([DB_USER, DB_PASSWORD, DB_NAME]):
    raise ValueError("DB接続情報が.envに設定されていません")

# DB接続URL
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
)

# DBエンジン
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# DBセッション
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# ORMモデルの共通基盤
Base = declarative_base()
