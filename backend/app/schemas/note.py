# app/schemas/note.py
from pydantic import BaseModel
from typing import Optional

class NoteSchema(BaseModel):
    content: str
    color: Optional[str] = "#FFFFFF"
    sticker: Optional[str] = "📌"   # ← Thêm trường sticker
    is_pinned: Optional[bool] = False

class Note(BaseModel):
    content: str
    color: Optional[str] = "#FFFFFF"
    sticker: Optional[str] = "📌"