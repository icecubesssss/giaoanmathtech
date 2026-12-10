#!/usr/bin/env python3
"""Dựng giá trị tĩnh cho 2 tab "Ý Ch.I lớp 9C" và "Dạng Ch.I lớp 9C" (file Sheets "Phân dạng lớp 9") — 10/12/2026.

Đầu vào: inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/phan-dang-y.json (scripts/phan_dang_ch1_9c.py --ghi),
         ban-ghi/*.json (để cắt nội dung từng ý), outputs/ngan-hang-sheet/lop-9-dai-so-chuong-01/kiem-ke.json (đề đã mở).
% đề = số đề có ít nhất một ý thuộc dạng / số đề đã mở cùng kỳ (kể cả đề không có câu ch.I).
Một file bộ nhiều đề (d1, d2, de01…) tính mỗi đề một; mã đề song song (901/902, T901…) tính một.

    python3 scripts/sheets_phan_dang_y_ch1_9c.py [--out DIR]   → y.json, dang.json
"""
import collections
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import phan_dang_ch1_9c as pd  # noqa: E402

KK = ROOT / "outputs/ngan-hang-sheet/lop-9-dai-so-chuong-01/kiem-ke.json"
KY_GOC = {"giua-ki-1": "GK1", "cuoi-ki-1": "CK1", "giua-ki-2": "GK2", "de-cuoi-ki-2": "CK2",
          "thi-thu-vao-10": "Thi thử", "de-thi-thu-ha-noi": "Thi thử"}
KYS = ["GK1", "CK1", "GK2", "CK2", "Thi thử", "Sở"]
HANG = {"NB": 1, "TH": 2, "VD": 3, "VDC": 4}
GOP = [("Lập hệ gộp (C1-06 + C1-07)", {"C1-06", "C1-07"}),
       ("Ẩn phụ gộp (C1-04 + C1-07: làm chung giải bằng ẩn phụ 1/x)", {"C1-04", "C1-07"})]


