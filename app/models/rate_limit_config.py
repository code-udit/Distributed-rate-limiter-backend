from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base


class RateLimitConfig(Base):
    __tablename__ = "rate_limit_configs"

    id = Column(Integer, primary_key=True)

    api_key_id = Column(
        Integer,
        ForeignKey("api_keys.id")
    )

    algorithm = Column(String, nullable=False)

    limit = Column(Integer, nullable=False)

    window = Column(Integer, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    api_key = relationship(
        "ApiKey",
        back_populates="rate_limit_configs"
    )