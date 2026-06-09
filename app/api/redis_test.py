from fastapi import APIRouter

from app.db.redis_client import redis_client

from app.core.instance import INSTANCE_ID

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

@router.get("/instance")
def instance():
    return {
        "instance_id": INSTANCE_ID
    }   