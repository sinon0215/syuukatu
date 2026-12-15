from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.school_class import SchoolClass
from app.models.teacher_class import TeacherClass
from app.models.user import User
from app.routers.auth import get_admin_user, get_password_ready_user
from app.schemas.school_class import SchoolClassResponse

admin_router = APIRouter(prefix="/api/classes", tags=["クラス"])
teacher_router = APIRouter(prefix="/api/teacher/classes", tags=["教員"])

@admin_router.get("")
def list_all_classes(_: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    rows = db.query(SchoolClass).order_by(SchoolClass.school_year.desc(), SchoolClass.class_name).all()
    return {"success": True, "message": "クラス一覧を取得しました", "data": [SchoolClassResponse.model_validate(row).model_dump() for row in rows]}

@teacher_router.get("")
def list_teacher_classes(current_user: User = Depends(get_password_ready_user), db: Session = Depends(get_db)):
    from fastapi import HTTPException
    if current_user.role != "teacher":
        raise HTTPException(status_code=403, detail="教員権限が必要です")
    rows = (
        db.query(SchoolClass)
        .join(TeacherClass, TeacherClass.class_id == SchoolClass.id)
        .filter(TeacherClass.teacher_id == current_user.id)
        .order_by(SchoolClass.school_year.desc(), SchoolClass.class_name)
        .all()
    )
    return {"success": True, "message": "担当クラスを取得しました", "data": [SchoolClassResponse.model_validate(row).model_dump() for row in rows]}
