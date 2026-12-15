from datetime import date, timedelta
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.routers.auth import get_password_ready_user
from app.schemas.guidance_record import GuidanceRecordCreate, GuidanceRecordUpdate
from app.services import guidance_record_service, teacher_dashboard_service
from app.services.datetime_utils import today_jst

router = APIRouter(prefix="/api/teacher", tags=["教員ダッシュボード"])


def _require_teacher(user: User) -> User:
    if user.role != "teacher":
        raise HTTPException(status_code=403, detail="教員権限が必要です")
    return user


def _raise_service_error(exc: Exception):
    if isinstance(exc, LookupError):
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    if isinstance(exc, PermissionError):
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    if isinstance(exc, ValueError):
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    raise exc


@router.get("/classes/{class_id}/summary")
def get_class_summary(
    class_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        data = teacher_dashboard_service.get_teacher_class_summary(db, current_user.id, class_id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "担当クラスの概要を取得しました", "data": data}


@router.get("/dashboard")
def get_dashboard(
    class_id: int = Query(gt=0),
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        data = teacher_dashboard_service.get_teacher_dashboard(db, current_user.id, class_id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "クラスの就職活動状況を取得しました", "data": data}


@router.get("/classes/{class_id}/students")
def get_class_students(
    class_id: int,
    keyword: str | None = Query(default=None, max_length=100),
    activity_status: Literal["all", "active", "inactive", "follow_up"] = "all",
    sort_by: Literal["name", "application_count", "offered_count", "last_activity_at"] = "name",
    sort_order: Literal["asc", "desc"] = "asc",
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        items, total = teacher_dashboard_service.list_teacher_students(
            db, current_user.id, class_id, keyword, activity_status,
            sort_by, sort_order, offset, limit,
        )
    except LookupError as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "クラスの学生一覧を取得しました",
        "data": {"items": items, "total": total, "offset": offset, "limit": limit},
    }


@router.get("/classes/{class_id}/follow-ups")
def get_follow_up_students(
    class_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        rows = teacher_dashboard_service.list_follow_up_students(db, current_user.id, class_id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "要フォロー学生一覧を取得しました",
        "data": {"items": rows, "total": len(rows)},
    }


@router.get("/classes/{class_id}/schedule")
def get_class_schedule(
    class_id: int,
    date_from: date | None = Query(default=None, alias="from"),
    date_to: date | None = Query(default=None, alias="to"),
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    start_date = date_from or today_jst()
    end_date = date_to or (start_date + timedelta(days=6))
    try:
        rows = teacher_dashboard_service.list_teacher_schedule(
            db, current_user.id, class_id, start_date, end_date
        )
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "クラスの選考予定を取得しました", "data": rows}


@router.get("/students/{student_id}")
def get_student_detail(
    student_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        data = teacher_dashboard_service.get_teacher_student_detail(db, current_user.id, student_id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "学生詳細を取得しました", "data": data}


@router.get("/students/{student_id}/guidance-records")
def get_guidance_records(
    student_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        rows = guidance_record_service.list_teacher_guidance_records(db, current_user.id, student_id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "指導記録一覧を取得しました", "data": rows}


@router.post("/students/{student_id}/guidance-records", status_code=201)
def post_guidance_record(
    student_id: int,
    payload: GuidanceRecordCreate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        data = guidance_record_service.create_guidance_record(db, current_user.id, student_id, payload)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "指導記録を登録しました", "data": data}


@router.patch("/guidance-records/{record_id}")
def patch_guidance_record(
    record_id: int,
    payload: GuidanceRecordUpdate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_teacher(current_user)
    try:
        data = guidance_record_service.update_guidance_record(db, current_user.id, record_id, payload)
    except (LookupError, PermissionError, ValueError) as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "指導記録を更新しました", "data": data}
