# Nhật ký hỗ trợ AI — Bài A

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài toán | Giải thích ba lựa chọn và gợi ý lộ trình | Chọn bài A | Đối chiếu với `docs/02-example.md` |
| Task | Soạn đặc tả trường, lịch và ca biên từ đề | Cần đọc lại và xác nhận | So với lịch và output schema trong `docs/02-example.md` |
| Dataset v1.0 | Đề xuất 24 ca và ground truth | Đã rà 24 ca theo lịch, nhờ Hải rà chéo A03, A05, A14, A16, A23; ghi kết quả trong `2-dataset-review.md` | Script xác nhận 24 ID, 6 nhóm; đã sửa A15 tránh đáp án mơ hồ và A08 để phủ `hoi_lich`; người học ghi không thấy nhãn sai còn lại |
| Rubric | Soạn thang 0–2, critical failures, quality bar và luật quyết định | Chốt luật trước v1; tự chấm 8 reply v1 và gửi 8 điểm Judge để kiểm | Rubric được commit trước v1; nhãn tay và Judge khớp 7/8, khác ở A14; luật quyết định không đổi |
| Chạy App v1/v2 và Judge | Công cụ trình duyệt của trợ lý không hoạt động; nhận output thật v1/v2 do người học gửi, trợ lý chấm 24 reply mỗi bản theo rubric | Chạy v1 và v2 trong Chat App mới với cùng GPT-6 Sol; tự chấm 8 reply v1 | Exact match v1 7/24, v2 24/24; 8 điểm Judge đã lưu, full Judge cho hai bản còn chờ |
| Phân tích và quyết định | Phân tích lỗi trường, soạn prompt v2, tính bảng điểm và quyết định theo luật đã commit | Rà soát dataset và cung cấp output, nhãn tay/Judge mẫu | v1 6/24, v2 24/24 ca đạt theo điểm trợ lý; critical 3→0; quyết định Ship trong phạm vi lab, chưa chứng minh ngoài mẫu |
| Dataset v1.1 | Đề xuất A25 và A26 từ các lỗi đã thấy | Cần tự kiểm ground truth hai ca mới | Không đưa A25/A26 vào phép so v1/v2 |

Không đưa ground truth cho Chat App. Không dùng dữ liệu khách thật.
