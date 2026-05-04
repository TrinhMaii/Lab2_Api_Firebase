import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_BASE = "http://localhost:8000"
FIREBASE_API_KEY = os.getenv("FIREBASE_API_KEY")

# --- XÁC THỰC FIREBASE TRỰC TIẾP TỪ FRONTEND ---
def signup(email: str, password: str):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={FIREBASE_API_KEY}"
    r = requests.post(url, json={"email": email, "password": password, "returnSecureToken": True})
    r.raise_for_status()
    return r.json()

def login(email: str, password: str):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}"
    r = requests.post(url, json={"email": email, "password": password, "returnSecureToken": True})
    r.raise_for_status()
    return r.json()

# --- GỌI API BACKEND ---
def get_notes(id_token: str):
    r = requests.get(
        f"{API_BASE}/notes",
        headers={"Authorization": f"Bearer {id_token}"}
    )
    r.raise_for_status()
    return r.json()

def create_note(id_token: str, content: str, color: str, sticker: str = "📌"):
    r = requests.post(
        f"{API_BASE}/notes",
        json={"content": content, "color": color, "sticker": sticker},
        headers={"Authorization": f"Bearer {id_token}"}
    )
    r.raise_for_status()
    return r.json()

def update_note(id_token: str, note_id: str, content: str, color: str, sticker: str = "📌"):
    r = requests.put(
        f"{API_BASE}/notes/{note_id}",
        json={"content": content, "color": color, "sticker": sticker},
        headers={"Authorization": f"Bearer {id_token}"}
    )
    r.raise_for_status()
    return r.json()

def delete_note(id_token: str, note_id: str):
    r = requests.delete(
        f"{API_BASE}/notes/{note_id}",
        headers={"Authorization": f"Bearer {id_token}"}
    )
    r.raise_for_status()
    return r.json()

def toggle_pin(id_token: str, note_id: str):
    r = requests.patch(f"{API_BASE}/notes/{note_id}/pin", headers={"Authorization": f"Bearer {id_token}"})
    r.raise_for_status()
    return r.json()