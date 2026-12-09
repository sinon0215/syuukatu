from sqlalchemy import BigInteger, Column, DateTime, Enum, ForeignKey, Integer, String, func
from app.database.connection import Base


class StudentActivityLog(Base):
    __tablename__ = "student_activity_logs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False)
    actor_user_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT", onupdate="CASCADE"), nullable=False)
    activity_type = Column(Enum("application_created", "application_updated", "selection_event_created", "selection_event_updated", "selection_memo_created", "selection_memo_updated", name="student_activity_type"), nullable=False)
    reference_id = Column(Integer)
    activity_detail = Column(String(500))
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