def de_key(rid: str) -> str:
    k = re.sub(r"-[^-]+$", "", rid)                 # bỏ đoạn cuối = số bài
    k = re.sub(r"-[tT]?9\d\d$", "", k)              # mã đề song song 901/902
    k = re.sub(r"-(\d|9A\d)$", "", k)               # hậu tố lạc (…-2025-1, …-9A5)
    return k


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else Path(os.environ["TMPDIR"]) / "pd1"
    out.mkdir(parents=True, exist_ok=True)
    P = json.loads(pd.OUT.read_text())
    ys = P["y"]
    # nội dung từng ý + nguồn
    rec = {r["id"]: r for f in sorted(pd.BG.glob("*.json")) for r in json.load(open(f))}
    txt = {}
    for r in rec.values():
        part = pd.tach_y(r["de"], [n for n, _ in r["y"]])
        dan = os.path.commonprefix(list(part.values())) if len(part) > 1 else ""
        for n, _ in r["y"]:
            t = part.get(n, r["de"])
            txt[(r["id"], n)] = t[len(dan):] if dan and len(t) > len(dan) + 5 else t   # ý nhiều: bỏ phần dẫn chung
    # mẫu số
    kk = json.loads(KK.read_text())
    keys_of = collections.defaultdict(set)
    for y in ys:
        keys_of[y["file"]].add(de_key(y["id"]))
    mau = collections.Counter()
    for x in kk:
        if x["nhom"] == "de":
            mau[KY_GOC[x["goc"]]] += max(1, len(keys_of[x["file"]]))
    so = {y["file"] for y in ys if y["ky"] == "Sở"}
    mau["Sở"] = len(so)

    def pct(dangs):
        res = []
        for k in KYS:
            de = {de_key(y["id"]) for y in ys if y["ky"] == k and y["dang"] in dangs}
            res.append(round(len(de) / mau[k], 2) if mau[k] else 0)
        return res

    # tab Ý — gọn: tên kỹ thuật / tên dạng tra bằng ARRAYFORMULA từ bảng kỹ thuật ở tab Dạng (cột S:U)
    TD = "'Dạng Ch.I lớp 9C'"
    rows = [["Mã câu", "Ý", "Nội dung ý (100 ký tự đầu; đầy đủ ở tab Phân dạng Ch.I, tra theo mã câu)", "Mức",
             "Mã kỹ thuật",
             f'=ARRAYFORMULA({{"Tên kỹ thuật";IF(E2:E="","",IFERROR(VLOOKUP(E2:E,{TD}!$S$5:$U$40,3,FALSE),"MÃ LẠ"))}})',
             "Mã dạng",
             f'=ARRAYFORMULA({{"Tên dạng";IF(G2:G="","",IFERROR(VLOOKUP(G2:G,{TD}!$A$5:$B$12,2,FALSE),"MÃ LẠ"))}})',
             "Kỳ thi", "Ưu tiên (1 đề thi, 2 SGK, 3 tài liệu)", "BIÊN (cần Thầy chốt)"]]
    for y in ys:
        t = re.sub(r"\s+", " ", txt.get((y["id"], y["y"]), "")).strip()
        r = rec[y["id"]]
        rows.append([y["id"], y["y"], t[:100] + ("…" if len(t) > 100 else ""), y["muc"],
                     y["kt"], None, y["dang"], None,
                     y["ky"] if y["ky"] != "SGK/TL" else ("SGK" if r["uu"] == 2 else "Tài liệu"),
                     r["uu"], "BIÊN" if y["bien"] else ""])
    (out / "y.json").write_text(json.dumps(rows, ensure_ascii=False))
    n = 300
    for i in range(0, len(rows) - 1, n):
        part = rows[1 + i:1 + i + n]
        (out / f"y-{i // n}.json").write_text(json.dumps({"range": f"'Ý Ch.I lớp 9C'!A{2 + i}:K{1 + i + len(part)}", "rows": part}, ensure_ascii=False))

    # tab Dạng
    hdr = ["Mã dạng", "Tên dạng", "Mức gốc", "Gồm kỹ thuật", "Số ý", "NB", "TH", "VD", "VDC",
           *[f"% đề {k}" for k in KYS], "✔ Dạy 9C (Thầy tick)", "Đề xuất (Claude)"]
    dg = [["Dạng chương I (hệ hai phương trình bậc nhất hai ẩn) theo tài liệu Chủ đề 1 + tài liệu lớp B; mỗi dạng gồm vài kỹ thuật (mã I-xx ở tab Ý Ch.I lớp 9C)"],
          ["% đề = số đề có ít nhất một ý thuộc dạng / số đề đã mở cùng kỳ (kể cả đề không có câu ch.I). Bộ nhiều đề tính mỗi đề một; mã đề song song 901/902 tính một. Chỉ đếm 'có mặt', không đếm mức VD vì mức do agent gán còn lệch."],
          ["", "", "", "", "", "", "", "", "Số đề đã mở", *[mau[k] for k in KYS]],
          hdr]
    for d, (ten, muc) in P["dang"].items():
        yd = [y for y in ys if y["dang"] == d]
        c = collections.Counter(y["muc"] for y in yd)
        kts = ", ".join(k for k, (dd, _) in pd.KT.items() if dd == d)
        dg.append([d, ten, muc, kts, len(yd), c["NB"], c["TH"], c["VD"], c["VDC"], *pct({d}),
                   False, "Không dạy: ngoài 9C (VDC)" if d == "C1-08" else "Dạy"])
    dg.append([""])
    dg.append(["Gộp", "Dòng gộp để xem dạng VD dùng kỹ thuật của dạng khác (không tick)"])
    for ten, ds in GOP:
        yd = [y for y in ys if y["dang"] in ds]
        c = collections.Counter(y["muc"] for y in yd)
        dg.append(["", ten, "", "", len(yd), c["NB"], c["TH"], c["VD"], c["VDC"], *pct(ds), "", ""])
    dg.append(["", "Phá ngoặc gộp (C1-03 + phá ngoặc nằm trong bài lập hệ)", "", "", "", "", "", "", "",
               "", "", "", "", "", "", "", "Chưa đếm được bằng máy: phá ngoặc trong bài lập hệ (dự định đổi vận tốc, diện tích thay đổi) chưa gắn mã riêng; ước lượng phiên 09/12: GK1 48%, CK1 38%, GK2 8%, CK2 12%, thi thử 4%"])
    (out / "dang.json").write_text(json.dumps(dg, ensure_ascii=False))
    kt = [["Mã kỹ thuật", "Mã dạng", "Tên kỹ thuật", "Số ý"]] + [
        [k, d, ten, sum(1 for y in ys if y["kt"] == k)] for k, (d, ten) in pd.KT.items()]
    (out / "ky-thuat.json").write_text(json.dumps({"range": "'Dạng Ch.I lớp 9C'!S4", "rows": kt}, ensure_ascii=False))
    print("mẫu số:", dict(mau))
    for r in dg[4:12]:
        print(r[0], r[4], r[9:15])
    for r in dg[14:16]:
        print(r[1][:30], r[4], r[9:15])
    print(f"Ý {len(rows)-1} dòng → {out}")


if __name__ == "__main__":
    main()
