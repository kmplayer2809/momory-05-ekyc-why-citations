"""Khớp khuôn mặt: so selfie với ảnh chân dung trên giấy tờ bằng vector đặc trưng."""
import yaml

from src.face_match.liveness import is_live

CONFIG = yaml.safe_load(open("src/face_match/config.yaml"))["face_match"]


def embed(image: bytes) -> list[float]:
    """Vector đặc trưng khuôn mặt từ model cấu hình ở `model`."""
    if len(image) > CONFIG["max_image_kb"] * 1024:
        raise ValueError("ảnh quá lớn")
    raise NotImplementedError("gọi model nhận diện khuôn mặt")


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return dot / (na * nb) if na and nb else 0.0


def match_face(card_image: bytes, selfie: bytes, frames: list[bytes] | None = None) -> dict:
    if not is_live(frames or [selfie]):
        return {"score": 0.0, "matched": False, "reason": "liveness"}
    score = cosine(embed(card_image), embed(selfie))
    return {"score": round(score, 4), "matched": score >= CONFIG["match_threshold"]}


# == ghi chú thay đổi ==
# - Thêm log điểm khớp theo phiên
# - Thêm test cho cosine với vector rỗng
# - Làm tròn điểm khớp 4 chữ số
# - Face match: chuẩn hoá ảnh xoay ngang
# - Thêm log điểm khớp theo phiên
# - Face match: chuẩn hoá ảnh xoay ngang
# - Face match: chuẩn hoá ảnh xoay ngang
# - Face match: kiểm tra kích thước ảnh trước khi trích đặc trưng
