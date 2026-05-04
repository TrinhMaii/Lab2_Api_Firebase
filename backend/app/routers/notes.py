from fastapi import APIRouter, Depends, HTTPException
from firebase_admin import firestore
from app.core.firebase_config import db
from app.dependencies.auth import verify_token
from app.schemas.note import NoteSchema
from datetime import datetime, timedelta

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.post("/")
def create_note(note: NoteSchema, user=Depends(verify_token)):
    doc_ref = db.collection("notes").document()
    doc_ref.set({
        "uid": user["uid"],
        "content": note.content,
        "color": note.color,
        "sticker": note.sticker if note.sticker else "📌",
        "is_pinned": False,
        "created_at": firestore.SERVER_TIMESTAMP
    })
    return {"message": "Đã tạo", "id": doc_ref.id}

@router.get("/")
def get_notes(user=Depends(verify_token)):
    try:
        notes_ref = db.collection("notes").where("uid", "==", user["uid"]).stream()
        raw_notes = []
        for doc in notes_ref:
            data = doc.to_dict()
            data['id'] = doc.id
            raw_notes.append(data)
        
        # SỬA LỖI: Chuyển về timestamp (float) để so sánh an toàn, không bị lệch múi giờ[cite: 10]
        raw_notes.sort(key=lambda x: x.get('created_at').timestamp() if x.get('created_at') else 0, reverse=True)
        raw_notes.sort(key=lambda x: (not x.get('is_pinned', False), -(x.get('created_at').timestamp() if x.get('created_at') else 0)))
        
        processed_notes = []
        for note in raw_notes:
            ts = note.get("created_at")
            # Cộng 7 tiếng để đúng giờ Việt Nam[cite: 10]
            time_str = (ts + timedelta(hours=7)).strftime("%H:%M - %d/%m/%Y") if ts else "Vừa xong"
            
            processed_notes.append({
                "id": note['id'],
                "content": note.get("content"),
                "color": note.get("color", "#FFFFFF"),
                "sticker": note.get("sticker", "📌"),
                "is_pinned": note.get("is_pinned", False),  # ✅ Fix: trả về trạng thái ghim
                "created_at": time_str
            })
        return {"notes": processed_notes}
    except Exception as e:
        # Trả về lỗi chi tiết để debug nếu có biến cố[cite: 10]
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{note_id}")
def update_note(note_id: str, note: NoteSchema, user=Depends(verify_token)):
    note_ref = db.collection("notes").document(note_id)
    doc = note_ref.get()
    if not doc.exists or doc.to_dict().get("uid") != user["uid"]:
        raise HTTPException(status_code=403, detail="Không có quyền")
    note_ref.update({"content": note.content, "color": note.color, "sticker": note.sticker if note.sticker else "📌"})
    return {"message": "Thành công"}

@router.delete("/{note_id}")
def delete_note(note_id: str, user=Depends(verify_token)):
    note_ref = db.collection("notes").document(note_id)
    doc = note_ref.get()
    if not doc.exists or doc.to_dict().get("uid") != user["uid"]:
        raise HTTPException(status_code=403, detail="Không có quyền")
    note_ref.delete()
    return {"message": "Đã xóa"}

@router.patch("/{note_id}/pin") # Endpoint mới để ghim/bỏ ghim[cite: 5]
def toggle_pin(note_id: str, user=Depends(verify_token)):
    note_ref = db.collection("notes").document(note_id)
    doc = note_ref.get()
    if not doc.exists or doc.to_dict().get("uid") != user["uid"]:
        raise HTTPException(status_code=403, detail="Không có quyền")
    current_status = doc.to_dict().get("is_pinned", False)
    note_ref.update({"is_pinned": not current_status})
    return {"message": "Đã cập nhật"}