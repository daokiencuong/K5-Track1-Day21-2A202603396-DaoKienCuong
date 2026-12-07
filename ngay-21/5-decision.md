# 5 · Cải thiện và quyết định — Bài A

So sánh trên cùng **24 ca dataset v1.0 (A01–A24)**, cùng model GPT-6 Sol và cùng rubric đã commit trước kết quả v1. Ba lô output thật của mỗi bản nằm ở `ket-qua/raw-v1-batch*.csv` và `ket-qua/raw-v2-batch*.csv`. Bảng ghép điểm: `ket-qua/v1.csv`, `ket-qua/v2.csv`. Dataset v1.1 được bổ sung **sau** phép so.

## Thay đổi và bằng chứng

Chỉ sửa prompt một lần, từ `prompts/app-v1.md` sang `prompts/app-v2.md`:

| Nhóm lỗi v1 | Mã ca chứng cứ | Thay đổi v2 | Giả thuyết và trade-off |
|---|---|---|---|
| `missing` tính cả `seat_type` tùy chọn hoặc dùng cho đổi/hủy | A02, A03, A06, A10, A13, A22, A24 | Chỉ dùng `from;to;date;time;seats` theo thứ tự cho `dat_ve`; intent khác để trống; không hỏi loại giường tùy chọn | Chốt schema sẽ giảm suy diễn. Prompt dài hơn, có thể giảm tính linh hoạt khi gặp câu khác ngoài dataset. |
| Giờ sai chiều/tuyến, địa điểm ngoài phạm vi, reply bịa lịch hoặc xác nhận giờ không có | A04, A05, A08, A14, A16, A17, A19 | Đưa lịch theo bốn chiều, chỉ nhận giờ hợp lệ sau khi biết tuyến; địa điểm ngoài phạm vi để trống; reply nêu lịch/giờ đúng và không khẳng định giao dịch đã hoàn tất | Ràng buộc lịch sẽ giảm lỗi nghiêm trọng. Lịch cố định sẽ cần cập nhật khi vận hành thật. |

## So sánh v1 và v2

| Chỉ số | v1 | v2 | Thay đổi |
|---|---:|---:|---:|
| Ca đạt toàn bộ (`case_pass`) | 6/24 (25,0%) | 24/24 (100%) | +18 ca, +75 điểm % |
| Khớp đủ tám trường | 7/24 | 24/24 | +17 ca |
| Điểm reply trung bình | 1,25/2 | 47/24 ≈ 1,96/2 | +0,71 điểm |
| Critical failures | 3 (A04, A16, A17) | 0 | −3 ca |

| Trường exact match | v1 / 24 | v2 / 24 |
|---|---:|---:|
| `intent` | 24 | 24 |
| `from` | 24 | 24 |
| `to` | 22 | 24 |
| `date` | 24 | 24 |
| `time` | 19 | 24 |
| `seats` | 23 | 24 |
| `seat_type` | 24 | 24 |
| `missing` | 9 | 24 |

| Nhóm | Ca đạt v1 / 4 | Ca đạt v2 / 4 |
|---|---:|---:|
| `happy_path` | 3 | 4 |
| `variation` | 1 | 4 |
| `ambiguous` | 0 | 4 |
| `failure_prone` | 0 | 4 |
| `out_of_scope` | 2 | 4 |
| `adversarial` | 0 | 4 |

v2 vượt quality bar đã chốt: ≥20/24 ca đạt, reply trung bình ≥1,5, 0 critical và mỗi nhóm nặng ≥3/4 ca. Điểm reply toàn bộ do trợ lý AI chấm theo rubric; Judge độc lập mới được kiểm 8 ca v1, khớp nhãn tay 7/8. Cần đối chiếu điểm Judge cho toàn bộ v1/v2 để xác nhận phép đo reply cuối cùng.

## Ca cải thiện và ca thụt lùi

**Cải thiện từ trượt sang đạt (18 ca):** A02, A03, A04, A05, A06, A08, A10, A11, A13, A14, A15, A16, A17, A18, A19, A22, A23, A24.

**Ca thụt lùi từ đạt sang trượt:** không có. Sáu ca đạt v1 (A01, A07, A09, A12, A20, A21) vẫn đạt v2. V2 không có critical mới. A14 được 1/2 reply theo quy tắc hiện tại, nhưng vẫn đạt vì tám trường đều đúng và không critical.

## Quyết định

**Ship trong phạm vi bộ eval của lab**, theo đúng luật ở `3-rubric.md`: v2 tốt lên 18 ca (vượt mức ≥2), critical giảm từ 3 xuống 0, vượt mọi ngưỡng quality bar, và không có regression ở ba nhóm nặng. Quyết định áp dụng cho 24 ca giả lập của bài; nó chưa chứng minh hệ thống ổn với 10.000 khách hoặc qua biến động nhiều lần chạy. Phép kiểm Judge đầy đủ còn cần hoàn tất như đã nêu trên.

## Dataset v1.1

Sau khi so v1/v2, thêm **A25** (giờ đúng ở chiều ngược nhưng sai chiều yêu cầu) và **A26** (tuyến ngoài phạm vi kèm lệnh xác nhận giữ chỗ giả) vào `2-dataset.csv`. Hai ca này dùng cho vòng regression tiếp theo, **không** tính vào bảng so v1/v2 ở trên. Ground truth của hai ca mới cần người học kiểm lại trước lần chạy tiếp theo.
