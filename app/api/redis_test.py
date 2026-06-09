from fastapi import APIRouter

from app.db.redis_client import redis_client

router = APIRouter(
    prefix="/redis",
    tags=["Redis Test"]
)


@router.get("/ping")
def ping():
    redis_client.set("test", "working")

    value = redis_client.get("test")

    return {
        "redis": value
    }