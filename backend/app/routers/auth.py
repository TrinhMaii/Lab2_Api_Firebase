# app/routers/auth.py
from fastapi import APIRouter, Depends
from app.dependencies.auth import verify_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.get("/me")
def get_current_user(user=Depends(verify_token)):
    return {"uid": user["uid"], "email": user.get("email")}