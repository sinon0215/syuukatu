from sqlalchemy import Column, DateTime, Index, String, UniqueConstraint, func
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT

from app.database.connection import Base


class SchoolClass(Base):
    __tablename__ = "classes"
    __table_args__ = (UniqueConstraint("school_year", "class_name", name="uq_classes_school_year_name"),)

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    class_name = Column(String(100), nullable=False)
    school_year = Column(SMALLINT(unsigned=True), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
        server_onupdate=func.current_timestamp(),
    )
