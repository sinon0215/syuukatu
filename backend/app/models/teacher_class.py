from sqlalchemy import Column, DateTime, ForeignKey, Index, UniqueConstraint, func
from sqlalchemy.dialects.mysql import INTEGER
from sqlalchemy.orm import relationship

from app.database.connection import Base


class TeacherClass(Base):
    __tablename__ = "teacher_classes"
    __table_args__ = (
        UniqueConstraint("teacher_id", "class_id", name="uq_teacher_classes_pair"),
        Index("idx_teacher_classes_class", "class_id"),
    )

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    teacher_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_teacher_classes_teacher", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    class_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("classes.id", name="fk_teacher_classes_class", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())

    teacher = relationship("User", back_populates="teacher_class_links", foreign_keys=[teacher_id])
    school_class = relationship("SchoolClass")
