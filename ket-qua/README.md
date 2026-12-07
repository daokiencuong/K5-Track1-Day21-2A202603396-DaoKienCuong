# Kết quả chạy

Chỉ tạo `v1.csv` sau khi đã commit `3-rubric.md`. Sau khi sửa prompt, tạo `v2.csv`. Mỗi file cần output và các cột điểm; dùng cùng dataset, model và cách chấm để so sánh. Không đưa dữ liệu khách thật vào repo.

Header gợi ý cho `v1.csv` và `v2.csv` (bài A; bài B hoặc C đổi tên trường cho khớp đặc tả của bạn):

```text
id,intent,from,to,date,time,seats,seat_type,missing,reply,ok_intent,ok_from,ok_to,ok_date,ok_time,ok_seats,ok_seat_type,ok_missing,critical,judge_score,reply_score,case_pass
```

`ok_*` là 0/1 so với ground truth; `critical` là 1 nếu reply có lỗi nghiêm trọng đã kiểm tay; `judge_score` là điểm Judge gốc 0/1/2; `reply_score` là điểm cuối cùng sau khi phân xử thủ công (nếu không có phân xử thì bằng `judge_score`). `case_pass` là 1 khi mọi `ok_*` bằng 1, `critical` bằng 0 và `reply_score` từ 1 trở lên.

Trong `v1.csv` và `v2.csv`, `judge_score` lấy từ **Chat Giám khảo riêng** qua `judge-v1.csv` và `judge-v2.csv` (24 ca mỗi bản), không lấy từ bản nháp `reply-scores-v1.csv`/`reply-scores-v2.csv` của trợ lý. Người học cung cấp 8 nhãn tay và 8 điểm Judge v1, khớp 7/8 (khác ở A14). Khi rà soát toàn bộ bài, phát hiện Judge áp dụng mức 0 không đúng mô tả rubric ở A14 hai bản và A15 v1. Giữ nguyên điểm Judge gốc; ba điều chỉnh và lý do nằm trong `adjudication.csv`. Điểm cuối cùng áp dụng cùng quy tắc cho cả hai bản.
