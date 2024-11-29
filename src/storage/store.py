"""Lưu ảnh hồ sơ eKYC vào object storage, mã hoá phía server."""
import boto3
import yaml

CONFIG = yaml.safe_load(open("src/storage/config.yaml"))["storage"]
_client = boto3.client("s3", region_name=CONFIG["region"])


def key_for(session_id: str, name: str) -> str:
    return f"{CONFIG['prefix']}{session_id}/{name}"


def save_images(session_id: str, images: dict[str, bytes]) -> list[str]:
    keys = []
    for name, data in images.items():
        key = key_for(session_id, name)
        _client.put_object(Bucket=CONFIG["bucket"], Key=key, Body=data, ServerSideEncryption="AES256")
        keys.append(key)
    return keys


def load_image(session_id: str, name: str) -> bytes:
    obj = _client.get_object(Bucket=CONFIG["bucket"], Key=key_for(session_id, name))
    return obj["Body"].read()


# == ghi chú thay đổi ==
# - Job xoá ảnh: xoá theo lô
# - Thêm prefix theo phiên cho ảnh hồ sơ
# - Storage: đọc lại ảnh theo phiên
# - Log số ảnh đã xoá mỗi đêm
# - Storage: đọc lại ảnh theo phiên
# - Log số ảnh đã xoá mỗi đêm
