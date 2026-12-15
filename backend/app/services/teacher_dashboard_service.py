from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta

from sqlalchemy import bindparam, text
from sqlalchemy.orm import Session

from app.models.application import Application
from app.models.company import Company
from app.models.guidance_record import GuidanceRecord
from app.models.school_class import SchoolClass
from app.models.selection_event import SelectionEvent
from app.models.selection_memo import SelectionMemo
from app.models.teacher_class import TeacherClass
from app.models.user import User
from app.services.application_service import ACTIVE_APPLICATION_STATUSES
from app.services.student_service import EVENT_TYPE_LABELS
from app.services.datetime_utils import to_api_datetime


def ensure_teacher_class(db: Session, teacher_id: int, class_id: int) -> SchoolClass:
    school_class = (
        db.query(SchoolClass)
        .join(TeacherClass, TeacherClass.class_id == SchoolClass.id)
        .filter(TeacherClass.teacher_id == teacher_id, SchoolClass.id == class_id)
        .first()
    )
    if school_class is None:
        raise LookupError("指定されたクラスは担当クラスではありません")
    return school_class


def ensure_teacher_student(db: Session, teacher_id: int, student_id: int) -> User:
    student = db.query(User).filter(User.id == student_id, User.role == "student").first()
    if student is None:
        raise LookupError("学生が見つかりません")
    if student.class_id is None:
        raise LookupError("学生の所属クラスが設定されていません")
    ensure_teacher_class(db, teacher_id, student.class_id)
    return student


def _get_student_metrics(db: Session, students: list[User]) -> list[dict]:
    if not students:
        return []

    student_ids = [student.id for student in students]
    activity_statement = text(
        "SELECT student_id, last_activity_at, inactive_days, needs_follow_up "
        "FROM vw_student_follow_up WHERE student_id IN :student_ids"
    ).bindparams(bindparam("student_ids", expanding=True))
    activity_rows = db.execute(
        activity_statement,
        {"student_ids": student_ids},
    ).mappings().all()
    if not activity_rows:
        activity_map = {}
    else:
        activity_map = {row["student_id"]: row for row in activity_rows}

    application_rows = (
        db.query(Application, Company.company_name)
        .join(Company, Company.id == Application.company_id)
        .filter(Application.student_id.in_(student_ids))
        .order_by(Application.updated_at.desc(), Application.id.desc())
        .all()
    )
    applications_by_student: dict[int, list[Application]] = defaultdict(list)
    for application, _company_name in application_rows:
        applications_by_student[application.student_id].append(application)

    metrics = []
    for student in students:
        applications = applications_by_student[student.id]
        active_count = sum(app.status in ACTIVE_APPLICATION_STATUSES for app in applications)
        offered_count = sum(app.status == "offered" for app in applications)
        activity = activity_map.get(student.id)
        inactive_days = int(activity["inactive_days"]) if activity else 0
        no_active_applications = active_count == 0
        inactive_14_days = bool(activity["needs_follow_up"]) if activity else False
        reasons = []
        if no_active_applications:
            reasons.append("応募中の企業が0社")
        if inactive_14_days:
            reasons.append("14日以上更新なし")
        metrics.append({
            "student_id": student.id,
            "full_name": student.full_name,
            "login_id": student.login_id,
            "account_status": student.account_status,
            "application_count": len(applications),
            "active_application_count": active_count,
            "offered_count": offered_count,
            "latest_status": applications[0].status if applications else None,
            "last_activity_at": to_api_datetime(activity["last_activity_at"] if activity else student.created_at),
            "inactive_days": inactive_days,
            "needs_follow_up": bool(reasons),
            "follow_up_reasons": reasons,
            "_applications": applications,
        })
    return metrics


