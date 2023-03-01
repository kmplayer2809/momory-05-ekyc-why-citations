# eKYC demo

Dịch vụ eKYC mở ví (demo cho MoMory): chụp giấy tờ tuỳ thân → OCR → xác thực định danh → khớp khuôn mặt (kèm
liveness) → lưu ảnh hồ sơ có thời hạn.

> **MoMory · case 05: "Tại sao" có dẫn nguồn.** Lịch sử repo (commit, PR, issue) là hư cấu. Các ngưỡng quan trọng
> đều có nguồn: ADR-003 (ngưỡng khớp khuôn mặt), ADR-005 (thời hạn lưu ảnh), INC-2024-012 (gọi xác thực định danh
> lặp lại làm treo luồng mở ví), RFC-002 (số lần chụp lại giấy tờ). Hỏi MoMory "Tại sao": câu có nguồn được trả lời
> kèm trích dẫn và đường đi trong graph; câu không có nguồn bị từ chối.
>
> | Câu hỏi | MoMory |
> | --- | --- |
> | Vì sao ngưỡng khớp khuôn mặt là 0.85? | trả lời, trích ADR-003 |
> | Vì sao ảnh eKYC chỉ lưu 30 ngày? | trả lời, trích ADR-005 |
> | Vì sao chỉ gọi xác thực định danh tối đa 2 lần? | trả lời, trích INC-2024-012 |
> | Vì sao chỉ cho chụp lại giấy tờ tối đa 3 lần? | trả lời, trích RFC-002 |
> | Vì sao dùng FastAPI? | **từ chối**: không nguồn nào nói |
> | Vì sao chọn AWS? | **từ chối**: không nguồn nào nói |
>
> Tuỳ chọn: mở PR từ nhánh `demo/threshold-080` (đổi `match_threshold` 0.85 → 0.80 trong
> `src/face_match/config.yaml`); sau khi xác minh bản ghi từ ADR-003, MoMory comment lý do thiết kế đã xác minh và
> bản ghi bị PR làm lỗi thời. MoMory chỉ cảnh báo, không duyệt hay chặn PR.

| Module | Nội dung |
| --- | --- |
| `src/ocr` | đọc giấy tờ tuỳ thân, giới hạn số lần chụp lại |
| `src/id_verify` | gọi cổng xác thực định danh |
| `src/face_match` | khớp selfie với ảnh trên giấy tờ, liveness |
| `src/storage` | lưu ảnh hồ sơ, xoá khi hết hạn |
