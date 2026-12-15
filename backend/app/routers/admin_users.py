from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.routers.auth import get_admin_user
from app.schemas.admin_user import AdminUserCreate, AdminUserResponse, AdminUserStatusUpdate, AdminUserUpdate
from app.schemas.school_class import SchoolClassResponse
from app.services import admin_user_service
from app.models.school_class import SchoolClass

router = APIRouter(prefix="/api/admin", tags=["管理者"])


@router.get("/users")
def get_users(
    keyword: str | None = Query(default=None, max_length=100),
    role: str | None = Query(default=None, pattern="^(student|teacher)$"),
    status: str | None = Query(default=None, pattern="^(active|inactive)$"),
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    _: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    rows, total = admin_user_service.list_users(db, keyword, role, status, offset, limit)
    return {
        "success": True, "message": "アカウント一覧を取得しました",
        "data": {"items": [AdminUserResponse.model_validate(row).model_dump() for row in rows], "total": total, "offset": offset, "limit": limit},
    }


@router.post("/users", status_code=201)
def post_user(payload: AdminUserCreate, administrator: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    try:
        user = admin_user_service.create_user(db, payload, administrator.id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"success": True, "message": "アカウントを作成しました。初回ログイン時にパスワード変更が必要です", "data": AdminUserResponse.model_validate(user).model_dump()}


@router.patch("/users/{user_id}")
def patch_user(user_id: int, payload: AdminUserUpdate, _: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    try:
        user = admin_user_service.update_user(db, user_id, payload)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"success": True, "message": "アカウントを更新しました", "data": AdminUserResponse.model_validate(user).model_dump()}


@router.patch("/users/{user_id}/status")
def patch_user_status(user_id: int, payload: AdminUserStatusUpdate, _: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    try:
        user = admin_user_service.update_status(db, user_id, payload.account_status)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    return {"success": True, "message": "アカウント状態を更新しました", "data": AdminUserResponse.model_validate(user).model_dump()}


@router.post("/users/{user_id}/password-reset")
def post_password_reset(user_id: int, _: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    try:
        user, temporary_password = admin_user_service.reset_password(db, user_id)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    return {
        "success": True,
        "message": "仮パスワードを発行しました。この値は今回のみ表示されます",
        "data": {"user": AdminUserResponse.model_validate(user).model_dump(), "temporary_password": temporary_password},
    }


@router.get("/classes")
def get_admin_classes(_: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    rows = db.query(SchoolClass).order_by(SchoolClass.school_year.desc(), SchoolClass.class_name).all()
    return {"success": True, "message": "クラス一覧を取得しました", "data": [SchoolClassResponse.model_validate(row).model_dump() for row in rows]}
