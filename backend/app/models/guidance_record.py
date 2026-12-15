from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Index, Text, func, text
from sqlalchemy.dialects.mysql import INTEGER

from app.database.connection import Base


class GuidanceRecord(Base):
    __tablename__ = "guidance_records"
    __table_args__ = (
        Index("idx_guidance_student_date", "student_id", "guidance_date"),
        Index("idx_guidance_teacher", "teacher_id"),
        Index("idx_guidance_follow_up", "follow_up_required", "follow_up_due_at"),
    )

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    student_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_guidance_student", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    teacher_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_guidance_teacher", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    guidance_content = Column(Text, nullable=False)
    follow_up_required = Column(Boolean, nullable=False, default=False, server_default=text("0"))
    follow_up_due_at = Column(DateTime, nullable=True)
    guidance_date = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
        server_onupdate=func.current_timestamp(),
    )
