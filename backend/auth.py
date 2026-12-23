"""
Authentication file for users of the QAQCMin 
"""

import os
from datetime import datetime, timedelta, timezone
from fastapi import Depends, FastAPI, HTTPException, status, APIRouter
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
import psycopg
from psycopg.rows import dict_row
from pydantic import BaseModel, EmailStr
from pwdlib import PasswordHash

DATABASE_URL = os.environ["DATABASE_URL"]
JWT_SECRET = os.environ.get("JWT_SECRET", "change-it-in-prod")
JWT_ALG = "HS256"
TOKEN_EXPIRE_HOURS = 12

password_hash = PasswordHash.recommended() 
security = HTTPBearer()
router = APIRouter(prefix="/auth", tags=["auth"])

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str

class LoginRequest(BaseModel):
    username: str
    password: str

def create_access_token(user_id: int, username: str, role: str) -> str:
    payload = {
        "sub": str(user_id),
        "username": username,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(hours=TOKEN_EXPIRE_HOURS),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)



def get_current_user(creds: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    try:
        payload = jwt.decode(creds.credentials, JWT_SECRET, algorithms=[JWT_ALG])
        return {
            "id": int(payload["sub"]),
            "username": payload["username"],
            "role": payload["role"],
        }
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

def require_geologist(user: dict = Depends(get_current_user)) -> dict:
    """
    Set the geologist role as required to some functions
    """
    if user["role"] != "geologist":
        raise HTTPException(status_code=403, detail="Geologists only")
    return user

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(data: RegisterRequest):
    if len(data.password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")  

    pw_hash = password_hash.hash(data.password)
    safe_role = "viewer"

    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            try:
                cur.execute(
                    """
                    INSERT INTO users (username, email, password_hash, role)
                    VALUES (%s, %s, %s, %s)
                    RETURNING id, username, email, role
                    """,
                    (data.username.strip(), data.email.lower(), pw_hash, safe_role),
                )
                user = cur.fetchone()
                conn.commit()
            except psycopg.errors.UniqueViolation:
                conn.rollback()
                raise HTTPException(status_code=409, detail="Username or email already exists")

    return {"user": user}

@router.post("/login")
def login(data: LoginRequest):
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, username, password_hash, role, is_active
                FROM users
                WHERE username = %s
                """,
                (data.username.strip(),),
            )
            user = cur.fetchone()

    if not user or not user["is_active"] or not password_hash.verify(data.password, user["password_hash"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(user["id"], user["username"], user["role"])
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {"id": user["id"], "username": user["username"], "role": user["role"]},
    }

@router.get("/me")
def me(current_user: dict = Depends(get_current_user)):
    return current_user