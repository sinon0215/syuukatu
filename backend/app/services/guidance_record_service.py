from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.guidance_record import GuidanceRecord
from app.models.user import User
from app.services.datetime_utils import to_api_datetime
from app.services.teacher_dashboard_service import ensure_teacher_student


def list_student_guidance_records(db: Session, student_id: int):
    rows = (
        db.query(GuidanceRecord, User.full_name)
        .join(User, User.id == GuidanceRecord.teacher_id)
        .filter(GuidanceRecord.student_id == student_id)
        .order_by(GuidanceRecord.guidance_date.desc(), GuidanceRecord.id.desc())
        .all()
    )
    return [_record_dict(record, teacher_name, include_updated=True) for record, teacher_name in rows]


def _record_dict(record: GuidanceRecord, teacher_name: str, include_updated: bool = True) -> dict:
    data = {
        "id": record.id,
        "student_id": record.student_id,
        "teacher_id": record.teacher_id,
        "teacher_name": teacher_name,
        "guidance_content": record.guidance_content,
        "follow_up_required": bool(record.follow_up_required),
        "follow_up_due_at": to_api_datetime(record.follow_up_due_at),
        "guidance_date": to_api_datetime(record.guidance_date),
        "created_at": to_api_datetime(record.created_at),
    }
    if include_updated:
        data["updated_at"] = to_api_datetime(record.updated_at)
    return data


def list_teacher_guidance_records(db: Session, teacher_id: int, student_id: int):
    ensure_teacher_student(db, teacher_id, student_id)
    return list_student_guidance_records(db, student_id)


def create_guidance_record(db: Session, teacher_id: int, student_id: int, payload) -> dict:
    ensure_teacher_student(db, teacher_id, student_id)
    data = payload.model_dump(exclude_unset=True)
    if data.get("follow_up_required") is False:
        data["follow_up_due_at"] = None
    record = GuidanceRecord(student_id=student_id, teacher_id=teacher_id, **data)
    db.add(record)
    try:
        db.commit()
        db.refresh(record)
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("指導記録を登録できませんでした") from exc
    teacher_name = db.query(User.full_name).filter(User.id == teacher_id).scalar() or ""
    return _record_dict(record, teacher_name)


def update_guidance_record(db: Session, teacher_id: int, record_id: int, payload) -> dict:
    record = db.query(GuidanceRecord).filter(GuidanceRecord.id == record_id).first()
    if record is None:
        raise LookupError("指導記録が見つかりません")
    ensure_teacher_student(db, teacher_id, record.student_id)
    if record.teacher_id != teacher_id:
        raise PermissionError("指導記録を登録した教員のみ更新できます")

    data = payload.model_dump(exclude_unset=True)
    if data.get("follow_up_required") is False:
        data["follow_up_due_at"] = None
    for key, value in data.items():
        setattr(record, key, value)
    try:
        db.commit()
        db.refresh(record)
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("指導記録を更新できませんでした") from exc
    teacher_name = db.query(User.full_name).filter(User.id == teacher_id).scalar() or ""
    return _record_dict(record, teacher_name)
