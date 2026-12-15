from sqlalchemy import Column, DateTime, ForeignKey, Index, Text, func
from sqlalchemy.dialects.mysql import INTEGER

from app.database.connection import Base


class SelectionMemo(Base):
    __tablename__ = "selection_memos"
    __table_args__ = (
        Index("idx_selection_memos_student", "student_id", "created_at"),
        Index("idx_selection_memos_application", "application_id"),
        Index("idx_selection_memos_event", "event_id"),
    )

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    application_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("applications.id", name="fk_selection_memos_application", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    event_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("selection_events.id", name="fk_selection_memos_event", ondelete="SET NULL", onupdate="CASCADE"),
        nullable=True,
    )
    student_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_selection_memos_student", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    memo_content = Column(Text, nullable=True)
    reflection = Column(Text, nullable=True)
    next_action = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
        server_onupdate=func.current_timestamp(),
    )
