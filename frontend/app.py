import streamlit as st
import streamlit.components.v1 as components
from api_client import signup, login, get_notes, create_note, update_note, delete_note, toggle_pin

st.set_page_config(page_title="Bảng Ghim 🐾", layout="wide")

# ===================== KHỞI TẠO SESSION STATE =====================
if "user" not in st.session_state:
    st.session_state.user = None
if "show_signup" not in st.session_state:
    st.session_state.show_signup = False
# FIX BUG ĐĂNG NHẬP: Dùng staging variable để tránh double-render
if "_login_result" not in st.session_state:
    st.session_state._login_result = None

# Nếu có kết quả login từ lần render trước → apply ngay đầu render này
if st.session_state._login_result is not None:
    st.session_state.user = st.session_state._login_result
    st.session_state._login_result = None

# ===================== STICKER OPTIONS =====================
STICKERS = {
    "📌 Ghim đỏ": "📌",
    "🌸 Hoa anh đào": "🌸",
    "⭐ Ngôi sao": "⭐",
    "🌈 Cầu vồng": "🌈",
    "🦋 Bướm": "🦋",
    "🍀 Cỏ 4 lá": "🍀",
    "🎀 Nơ": "🎀",
    "🌙 Mặt trăng": "🌙",
    "☁️ Mây": "☁️",
    "🍓 Dâu tây": "🍓",
    "🌻 Hoa hướng dương": "🌻",
    "🐱 Mèo": "🐱",
    "🐻 Gấu": "🐻",
    "🦊 Cáo": "🦊",
    "🐰 Thỏ": "🐰",
    "✨ Lấp lánh": "✨",
    "💖 Tim hồng": "💖",
    "🎵 Nốt nhạc": "🎵",
}

STICKER_LIST = list(STICKERS.values())

