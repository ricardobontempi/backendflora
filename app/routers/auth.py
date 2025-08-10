from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import LoginRequest, Token
from ..crud import authenticate_user
from ..security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
  user = authenticate_user(db, payload.email, payload.password)
  if not user:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Email ou senha inválidos")
  token = create_access_token(subject=user.email)
  return {"access_token": token, "token_type": "bearer"}
