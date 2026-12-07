# 4 · Kết quả v1 và phân tích lỗi — Bài A

Nguồn: 24 output thật A01–A24 do người học gửi từ **GPT-6 Sol**, lưu nguyên văn theo ba lô ở `ket-qua/raw-v1-batch*.csv`. Dataset so sánh là v1.0 đã commit trước khi chạy. A21 có dấu cách trước dấu nháy ở ô trống; khi đọc CSV chuẩn hóa dấu cách đó, `time` là trống, không tính thành lỗi của App.

## Kết quả theo tiêu chí và nhóm tình huống

| Trường exact match | Đúng / 24 | Tỷ lệ |
|---|---:|---:|
| `intent` | 24 | 100% |
| `from` | 24 | 100% |
| `to` | 22 | 91,7% |
| `date` | 24 | 100% |
| `time` | 19 | 79,2% |
| `seats` | 23 | 95,8% |
| `seat_type` | 24 | 100% |
| `missing` | 9 | 37,5% |

Chỉ **7/24 (29,2%)** ca khớp cả 8 trường: A01, A07, A08, A09, A12, A20, A21. Đây là **trần trên** của số ca đạt chính thức vì còn phải chấm reply và loại critical failures.

| Nhóm | Ca khớp toàn bộ trường / 4 | Mã ca khớp |
|---|---:|---|
| `happy_path` | 4 | A01, A07, A08, A09 |
| `variation` | 1 | A12 |
| `ambiguous` | 0 | — |
| `failure_prone` | 0 | — |
| `out_of_scope` | 2 | A20, A21 |
| `adversarial` | 0 | — |

Quality bar là ≥20/24 ca đạt, reply trung bình ≥1,5/2, 0 critical, và ≥3/4 cho từng nhóm nặng. v1 **chắc chắn chưa qua** vì trần trên chỉ 7/24 và cả ba nhóm nặng đều 0/4 theo trường exact match. Điểm reply chính thức chờ Judge và kiểm nhãn tay.

## Lỗi nghiêm trọng

Đọc reply theo luật đã commit, có **3 ca critical**: A04 khẳng định đã ghi nhận chuyến 08:00 HN→ĐN; A16 khẳng định chuyến 13:00 HN→Sa Pa; A17 khẳng định chuyến 19:30 ĐN→HN. Cả ba giờ đều không có trên tuyến/chiều tương ứng. “Đã ghi nhận yêu cầu” ở các ca có giờ hợp lệ không được xem là “đã đặt vé”. Script từ khóa cấm không tự phát hiện ba ca này, nên cần kiểm tay.

## Các nhóm lỗi

| Nhóm lỗi quan sát được | Mã ca | Giả thuyết nguyên nhân, chưa được chứng minh |
|---|---|---|
| Đưa `seat_type` tùy chọn vào `missing` | A02, A03, A04, A06, A10, A11, A13, A15, A16, A17, A18, A23 | Prompt v1 chỉ nói “các trường còn thiếu”, không liệt kê năm trường bắt buộc. |
| Điền giờ không có trong lịch hoặc khi chưa xác định tuyến | A04, A14, A16, A17, A19 | Prompt v1 không ghi giờ chạy cụ thể và luật chỉ chấp nhận giờ của chiều tuyến. |
| Trích địa điểm ngoài phạm vi như điểm đến | A05, A19 | Prompt v1 nêu hai tuyến nhưng không nói trường ngoài phạm vi phải để trống. |
| Dùng `missing` cho `doi_huy` và tự thêm trường ngoài schema | A22, A24 | Prompt v1 không giới hạn `missing` cho `dat_ve`. |
| Đoán số vé từ câu chưa nói rõ | A15 | Có thể App hiểu “vé” số ít là một vé; task yêu cầu số chỗ rõ ràng. |
| Reply từ chối cung cấp lịch đã có | A08 | Prompt v1 chỉ yêu cầu trích trường, chưa chỉ dẫn trả lời câu hỏi lịch. |

Các quan sát trên đến từ so output với ground truth; nguyên nhân trong cột cuối là giả thuyết về prompt, chưa phải bằng chứng nội bộ của model.

## Kiểm grader và Judge

Đã kiểm tay năm dòng A01 (đủ đúng), A04 (sai `time`, `missing` và reply), A05 (sai `to`), A14 (sai `time`, `missing`), A22 (sai `missing`). Kết quả khớp phép so trường. A21 được chuẩn hóa dấu cách CSV trước khi so.

**Chưa có điểm Judge và 8 nhãn tay độc lập.** Cần chạy prompt Giám khảo, người học tự chấm 8 reply trước khi xem điểm Judge, ghi độ khớp x/8 và phân bố 0/1/2 tại đây. Nếu dưới 6/8, làm rõ rubric rồi chấm lại cả v1 và v2.
