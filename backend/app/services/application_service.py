from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.application import Application
from app.models.company import Company
from app.models.selection_event import SelectionEvent
from app.models.selection_memo import SelectionMemo
from app.models.student_activity_log import StudentActivityLog

ACTIVE_APPLICATION_STATUSES = (
    "applied", "document_screening", "aptitude_test",
    "first_interview", "second_interview", "final_interview",
)


def _get_owned_application(db: Session, application_id: int, student_id: int) -> Application:
    row = (
        db.query(Application)
        .filter(Application.id == application_id, Application.student_id == student_id)
        .first()
    )
    if row is None:
        raise LookupError("応募情報が見つかりません")
    return row


def _add_activity(db: Session, student_id: int, activity_type: str, reference_id: int, detail: str) -> None:
    db.add(StudentActivityLog(
        student_id=student_id,
        actor_user_id=student_id,
        activity_type=activity_type,
        reference_id=reference_id,
        activity_detail=detail[:500],
    ))


def list_applications(db: Session, student_id: int):
    rows = (
        db.query(Application, Company.company_name)
        .join(Company, Company.id == Application.company_id)
        .filter(Application.student_id == student_id)
        .order_by(Application.updated_at.desc(), Application.id.desc())
        .all()
    )
    return [_application_dict(application, company_name) for application, company_name in rows]


def _application_dict(application: Application, company_name: str) -> dict:
    return {
        "id": application.id,
        "student_id": application.student_id,
        "company_id": application.company_id,
        "company_name": company_name,
        "position_name": application.position_name,
        "status": application.status,
        "applied_at": application.applied_at,
        "notes": application.notes,
        "created_at": application.created_at,
        "updated_at": application.updated_at,
    }


def create_application(db: Session, payload, student_id: int) -> dict:
    company = db.query(Company).filter(Company.id == payload.company_id).first()
    if company is None:
        raise LookupError("指定された企業が見つかりません")

    application = Application(
        student_id=student_id,
        company_id=payload.company_id,
        position_name=payload.position_name,
        status=payload.status,
        applied_at=payload.applied_at,
        notes=payload.notes,
    )
    try:
        db.add(application)
        db.flush()
        _add_activity(db, student_id, "application_created", application.id, f"応募情報を登録: {company.company_name}")
        db.commit()
        db.refresh(application)
        return _application_dict(application, company.company_name)
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("応募情報を登録できませんでした。DB制約を確認してください") from exc


def update_application(db: Session, application_id: int, student_id: int, payload) -> dict:
    application = _get_owned_application(db, application_id, student_id)
    data = payload.model_dump(exclude_unset=True)
    if "company_id" in data:
        company = db.query(Company).filter(Company.id == data["company_id"]).first()
        if company is None:
            raise LookupError("指定された企業が見つかりません")
        application.company_id = company.id
    else:
        company = db.query(Company).filter(Company.id == application.company_id).first()

    for key in ("position_name", "status", "applied_at", "notes"):
        if key in data:
            setattr(application, key, data[key])
    _add_activity(db, student_id, "application_updated", application.id, "応募情報を更新")
    try:
        db.commit()
        db.refresh(application)
        return _application_dict(application, company.company_name)
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("応募情報を更新できませんでした。DB制約を確認してください") from exc


def delete_application(db: Session, application_id: int, student_id: int) -> None:
    application = _get_owned_application(db, application_id, student_id)
    company_name = db.query(Company.company_name).filter(Company.id == application.company_id).scalar() or "企業"
    # activity_logs.reference_idにはFKがないため、応募削除後も履歴が残る。
    _add_activity(db, student_id, "application_updated", application.id, f"応募情報を削除: {company_name}")
    db.delete(application)  # 関連する予定・メモはSQLのON DELETE CASCADEで削除される。
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("応募情報を削除できませんでした") from exc


