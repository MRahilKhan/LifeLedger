from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.dependencies import get_db

from app.api.routes.auth import router as auth_router
from app.api.routes.documents import router as documents_router
from app.api.routes.categories import router as categories_router
from app.api.routes.notifications import router as notifications_router

from app.services.scheduler_service import (
    start_scheduler,
    stop_scheduler
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()

    try:
        yield
    finally:
        stop_scheduler()


app = FastAPI(
    title="LifeLedger API",
    description="Personal Document and Expiry Management System",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth_router)
app.include_router(documents_router)
app.include_router(categories_router)
app.include_router(notifications_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to LifeLedger!",
        "status": "Running successfully"
    }


@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))

    return {
        "message": "Database connected successfully!",
        "database_test": result.scalar()
    }