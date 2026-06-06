from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.api_key import router as api_key_router

app = FastAPI(
    title="Distributed Rate Limiter"
)

app.include_router(auth_router)
app.include_router(api_key_router)


@app.get("/")
def health_check():
    return {
        "message": "Distributed Rate Limiter Running"
    }