# ===================== CSS =====================
if not st.session_state.user:
    st.markdown("""
        <style>
        @import url('https://fonts.bunny.net/css?family=nunito:400,600,700,800');

        .stApp {
            background: linear-gradient(135deg, #fce4ec 0%, #f8bbd0 40%, #e1bee7 100%);
            font-family: 'Nunito', sans-serif;
        }
        [data-testid="stForm"] {
            background: rgba(255,255,255,0.85);
            backdrop-filter: blur(12px);
            padding: 40px 36px !important;
            border-radius: 24px;
            box-shadow: 0 20px 60px rgba(233,30,99,0.15), 0 2px 8px rgba(0,0,0,0.06);
            border: 1.5px solid rgba(255,255,255,0.9);
        }
        .login-header {
            text-align: center;
            font-family: 'Nunito', sans-serif;
            font-weight: 800;
            color: #c2185b;
            margin-bottom: 8px;
            font-size: 1.6rem;
        }
        .pet-guardian {
            font-size: 90px;
            text-align: center;
            display: block;
            margin: 0 auto 10px;
            animation: bounce 2.5s ease-in-out infinite;
        }
        @keyframes bounce {
            0%, 100% { transform: translateY(0) rotate(-3deg); }
            50% { transform: translateY(-18px) rotate(3deg); }
        }
        .subtitle {
            text-align: center;
            color: #ec407a;
            font-size: 0.9rem;
            margin-bottom: 24px;
            font-family: 'Nunito', sans-serif;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        @import url('https://fonts.bunny.net/css?family=caveat:500,700|nunito:500,700,800');

        /* Nền phòng */
        .stApp {
            background-color: #f0ebe3;
            background-image:
                repeating-linear-gradient(0deg, transparent, transparent 39px, rgba(180,160,130,0.15) 39px, rgba(180,160,130,0.15) 40px),
                repeating-linear-gradient(90deg, transparent, transparent 39px, rgba(180,160,130,0.15) 39px, rgba(180,160,130,0.15) 40px);
        }

        /* BẢNG CORK */
        [data-testid="stMainBlockContainer"] {
            background-color: #c8956c;
            background-image:
                url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='4' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0.3'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23noise)' opacity='0.35'/%3E%3C/svg%3E"),
                radial-gradient(ellipse at 20% 30%, #d4a574 0%, transparent 50%),
                radial-gradient(ellipse at 80% 70%, #b8805a 0%, transparent 50%),
                radial-gradient(ellipse at 60% 20%, #c9956d 0%, transparent 40%);
            background-size: 200px 200px, 100% 100%, 100% 100%, 100% 100%;
            border: 22px solid #6b3d1e;
            border-radius: 6px;
            padding: 55px 45px !important;
            box-shadow:
                inset 0 0 80px rgba(0,0,0,0.25),
                inset 0 0 20px rgba(100,60,20,0.3),
                0 15px 40px rgba(0,0,0,0.35),
                0 3px 10px rgba(0,0,0,0.2);
            margin: 24px auto !important;
            max-width: 96% !important;
            position: relative;
        }

        /* Viền khung gỗ texture */
        [data-testid="stMainBlockContainer"]::before {
            content: '';
            position: absolute;
            inset: -22px;
            border-radius: 6px;
            background:
                repeating-linear-gradient(
                    92deg,
                    transparent 0px, transparent 8px,
                    rgba(255,255,255,0.04) 8px, rgba(255,255,255,0.04) 9px
                );
            pointer-events: none;
        }

        /* Sticky note CHƯA ghim */
        .sticky-note {
            padding: 22px 20px 36px 20px;
            border-radius: 2px;
            box-shadow:
                6px 6px 0px rgba(0,0,0,0.2),
                8px 10px 20px rgba(0,0,0,0.3);
            margin-bottom: 28px;
            min-height: 175px;
            position: relative;
            border-top: 1px solid rgba(255,255,255,0.5);
            transition: transform 0.25s cubic-bezier(.34,1.56,.64,1), box-shadow 0.25s;
            opacity: 0.88;
        }
        .sticky-note:hover {
            transform: rotate(1.5deg) scale(1.03) translateY(-4px);
            box-shadow: 10px 14px 28px rgba(0,0,0,0.4);
            z-index: 10;
            opacity: 1;
        }

        /* Sticky note ĐÃ GHIM — nổi bật hơn hẳn */
        .sticky-note.pinned {
            opacity: 1;
            box-shadow:
                6px 6px 0px rgba(0,0,0,0.25),
                10px 14px 30px rgba(0,0,0,0.45),
                0 0 0 3px rgba(255,255,255,0.6);
            border-top: 3px solid rgba(255,255,255,0.8);
            z-index: 5;
        }
        .sticky-note.pinned:hover {
            transform: rotate(0.5deg) scale(1.04) translateY(-5px);
        }

        /* Badge "GHIM" góc trên trái */
        .pin-badge {
            position: absolute;
            top: 8px;
            left: 8px;
            background: rgba(220,38,38,0.85);
            color: white;
            font-size: 9px;
            font-weight: 800;
            font-family: 'Nunito', sans-serif;
            padding: 2px 6px;
            border-radius: 4px;
            letter-spacing: 0.5px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.3);
        }

        /* Tape strip ở đầu note */
        .sticky-note::before {
            content: '';
            position: absolute;
            top: -12px;
            left: 50%;
            transform: translateX(-50%);
            width: 50px;
            height: 22px;
            background: rgba(255,255,255,0.45);
            border-radius: 2px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.15);
        }

        .sticker-icon {
            position: absolute;
            top: -22px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 36px;
            z-index: 10;
            filter: drop-shadow(2px 3px 3px rgba(0,0,0,0.35));
        }
        /* Vùng nội dung nền trắng */
        .note-content-wrap {
            background: rgba(255, 255, 255, 0.82);
            border-radius: 6px;
            padding: 12px 14px;
            margin: 10px 0 8px 0;
            box-shadow: inset 0 1px 3px rgba(0,0,0,0.06);
            min-height: 70px;
        }
        .note-content {
            font-family: 'Caveat', cursive;
            font-size: 21px;
            color: #1a1a1a;
            line-height: 1.45;
            word-break: break-word;
        }
        .note-date {
            font-size: 10px;
            color: rgba(0,0,0,0.4);
            position: absolute;
            bottom: 10px;
            right: 14px;
            font-family: 'Nunito', sans-serif;
        }

        /* Header */
        .board-header {
            font-family: 'Nunito', sans-serif;
            font-weight: 800;
            font-size: 1.9rem;
            color: #fff;
            text-shadow: 2px 3px 6px rgba(0,0,0,0.4);
            margin-bottom: 0;
        }

        /* Buttons */
        .stButton > button {
            background: rgba(255,255,255,0.75) !important;
            border: 1.5px solid rgba(100,60,20,0.4) !important;
            border-radius: 8px !important;
            font-size: 16px !important;
            transition: all 0.15s !important;
            box-shadow: 0 2px 5px rgba(0,0,0,0.15) !important;
        }
        .stButton > button:hover {
            background: rgba(255,255,255,0.95) !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2) !important;
        }
        /* Sticker picker grid */
        .sticker-grid {
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 8px;
            margin: 10px 0;
        }
        .sticker-btn {
            font-size: 26px;
            background: rgba(255,255,255,0.6);
            border: 2px solid transparent;
            border-radius: 10px;
            cursor: pointer;
            padding: 6px;
            text-align: center;
            transition: all 0.15s;
        }
        .sticker-btn:hover { background: white; transform: scale(1.2); }
        .sticker-btn.selected { border-color: #e91e63; background: #fce4ec; }

        /* Empty board */
        .empty-board {
            text-align: center;
            color: rgba(255,255,255,0.7);
            font-family: 'Caveat', cursive;
            font-size: 1.5rem;
            padding: 60px 0;
            text-shadow: 1px 2px 4px rgba(0,0,0,0.2);
        }
        </style>
    """, unsafe_allow_html=True)


