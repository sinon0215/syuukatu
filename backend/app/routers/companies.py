from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.routers.auth import get_password_ready_user
from app.schemas.company import CompanyCreate, CompanyResponse
from app.services import company_service

router = APIRouter(prefix="/api/companies", tags=["企業"])


def _require_student(user: User) -> User:
    if user.role != "student":
        raise HTTPException(status_code=403, detail="学生権限が必要です")
    return user


@router.get("")
def get_companies(
    keyword: str | None = Query(default=None, max_length=100),
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    _: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    rows, total = company_service.list_companies(db, keyword, offset, limit)
    return {
        "success": True,
        "message": "企業一覧を取得しました",
        "data": {
            "items": [CompanyResponse.model_validate(row).model_dump(mode="json") for row in rows],
            "total": total,
            "offset": offset,
            "limit": limit,
        },
    }


@router.post("", status_code=201)
def post_company(
    payload: CompanyCreate,
    current_user: User = Depends(get_password_ready_user),
    db: Session = Depends(get_db),
):
    _require_student(current_user)
    try:
        company = company_service.create_company(db, payload, current_user.id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {
        "success": True,
        "message": "企業を登録しました",
        "data": CompanyResponse.model_validate(company).model_dump(mode="json"),
    }
