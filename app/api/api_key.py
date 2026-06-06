from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.session import get_db

from app.schemas.api_key import ApiKeyCreate

from app.models.user import User

from app.services.api_key_service import ApiKeyService

from app.core.dependencies import get_current_user

router = APIRouter(
    prefix="/keys",
    tags=["API Keys"]
)


@router.post("/")
def create_key(
    payload: ApiKeyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return ApiKeyService.create(
        db,
        current_user.id,
        payload.name
    )


@router.get("/")
def get_keys(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return ApiKeyService.get_all(
        db,
        current_user.id
    )


@router.delete("/{api_key_id}")
def delete_key(
    api_key_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted = ApiKeyService.delete(
        db,
        api_key_id,
        current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="API Key not found"
        )

    return {
        "message": "API Key deleted"
    }