# ===================== MÀN HÌNH CHÍNH =====================
if st.session_state.user:
    col_t, col_a = st.columns([4, 1])
    with col_t:
        st.markdown('<div class="board-header">📍 Bảng Ghi Chú 🐾</div>', unsafe_allow_html=True)
    with col_a:
        with st.popover("➕ Thêm Note", use_container_width=True):
            with st.form("new_note", clear_on_submit=True):
                content = st.text_area("Hôm nay có gì mới? 🌸", height=100)
                color = st.color_picker("Màu giấy", "#FFD1DC")

                # Sticker picker
                st.markdown("**Chọn sticker:**")
                sticker_names = list(STICKERS.keys())
                # Chia thành 3 cột để chọn
                chosen_sticker = st.selectbox(
                    "Sticker",
                    options=sticker_names,
                    format_func=lambda x: x,
                    label_visibility="collapsed"
                )

                if st.form_submit_button("📌 Ghim lên bảng!", use_container_width=True):
                    if content.strip():
                        sticker_emoji = STICKERS[chosen_sticker]
                        create_note(
                            st.session_state.user["idToken"],
                            content,
                            color,
                            sticker_emoji
                        )
                        st.rerun()
                    else:
                        st.warning("Viết gì đó đã nào!")

        if st.button("👋 Đăng xuất", use_container_width=True):
            st.session_state.user = None
            st.rerun()

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    try:
        res = get_notes(st.session_state.user["idToken"])
        notes = res.get("notes", [])

        if not notes:
            st.markdown('<div class="empty-board">✨ Bảng đang trống...<br>Hãy ghim ghi chú đầu tiên lên đây nhé! 🌸</div>', unsafe_allow_html=True)
        else:
            cols = st.columns(3)
            for idx, note in enumerate(notes):
                with cols[idx % 3]:
                    sticker = note.get("sticker", "📌")
                    is_pinned = note.get("is_pinned", False)

                    # Thêm góc nghiêng ngẫu nhiên nhẹ dựa trên idx
                    rotations = [-2.5, 1.2, -1.8, 2.0, -0.8, 1.5]
                    rotate = rotations[idx % len(rotations)]

                    pinned_class = "pinned" if is_pinned else ""
                    pin_badge = '<div class="pin-badge">&#128204; GHIM</div>' if is_pinned else ""
                    note_color = note["color"]
                    note_content = note["content"]
                    note_date = note["created_at"]

                    note_html = """
                    <style>
                    .sn-wrap { font-family: 'Caveat', cursive; position: relative;
                        border-radius: 2px; padding: 22px 18px 38px 18px; min-height: 170px;
                        margin-bottom: 4px; border-top: 1px solid rgba(255,255,255,0.5);
                        box-shadow: 6px 6px 0 rgba(0,0,0,0.2), 8px 10px 20px rgba(0,0,0,0.3); }
                    .sn-wrap.pinned { box-shadow: 6px 6px 0 rgba(0,0,0,0.25), 10px 14px 30px rgba(0,0,0,0.45), 0 0 0 3px rgba(255,255,255,0.6); border-top: 3px solid rgba(255,255,255,0.8); }
                    .sn-tape { position: absolute; top: -11px; left: 50%; transform: translateX(-50%);
                        width: 48px; height: 20px; background: rgba(255,255,255,0.42); border-radius: 2px; }
                    .sn-badge { position: absolute; top: 8px; left: 8px;
                        background: rgba(220,38,38,0.85); color: white; font-size: 9px;
                        font-weight: 800; font-family: sans-serif; padding: 2px 6px;
                        border-radius: 4px; letter-spacing: 0.5px; }
                    .sn-sticker { position: absolute; top: -20px; left: 50%; transform: translateX(-50%);
                        font-size: 34px; filter: drop-shadow(2px 3px 3px rgba(0,0,0,0.35)); }
                    .sn-body { background: rgba(255,255,255,0.82); border-radius: 6px;
                        padding: 10px 12px; margin: 10px 0 8px; min-height: 65px;
                        box-shadow: inset 0 1px 3px rgba(0,0,0,0.06); }
                    .sn-text { font-size: 20px; color: #1a1a1a; line-height: 1.45; word-break: break-word; }
                    .sn-date { font-size: 10px; color: rgba(0,0,0,0.4); text-align: right;
                        font-family: sans-serif; margin-top: 4px; }
                    </style>
                    """
                    note_html += (
                        '<div class="sn-wrap ' + pinned_class + '" '
                        'style="background-color:' + note_color + ';transform:rotate(' + str(rotate) + 'deg)">'
                        '<div class="sn-tape"></div>'
                        + pin_badge
                        + '<div class="sn-sticker">' + sticker + '</div>'
                        + '<div class="sn-body"><div class="sn-text">' + note_content + '</div></div>'
                        + '<div class="sn-date">&#128336; ' + note_date + '</div>'
                        + '</div>'
                    )
                    components.html(note_html, height=230, scrolling=False)

                    b1, b2, b3 = st.columns(3)
                    pin_icon = "📌" if is_pinned else "📍"
                    with b1:
                        if st.button(pin_icon, key=f"p_{note['id']}", help="Ghim / Bỏ ghim"):
                            toggle_pin(st.session_state.user["idToken"], note["id"])
                            st.rerun()
                    with b2:
                        if st.button("🗑️", key=f"d_{note['id']}", help="Xóa"):
                            delete_note(st.session_state.user["idToken"], note["id"])
                            st.rerun()
                    with b3:
                        if st.button("✏️", key=f"e_{note['id']}", help="Sửa"):
                            st.session_state[f"edit_{note['id']}"] = True

                    if st.session_state.get(f"edit_{note['id']}"):
                        with st.form(f"edit_f_{note['id']}"):
                            nc = st.text_area("Nội dung mới", value=note["content"])
                            new_sticker = st.selectbox(
                                "Đổi sticker",
                                options=list(STICKERS.keys()),
                                index=STICKER_LIST.index(sticker) if sticker in STICKER_LIST else 0
                            )
                            if st.form_submit_button("✅ Cập nhật"):
                                update_note(
                                    st.session_state.user["idToken"],
                                    note["id"],
                                    nc,
                                    note["color"],
                                    STICKERS[new_sticker]
                                )
                                st.session_state[f"edit_{note['id']}"] = False
                                st.rerun()

    except Exception as e:
        st.error(f"Lỗi tải dữ liệu: {e}")


