from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Text, func
from app.database.connection import Base


class GuidanceRecord(Base):
    __tablename__ = "guidance_records"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False)
    teacher_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT", onupdate="CASCADE"), nullable=False)
    guidance_content = Column(Text, nullable=False)
    follow_up_required = Column(Boolean, nullable=False, default=False)
    follow_up_due_at = Column(DateTime)
    guidance_date = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
