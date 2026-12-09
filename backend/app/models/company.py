from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, func
from app.database.connection import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_name = Column(String(200), nullable=False)
    industry = Column(String(100))
    location = Column(String(255))
    website = Column(String(500))
    description = Column(Text)
    created_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL", onupdate="CASCADE"))
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
