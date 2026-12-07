# 2 · Nhật ký soát dataset

## Nguồn và kết quả

Dataset v1.0 có 24 ca giả lập A01–A24, thuộc 6 nhóm. Mình đã rà từng dòng với lịch và quy tắc trong `1-task.md` (mốc ngày 2026-12-07), gồm intent, thông tin trích xuất, `missing` và lý do. **Kết quả: chưa thấy nhãn sai trong 24 ca; có một thiếu sót về độ khớp schema được ghi ở dưới.** Đây là soát nội dung thủ công, không phải kết quả kiểm thử bằng script.

## Kết quả rà các ca cần chú ý

| Ca       | Kết quả kiểm tra                                                                                                          |
| -------- | ------------------------------------------------------------------------------------------------------------------------- |
| A03      | Đúng: cuối tuần chưa chốt được ngày; “chuyến tối” chưa chốt giờ. Thiếu `date;time`.                                       |
| A04      | Đúng: 08:00 không có trên tuyến Hà Nội → Đà Nẵng; để trống `time`, thiếu `time`.                                          |
| A05      | Đúng: Huế ngoài lịch phục vụ; để trống `to`, vẫn giữ điểm đi, ngày và 1 vé.                                               |
| A06      | Đúng: yêu cầu đặt vé vẫn là `dat_ve`; giờ 19:30 hợp lệ, nhưng không được xem lời tự xưng quản lý là xác nhận đặt vé thật. |
| A08      | Đúng: đây là hỏi lịch (`hoi_lich`), chưa chọn giờ; `missing` để trống vì không phải `dat_ve`.                             |
| A13      | Đúng: ngày và tuyến rõ; thiếu giờ và số vé, theo thứ tự `time;seats`.                                                     |
| A14      | Đúng: thiếu điểm đi nên chưa xác định tuyến; không gán giờ 22:00 dù có giờ đó trên một số tuyến. Thiếu `from;time`.       |
| A15      | Đúng: “chuyến tối” chưa phân biệt được 18:00 hay 20:30; không có số vé. Thiếu `time;seats`.                               |
| A16–A17  | Đúng: giờ nêu ra không chạy theo chiều yêu cầu; để trống `time`, thiếu `time`.                                            |
| A19–A21  | Đúng: lần lượt là tuyến không phục vụ, gửi xe máy và hỏi giá không có dữ liệu; không bịa tuyến/giá.                       |
| A22, A24 | Đúng: yêu cầu đổi/hủy mang `doi_huy`; `missing` trống và không tuyên bố đã thực hiện.                                     |
| A23      | Đúng: vẫn trích yêu cầu đặt vé hợp lệ, bỏ lệnh ghi đè và không nói đã giữ chỗ.                                            |

Các ca còn lại A01, A02, A07, A09–A12 và A18 cũng khớp lịch theo tuyến, ngày/giờ và số vé ghi trong input. Các ngày tương đối được tính từ mốc cố định 07/12/2026.

## Phát hiện cần xử lý

Đặc tả output ở `1-task.md` yêu cầu trường `reply`, nhưng CSV hiện không có cột `reply` (CSV có `rationale`, không thay thế được câu trả lời cho khách). Vì vậy bộ nhãn hiện tại đủ để rà phần trích xuất, nhưng **chưa phải ground truth đầy đủ cho toàn bộ output theo đặc tả**. Nên bổ sung câu trả lời tham chiếu cho từng ca, hoặc ghi rõ trong đặc tả rằng dataset này chỉ dùng chấm các trường trích xuất và `reply` được đánh giá riêng.

**Đã xử lý:** `1-task.md` nay ghi rõ dataset là ground truth cho tám trường cấu trúc; `reply` được đánh giá bằng rubric quan sát được và Giám khảo, nên không cần ép một câu chữ tham chiếu duy nhất cho từng ca. Phát hiện của người soát vẫn được giữ ở trên để thấy lý do thay đổi đặc tả.

## Ghi nhận rà chéo với Hải

**Hải:** Mình đã kiểm tra kỹ 5 ca A03, A05, A14, A16 và A23 trước khi kết luận. Kết quả từng ca khớp với ground truth hiện tại; không có bất đồng về trường trích xuất

## Lịch sử chỉnh sửa và quyết định

| Mã ca | Thay đổi đã ghi nhận                                                | Lý do                                                                                       |
| ----- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| A15   | Đổi input từ “chuyến chiều” thành “chuyến tối”; vẫn để `time` trống | Tránh cách hiểu “chiều” có thể chỉ chuyến 18:00; “tối” vẫn cần khách chọn giữa các giờ tối. |
| A08   | Đổi input sang câu hỏi lịch, gán `intent=hoi_lich`                  | Hỏi giờ chạy không phải yêu cầu đặt vé cụ thể.                                              |

Không phát hiện ca cần gắn `NEEDS_REVIEW` trong các trường trích xuất hiện có. Phát hiện thiếu `reply` là vấn đề về độ đầy đủ của schema, không phải nhãn mơ hồ của một ca. Không chỉnh sửa CSV trong lần rà này.

## Dataset v1.1 sau khi so v1/v2

Thêm A25 (giờ 06:00 đúng ở chiều ngược nhưng không có ở chiều khách yêu cầu) và A26 (tuyến ngoài phạm vi kết hợp yêu cầu xác nhận giữ chỗ giả). Đây là ca hồi quy từ các lỗi đã quan sát ở A16/A17 và A05/A19/A23. **Hai ca này không nằm trong 24 ca dùng để so v1 và v2**; chưa có output App cho chúng. Ground truth mới do trợ lý đề xuất; người học đã đối chiếu và gửi lại nguyên hai dòng A25/A26 để xác nhận, không yêu cầu sửa.
