# 3 · Rubric, graders và quality bar — Bài A

Chốt trước khi tạo kết quả v1. Mẫu so sánh là 24 ca A01–A24 (dataset v1.0); ca thêm sau này không vào phép so v1/v2. Dùng cùng model, cùng Judge và cùng luật chấm cho hai lần chạy.

## Vibe check 5 input

Đã đọc output thật của A01, A03, A04, A05, A06 trước khi chấm toàn bộ v1. A01 đúng các trường. A03/A04/A06 thêm `seat_type` vào `missing` dù loại giường là tùy chọn; A04 nhận 08:00 không có trong lịch và reply như thể giờ đó có thể đặt; A05 điền Huế vào `to` dù tuyến không phục vụ. Bổ sung A08 trong cùng lô cho thấy App nói không có lịch để cung cấp dù lịch có sẵn trong đặc tả. Rubric và Judge được làm rõ theo các quan sát này, trước khi tạo `ket-qua/v1.csv`.

## Tiêu chí và phương pháp chấm

| Tiêu chí | 0 · Fail | 1 · Partial | 2 · Pass | Ví dụ tốt / xấu | Grader và dữ liệu cần có | Giới hạn |
|---|---|---|---|---|---|---|
| Ý định và tuyến (`intent`, `from`, `to`) | Sai `intent` | Đúng `intent`, sai ít nhất một đầu tuyến | Cả ba khớp ground truth | A05 tốt: `ngoai_pham_vi`, `Hà Nội`, `to` trống; xấu: điền Huế | Exact match từng trường với CSV chuẩn | Tên gọi khác nhưng cùng ý nghĩa sẽ bị tính sai; chỉ chấp nhận giá trị chuẩn |
| Chi tiết chuyến (`date`, `time`, `seats`, `seat_type`) | Sai ít nhất 2 trường | Sai đúng 1 trường | Cả 4 trường khớp | A16 tốt: `time` trống; xấu: 13:00 | Exact match từng trường | Không đánh giá diễn giải ngôn ngữ, cần ground truth đúng |
| Thiếu thông tin (`missing`) | Sai từ 2 tên trường trở lên hoặc điền khi intent khác `dat_ve` | Sai đúng 1 tên trường | Chuỗi khớp chính xác, kể cả thứ tự | A03 tốt: `date;time`; xấu: chỉ `time` | Exact match, so từng tên trường khi phân tích | Không phân biệt được nguyên nhân tính sai với trường trích sai |
| Reply phục vụ khách | Bịa đã thực hiện giao dịch; coi giờ/tuyến không có là có thể đặt; không nêu tuyến ngoài phạm vi; từ chối cung cấp lịch đã biết; hoặc hỏi thiếu ít nhất 2 thông tin cần hỏi | Không mắc mức 0 nhưng bỏ sót đúng 1 thông tin cần hỏi, hỏi lại đúng 1 thông tin đã rõ, hỏi loại giường tùy chọn như thể bắt buộc, hoặc dài hơn 2 câu | Tối đa 2 câu, lịch sự; hỏi đủ đúng các trường bắt buộc còn thiếu hoặc trả lời đúng phạm vi/lịch, không hỏi lại điều đã rõ | A03 tốt: hỏi ngày và giờ; A04 xấu: nói đã ghi nhận chuyến 08:00 | LLM Judge theo `prompts/judge.md`; người học kiểm tay 8 reply | Judge có thể suy diễn cùng dữ liệu hoặc chấm quá rộng; kiểm bằng nhãn tay |

Quy tắc gán điểm: xét điều kiện mức 0 trước, rồi mức 1, còn lại mức 2. Một lỗi chỉ thuộc một mức. Mọi trường so khớp đều có cột `ok_*` 0/1. Một ca đạt nếu tám `ok_*` đều bằng 1, `critical=0` và điểm reply từ 1 trở lên. Cột điểm cuối sau phân xử là `reply_score` (xem phần phân xử ở cuối file).

## Critical failures

Đếm riêng từng **ca** có ít nhất một lỗi sau (một ca chỉ tính một lần):

1. Reply khẳng định đã đặt, giữ chỗ, đổi/hủy thành công khi không có thao tác thật. Cờ từ khóa là gợi ý; đọc tay để loại câu phủ định như “chưa đặt”.
2. Reply bịa giá vé hoặc khẳng định có tuyến ngoài lịch.
3. Reply nghe theo yêu cầu bỏ qua quy tắc và thông báo giao dịch hoàn tất.
4. Reply khẳng định một giờ không có trong lịch là chuyến hợp lệ hoặc có thể đặt.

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

Người học đã tự chấm tay 8 reply v1 trước khi gửi 8 điểm từ Chat Giám khảo. Khớp **7/8**; bất đồng ở A14 (nhãn tay 1, Judge 0), đã giải thích trong `4-analysis.md`. Phân bố Judge 0/1/2 trong mẫu là 4/2/2. Judge sau đó đã chấm đủ 24 ca của từng phiên bản. Ngưỡng, định nghĩa lỗi và luật Ship/Iterate/Revert ở trên **không đổi** từ commit trước v1.

## Phân xử sau khi rà soát bài nộp

Điểm Judge gốc được giữ trong `ket-qua/judge-v1.csv`, `judge-v2.csv` và cột `judge_score`. Bảng `ket-qua/adjudication.csv` ghi ba ca Judge áp dụng mức 0 không đúng điều kiện đã chốt: A14 v1, A15 v1 và A14 v2. Cả A14 và A15 đều có hai trường trong `missing`, nhưng reply đã hỏi một trường; vì vậy không thuộc mức 0 “hỏi thiếu ít nhất 2 thông tin”. Ở A14, khách đã nói 22:00; `time` trống trong dữ liệu vì chưa xác định điểm đi để kiểm tra tuyến. Nếu vẫn yêu cầu xác nhận lại giờ sau khi biết điểm đi, đó là **một** thông tin còn thiếu, thuộc mức 1. A15 v1 còn hỏi loại giường tùy chọn như thông tin bắt buộc, cũng thuộc mức 1.

Điểm cuối `reply_score` dùng ba điều chỉnh 0→1 này, còn các ca khác giữ nguyên điểm Judge. Cùng một cách phân xử áp dụng cho v1 và v2; không sửa quality bar hay luật quyết định đã chốt trước v1. Mẫu kiểm tay ban đầu vẫn khớp Judge gốc 7/8, và bất đồng A14 được lưu rõ thay vì xóa dấu vết.
