from fastapi import APIRouter

from app.db.session import SessionLocal
from app.models.request_log import RequestLog

from sqlalchemy import func

from fastapi import Query

from fastapi import HTTPException


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/overview")
def analytics_overview():

    db = SessionLocal()

    try:

        total_requests = (
            db.query(RequestLog)
            .count()
        )

        allowed_requests = (
            db.query(RequestLog)
            .filter(
                RequestLog.allowed == True
            )
            .count()
        )

        blocked_requests = (
            db.query(RequestLog)
            .filter(
                RequestLog.allowed == False
            )
            .count()
        )

        return {
            "total_requests": total_requests,
            "allowed_requests": allowed_requests,
            "blocked_requests": blocked_requests
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        db.close()




@router.get("/usage")
@router.get("/usage")
def analytics_usage(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    algorithm: str | None = None
):

    db = SessionLocal()

    try:

        query = db.query(
            RequestLog
        )

        if algorithm:

            query = query.filter(
                RequestLog.algorithm == algorithm
            )

        logs = (
            query
            .offset(skip)
            .limit(limit)
            .all()
        )

        return [
            {
                "id": log.id,
                "api_key_id": log.api_key_id,
                "algorithm": log.algorithm,
                "allowed": log.allowed,
                "latency": log.latency,
                "timestamp": log.timestamp
            }
            for log in logs
        ]

    finally:
        db.close()



@router.get("/trends")
def analytics_trends():

    db = SessionLocal()

    try:

        result = (
            db.query(
                RequestLog.algorithm,
                func.count(RequestLog.id)
            )
            .group_by(
                RequestLog.algorithm
            )
            .all()
        )

        return [
            {
                "algorithm": row[0],
                "requests": row[1]
            }
            for row in result
        ]

    finally:
        db.close()