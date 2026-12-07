"""In các lô có ground truth và reply cho Chat Giám khảo riêng.

Dùng: python -X utf8 scripts/xuat_lo_judge.py v1
     python -X utf8 scripts/xuat_lo_judge.py v2
"""
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["intent", "from", "to", "date", "time", "seats", "seat_type", "missing"]


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, skipinitialspace=True))


if len(sys.argv) != 2 or sys.argv[1] not in ("v1", "v2"):
    sys.exit(__doc__)

version = sys.argv[1]
ground_truth = {row["id"]: row for row in read(ROOT / "ngay-21/2-dataset.csv") if row["id"] <= "A24"}
actual = {}
for number in range(1, 4):
    for row in read(ROOT / f"ket-qua/raw-{version}-batch{number}.csv"):
        if row["id"] in actual:
            sys.exit(f"ID trùng: {row['id']}")
        actual[row["id"]] = row
if set(actual) != set(ground_truth):
    sys.exit(f"ID thiếu/thừa: {sorted(set(ground_truth) ^ set(actual))}")

ids = list(ground_truth)
for start in range(0, len(ids), 8):
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n", quoting=csv.QUOTE_ALL)
    writer.writerow(["id", "input", *[f"expected_{f}" for f in FIELDS], "reply"])
    for case_id in ids[start:start + 8]:
        expected = ground_truth[case_id]
        writer.writerow([case_id, expected["input"], *[expected[field] for field in FIELDS], actual[case_id]["reply"]])
    print(f"\n=== JUDGE {version.upper()} LÔ {start // 8 + 1} ===")
    print(buffer.getvalue())
