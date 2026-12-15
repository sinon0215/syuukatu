from sqlalchemy import Column, DateTime, ForeignKey, Index, String, UniqueConstraint, func
from sqlalchemy.dialects.mysql import CHAR, INTEGER

from app.database.connection import Base


class AuthSession(Base):
    __tablename__ = "auth_sessions"
    __table_args__ = (
        UniqueConstraint("token_hash", name="uq_auth_sessions_token_hash"),
        Index("idx_auth_sessions_user", "user_id"),
        Index("idx_auth_sessions_expires", "expires_at"),
    )

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    user_id = Column(
        INTEGER(unsigned=True),
        ForeignKey("users.id", name="fk_auth_sessions_user", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    token_hash = Column(CHAR(64), nullable=False)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.current_timestamp())
