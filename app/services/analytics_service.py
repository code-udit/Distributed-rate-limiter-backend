from sqlalchemy.orm import Session

from app.models.request_log import RequestLog


class AnalyticsService:

    @staticmethod
    def log_request(
        db: Session,
        api_key_id: int,
        algorithm: str,
        allowed: bool,
        latency: float
    ):
        log = RequestLog(
            api_key_id=api_key_id,
            allowed=allowed,
            algorithm=algorithm,
            latency=latency
        )

        db.add(log)
        db.commit()
