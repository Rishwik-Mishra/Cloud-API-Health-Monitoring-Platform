from fastapi import FastAPI
from app import models
from app.database import engine
from app.routes import router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Service")

app.include_router(router, tags=["User & API Monitoring"])

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "user-service"
    }

@app.get("/")
def root():
    return {"message": "API is running 🚀"}