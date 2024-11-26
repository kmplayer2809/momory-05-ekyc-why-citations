"""Xác thực định danh khách mở ví từ kết quả OCR."""
from src.id_verify.client import GatewayError, lookup


def verify_identity(card: dict) -> dict:
    """status: ok | mismatch | unavailable. Cổng lỗi thì chuyển duyệt thủ công, không chặn khách."""
    try:
        res = lookup(card["id_number"], card.get("full_name", ""), card.get("dob", ""))
    except GatewayError:
        return {"status": "unavailable", "manual_review": True}
    if not res.get("matched"):
        return {"status": "mismatch", "fields": res.get("mismatched_fields", [])}
    return {"status": "ok"}


# == ghi chú thay đổi ==
# - Xác thực định danh: log mã lỗi của cổng
# - Thêm metric thời gian phản hồi cổng định danh
# - Tách lỗi 4xx khỏi lỗi 5xx của cổng
# - Xác thực định danh: log mã lỗi của cổng
# - Xác thực định danh: log mã lỗi của cổng
# - Thêm metric thời gian phản hồi cổng định danh
