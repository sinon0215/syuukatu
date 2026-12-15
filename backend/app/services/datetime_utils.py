from datetime import date, datetime
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")


def today_jst() -> date:
    return datetime.now(JST).date()


def to_db_datetime(value: datetime | None) -> datetime | None:
    """MariaDB DATETIME向けにJSTの壁時計時刻へ変換し、tzinfoを外す。"""
    if value is None:
        return None
    if value.tzinfo is not None:
        return value.astimezone(JST).replace(tzinfo=None)
    return value


def to_api_datetime(value: datetime | str | None) -> datetime | None:
    """DB日時をJSTとしてAPIへ返す。文字列はISO 8601として解釈する。"""
    if value is None:
        return None
    if isinstance(value, str):
        value = datetime.fromisoformat(value)
    if value.tzinfo is None:
        return value.replace(tzinfo=JST)
    return value.astimezone(JST)
