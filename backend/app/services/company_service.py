from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.company import Company


def list_companies(db: Session, keyword: str | None, offset: int, limit: int):
    query = db.query(Company)
    if keyword and keyword.strip():
        like = f"%{keyword.strip()}%"
        query = query.filter(
            or_(Company.company_name.like(like), Company.industry.like(like), Company.location.like(like))
        )
    total = query.count()
    rows = query.order_by(Company.company_name, Company.id).offset(offset).limit(limit).all()
    return rows, total


def create_company(db: Session, payload, creator_id: int) -> Company:
    company = Company(
        company_name=payload.company_name.strip(),
        industry=payload.industry,
        location=payload.location,
        website=payload.website,
        description=payload.description,
        created_by=creator_id,
    )
    try:
        db.add(company)
        db.commit()
        db.refresh(company)
        return company
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("企業情報を登録できませんでした。入力内容を確認してください") from exc
