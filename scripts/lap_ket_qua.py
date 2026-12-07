"""Ghép output App, điểm Judge, phân xử thủ công và critical thành kết quả chính thức.

Dùng: python -X utf8 scripts/lap_ket_qua.py v1 ket-qua/judge-v1.csv --critical A04,A16,A17
     python -X utf8 scripts/lap_ket_qua.py v2 ket-qua/judge-v2.csv
Chỉ chạy sau khi có điểm Judge và đã kiểm tay critical; điểm phân xử ở ket-qua/adjudication.csv.
"""
import argparse
import csv
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["intent", "from", "to", "date", "time", "seats", "seat_type", "missing"]


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, skipinitialspace=True))


def normalize(value):
    return " ".join(unicodedata.normalize("NFC", (value or "").strip().casefold()).split())


def keyed(rows, label):
    result = {}
    for row in rows:
        case_id = row.get("id", "").strip()
        if not case_id or case_id in result:
            sys.exit(f"{label}: ID rỗng hoặc trùng: {case_id!r}")
        result[case_id] = row
    return result


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("version", choices=("v1", "v2"))
parser.add_argument("judge_csv", type=Path)
parser.add_argument("--critical", default="", help="Các ID có critical failure đã kiểm tay, ngăn bằng dấu phẩy")
parser.add_argument("--adjudication", type=Path, default=ROOT / "ket-qua/adjudication.csv",
                    help="Điểm reply đã phân xử thủ công; giữ nguyên điểm Judge gốc")
args = parser.parse_args()

expected = keyed([r for r in read(ROOT / "ngay-21/2-dataset.csv") if r["id"] <= "A24"], "dataset v1.0")
app_rows = []
for number in range(1, 4):
    app_rows.extend(read(ROOT / f"ket-qua/raw-{args.version}-batch{number}.csv"))
actual = keyed(app_rows, "App")
judge = keyed(read(args.judge_csv), "Judge")
critical_ids = {x.strip() for x in args.critical.split(",") if x.strip()}
adjudications = {}
if not args.adjudication.exists():
    sys.exit(f"Thiếu bảng phân xử: {args.adjudication}")
for item in read(args.adjudication):
    if item.get("version") != args.version:
        continue
    case_id = item.get("id", "").strip()
    if not case_id or case_id in adjudications:
        sys.exit(f"Adjudication: ID rỗng hoặc trùng trong {args.version}: {case_id!r}")
    if item.get("judge_score", "").strip() not in ("0", "1", "2") or item.get("final_score", "").strip() not in ("0", "1", "2"):
        sys.exit(f"Adjudication: điểm không hợp lệ ở {case_id}")
    if not item.get("reason", "").strip():
        sys.exit(f"Adjudication: thiếu lý do ở {case_id}")
    adjudications[case_id] = item

for label, ids in (("App", set(actual)), ("Judge", set(judge))):
    if ids != set(expected):
        sys.exit(f"{label}: thiếu/thừa ID: {sorted(ids ^ set(expected))}")
if critical_ids - set(expected):
    sys.exit(f"Critical có ID ngoài dataset: {sorted(critical_ids - set(expected))}")
if any(judge[i].get("score", "").strip() not in ("0", "1", "2") for i in expected):
    sys.exit("Judge cần điểm 0, 1 hoặc 2 cho mọi ID")
for case_id, item in adjudications.items():
    if case_id not in expected:
        sys.exit(f"Adjudication: ID ngoài dataset: {case_id}")
    if item["judge_score"].strip() != judge[case_id]["score"].strip():
        sys.exit(f"Adjudication: điểm Judge gốc không khớp ở {case_id}")

path = ROOT / f"ket-qua/{args.version}.csv"
columns = ["id", *FIELDS, "reply", *[f"ok_{f}" for f in FIELDS], "critical", "judge_score", "reply_score", "case_pass"]
with path.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=columns)
    writer.writeheader()
    for case_id in expected:
        row = {"id": case_id, **{f: actual[case_id][f].strip() for f in FIELDS}, "reply": actual[case_id]["reply"]}
        row.update({f"ok_{f}": int(normalize(actual[case_id][f]) == normalize(expected[case_id][f])) for f in FIELDS})
        row["critical"] = int(case_id in critical_ids)
        row["judge_score"] = int(judge[case_id]["score"])
        row["reply_score"] = int(adjudications[case_id]["final_score"]) if case_id in adjudications else row["judge_score"]
        row["case_pass"] = int(all(row[f"ok_{f}"] for f in FIELDS) and not row["critical"] and row["reply_score"] >= 1)
        writer.writerow(row)

print(f"Đã tạo {path}: {len(expected)} ca, {len(critical_ids)} critical.")
