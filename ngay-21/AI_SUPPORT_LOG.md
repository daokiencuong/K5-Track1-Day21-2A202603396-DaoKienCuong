# Nhật ký hỗ trợ AI — Bài A

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài toán | Giải thích ba lựa chọn và gợi ý lộ trình | Chọn bài A | Đối chiếu với `docs/02-example.md` |
| Task | Soạn đặc tả trường, lịch và ca biên từ đề | Cần đọc lại và xác nhận | So với lịch và output schema trong `docs/02-example.md` |
| Dataset v1.0 | Đề xuất 24 ca và ground truth | Cần tự giải từng ca trước khi xem đáp án và soát chéo 5 ca với bạn học | Script xác nhận 24 ID, 6 nhóm; đã sửa input A15 từ “chuyến chiều” thành “chuyến tối” để tránh đáp án mơ hồ; kiểm tay của người học còn chờ |
| Rubric | Soạn thang 0–2, critical failures, quality bar và luật quyết định | Cần xác nhận ngưỡng | Rubric được commit trước mọi kết quả v1; kiểm tra độ khớp Judge với 8 nhãn tay còn chờ |
| Chạy App v1/v2 và Judge | Công cụ trình duyệt của trợ lý báo không có browser host; đã nhận và lưu output thật của v1 A01–A24 do người học gửi; trợ lý AI chấm 24 reply theo rubric trong cuộc chat này | Chạy v1 với GPT-6 Sol; cần tự chấm 8 reply để kiểm Judge và chạy v2 cùng model | Exact match v1: 7/24 ca đúng mọi trường; sau chấm reply: 6/24 ca đạt, trung bình 1,25/2; chưa có Judge độc lập hay v2 |
| Phân tích và quyết định | Phân tích lỗi trường và soạn prompt v2 từ 24 output v1 | Cần kiểm lại ca lỗi và quyết định theo luật đã commit | Ba ca critical A04, A16, A17 được đọc tay; điểm reply và quyết định còn chờ |

Không đưa ground truth cho Chat App. Không dùng dữ liệu khách thật.
