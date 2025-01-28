"""OCR mặt trước giấy tờ tuỳ thân: số giấy tờ và các dòng chữ đọc được."""
import yaml

CONFIG = yaml.safe_load(open("src/ocr/config.yaml"))["ocr"]


def run_engine(image: bytes) -> list[tuple[str, float]]:
    """Các dòng chữ kèm độ tin cậy, từ engine cấu hình ở `engine`."""
    raise NotImplementedError("gọi engine OCR")


def _id_number(lines: list[str]) -> str | None:
    for text in lines:
        digits = text.replace(" ", "")
        if digits.isdigit() and len(digits) in (9, 12):
            return digits
    return None


def read_id_card(image: bytes) -> dict | None:
    """None khi ảnh không đủ rõ (dưới min_confidence) hoặc không thấy số giấy tờ."""
    lines = [text for text, conf in run_engine(image) if conf >= CONFIG["min_confidence"]]
    number = _id_number(lines)
    if number is None:
        return None
    return {"id_number": number, "lines": lines}


# == ghi chú thay đổi ==
# - Ghi lý do chụp hỏng để thống kê
# - OCR: bỏ dòng có độ tin cậy thấp
# - Ghi lý do chụp hỏng để thống kê
# - Chuẩn hoá ảnh trước khi OCR
# - Nhận số giấy tờ có dấu cách
# - Chuẩn hoá ảnh trước khi OCR
# - Nhận số giấy tờ có dấu cách
