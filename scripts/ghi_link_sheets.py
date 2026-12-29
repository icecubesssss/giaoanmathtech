#!/usr/bin/env python3
"""Ghi link Drive lên Google Sheets CÓ KIỂM NGƯỢC (29/12/2026).

Vì sao có script này: ghi link theo vị trí bằng tay/AI hay lệch dòng hoặc dán ID thư mục cũ
(đã vào thùng rác) — Thầy phải nhắc 2–3 lượt. Script làm 4 bước, bước nào sai thì DỪNG:

  1. Dựng bảng ID thật: với MỖI thư mục/tệp khai trong kế hoạch, đọc ID từ ổ Drive cục bộ
     (`xattr -p com.google.drivefs.item-id#S`). Chưa đồng bộ (không có ID) ⇒ chờ, thử lại,
     quá hạn thì dừng — KHÔNG đoán ID.
  2. Sinh lô ghi: cột link = =HYPERLINK("url";"tên") (locale vi_VN ⇒ dấu ;), cùng các cột
     chữ khai trong kế hoạch. Ghi bằng `gsheets mutate batch`.
  3. Đọc ngược vùng vừa ghi (FORMULA), bóc ID trong từng ô link, tra ngược ra tên thư mục.
  4. So từng dòng: ô nhãn (vd cột B "Phiếu 9.3") + ID ⇒ đúng thư mục khai trong kế hoạch?
     In bảng dòng | nhãn | thư mục link trỏ tới | OK/SAI. Có SAI ⇒ mã thoát 1.

Kế hoạch là một file JSON:
{
  "sheet_id": "...", "tab": "ThaiTD - Checklist duyệt phiếu chi tiết 9C",
  "drive_dir": "<thư mục chương trên ổ Drive cục bộ>",
  "cot_link": "C", "cot_nhan": "B",
  "dong": [
    {"row": 49, "nhan": "Phiếu 9.1", "muc": "Ca-01 - …", "ten": "Chữ hiện trên link",
     "loai": "folder" | "file", "them": {"Z": "ghi chú …"}}
  ]
}
"muc" là đường dẫn TƯƠNG ĐỐI trong drive_dir (thư mục, hoặc tệp PDF khi loai = file).

Dùng:  python3 scripts/ghi_link_sheets.py <ke-hoach.json> [--thu]   (--thu: chỉ in, không ghi)
Bash cần allowed_domains: sheets.googleapis.com, oauth2.googleapis.com, *.googleapis.com
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

GS = Path.home() / ".gemini/antigravity-cli/bin/gsheets"
ENV = dict(os.environ, ANTIGRAVITY_APP_DATA_DIR=str(Path.home() / ".gemini/antigravity-cli"))
ATTR = "com.google.drivefs.item-id#S"


def lay_id(p: Path, cho=180):
    het = time.time() + cho
    while True:
        r = subprocess.run(["xattr", "-p", ATTR, str(p)], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
        if time.time() > het:
            return None
        time.sleep(10)


def url(loai, i):
    return (f"https://drive.google.com/file/d/{i}/view" if loai == "file"
            else f"https://drive.google.com/drive/folders/{i}")


def gs(*args):
    r = subprocess.run([str(GS), *args], capture_output=True, text=True, env=ENV)
    if r.returncode != 0:
        sys.exit(f"gsheets lỗi: {' '.join(args[:3])}\n{r.stderr[-800:]}")
    return r.stdout


def main():
    ke = json.loads(Path(sys.argv[1]).read_text())
    thu = "--thu" in sys.argv
    goc = Path(ke["drive_dir"])
    cl, cn = ke.get("cot_link", "C"), ke.get("cot_nhan", "B")
    tab = ke["tab"]

    # 1. bảng ID thật
    bang = {}  # id -> muc
    for d in ke["dong"]:
        p = goc / d["muc"]
        if not p.exists():
            sys.exit(f"KHÔNG có trên ổ Drive: {p}")
        i = lay_id(p)
        if not i:
            sys.exit(f"Chưa đồng bộ (không có ID) sau 3 phút: {p} — chờ Drive đồng bộ rồi chạy lại.")
        d["_id"] = i
        bang[i] = d["muc"]

    # 2. lô ghi
    ops = []
    for d in ke["dong"]:
        r = d["row"]
        ten = d["ten"].replace('"', "'")
        ops.append({"op": "write", "range": f"'{tab}'!{cn}{r}", "data": [[d["nhan"]]]})
        ops.append({"op": "write", "range": f"'{tab}'!{cl}{r}",
                    "data": [[f'=HYPERLINK("{url(d.get("loai", "folder"), d["_id"])}";"{ten}")']]})
        for cot, gt in (d.get("them") or {}).items():
            ops.append({"op": "write", "range": f"'{tab}'!{cot}{r}", "data": [[gt]]})
    lo = Path(sys.argv[1]).with_suffix(".ops.json")
    lo.write_text(json.dumps(ops, ensure_ascii=False, indent=1))
    print(f"lô ghi: {lo} ({len(ops)} thao tác)")
    if thu:
        for d in ke["dong"]:
            print(f"  dòng {d['row']:>3} | {d['nhan']:<14} | {d['muc']} | {d['_id']}")
        return
    gs("mutate", "batch", ke["sheet_id"], "-f", str(lo))

    # 3–4. đọc ngược + đối chiếu
    r0, r1 = min(d["row"] for d in ke["dong"]), max(d["row"] for d in ke["dong"])
    out = gs("readonly", "read", ke["sheet_id"], f"'{tab}'!{cn}{r0}:{cl}{r1}",
             "--value-render-option", "FORMULA", "--json")
    v = json.loads(out)
    sai = 0
    print(f"\n{'dòng':>4} | {'nhãn trên sheet':<16} | link trỏ tới thư mục | kết quả")
    for d in ke["dong"]:
        hang = v[d["row"] - r0] if d["row"] - r0 < len(v) else []
        nhan = hang[0] if hang else ""
        o = hang[-1] if len(hang) > 1 else ""
        m = re.search(r"(?:folders/|file/d/)([A-Za-z0-9_-]+)", str(o))
        tro = bang.get(m.group(1), f"ID LẠ {m.group(1)}") if m else "KHÔNG CÓ LINK"
        ok = (nhan == d["nhan"]) and (tro == d["muc"])
        sai += not ok
        print(f"{d['row']:>4} | {nhan:<16} | {tro} | {'OK' if ok else 'SAI'}")
    if sai:
        sys.exit(f"\n{sai} dòng SAI — sửa kế hoạch rồi chạy lại.")
    print("\nTất cả link khớp đúng thư mục.")


if __name__ == "__main__":
    main()
