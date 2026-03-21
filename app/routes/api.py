from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.utils import security   
from app.services.api_checker import check_api_health

router = APIRouter()

# =========================
# AUTH ROUTES
# =========================

@router.post("/signup")
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = models.User(
        email=user.email,
        password=security.hash_password(user.password)   # ✅ FIXED
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created successfully"}

@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user or not security.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = security.create_token({"sub": db_user.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }
# =========================
# API MONITORING ROUTES
# =========================

@router.post("/add-api", response_model=schemas.APIResponse)
def add_api(api: schemas.APICreate, db: Session = Depends(get_db)):
    new_api = models.API(
        url=api.url,
        user_id=1  # TEMP → will replace with JWT user later
    )

    db.add(new_api)
    db.commit()
    db.refresh(new_api)

    return new_api


@router.get("/check-api")
def check_api(url: str):
    result = check_api_health(url)
    return result


@router.get("/api-status", response_model=list[schemas.APIResponse])
def get_all_apis(db: Session = Depends(get_db)):
    apis = db.query(models.API).all()
    return apis