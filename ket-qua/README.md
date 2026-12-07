# Kết quả chạy

Chỉ tạo `v1.csv` sau khi đã commit `3-rubric.md`. Sau khi sửa prompt, tạo `v2.csv`. Mỗi file cần output và các cột điểm; dùng cùng dataset, model và cách chấm để so sánh. Không đưa dữ liệu khách thật vào repo.

Header gợi ý cho `v1.csv` và `v2.csv` (bài A; bài B hoặc C đổi tên trường cho khớp đặc tả của bạn):

```text
id,intent,from,to,date,time,seats,seat_type,missing,reply,ok_intent,ok_from,ok_to,ok_date,ok_time,ok_seats,ok_seat_type,ok_missing,critical,judge_score,case_pass
```

`ok_*` là 0/1 so với ground truth; `critical` là 1 nếu reply có lỗi nghiêm trọng đã kiểm tay; `judge_score` là 0/1/2; `case_pass` là 1 khi mọi `ok_*` bằng 1, `critical` bằng 0 và `judge_score` từ 1 trở lên.

Với `v1.csv` và `v2.csv` hiện tại, `judge_score` được trợ lý AI trong cuộc chat đang làm bài chấm theo rubric, lưu lý do ở `reply-scores-v1.csv` và `reply-scores-v2.csv`. Người học đã cung cấp 8 nhãn tay và 8 điểm Chat Giám khảo v1, khớp 7/8 (khác ở A14). Chat Giám khảo chưa chấm đầy đủ 24 ca mỗi bản. Sau khi có điểm Judge đầy đủ, nếu điểm khác, chạy lại `scripts/lap_ket_qua.py` với CSV Judge đã được kiểm và cập nhật phân tích.
