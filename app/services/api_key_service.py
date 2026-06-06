import secrets

from sqlalchemy.orm import Session

from app.models.api_key import ApiKey


class ApiKeyService:

    @staticmethod
    def generate_key():
        return f"rl_{secrets.token_hex(16)}"

    @staticmethod
    def create(
        db: Session,
        user_id: int,
        name: str
    ):
        api_key = ApiKey(
            user_id=user_id,
            name=name,
            key=ApiKeyService.generate_key()
        )

        db.add(api_key)
        db.commit()
        db.refresh(api_key)

        return api_key

    @staticmethod
    def get_all(
        db: Session,
        user_id: int
    ):
        return (
            db.query(ApiKey)
            .filter(ApiKey.user_id == user_id)
            .all()
        )

    @staticmethod
    def delete(
        db: Session,
        api_key_id: int,
        user_id: int
    ):
        api_key = (
            db.query(ApiKey)
            .filter(
                ApiKey.id == api_key_id,
                ApiKey.user_id == user_id
            )
            .first()
        )

        if not api_key:
            return False

        db.delete(api_key)
        db.commit()

        return True