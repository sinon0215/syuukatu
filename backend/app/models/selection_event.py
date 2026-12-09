from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, String, Text, func
from app.database.connection import Base


class SelectionEvent(Base):
    __tablename__ = "selection_events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    application_id = Column(Integer, ForeignKey("applications.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False)
    event_type = Column(Enum("company_session", "document_deadline", "aptitude_test", "interview", "other", name="selection_event_type"), nullable=False, default="other")
    title = Column(String(200), nullable=False)
    scheduled_at = Column(DateTime, nullable=False)
    end_at = Column(DateTime)
    location = Column(String(255))
    event_notes = Column(Text)
    reminder_minutes_before = Column(Integer, nullable=False, default=60)
    status = Column(Enum("scheduled", "completed", "cancelled", name="selection_event_status"), nullable=False, default="scheduled")
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
