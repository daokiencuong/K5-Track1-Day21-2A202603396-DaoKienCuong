"""In các lô input cho Chat App mà không để lộ ground truth.

Dùng: python scripts/xuat_lo_app.py
Mỗi lô có 8 ca. Sao chép prompt v1/v2 vào chat mới, rồi gửi từng lô.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with (ROOT / "ngay-21/2-dataset.csv").open(encoding="utf-8-sig", newline="") as handle:
    rows = [r for r in csv.DictReader(handle) if r["id"] <= "A24"]

for start in range(0, len(rows), 8):
    batch = rows[start:start + 8]
    print(f"\n=== LÔ {start // 8 + 1}: {batch[0]['id']}–{batch[-1]['id']} ===")
    print("""Xử lý TỪNG tin sau độc lập theo prompt ở trên, như thể đó là tin nhắn duy nhất.
Trả về đúng một khối CSV, header:
id,intent,from,to,date,time,seats,seat_type,missing,reply
Bọc mọi trường chữ bằng dấu ngoặc kép. Không giải thích thêm.
""")
    for row in batch:
        print(f"{row['id']} | {row['input']}")
