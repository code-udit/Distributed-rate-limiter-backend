from fastapi import FastAPI

app = FastAPI(
    title="Distributed Rate Limiter"
)


@app.get("/")
def health_check():
    return {
        "message": "Distributed Rate Limiter Running"
    }