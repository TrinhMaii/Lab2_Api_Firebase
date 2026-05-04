# app/dependencies/auth.py
from fastapi import HTTPException, Header
from firebase_admin import auth

def verify_token(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token không hợp lệ")
    
    token = authorization.split("Bearer ")[1]
    try:
        decoded_token = auth.verify_id_token(token)
        return decoded_token 
    except Exception:
        raise HTTPException(status_code=401, detail="Xác thực thất bại, vui lòng đăng nhập lại")