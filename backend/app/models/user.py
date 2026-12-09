from sqlalchemy import Boolean, Column, DateTime, Enum, ForeignKey, Integer, String, func
from sqlalchemy.orm import relationship
from app.database.connection import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    class_id = Column(Integer, ForeignKey("classes.id", ondelete="SET NULL", onupdate="CASCADE"), nullable=True)
    login_id = Column(String(100), nullable=False, unique=True)
    email = Column(String(255), nullable=True, unique=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=False)
    role = Column(Enum("administrator", "student", "teacher", name="user_role"), nullable=False)
    account_status = Column(Enum("active", "inactive", name="account_status"), nullable=False, default="active")
    must_change_password = Column(Boolean, nullable=False, default=False)
    created_by_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL", onupdate="CASCADE"), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())

    created_by = relationship("User", remote_side=[id], foreign_keys=[created_by_user_id])
    school_class = relationship("SchoolClass", foreign_keys=[class_id])
    teacher_class_links = relationship("TeacherClass", back_populates="teacher", foreign_keys="TeacherClass.teacher_id", cascade="all, delete-orphan")

    @property
    def class_ids(self) -> list[int]:
        if self.role != "teacher":
            return []
        return [link.class_id for link in self.teacher_class_links]