def get_teacher_class_summary(db: Session, teacher_id: int, class_id: int) -> dict:
    school_class = ensure_teacher_class(db, teacher_id, class_id)
    student_count = (
        db.query(User.id)
        .filter(User.class_id == class_id, User.role == "student", User.account_status == "active")
        .count()
    )
    return {
        "id": school_class.id,
        "class_name": school_class.class_name,
        "school_year": school_class.school_year,
        "student_count": student_count,
    }


def get_teacher_dashboard(db: Session, teacher_id: int, class_id: int) -> dict:
    school_class = ensure_teacher_class(db, teacher_id, class_id)
    students = (
        db.query(User)
        .filter(User.class_id == class_id, User.role == "student", User.account_status == "active")
        .order_by(User.full_name, User.id)
        .all()
    )
    metrics = _get_student_metrics(db, students)
    status_counts: Counter = Counter()
    job_counts: Counter = Counter()
    total_applications = 0
    offered_applications = 0
    offered_students = 0
    active_students = 0

    for metric in metrics:
        applications = metric["_applications"]
        total_applications += len(applications)
        offered_applications += metric["offered_count"]
        offered_students += int(metric["offered_count"] > 0)
        active_students += int(metric["active_application_count"] > 0)
        for application in applications:
            status_counts[application.status] += 1
            job_counts[application.position_name or "未設定"] += 1

    student_count = len(students)
    follow_up_count = sum(metric["needs_follow_up"] for metric in metrics)
    return {
        "class": {
            "id": school_class.id,
            "class_name": school_class.class_name,
            "school_year": school_class.school_year,
        },
        "summary": {
            "student_count": student_count,
            "active_students": active_students,
            "total_applications": total_applications,
            "active_application_count": sum(m["active_application_count"] for m in metrics),
            "offered_application_count": offered_applications,
            "offered_student_count": offered_students,
            "offer_rate": round(offered_students / student_count * 100, 1) if student_count else 0.0,
            "follow_up_count": follow_up_count,
        },
        "application_status_distribution": [
            {"status": key, "count": value} for key, value in sorted(status_counts.items())
        ],
        "job_type_distribution": [
            {"position_name": key, "count": value}
            for key, value in sorted(job_counts.items(), key=lambda item: (-item[1], item[0]))
        ],
    }


def list_teacher_students(
    db: Session,
    teacher_id: int,
    class_id: int,
    keyword: str | None,
    activity_status: str,
    sort_by: str,
    sort_order: str,
    offset: int,
    limit: int,
):
    ensure_teacher_class(db, teacher_id, class_id)
    students = (
        db.query(User)
        .filter(User.class_id == class_id, User.role == "student", User.account_status == "active")
        .all()
    )
    metrics = _get_student_metrics(db, students)

    if keyword and keyword.strip():
        key = keyword.strip().casefold()
        metrics = [m for m in metrics if key in m["full_name"].casefold() or key in m["login_id"].casefold()]
    if activity_status == "active":
        metrics = [m for m in metrics if m["inactive_days"] < 14]
    elif activity_status == "inactive":
        metrics = [m for m in metrics if m["inactive_days"] >= 14]
    elif activity_status == "follow_up":
        metrics = [m for m in metrics if m["needs_follow_up"]]

    sort_keys = {
        "name": lambda m: m["full_name"].casefold(),
        "application_count": lambda m: m["application_count"],
        "offered_count": lambda m: m["offered_count"],
        "last_activity_at": lambda m: m["last_activity_at"],
    }
    metrics.sort(key=sort_keys[sort_by], reverse=(sort_order == "desc"))
    total = len(metrics)
    page = metrics[offset: offset + limit]
    items = [{k: v for k, v in m.items() if not k.startswith("_")} for m in page]
    return items, total


def list_follow_up_students(db: Session, teacher_id: int, class_id: int):
    ensure_teacher_class(db, teacher_id, class_id)
    students = (
        db.query(User)
        .filter(User.class_id == class_id, User.role == "student", User.account_status == "active")
        .all()
    )
    metrics = _get_student_metrics(db, students)
    rows = [
        {k: v for k, v in m.items() if not k.startswith("_")}
        for m in metrics if m["needs_follow_up"]
    ]
    rows.sort(key=lambda row: (-len(row["follow_up_reasons"]), row["inactive_days"] * -1, row["full_name"]))
    return rows


