from fastapi import FastAPI
from app.health import router as health_router

app = FastAPI(title="FastAPI Template")

app.include_router(health_router)


@app.get("/")
def root():
    return {"status": "ok"}
