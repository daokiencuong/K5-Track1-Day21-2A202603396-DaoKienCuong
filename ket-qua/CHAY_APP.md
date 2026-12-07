# Chạy Chat App và gửi output để hoàn tất bài

1. Mở **Chat App v1 mới**, dùng một model xác định; dán toàn bộ nội dung trong `ngay-21/prompts/app-v1.md`. Không gửi `2-dataset.csv` hoặc ground truth vào Chat App.
2. Chạy `python -X utf8 scripts/xuat_lo_app.py`. Lệnh chỉ in `id` và `input`, chia 3 lô, mỗi lô 8 ca. Sao chép lần lượt từng lô vào Chat App. Lưu nguyên văn 3 khối CSV App trả về. Nếu App sai định dạng, yêu cầu nó chỉ định dạng lại output, không cung cấp đáp án.
3. Gửi 3 khối CSV đó cho trợ lý ở cuộc chat này để chấm và phân tích v1. Ghi tên công cụ, model đã dùng. Trợ lý sẽ viết prompt v2 sau khi có lỗi v1.
4. Mở **Chat App v2 mới** với cùng model, dán `ngay-21/prompts/app-v2.md`; chạy lại đúng 3 lô đó. Không sửa dataset v1.0 giữa hai lần chạy. Lưu và gửi 3 khối CSV v2.
5. Trước khi xem điểm Judge, tự chấm reply của 8 ca A01, A02, A03, A04, A08, A14, A16, A22 theo mức 0/1/2 trong `3-rubric.md`, rồi gửi 8 nhãn tay cho trợ lý.
6. Mở **Chat Giám khảo riêng**, dán khối `text` của `ngay-21/prompts/judge.md`. Chạy `python -X utf8 scripts/xuat_lo_judge.py v1`; lệnh in 3 lô gồm input, ground truth và reply v1. Gửi từng lô cho Judge, giữ lại CSV điểm. Sau khi có 3 lô output v2, chạy lệnh tương tự với `v2` và cùng Chat Giám khảo, cùng rubric. Gửi các CSV điểm cho trợ lý để đối chiếu 8 nhãn tay và lập bảng kết quả chính thức.

Các file kết quả v1/v2 chỉ được tạo từ output thật. Hai ca bổ sung vào dataset v1.1 sẽ được thêm **sau** khi so v1/v2 và không đưa vào mẫu 24 ca so sánh.
