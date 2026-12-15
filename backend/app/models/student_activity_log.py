from sqlalchemy import Column, DateTime, Enum, ForeignKey, Index, String, func
from sqlalchemy.dialects.mysql import BIGINT, INTEGER

from app.database.connection import Base


class StudentActivityLog(Base):
    __tablename__ = "student_activity_logs"
    __table_args__ = (
        Index("idx_activity_student_created", "student_id", "created_at"),
        Index("idx_activity_actor", "actor_user_id"),
        Index("idx_activity_type", "activity_type"),
    )

    id = Column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    student_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_activity_student", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    actor_user_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_activity_actor", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    activity_type = Column(
        Enum(
            "application_created", "application_updated", "selection_event_created",
            "selection_event_updated", "selection_memo_created", "selection_memo_updated",
            name="student_activity_type",
        ),
        nullable=False,
    )
    # 参照先が複数テーブルにまたがるため、FKは設定しない（SQL定義と同じ）。
    reference_id = Column(INTEGER(unsigned=True), nullable=True)
    activity_detail = Column(String(500), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