def list_teacher_schedule(db: Session, teacher_id: int, class_id: int, date_from: date, date_to: date):
    ensure_teacher_class(db, teacher_id, class_id)
    if date_to < date_from:
        raise ValueError("toにはfrom以降の日付を指定してください")
    if (date_to - date_from).days > 30:
        raise ValueError("取得期間は最大31日間です")
    start_at = datetime.combine(date_from, time.min)
    end_at = datetime.combine(date_to + timedelta(days=1), time.min)
    rows = (
        db.query(SelectionEvent, Application, Company.company_name, User.id, User.full_name)
        .join(Application, Application.id == SelectionEvent.application_id)
        .join(Company, Company.id == Application.company_id)
        .join(User, User.id == Application.student_id)
        .filter(
            User.class_id == class_id,
            User.role == "student",
            User.account_status == "active",
            SelectionEvent.status == "scheduled",
            SelectionEvent.scheduled_at >= start_at,
            SelectionEvent.scheduled_at < end_at,
        )
        .order_by(SelectionEvent.scheduled_at, SelectionEvent.id)
        .all()
    )
    return [
        {
            "event_id": event.id,
            "student_id": student_id,
            "student_name": student_name,
            "application_id": application.id,
            "company_name": company_name,
            "event_type": event.event_type,
            "event_type_label": EVENT_TYPE_LABELS[event.event_type],
            "title": event.title,
            "scheduled_at": to_api_datetime(event.scheduled_at),
            "end_at": to_api_datetime(event.end_at),
            "location": event.location,
        }
        for event, application, company_name, student_id, student_name in rows
    ]


def get_teacher_student_detail(db: Session, teacher_id: int, student_id: int) -> dict:
    student = ensure_teacher_student(db, teacher_id, student_id)
    applications = (
        db.query(Application, Company.company_name)
        .join(Company, Company.id == Application.company_id)
        .filter(Application.student_id == student_id)
        .order_by(Application.updated_at.desc(), Application.id.desc())
        .all()
    )
    application_items = []
    for application, company_name in applications:
        events = db.query(SelectionEvent).filter(
            SelectionEvent.application_id == application.id
        ).order_by(SelectionEvent.scheduled_at.desc()).all()
        memos = db.query(SelectionMemo).filter(
            SelectionMemo.application_id == application.id,
            SelectionMemo.student_id == student_id,
        ).order_by(SelectionMemo.updated_at.desc()).all()
        application_items.append({
            "id": application.id,
            "company_id": application.company_id,
            "company_name": company_name,
            "position_name": application.position_name,
            "status": application.status,
            "applied_at": application.applied_at.isoformat() if application.applied_at else None,
            "notes": application.notes,
            "events": [
                {
                    "id": event.id,
                    "event_type": event.event_type,
                    "title": event.title,
                    "scheduled_at": to_api_datetime(event.scheduled_at).isoformat(),
                    "end_at": to_api_datetime(event.end_at).isoformat() if event.end_at else None,
                    "location": event.location,
                    "status": event.status,
                }
                for event in events
            ],
            "memos": [
                {
                    "id": memo.id,
                    "event_id": memo.event_id,
                    "memo_content": memo.memo_content,
                    "reflection": memo.reflection,
                    "next_action": memo.next_action,
                    "created_at": to_api_datetime(memo.created_at).isoformat(),
                    "updated_at": to_api_datetime(memo.updated_at).isoformat(),
                }
                for memo in memos
            ],
        })

    return {
        "student": {
            "id": student.id,
            "login_id": student.login_id,
            "full_name": student.full_name,
            "email": student.email,
            "class_id": student.class_id,
            "account_status": student.account_status,
        },
        "applications": application_items,
    }
