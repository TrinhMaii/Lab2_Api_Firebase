# app/core/firebase_config.py
import os
import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv

load_dotenv()
cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH")

if not cred_path:
    raise ValueError("Chưa cấu hình FIREBASE_CREDENTIALS_PATH trong file .env")

# Đảm bảo Firebase chỉ khởi tạo 1 lần
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)

db = firestore.client()