from fastapi import FastAPI, Request
import time

from app.utils.logger import logger
from app import models
from app.database import engine
from app.routes import router

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Service")

# Include routes
app.include_router(router, tags=["User & API Monitoring"])


# ✅ Health Check Endpoint
@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "user-service"
    }


# ✅ Root Endpoint
@app.get("/")
def root():
    return {"message": "API is running 🚀"}


# ✅ Logging Middleware (Improved)
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    try:
        response = await call_next(request)
    except Exception as e:
        logger.error(f"Error occurred: {str(e)}")
        raise e

    process_time = time.time() - start_time

    logger.info(
        f"{request.client.host} - "
        f"{request.method} {request.url.path} "
        f"Status: {response.status_code} "
        f"Time: {process_time:.4f}s"
    )

    return response