from pydantic import BaseModel


class RateLimitRequest(BaseModel):
    api_key: str