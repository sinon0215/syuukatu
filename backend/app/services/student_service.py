from datetime import date, datetime, time, timedelta

from sqlalchemy.orm import Session

from app.models.application import Application
from app.models.company import Company
from app.models.guidance_record import GuidanceRecord
from app.models.selection_event import SelectionEvent
from app.models.user import User
from app.services.datetime_utils import to_api_datetime

EVENT_TYPE_LABELS = {
    "company_session": "企業説明会",
    "document_deadline": "書類提出締切",
    "aptitude_test": "適性検査",
    "interview": "面接",
    "other": "その他",
}


def get_student_schedule(db: Session, student_id: int, date_from: date, date_to: date):
    if date_to < date_from:
        raise ValueError("toにはfrom以降の日付を指定してください")
    if (date_to - date_from).days > 30:
        raise ValueError("取得期間は最大31日間です")

    start_at = datetime.combine(date_from, time.min)
    end_at = datetime.combine(date_to + timedelta(days=1), time.min)
    rows = (
        db.query(SelectionEvent, Application.id, Company.company_name)
        .join(Application, Application.id == SelectionEvent.application_id)
        .join(Company, Company.id == Application.company_id)
        .filter(
            Application.student_id == student_id,
            SelectionEvent.status == "scheduled",
            SelectionEvent.scheduled_at >= start_at,
            SelectionEvent.scheduled_at < end_at,
        )
        .order_by(SelectionEvent.scheduled_at, SelectionEvent.id)
        .all()
    )
    return [
        {
            "id": event.id,
            "application_id": application_id,
            "company_name": company_name,
            "event_type": event.event_type,
            "event_type_label": EVENT_TYPE_LABELS[event.event_type],
            "title": event.title,
            "scheduled_at": to_api_datetime(event.scheduled_at),
            "end_at": to_api_datetime(event.end_at),
            "location": event.location,
            "status": event.status,
        }
        for event, application_id, company_name in rows
    ]


def get_student_guidance_records(db: Session, student_id: int):
    rows = (
        db.query(GuidanceRecord, User.full_name)
        .join(User, User.id == GuidanceRecord.teacher_id)
        .filter(GuidanceRecord.student_id == student_id)
        .order_by(GuidanceRecord.guidance_date.desc(), GuidanceRecord.id.desc())
        .all()
    )
    return [
        {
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
        for record, teacher_name in rows
    ]
