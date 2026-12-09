from sqlalchemy import Column, Date, DateTime, Enum, ForeignKey, Integer, String, Text, func
from app.database.connection import Base


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False)
    company_id = Column(Integer, ForeignKey("companies.id", ondelete="RESTRICT", onupdate="CASCADE"), nullable=False)
    position_name = Column(String(150))
    status = Column(Enum("interested", "applied", "document_screening", "aptitude_test", "first_interview", "second_interview", "final_interview", "offered", "rejected", "withdrawn", name="application_status"), nullable=False, default="interested")
    applied_at = Column(Date)
    notes = Column(Text)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
