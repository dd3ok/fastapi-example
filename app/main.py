from fastapi import FastAPI
from app.api.v1.endpoints import users
from app.models.user import Base
from app.core.db import engine

app = FastAPI(title="User API Service")

# 라우터 등록
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])

@app.get("/ping")
async def ping():
    return {"message": "pong"}

    from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(debug=settings.DEBUG)

@app.get("/env")
def read_env():
    return {"DATABASE_URL": settings.DATABASE_URL, "DEBUG": settings.DEBUG}