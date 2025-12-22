from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from jose.exceptions import JWTError
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY = "secret123"
ALGORITHM = "HS256"
# Access tokens short-lived (minutes)
ACCESS_TOKEN_EXPIRE_MINUTES = 60
# Refresh tokens longer-lived (days)
REFRESH_TOKEN_EXPIRE_DAYS = 7

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def _decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = _decode_token(token)
    if not payload or payload.get("type") != "access":
        raise credentials_exception
    return payload

def require_role(role: str):
    def _require(current: dict = None):
        # current will be injected by Depends(get_current_user) when used
        if current is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
        if current.get("role") != role:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient privileges")
        return current
    return _require

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def hash_password(p):
    return pwd_context.hash(p)

def verify_password(p, hp):
    return pwd_context.verify(p, hp)

def _ensure_sub(to_encode: dict, data: dict):
    if "sub" not in to_encode:
        if "email" in data:
            to_encode["sub"] = data.get("email")
        elif "id" in data:
            to_encode["sub"] = str(data.get("id"))
    return to_encode


def create_access_token(data: dict, expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES):
    to_encode = data.copy()
    to_encode["type"] = "access"
    to_encode = _ensure_sub(to_encode, data)
    to_encode["exp"] = datetime.utcnow() + timedelta(minutes=expires_minutes)
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def create_refresh_token(data: dict, expires_days: int = REFRESH_TOKEN_EXPIRE_DAYS):
    to_encode = data.copy()
    to_encode["type"] = "refresh"
    to_encode = _ensure_sub(to_encode, data)
    to_encode["exp"] = datetime.utcnow() + timedelta(days=expires_days)
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def verify_refresh_token(token: str):
    payload = _decode_token(token)
    if not payload or payload.get("type") != "refresh":
        return None
    return payload