def list_selection_events(db: Session, application_id: int, student_id: int):
    _get_owned_application(db, application_id, student_id)
    return (
        db.query(SelectionEvent)
        .filter(SelectionEvent.application_id == application_id)
        .order_by(SelectionEvent.scheduled_at, SelectionEvent.id)
        .all()
    )


def create_selection_event(db: Session, application_id: int, student_id: int, payload) -> SelectionEvent:
    _get_owned_application(db, application_id, student_id)
    event = SelectionEvent(application_id=application_id, **payload.model_dump())
    db.add(event)
    try:
        db.flush()
        _add_activity(db, student_id, "selection_event_created", event.id, f"選考予定を登録: {event.title}")
        db.commit()
        db.refresh(event)
        return event
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("選考予定を登録できませんでした") from exc


def update_selection_event(db: Session, event_id: int, student_id: int, payload) -> SelectionEvent:
    event = (
        db.query(SelectionEvent)
        .join(Application, Application.id == SelectionEvent.application_id)
        .filter(SelectionEvent.id == event_id, Application.student_id == student_id)
        .first()
    )
    if event is None:
        raise LookupError("選考予定が見つかりません")

    data = payload.model_dump(exclude_unset=True)
    scheduled_at = data.get("scheduled_at", event.scheduled_at)
    end_at = data.get("end_at", event.end_at)
    if end_at is not None and end_at < scheduled_at:
        raise ValueError("end_atはscheduled_at以降を指定してください")
    for key, value in data.items():
        setattr(event, key, value)
    _add_activity(db, student_id, "selection_event_updated", event.id, f"選考予定を更新: {event.title}")
    try:
        db.commit()
        db.refresh(event)
        return event
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("選考予定を更新できませんでした") from exc


def list_selection_memos(db: Session, application_id: int, student_id: int):
    _get_owned_application(db, application_id, student_id)
    return (
        db.query(SelectionMemo)
        .filter(SelectionMemo.application_id == application_id, SelectionMemo.student_id == student_id)
        .order_by(SelectionMemo.updated_at.desc(), SelectionMemo.id.desc())
        .all()
    )


def _validate_event_for_application(db: Session, event_id: int | None, application_id: int) -> None:
    if event_id is None:
        return
    exists = db.query(SelectionEvent.id).filter(
        SelectionEvent.id == event_id,
        SelectionEvent.application_id == application_id,
    ).first()
    if exists is None:
        raise ValueError("event_idは同じ応募情報に紐づく選考予定を指定してください")


def create_selection_memo(db: Session, application_id: int, student_id: int, payload) -> SelectionMemo:
    _get_owned_application(db, application_id, student_id)
    _validate_event_for_application(db, payload.event_id, application_id)
    memo = SelectionMemo(
        application_id=application_id,
        student_id=student_id,
        **payload.model_dump(),
    )
    db.add(memo)
    try:
        db.flush()
        _add_activity(db, student_id, "selection_memo_created", memo.id, "選考メモを登録")
        db.commit()
        db.refresh(memo)
        return memo
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("選考メモを登録できませんでした") from exc


def update_selection_memo(db: Session, memo_id: int, student_id: int, payload) -> SelectionMemo:
    memo = db.query(SelectionMemo).filter(
        SelectionMemo.id == memo_id,
        SelectionMemo.student_id == student_id,
    ).first()
    if memo is None:
        raise LookupError("選考メモが見つかりません")
    # memo.student_idだけでなく、参照先applicationも本人所有か確認する。
    _get_owned_application(db, memo.application_id, student_id)
    data = payload.model_dump(exclude_unset=True)
    if "event_id" in data:
        _validate_event_for_application(db, data["event_id"], memo.application_id)
    for key, value in data.items():
        setattr(memo, key, value)
    _add_activity(db, student_id, "selection_memo_updated", memo.id, "選考メモを更新")
    try:
        db.commit()
        db.refresh(memo)
        return memo
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("選考メモを更新できませんでした") from exc
