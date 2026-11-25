
from sqlalchemy import text

from app.database.connection import engine


def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("DB接続成功:", result.fetchone())

    except Exception as error:
        print("DB接続失敗:", error)


if __name__ == "__main__":
    test_connection()
