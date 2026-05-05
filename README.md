# Lab2_API_Firebase - Your Online Note Board 🐾

Ứng dụng ghi chú cá nhân với giao diện bảng ghim, tích hợp Firebase Authentication và Firestore, xây dựng bằng FastAPI (backend) và Streamlit (frontend).

---

## Thông tin sinh viên

| Thông tin | Chi tiết |
|-----------|----------|
| **Họ và tên** | Trịnh Kim Mai |
| **MSSV** | 24120199 |
| **Lớp** | 24CTT3 |
| **Môn học** | Tư Duy Tính Toán |
| **Giảng viên** | Lê Đức Khoan |

---

## Mô tả hệ thống

Ứng dụng cho phép người dùng đăng ký, đăng nhập bằng Firebase Authentication và quản lý ghi chú cá nhân trên một bảng ghim ảo. Mỗi ghi chú hỗ trợ chọn màu, chọn sticker, ghim lên đầu danh sách, chỉnh sửa và xoá. Dữ liệu được lưu trữ trên Firestore và phân tách theo từng người dùng.

---

## Cấu trúc dự án

```
project/
├── frontend/
│   ├── app.py              
│   └── api_client.py       
├── backend/
│   ├── main.py  
│   └── app/       
│       ├── core/
│       │   └── firebase_config.py
│       ├── routers/
│       │   ├── auth.py
│       │   └── notes.py
│       ├── schemas/
│       │   └── note.py
│       └── dependencies/
│           └── auth.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Cài đặt

### Yêu cầu

- Python **3.10** hoặc **3.11** (khuyến nghị, tránh dùng 3.14+)
- Tài khoản Firebase với Firestore và Authentication đã được bật
- VS Code + extension [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python)

### Các bước cài đặt

**Bước 1 — Clone repository**

```bash
git clone [LINK_GITHUB_CỦA_BẠN]
cd [TÊN_FOLDER]
```

**Bước 2 — Tạo môi trường ảo (venv)**

Trên Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

Trên macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

> Sau khi kích hoạt thành công, terminal sẽ hiển thị `(venv)` ở đầu dòng.

**Bước 3 — Cài đặt thư viện**

```bash
pip install -r requirements.txt
```

**Bước 4 — Cấu hình Firebase**

Tạo file `.env` ở thư mục gốc với nội dung:

```env
FIREBASE_API_KEY=your_firebase_web_api_key
FIREBASE_CREDENTIALS_PATH=path/to/serviceAccountKey.json
```

- `FIREBASE_API_KEY`: lấy từ Firebase Console → Project Settings → General → Web API Key
- `FIREBASE_CREDENTIALS_PATH`: đường dẫn đến file JSON tải về từ Firebase Console → Project Settings → Service Accounts → Generate new private key

---

## Chạy chương trình

Đảm bảo môi trường ảo đã được kích hoạt (`(venv)` hiện ở đầu terminal).

**Chạy Backend**

```bash
cd backend
uvicorn main:app --reload --port 8000
```

Server sẽ khởi động tại: `http://localhost:8000`

**Chạy Frontend** (mở terminal mới)

```bash
cd frontend
streamlit run app.py
```

Giao diện sẽ mở tại: `http://localhost:8501`

Để tắt: nhấn `Ctrl+C`. Để thoát môi trường ảo: gõ `deactivate`.

---

## Hướng dẫn gọi API

### `GET /` — Thông tin hệ thống

```bash
curl http://127.0.0.1:8000/
```

**Response:**
```json
{
  "message": "Backend Note App đang hoạt động!"
}
```

---

### `GET /health` — Kiểm tra trạng thái

```bash
curl http://127.0.0.1:8000/health
```

**Response:**
```json
{
  "status": "ok"
}
```

---

### `GET /auth/me` — Thông tin người dùng hiện tại

```bash
curl http://127.0.0.1:8000/auth/me \
  -H "Authorization: Bearer <id_token>"
```

**Response:**
```json
{
  "uid": "abc123",
  "email": "mai@example.com"
}
```

---

### `POST /notes` — Tạo ghi chú mới

```bash
curl -X POST http://127.0.0.1:8000/notes \
  -H "Authorization: Bearer <id_token>" \
  -H "Content-Type: application/json" \
  -d '{"content": "Hôm nay trời đẹp!", "color": "#FFD1DC", "sticker": "🌸"}'
```

**Response:**
```json
{
  "message": "Đã tạo",
  "id": "note_document_id"
}
```

---

### `GET /notes` — Lấy danh sách ghi chú

```bash
curl http://127.0.0.1:8000/notes \
  -H "Authorization: Bearer <id_token>"
```

**Response:**
```json
{
  "notes": [
    {
      "id": "abc123",
      "content": "Hôm nay trời đẹp!",
      "color": "#FFD1DC",
      "sticker": "🌸",
      "is_pinned": false,
      "created_at": "15:30 - 04/05/2026"
    }
  ]
}
```

---

### `PUT /notes/{note_id}` — Cập nhật ghi chú

```bash
curl -X PUT http://127.0.0.1:8000/notes/abc123 \
  -H "Authorization: Bearer <id_token>" \
  -H "Content-Type: application/json" \
  -d '{"content": "Nội dung mới", "color": "#FFD1DC", "sticker": "⭐"}'
```

**Response:**
```json
{
  "message": "Thành công"
}
```

---

### `DELETE /notes/{note_id}` — Xoá ghi chú

```bash
curl -X DELETE http://127.0.0.1:8000/notes/abc123 \
  -H "Authorization: Bearer <id_token>"
```

**Response:**
```json
{
  "message": "Đã xóa"
}
```

---

### `PATCH /notes/{note_id}/pin` — Ghim / Bỏ ghim ghi chú

```bash
curl -X PATCH http://127.0.0.1:8000/notes/abc123/pin \
  -H "Authorization: Bearer <id_token>"
```

**Response:**
```json
{
  "message": "Đã cập nhật"
}
```

---

## Video Demo

> Link video: https://drive.google.com/file/d/138FWk2taEPqZXy_8ZQdjkBRjDPP6dQ4H/view?usp=sharing