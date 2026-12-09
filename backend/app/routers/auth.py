import os

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.schemas.auth import AuthUserResponse, LoginRequest, PasswordChangeRequest
from app.services import auth_service

router = APIRouter(prefix="/api/auth", tags=["認証"])
SESSION_COOKIE_NAME = "jsm_session"
COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"


def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
    token = request.cookies.get(SESSION_COOKIE_NAME)
    user = auth_service.get_session_user(db, token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="ログインが必要です")
    return user


def get_password_ready_user(current_user: User = Depends(get_current_user)) -> User:
    if current_user.must_change_password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="初回パスワード変更が必要です")
    return current_user


def get_admin_user(current_user: User = Depends(get_password_ready_user)) -> User:
    if current_user.role != "administrator":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="管理者権限が必要です")
    return current_user


@router.post("/login")
def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)):
    user = auth_service.authenticate(db, payload.login_id, payload.password.get_secret_value())
    if not user:
        raise HTTPException(status_code=401, detail="ログインIDまたはパスワードが正しくありません")
    token, expires_at = auth_service.create_session(db, user.id)
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=token,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="strict",
        max_age=auth_service.SESSION_HOURS * 60 * 60,
        path="/",
    )
    return {"success": True, "message": "ログインしました", "data": AuthUserResponse.model_validate(user).model_dump()}


@router.post("/logout")
def logout(request: Request, response: Response, db: Session = Depends(get_db)):
    auth_service.delete_session(db, request.cookies.get(SESSION_COOKIE_NAME))
    response.delete_cookie(SESSION_COOKIE_NAME, path="/", httponly=True, secure=COOKIE_SECURE, samesite="strict")
    return {"success": True, "message": "ログアウトしました", "data": None}


@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {"success": True, "message": "ログインユーザーを取得しました", "data": AuthUserResponse.model_validate(current_user).model_dump()}


@router.post("/password")
def change_password(payload: PasswordChangeRequest, response: Response, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        auth_service.change_password(
            db, current_user,
            payload.current_password.get_secret_value(),
            payload.new_password.get_secret_value(),
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    response.delete_cookie(SESSION_COOKIE_NAME, path="/", httponly=True, secure=COOKIE_SECURE, samesite="strict")
    return {"success": True, "message": "パスワードを変更しました。再度ログインしてください", "data": None}
