from fastapi import FastAPI
from app import models
from app.database import engine
from app.routes import router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Service")

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "healthy"}