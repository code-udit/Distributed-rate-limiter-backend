from app.db.session import SessionLocal
from app.models.request_log import RequestLog
from app.models.api_key import ApiKey


class AnalyticsService:

    @staticmethod
    def log_request(
        api_key: str,
        algorithm: str,
        allowed: bool,
        latency: float
    ):
        
        print("Analytics called")
        print(api_key)
        db = SessionLocal()

        try:
            api_key_record = (
                db.query(ApiKey)
                .filter(ApiKey.key == api_key)
                .first()
            )

            if not api_key_record:
                return

            log = RequestLog(
                api_key_id=api_key_record.id,
                allowed=allowed,
                algorithm=algorithm,
                latency=latency
            )

            db.add(log)
            db.commit()

        finally:
            db.close()