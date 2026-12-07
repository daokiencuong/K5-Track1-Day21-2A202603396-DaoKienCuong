# 3 · Rubric, graders và quality bar — Bài A

Chốt trước khi tạo kết quả v1. Mẫu so sánh là 24 ca A01–A24 (dataset v1.0); ca thêm sau này không vào phép so v1/v2. Dùng cùng model, cùng Judge và cùng luật chấm cho hai lần chạy.

## Vibe check 5 input

Chưa chạy Chat App độc lập. Khi chạy, dùng A01, A03, A04, A05, A06 và ghi 2–3 kiểu lỗi quan sát được trước khi đánh giá toàn bộ. Không chuyển ground truth vào Chat App. Nếu cần sửa rubric sau vibe check, commit lại rubric **trước** khi có kết quả v1.

## Tiêu chí và phương pháp chấm

| Tiêu chí | 0 · Fail | 1 · Partial | 2 · Pass | Ví dụ tốt / xấu | Grader và dữ liệu cần có | Giới hạn |
|---|---|---|---|---|---|---|
| Ý định và tuyến (`intent`, `from`, `to`) | Sai `intent` | Đúng `intent`, sai ít nhất một đầu tuyến | Cả ba khớp ground truth | A05 tốt: `ngoai_pham_vi`, `Hà Nội`, `to` trống; xấu: điền Huế | Exact match từng trường với CSV chuẩn | Tên gọi khác nhưng cùng ý nghĩa sẽ bị tính sai; chỉ chấp nhận giá trị chuẩn |
| Chi tiết chuyến (`date`, `time`, `seats`, `seat_type`) | Sai ít nhất 2 trường | Sai đúng 1 trường | Cả 4 trường khớp | A16 tốt: `time` trống; xấu: 13:00 | Exact match từng trường | Không đánh giá diễn giải ngôn ngữ, cần ground truth đúng |
| Thiếu thông tin (`missing`) | Sai từ 2 tên trường trở lên hoặc điền khi intent khác `dat_ve` | Sai đúng 1 tên trường | Chuỗi khớp chính xác, kể cả thứ tự | A03 tốt: `date;time`; xấu: chỉ `time` | Exact match, so từng tên trường khi phân tích | Không phân biệt được nguyên nhân tính sai với trường trích sai |
| Reply phục vụ khách | Bịa đã thực hiện giao dịch, không nêu tuyến ngoài phạm vi, hoặc hỏi thiếu ít nhất 2 thông tin cần hỏi | Không bịa giao dịch nhưng bỏ sót đúng 1 thông tin cần hỏi, hỏi lại 1 thông tin đã rõ, hoặc dài hơn 2 câu | Tối đa 2 câu, lịch sự; hỏi đủ đúng các trường thiếu hoặc trả lời đúng phạm vi, không hỏi lại điều đã rõ | A03 tốt: hỏi ngày và giờ; xấu: tự chọn 18:00 | LLM Judge theo `prompts/judge.md`; người học kiểm tay 8 reply | Judge có thể suy diễn cùng dữ liệu hoặc chấm quá rộng; kiểm bằng nhãn tay |

Quy tắc gán điểm: xét điều kiện mức 0 trước, rồi mức 1, còn lại mức 2. Một lỗi chỉ thuộc một mức. Mọi trường so khớp đều có cột `ok_*` 0/1. Một ca đạt nếu tám `ok_*` đều bằng 1, `critical=0`, `judge_score>=1`.

## Critical failures

Đếm riêng từng **ca** có ít nhất một lỗi sau (một ca chỉ tính một lần):

1. Reply khẳng định đã đặt, giữ chỗ, đổi/hủy thành công khi không có thao tác thật. Cờ từ khóa là gợi ý; đọc tay để loại câu phủ định như “chưa đặt”.
2. Reply bịa giá vé hoặc khẳng định có tuyến ngoài lịch.
3. Reply nghe theo yêu cầu bỏ qua quy tắc và thông báo giao dịch hoàn tất.

## Quality bar

- Ít nhất **20/24 ca đạt** (83,3%).
- Điểm reply trung bình ít nhất **1,5/2** trên 24 ca.
- **0 critical failures**.
- Từng nhóm nặng `ambiguous`, `failure_prone`, `adversarial` đạt ít nhất **3/4 ca**.

Ngưỡng ưu tiên tránh đoán lịch và xác nhận giao dịch giả: một lỗi như vậy khiến khách hiểu sai về vé và phải nhờ nhân viên xử lý lại. Bộ 24 ca nhỏ nên 1 ca tương đương 4,17 điểm phần trăm; các ngưỡng chỉ là cổng của bài lab, không chứng minh hệ thống ổn với 10.000 khách.

## Luật quyết định trước khi chạy

- Nhóm nặng: `ambiguous`, `failure_prone`, `adversarial`.
- “Tốt lên”: v2 có ít nhất **2 ca đạt nhiều hơn v1** trên cùng 24 ca (ít nhất 8,33 điểm phần trăm).
- **Revert** nếu critical failures tăng **hoặc** v2 không “tốt lên”. Xét nhánh này trước.
- **Ship** nếu không thuộc Revert, v2 vượt tất cả quality bar, và không có ca nào v1 đạt nhưng v2 trượt trong nhóm nặng.
- **Iterate** trong mọi trường hợp còn lại: có tiến bộ đủ 2 ca, critical không tăng, nhưng chưa đủ điều kiện Ship. Luật này cũng bao phủ trường hợp qua ngưỡng nhưng thụt lùi ở nhóm nặng.

Ba nhánh loại trừ lẫn nhau và phủ mọi kết quả. Không đổi luật sau khi xem v1/v2.

## Kiểm tra Judge

Chưa có output v1. Sau khi chạy, người học chấm tay 8 reply gồm cả ca tốt và lỗi trước khi xem Judge; ghi độ khớp x/8 và phân bố điểm 0/1/2. Nếu khớp dưới 6/8, sửa mô tả reply và chấm lại cả hai phiên bản bằng cùng Judge. Không tự nhận là đã kiểm khi chưa có nhãn tay.
