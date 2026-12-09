import hashlib
import os
import secrets
from datetime import datetime, timedelta

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError
from sqlalchemy.orm import Session

from app.models.auth_session import AuthSession
from app.models.user import User

password_hasher = PasswordHasher()
SESSION_HOURS = int(os.getenv("SESSION_HOURS", "12"))


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return password_hasher.verify(password_hash, password)
    except (VerifyMismatchError, InvalidHashError):
        return False


def authenticate(db: Session, login_id: str, password: str) -> User | None:
    user = db.query(User).filter(User.login_id == login_id).first()
    if not user or user.account_status != "active":
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def create_session(db: Session, user_id: int) -> tuple[str, datetime]:
    raw_token = secrets.token_urlsafe(48)
    expires_at = datetime.utcnow() + timedelta(hours=SESSION_HOURS)
    db.add(AuthSession(
        user_id=user_id,
        token_hash=hashlib.sha256(raw_token.encode("utf-8")).hexdigest(),
        expires_at=expires_at,
    ))
    db.commit()
    return raw_token, expires_at


def get_session_user(db: Session, raw_token: str | None) -> User | None:
    if not raw_token:
        return None
    token_hash = hashlib.sha256(raw_token.encode("utf-8")).hexdigest()
    session = (
        db.query(AuthSession)
        .filter(AuthSession.token_hash == token_hash, AuthSession.expires_at > datetime.utcnow())
        .first()
    )
    if not session:
        return None
    user = db.query(User).filter(User.id == session.user_id, User.account_status == "active").first()
    return user


def delete_session(db: Session, raw_token: str | None) -> None:
    if raw_token:
        token_hash = hashlib.sha256(raw_token.encode("utf-8")).hexdigest()
        db.query(AuthSession).filter(AuthSession.token_hash == token_hash).delete(synchronize_session=False)
        db.commit()


def change_password(db: Session, user: User, current_password: str, new_password: str) -> None:
    if not verify_password(current_password, user.password_hash):
        raise ValueError("現在のパスワードが正しくありません")
    if current_password == new_password:
        raise ValueError("新しいパスワードは現在のパスワードと異なるものにしてください")
    user.password_hash = hash_password(new_password)
    user.must_change_password = False
    db.query(AuthSession).filter(AuthSession.user_id == user.id).delete(synchronize_session=False)
    db.commit()
