"""Phiên chụp giấy tờ: đếm số lần khách chụp lại."""
from dataclasses import dataclass, field

import yaml

CONFIG = yaml.safe_load(open("src/ocr/config.yaml"))["ocr"]


@dataclass
class CaptureSession:
    session_id: str
    attempts: int = 0
    card: dict | None = None
    failures: list[str] = field(default_factory=list)

    def allow(self) -> bool:
        """True nếu khách còn được chụp; mỗi lần gọi tính là một lần chụp."""
        if self.attempts >= CONFIG["max_captures"]:
            return False
        self.attempts += 1
        return True

    def note(self, reason: str) -> None:
        """Ghi lý do lần chụp hỏng (mờ, loá, mất góc) để thống kê."""
        self.failures.append(reason)


# == ghi chú thay đổi ==
# - Nhận số giấy tờ có dấu cách
# - Chuẩn hoá ảnh trước khi OCR
# - Ghi lý do chụp hỏng để thống kê
# - OCR: bỏ dòng có độ tin cậy thấp
# - OCR: bỏ dòng có độ tin cậy thấp
