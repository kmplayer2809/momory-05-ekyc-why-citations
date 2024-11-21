"""Job hằng đêm: xoá ảnh hồ sơ eKYC quá retention_days ngày; kết quả eKYC vẫn giữ trong DB."""
from datetime import datetime, timedelta, timezone

from src.storage.store import CONFIG, _client


def expired_keys(now: datetime | None = None) -> list[str]:
    cutoff = (now or datetime.now(timezone.utc)) - timedelta(days=CONFIG["retention_days"])
    keys = []
    for page in _client.get_paginator("list_objects_v2").paginate(Bucket=CONFIG["bucket"], Prefix=CONFIG["prefix"]):
        keys += [o["Key"] for o in page.get("Contents", []) if o["LastModified"] < cutoff]
    return keys


def purge(now: datetime | None = None) -> int:
    keys = expired_keys(now)
    for i in range(0, len(keys), 1000):  # mỗi lần xoá tối đa 1000 key
        _client.delete_objects(Bucket=CONFIG["bucket"], Delete={"Objects": [{"Key": k} for k in keys[i:i + 1000]]})
    return len(keys)


# == ghi chú thay đổi ==
# - Storage: đọc lại ảnh theo phiên
# - Storage: đọc lại ảnh theo phiên
# - Storage: mã hoá ảnh phía server
