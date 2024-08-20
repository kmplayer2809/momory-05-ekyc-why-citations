"""Liveness: selfie phải là người thật trước camera, không phải ảnh in hay ảnh chụp lại màn hình."""
import yaml

CONFIG = yaml.safe_load(open("src/face_match/config.yaml"))["face_match"]


def liveness_score(frames: list[bytes]) -> float:
    """Điểm 0..1 từ chuỗi khung hình: chuyển động mắt, viền màn hình, vân moiré, phản xạ giấy in."""
    raise NotImplementedError("gọi model liveness")


def is_live(frames: list[bytes]) -> bool:
    return bool(frames) and liveness_score(frames) >= CONFIG["liveness_min_score"]
