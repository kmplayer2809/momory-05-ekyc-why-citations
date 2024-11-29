"""API mở ví bằng eKYC: giấy tờ -> OCR -> xác thực định danh -> khớp khuôn mặt -> lưu ảnh hồ sơ."""
from fastapi import FastAPI, File, HTTPException, UploadFile

from src.face_match.matcher import match_face
from src.id_verify.service import verify_identity
from src.ocr.capture import CaptureSession
from src.ocr.extract import read_id_card
from src.storage.store import save_images

app = FastAPI(title="ekyc-demo")
SESSIONS: dict[str, CaptureSession] = {}


@app.post("/ekyc/{session_id}/id-card")
async def upload_id_card(session_id: str, image: UploadFile = File(...)) -> dict:
    capture = SESSIONS.setdefault(session_id, CaptureSession(session_id))
    if not capture.allow():
        raise HTTPException(429, "Đã hết số lần chụp, hồ sơ chuyển sang duyệt thủ công")
    card = read_id_card(await image.read())
    if card is None:
        capture.note("không đọc được")
        raise HTTPException(422, "Không đọc được giấy tờ, vui lòng chụp lại")
    capture.card = card
    return {"session_id": session_id, "card": card}


@app.post("/ekyc/{session_id}/selfie")
async def upload_selfie(session_id: str, card_image: UploadFile = File(...), selfie: UploadFile = File(...)) -> dict:
    capture = SESSIONS.get(session_id)
    if capture is None or capture.card is None:
        raise HTTPException(409, "Phiên này chưa có giấy tờ")
    identity = verify_identity(capture.card)
    card_bytes, selfie_bytes = await card_image.read(), await selfie.read()
    face = match_face(card_bytes, selfie_bytes)
    save_images(session_id, {"card.jpg": card_bytes, "selfie.jpg": selfie_bytes})
    return {"session_id": session_id, "identity": identity, "face": face,
            "approved": identity["status"] == "ok" and face["matched"]}


# == ghi chú thay đổi ==
# - API: trả 409 khi phiên chưa có giấy tờ
# - API: trả 409 khi phiên chưa có giấy tờ
# - Gộp kết quả định danh và khuôn mặt vào phản hồi
# - API: thông báo lỗi chụp lại bằng tiếng Việt
# - API: trả 409 khi phiên chưa có giấy tờ
# - API: thông báo lỗi chụp lại bằng tiếng Việt
# - Thêm endpoint selfie cho luồng mở ví
# - API: thông báo lỗi chụp lại bằng tiếng Việt
# - Gộp kết quả định danh và khuôn mặt vào phản hồi
