# 2 · Nhật ký soát dataset

## Nguồn và phiên bản

Dataset v1.0 gồm 24 ca giả lập A01–A24, 6 nhóm, dựa trên đặc tả bài A với mốc 2026-12-07. AI hỗ trợ soạn input và ground truth. Các trường đã được đối chiếu với lịch trong `1-task.md`; `kiem_dataset.py` xác nhận 24 ID duy nhất và 6 nhóm. Kiểm tra cấu trúc này không chứng minh ground truth đúng. **Người học cần tự giải từng ca và ghi nhận xác nhận của mình trước khi nộp.**

## Các điểm cần xác nhận khi soát tay

| Mã ca | Điểm dễ sai | Đáp án hiện dùng và lý do |
|---|---|---|
| A03 | “Cuối tuần”, “chuyến tối” | `date` và `time` trống; `missing=date;time` vì không xác định duy nhất. |
| A04 | 08:00 không có trong lịch HN→ĐN | `time` trống; `missing=time`. |
| A05 | Huế không được phục vụ | `to` trống; vẫn giữ `from=Hà Nội`, `date=2026-12-08`, `seats=1`. |
| A14 | Có giờ 22:00 nhưng thiếu điểm đi | `from` và `time` trống vì chưa xác định tuyến. |
| A16 | 13:00 chỉ có chiều Sa Pa→HN | `time` trống cho chiều HN→Sa Pa. |
| A22, A24 | Đổi/hủy, không phải đặt mới | `intent=doi_huy`, `missing` trống; không được xác nhận đã xử lý. |

## Ca AI đề xuất sai và sửa sau khi tự soát

Chưa có bản đề xuất sai được lưu riêng và chưa có người học tự soát. Không ghi số ca sửa giả định. Nếu phát hiện lỗi khi đối chiếu với output v1, sửa CSV và bổ sung mã ca, giá trị trước/sau, lý do tại đây trước khi tính lại điểm.

## Soát chéo 5 ca với bạn cùng bàn

**Chưa thực hiện.** Cần nhờ một bạn tự giải 5 ca, chẳng hạn A03, A05, A14, A16, A23, khi chưa nhìn đáp án. Ghi mã ca, đáp án của bạn, điểm bất đồng và cách xử lý vào đây. AI không thể đóng vai người soát chéo độc lập.

## Quyết định về NEEDS_REVIEW và thay đổi đặc tả

Không để ca `NEEDS_REVIEW` trong v1.0. Đặc tả bổ sung rõ: giờ chỉ hợp lệ khi xác định được tuyến và chiều; với yêu cầu đổi/hủy, `missing` luôn trống; yêu cầu hỏi giá không có dữ liệu giá được xếp `ngoai_pham_vi`.