# ===================== MÀN HÌNH ĐĂNG NHẬP =====================
else:
    _, center_col, _ = st.columns([1, 1.2, 1])

    with center_col:
        st.markdown('<div class="pet-guardian">🐱</div>', unsafe_allow_html=True)
        st.markdown('<h2 class="login-header">Your Online Note Board 🐾</h2>', unsafe_allow_html=True)
        st.markdown('<p class="subtitle">Nơi lưu giữ những khoảnh khắc dễ thương ✨</p>', unsafe_allow_html=True)

        if st.session_state.show_signup:
            with st.form("signup_form"):
                st.markdown("### 🌸 Đăng ký tài khoản")
                email = st.text_input("Email", placeholder="mai@example.com")
                password = st.text_input("Mật khẩu", type="password", placeholder="Tối thiểu 6 ký tự")
                if st.form_submit_button("✨ Tạo tài khoản", use_container_width=True):
                    try:
                        signup(email, password)
                        st.success("Tạo thành công! Hãy quay lại đăng nhập nhé 🎉")
                        st.session_state.show_signup = False
                        st.rerun()
                    except Exception as e:
                        st.error(f"Lỗi: {e}")
            if st.button("← Quay lại Đăng nhập", use_container_width=True):
                st.session_state.show_signup = False
                st.rerun()
        else:
            with st.form("login_form"):
                st.markdown("### 🔑 Đăng nhập")
                email = st.text_input("Email", placeholder="mai@example.com")
                password = st.text_input("Mật khẩu", type="password", placeholder="••••••••")
                submitted = st.form_submit_button("🐾 Vào Bảng Ghim", use_container_width=True)

            # FIX: Xử lý login NGOÀI form để tránh double-render
            if submitted:
                try:
                    result = login(email, password)
                    # Set vào staging variable, rerun sẽ apply ở đầu script
                    st.session_state._login_result = result
                    st.rerun()
                except Exception:
                    st.error("❌ Email hoặc mật khẩu không đúng!")

            if st.button("Chưa có tài khoản? Đăng ký ngay 🌸", use_container_width=True):
                st.session_state.show_signup = True
                st.rerun()