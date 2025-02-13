"""Client cổng xác thực định danh."""
import time

import httpx
import yaml

CONFIG = yaml.safe_load(open("src/id_verify/config.yaml"))["id_verify"]


class GatewayError(Exception):
    """Cổng không trả lời được sau max_attempts lần."""


def lookup(id_number: str, full_name: str, dob: str) -> dict:
    """Đối chiếu thông tin giấy tờ; thử lại khi timeout hoặc 5xx, tối đa max_attempts lần."""
    last = None
    for attempt in range(1, CONFIG["max_attempts"] + 1):
        try:
            r = httpx.post(f"{CONFIG['gateway_url']}/verify", timeout=CONFIG["timeout_seconds"],
                           json={"id_number": id_number, "full_name": full_name, "dob": dob})
            if r.status_code < 500:
                r.raise_for_status()
                return r.json()
            last = GatewayError(f"cổng trả {r.status_code}")
        except httpx.TimeoutException as e:
            last = e
        if attempt < CONFIG["max_attempts"]:
            time.sleep(CONFIG["backoff_seconds"] * attempt)
    raise GatewayError(f"cổng xác thực định danh lỗi sau {CONFIG['max_attempts']} lần") from last


# == ghi chú thay đổi ==
# - Backoff tăng dần giữa các lần gọi cổng
# - Thêm metric thời gian phản hồi cổng định danh
# - Chuyển duyệt thủ công khi cổng không trả lời
# - Tách lỗi 4xx khỏi lỗi 5xx của cổng
# - Chuyển duyệt thủ công khi cổng không trả lời
# - Thêm metric thời gian phản hồi cổng định danh
# - Xác thực định danh: log mã lỗi của cổng
