import secrets

from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.auth_session import AuthSession
from app.models.school_class import SchoolClass
from app.models.teacher_class import TeacherClass
from app.models.user import User
from app.services.auth_service import hash_password


def list_users(db: Session, keyword: str | None, role: str | None, status: str | None, offset: int, limit: int):
    query = db.query(User).filter(User.role.in_(["student", "teacher"]))
    if keyword:
        like = f"%{keyword.strip()}%"
        query = query.filter(or_(User.login_id.like(like), User.full_name.like(like), User.email.like(like)))
    if role in ("student", "teacher"):
        query = query.filter(User.role == role)
    if status in ("active", "inactive"):
        query = query.filter(User.account_status == status)
    total = query.count()
    rows = query.order_by(User.role, User.full_name).offset(offset).limit(limit).all()
    return rows, total


def _validate_classes(db: Session, class_ids: list[int]) -> None:
    if not class_ids:
        return
    found = {row[0] for row in db.query(SchoolClass.id).filter(SchoolClass.id.in_(class_ids)).all()}
    missing = set(class_ids) - found
    if missing:
        raise ValueError(f"存在しないclass_idが指定されています: {sorted(missing)}")


def create_user(db: Session, payload, administrator_id: int) -> User:
    if db.query(User.id).filter(User.login_id == payload.login_id).first():
        raise ValueError("このlogin_idは既に使用されています")
    if payload.email and db.query(User.id).filter(User.email == payload.email).first():
        raise ValueError("このメールアドレスは既に使用されています")
    if payload.role == "student":
        _validate_classes(db, [payload.class_id])
    else:
        _validate_classes(db, payload.class_ids)

    user = User(
        login_id=payload.login_id,
        email=str(payload.email) if payload.email else None,
        password_hash=hash_password(payload.initial_password),
        full_name=payload.full_name,
        role=payload.role,
        class_id=payload.class_id if payload.role == "student" else None,
        account_status="active",
        must_change_password=True,
        created_by_user_id=administrator_id,
    )
    try:
        db.add(user)
        db.flush()
        if payload.role == "teacher":
            for class_id in payload.class_ids:
                db.add(TeacherClass(teacher_id=user.id, class_id=class_id))
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        raise ValueError("アカウント情報が他のデータと重複しているか、DB制約に違反しています")


def update_user(db: Session, user_id: int, payload) -> User:
    user = db.query(User).filter(User.id == user_id, User.role.in_(["student", "teacher"])).first()
    if not user:
        raise LookupError("対象アカウントが見つかりません")
    data = payload.model_dump(exclude_unset=True)
    if "email" in data and data["email"]:
        duplicate = db.query(User.id).filter(User.email == str(data["email"]), User.id != user_id).first()
        if duplicate:
            raise ValueError("このメールアドレスは既に使用されています")
        data["email"] = str(data["email"])
    if user.role == "student":
        if "class_ids" in data:
            raise ValueError("学生アカウントにclass_idsは指定できません")
        if data.get("class_id") is not None:
            _validate_classes(db, [data["class_id"]])
    else:
        if "class_id" in data:
            raise ValueError("教員の担当クラスはclass_idsで管理してください")
        if "class_ids" in data and data["class_ids"] is not None:
            _validate_classes(db, data["class_ids"])
            db.query(TeacherClass).filter(TeacherClass.teacher_id == user.id).delete(synchronize_session=False)
            for class_id in data["class_ids"]:
                db.add(TeacherClass(teacher_id=user.id, class_id=class_id))
    for key in ("email", "full_name", "class_id"):
        if key in data:
            setattr(user, key, data[key])
    try:
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        raise ValueError("更新内容がDB制約に違反しています")


def update_status(db: Session, user_id: int, account_status: str) -> User:
    user = db.query(User).filter(User.id == user_id, User.role.in_(["student", "teacher"])).first()
    if not user:
        raise LookupError("対象アカウントが見つかりません")
    user.account_status = account_status
    if account_status == "inactive":
        db.query(AuthSession).filter(AuthSession.user_id == user.id).delete(synchronize_session=False)
    db.commit()
    db.refresh(user)
    return user


def reset_password(db: Session, user_id: int) -> tuple[User, str]:
    user = db.query(User).filter(User.id == user_id, User.role.in_(["student", "teacher"])).first()
    if not user:
        raise LookupError("対象アカウントが見つかりません")
    temporary_password = secrets.token_urlsafe(12)
    user.password_hash = hash_password(temporary_password)
    user.must_change_password = True
    db.query(AuthSession).filter(AuthSession.user_id == user.id).delete(synchronize_session=False)
    db.commit()
    db.refresh(user)
    return user, temporary_password
