from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.schemas.user import UserCreate
from app.models.user import User
from app.core.database import SessionLocal
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    verify_refresh_token,
    get_current_user,
)

router = APIRouter(prefix="/auth")


class RefreshRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    u = User(email=user.email, password=hash_password(user.password), role=user.role)
    db.add(u); db.commit()
    return {"msg": "registered"}

@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    u = db.query(User).filter(User.email == user.email).first()
    if not u or not verify_password(user.password, u.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access = create_access_token({"id": u.id, "role": u.role, "email": u.email})
    refresh = create_refresh_token({"id": u.id, "role": u.role, "email": u.email})
    return TokenResponse(access_token=access, refresh_token=refresh).dict()


@router.post("/refresh")
def refresh_token(req: RefreshRequest):
    payload = verify_refresh_token(req.refresh_token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
    # create a new access token
    access = create_access_token({"id": payload.get("id"), "role": payload.get("role"), "email": payload.get("email")})
    refresh = create_refresh_token({"id": payload.get("id"), "role": payload.get("role"), "email": payload.get("email")})
    return TokenResponse(access_token=access, refresh_token=refresh).dict()


@router.get("/me")
def me(current: dict = Depends(get_current_user)):
    # return a safe subset of user info from token
    return {"id": current.get("id"), "email": current.get("email"), "role": current.get("role")}
