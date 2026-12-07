# Nhật ký hỗ trợ AI — Bài A

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài toán | Giải thích ba lựa chọn và gợi ý lộ trình | Chọn bài A | Đối chiếu với `docs/02-example.md` |
| Task | Soạn đặc tả trường, lịch và ca biên từ đề | Cần đọc lại và xác nhận | So với lịch và output schema trong `docs/02-example.md` |
| Dataset v1.0 | Đề xuất 24 ca và ground truth | Cần tự giải từng ca trước khi xem đáp án và soát chéo 5 ca với bạn học | Script xác nhận 24 ID, 6 nhóm; đã sửa input A15 từ “chuyến chiều” thành “chuyến tối” để tránh đáp án mơ hồ; kiểm tay của người học còn chờ |
| Rubric | Soạn thang 0–2, critical failures, quality bar và luật quyết định | Cần xác nhận ngưỡng | Rubric được commit trước mọi kết quả v1; kiểm tra độ khớp Judge với 8 nhãn tay còn chờ |
| Chạy App v1/v2 và Judge | Chưa chạy: công cụ trình duyệt báo không có browser host | Cần chạy các lô input trong chat App/Judge độc lập hoặc cung cấp output thật | Không tạo kết quả hay điểm giả |
| Phân tích và quyết định | Chưa thực hiện vì chưa có output thật | Cần kiểm lại ca lỗi và quyết định theo luật đã commit | Ghi sau khi có kết quả |

Không đưa ground truth cho Chat App. Không dùng dữ liệu khách thật.
