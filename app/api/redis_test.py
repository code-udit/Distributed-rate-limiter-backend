from fastapi import APIRouter

from app.db.redis_client import redis_client

from app.core.instance import INSTANCE_ID

from app.tasks.analytics_tasks import cleanup_old_logs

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


@router.get("/cleanup-logs")
def cleanup_logs():

    task = cleanup_old_logs.delay()

    return {
        "task_id": task.id
    }