from sqlalchemy import Column, DateTime, ForeignKey, Index, String, Text, func
from sqlalchemy.dialects.mysql import INTEGER

from app.database.connection import Base


class Company(Base):
    __tablename__ = "companies"
    __table_args__ = (Index("idx_companies_name", "company_name"),)

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    company_name = Column(String(200), nullable=False)
    industry = Column(String(100), nullable=True)
    location = Column(String(255), nullable=True)
    website = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)
    created_by = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_companies_created_by", ondelete="SET NULL", onupdate="CASCADE"),
        nullable=True,
    )
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
        server_onupdate=func.current_timestamp(),
    )
