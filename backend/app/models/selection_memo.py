from sqlalchemy import Column, DateTime, ForeignKey, Integer, Text, func
from app.database.connection import Base


class SelectionMemo(Base):
    __tablename__ = "selection_memos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    application_id = Column(Integer, ForeignKey("applications.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False)
    event_id = Column(Integer, ForeignKey("selection_events.id", ondelete="SET NULL", onupdate="CASCADE"))
    student_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False)
    memo_content = Column(Text)
    reflection = Column(Text)
    next_action = Column(Text)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
