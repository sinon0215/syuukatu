from sqlalchemy import Column, DateTime, Enum, ForeignKey, Index, String, Text, func, text
from sqlalchemy.dialects.mysql import INTEGER

from app.database.connection import Base


class SelectionEvent(Base):
    __tablename__ = "selection_events"
    __table_args__ = (
        Index("idx_selection_events_schedule", "scheduled_at", "status"),
        Index("idx_selection_events_application", "application_id"),
    )

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    application_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("applications.id", name="fk_selection_events_application", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    event_type = Column(
        Enum("company_session", "document_deadline", "aptitude_test", "interview", "other", name="selection_event_type"),
        nullable=False,
        default="other",
        server_default=text("'other'"),
    )
    title = Column(String(200), nullable=False)
    scheduled_at = Column(DateTime, nullable=False)
    end_at = Column(DateTime, nullable=True)
    location = Column(String(255), nullable=True)
    event_notes = Column(Text, nullable=True)
    reminder_minutes_before = Column(INTEGER(unsigned=True), nullable=False, default=60, server_default=text("60"))
    status = Column(
        Enum("scheduled", "completed", "cancelled", name="selection_event_status"),
        nullable=False,
        default="scheduled",
        server_default=text("'scheduled'"),
    )
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
        server_onupdate=func.current_timestamp(),
    )
