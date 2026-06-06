from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base


class ApiKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    key = Column(
        String,
        unique=True,
        nullable=False
    )

    name = Column(String, nullable=False)

    status = Column(
        String,
        default="active"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    user = relationship(
        "User",
        back_populates="api_keys"
    )

    rate_limit_configs = relationship(
        "RateLimitConfig",
        back_populates="api_key"
    )

    request_logs = relationship(
        "RequestLog",
        back_populates="api_key"
    )