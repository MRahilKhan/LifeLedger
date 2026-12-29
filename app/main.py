from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.dependencies import get_db

from app.api.routes.auth import router as auth_router
from app.api.routes.documents import router as documents_router
from app.api.routes.categories import router as categories_router

app = FastAPI(
    title="LifeLedger API",
    description="Personal Document and Expiry Management System",
    version="1.0.0"
    
)
app.include_router(auth_router)
app.include_router(documents_router)
app.include_router(categories_router)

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

