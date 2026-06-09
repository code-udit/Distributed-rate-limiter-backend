from datetime import datetime
from datetime import timedelta

from app.core.celery_app import celery_app
from app.db.session import SessionLocal
from app.models.request_log import RequestLog


@celery_app.task
def cleanup_old_logs():

    db = SessionLocal()

    try:

        cutoff = (
            datetime.utcnow()
            - timedelta(days=30)
        )

        deleted = (
            db.query(RequestLog)
            .filter(
                RequestLog.timestamp < cutoff
            )
            .delete()
        )

        db.commit()

        print(
            f"Deleted {deleted} old logs"
        )

        return deleted

    finally:
        db.close()