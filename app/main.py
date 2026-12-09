
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app.api.router import api_router

# Import models so SQLAlchemy registers their tables.
import app.models


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Development-only table initialization.
    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered Enterprise IT Helpdesk System",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "message": "Welcome to Enterprise IT Helpdesk API",
        "version": "0.1.0"
    }