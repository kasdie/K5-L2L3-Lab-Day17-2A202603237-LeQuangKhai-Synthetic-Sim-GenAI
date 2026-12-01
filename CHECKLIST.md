# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [x] Repo fork public, đã clone; cài thư viện trong môi trường ảo. Máy dùng Python 3.14 thay 3.12; xem `report/environment.txt` và giải thích trong report.
- [x] Đọc `SCENARIO.md`, `GUIDE.md` và quy ước nhãn.

## Phần 1 · CARLA (50 điểm)
- [x] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**.
- [x] Nhận xét riêng theo từng ảnh, có đối chiếu S-01 và số liệu box/visibility.
- [x] Tổng kết cả lô: 3 vấn đề lặp lại, tình huống còn thiếu, đề xuất lần chạy sau.
- [x] Kiểm tra box, số pixel, instance mask và semantic mask nhất quán; giữ nguyên nhãn gốc.

## Phần 2 · Ảnh AI (50 điểm)
- [x] 20 ảnh trong `ai_images/`, đủ 5 nhóm, mỗi nhóm 4 ảnh.
- [x] Gán 167 box `person`, `car`, `bus`; có `ai_images/boxes.xml` và cờ che khuất.
- [x] `report/ai_images.md`: công cụ, giới hạn metadata model, 20 prompt nguyên văn, số ảnh sinh/giữ, lỗi và so sánh CARLA.
- [x] `scripts/validate_submission.py` đạt; `label_ai.py --resume` đọc đủ 20 ảnh.

## Nộp
- [x] `git push` lên `main` thành công (commit bài làm `02de5cb`); đã đọc lại `report/validation.json` qua GitHub và xác nhận repo public.
- [x] Repo public; file bổ sung không chứa tài khoản CVAT, mật khẩu hoặc token; dùng email commit GitHub noreply.
- [ ] Dán link repo lên LMS trước hạn. Chưa có URL/phiên LMS để thực hiện bước này.
