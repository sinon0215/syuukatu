from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.routers.auth import get_password_ready_user
from app.schemas.application import (
    ApplicationCreate,
    ApplicationResponse,
    ApplicationUpdate,
    SelectionEventCreate,
    SelectionEventResponse,
    SelectionEventUpdate,
    SelectionMemoCreate,
    SelectionMemoResponse,
    SelectionMemoUpdate,
)
from app.services import application_service

router = APIRouter(prefix="/api/applications", tags=["応募・選考"])
events_router = APIRouter(prefix="/api/selection-events", tags=["選考予定"])
memos_router = APIRouter(prefix="/api/selection-memos", tags=["選考メモ"])


def _require_student(user: User) -> User:
    if user.role != "student":
        raise HTTPException(status_code=403, detail="学生権限が必要です")
    return user


def _raise_service_error(exc: Exception):
    if isinstance(exc, LookupError):
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    if isinstance(exc, PermissionError):
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    if isinstance(exc, ValueError):
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    raise exc


@router.get("")
def get_applications(
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    rows = application_service.list_applications(db, current_user.id)
    data = [ApplicationResponse.model_validate(row).model_dump(mode="json") for row in rows]
    return {"success": True, "message": "応募一覧を取得しました", "data": data}


@router.post("", status_code=201)
def post_application(
    payload: ApplicationCreate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        row = application_service.create_application(db, payload, current_user.id)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    data = ApplicationResponse.model_validate(row).model_dump(mode="json")
    return {"success": True, "message": "応募情報を登録しました", "data": data}


@router.patch("/{application_id}")
def patch_application(
    application_id: int,
    payload: ApplicationUpdate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        row = application_service.update_application(db, application_id, current_user.id, payload)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    data = ApplicationResponse.model_validate(row).model_dump(mode="json")
    return {"success": True, "message": "応募情報を更新しました", "data": data}


@router.delete("/{application_id}")
def delete_application(
    application_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        application_service.delete_application(db, application_id, current_user.id)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {"success": True, "message": "応募情報を削除しました", "data": None}


@router.get("/{application_id}/events")
def get_selection_events(
    application_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        rows = application_service.list_selection_events(db, application_id, current_user.id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "選考予定一覧を取得しました",
        "data": [SelectionEventResponse.model_validate(row).model_dump(mode="json") for row in rows],
    }


@router.post("/{application_id}/events", status_code=201)
def post_selection_event(
    application_id: int,
    payload: SelectionEventCreate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        row = application_service.create_selection_event(db, application_id, current_user.id, payload)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "選考予定を登録しました",
        "data": SelectionEventResponse.model_validate(row).model_dump(mode="json"),
    }


@events_router.patch("/{event_id}")
def patch_selection_event(
    event_id: int,
    payload: SelectionEventUpdate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        row = application_service.update_selection_event(db, event_id, current_user.id, payload)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "選考予定を更新しました",
        "data": SelectionEventResponse.model_validate(row).model_dump(mode="json"),
    }


@router.get("/{application_id}/memos")
def get_selection_memos(
    application_id: int,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        rows = application_service.list_selection_memos(db, application_id, current_user.id)
    except LookupError as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "選考メモ一覧を取得しました",
        "data": [SelectionMemoResponse.model_validate(row).model_dump(mode="json") for row in rows],
    }


@router.post("/{application_id}/memos", status_code=201)
def post_selection_memo(
    application_id: int,
    payload: SelectionMemoCreate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        row = application_service.create_selection_memo(db, application_id, current_user.id, payload)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "選考メモを登録しました",
        "data": SelectionMemoResponse.model_validate(row).model_dump(mode="json"),
    }


@memos_router.patch("/{memo_id}")
def patch_selection_memo(
    memo_id: int,
    payload: SelectionMemoUpdate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        row = application_service.update_selection_memo(db, memo_id, current_user.id, payload)
    except (LookupError, ValueError) as exc:
        _raise_service_error(exc)
    return {
        "success": True,
        "message": "選考メモを更新しました",
        "data": SelectionMemoResponse.model_validate(row).model_dump(mode="json"),
    }
