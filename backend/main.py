# app/main.py
from fastapi import FastAPI
from app.routers import auth, notes

app = FastAPI()

# Gắn các router vào app
app.include_router(auth.router)
app.include_router(notes.router)

@app.get("/")
def read_root():
    return {"message": "Backend Note App đang hoạt động!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}