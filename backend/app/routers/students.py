from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.routers.auth import get_password_ready_user
from app.services import student_service
from app.services.datetime_utils import today_jst

router = APIRouter(prefix="/api/students", tags=["学生"])


def _require_student(user: User) -> User:
    if user.role != "student":
        raise HTTPException(status_code=403, detail="学生権限が必要です")
    return user


@router.get("/me/schedule")
def get_my_schedule(
    date_from: date | None = Query(default=None, alias="from"),
    date_to: date | None = Query(default=None, alias="to"),
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    start_date = date_from or today_jst()
    end_date = date_to or (start_date + timedelta(days=6))
    try:
        rows = student_service.get_student_schedule(db, current_user.id, start_date, end_date)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"success": True, "message": "直近の選考予定を取得しました", "data": rows}


@router.get("/me/guidance-records")
def get_my_guidance_records(
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    rows = student_service.get_student_guidance_records(db, current_user.id)
    return {"success": True, "message": "指導記録を取得しました", "data": rows}
