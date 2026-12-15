from sqlalchemy import Column, Date, DateTime, Enum, ForeignKey, Index, Text, String, func, text
from sqlalchemy.dialects.mysql import INTEGER

from app.database.connection import Base


class Application(Base):
    __tablename__ = "applications"
    __table_args__ = (
        Index("idx_applications_student_status", "student_id", "status"),
        Index("idx_applications_company", "company_id"),
    )

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    student_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_applications_student", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    company_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("companies.id", name="fk_applications_company", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    position_name = Column(String(150), nullable=True)
    status = Column(
        Enum(
            "interested", "applied", "document_screening", "aptitude_test",
            "first_interview", "second_interview", "final_interview",
            "offered", "rejected", "withdrawn", name="application_status",
        ),
        nullable=False,
        default="interested",
        server_default=text("'interested'"),
    )
    applied_at = Column(Date, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
        server_onupdate=func.current_timestamp(),
    )
