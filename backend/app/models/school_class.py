from sqlalchemy import Column, DateTime, Integer, SmallInteger, String, UniqueConstraint, func
from app.database.connection import Base


class SchoolClass(Base):
    __tablename__ = "classes"
    __table_args__ = (UniqueConstraint("school_year", "class_name", name="uq_classes_school_year_name"),)

    id = Column(Integer, primary_key=True, autoincrement=True)
    class_name = Column(String(100), nullable=False)
    school_year = Column(SmallInteger, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(DateTime, nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
