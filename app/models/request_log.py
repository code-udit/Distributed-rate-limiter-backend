from sqlalchemy import Column, Integer, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base

from sqlalchemy import String
from sqlalchemy import Float


class RequestLog(Base):
    __tablename__ = "request_logs"

    id = Column(Integer, primary_key=True)

    api_key_id = Column(
        Integer,
        ForeignKey("api_keys.id")
    )

    allowed = Column(Boolean)

    timestamp = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    api_key = relationship(
        "ApiKey",
        back_populates="request_logs"
    )

    algorithm = Column(
        String,
        nullable=False
    )

    latency = Column(
        Float,
        nullable=False
    )