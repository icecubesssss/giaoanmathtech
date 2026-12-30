#!/usr/bin/env python3
"""Sửa lỗi khách quan phiếu CĐ1, CĐ2 ôn vào 10 lớp 9C sau đợt soát 30/12/2026.

    .venv/bin/python scripts/sua_soat_cd_vao10_p1p2_3012.py [--ghi]

P1: Ví dụ 1 chép lại nguyên văn đề gốc (THPT Chuyên Sơn Tây, Bài I.1); Ví dụ 2 tách danh sách
    kết quả thuận lợi thành hai mảnh công thức cho TeX ngắt dòng,
    đưa "⇒ n(A) = …" lên cuối dòng danh sách để khung ví dụ không lấn chân trang (tràn lề bản GV); Bài 12 chép lại nguyên văn đề
    gốc (THCS Giảng Võ, Câu I.1: "quý I năm 2026", "kết quả làm tròn…"); Bài 13 nhãn số trên cột bị nét
    lưới đứt nét cắt qua ⇒ nền trắng cho nhãn.
P2: Bài 16 đề tràn lề phải ⇒ xuống dòng trước $B = …$.
Sao lưu bản cũ vào storage/thung-rac/2026-12-30-soat-cd-vao10/ trước khi ghi.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LOPC = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
RAC = REPO / "storage/thung-rac/2026-12-30-soat-cd-vao10"

# (phiếu, nhãn khối, trường, cũ, mới)
SUA = [
    (1, "Ví dụ 1.", "text",
     r"1) Kết quả khảo sát $240$ học sinh lớp $9$ của một trường THCS về tổng điểm ba môn Toán, Văn, Tiếng Anh được ghi lại",
     r"1) Kết quả khảo sát chất lượng $240$ học sinh lớp $9$ của một trường THCS trên địa bàn thành phố Hà Nội về ba môn Toán, Văn, Tiếng Anh được ghi lại"),
    (1, "Ví dụ 2.", "text", r"(5; 4), (6; 3), (4; 6),", r"(5; 4), (6; 3)$, $(4; 6),"),
    (1, "Ví dụ 2.", "text", r"(6; 5), (6; 6)$.[[br]]$\Rightarrow n(A) =", r"(6; 5), (6; 6)$ $\Rightarrow n(A) ="),
    (1, "Bài 12.", "statement",
     r"1) Biểu đồ đoạn thẳng dưới đây cho biết số lượng các loại xe ô tô của một đại lí bán được trong quý I.[[br]]a) Tính số lượng xe ô tô đại lí đó đã bán được trong quý I.[[br]]b) Lập bảng tần số tương đối cho dữ liệu được biểu diễn trên biểu đồ.",
     r"1) Biểu đồ dưới đây cho biết số lượng các loại xe ô tô của một đại lí bán được trong quý I năm $2026$.[[br]]a) Tính số lượng xe ô tô đại lí đó đã bán được trong quý I năm $2026$.[[br]]b) Lập bảng tần số tương đối cho dữ liệu được biểu diễn trên biểu đồ (kết quả làm tròn đến chữ số thập phân thứ nhất)."),
    (1, "Bài 12.", "solution",
     r"1) a) Tổng số lượng xe ô tô đại lí đã bán được trong quý I là:",
     r"1) a) Tổng số lượng xe ô tô đại lí đã bán được trong quý I năm $2026$ là:"),
    (1, "Bài 13.", "figure.tikz",
     r"\node[above=1pt, font=\scriptsize\bfseries, ink] at (\x+0.5,\h) {$\h$};",
     r"\node[above=1pt, font=\scriptsize\bfseries, ink, fill=white, inner sep=1pt] at (\x+0.5,\h) {$\h$};"),
    (2, "Bài 16.", "statement",
     r"\dfrac{3\sqrt{x} + 9}{\sqrt{x} + 4}$ và $B = ",
     r"\dfrac{3\sqrt{x} + 9}{\sqrt{x} + 4}$ và[[br]]$B = "),
]


def khoi_theo_nhan(seed: dict) -> dict:
    out = {}
    for st in seed["stages"]:
        for b in st.get("blocks", []):
            if b.get("type") == "problem":
                out[b["label"]] = b
            elif b.get("type") == "noted":
                t = b.get("text", "")
                for k in ("Ví dụ 1.", "Ví dụ 2.", "Ví dụ 3."):
                    if t.startswith(r"\textbf{" + k + "}"):
                        out[k] = b
    return out


def main() -> int:
    ghi = "--ghi" in sys.argv
    for n in sorted({s[0] for s in SUA}):
        p = next(LOPC.glob(f"phieu-{n}-cd{n}-*.json"))
        seed = json.loads(p.read_text())
        kh = khoi_theo_nhan(seed)
        for nn, nhan, truong, cu, moi in SUA:
            if nn != n:
                continue
            b = kh[nhan]
            cha, _, con = truong.partition(".")
            chua, khoa = (b[cha], con) if con else (b, cha)
            gt = chua[khoa]
            dem = gt.count(cu)
            if dem == 0 and moi in gt:
                print(f"P{n} {nhan} {truong}: đã sửa từ trước")
                continue
            if dem != 1:
                print(f"!! P{n} {nhan} {truong}: chuỗi cũ xuất hiện {dem} lần — dừng")
                return 1
            chua[khoa] = gt.replace(cu, moi)
            print(f"P{n} {nhan} {truong}: OK")
        if ghi:
            RAC.mkdir(parents=True, exist_ok=True)
            bk = RAC / p.name
            if not bk.exists():
                shutil.copy2(p, bk)
            p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
            print("  đã ghi", p.relative_to(REPO), "· sao lưu", bk.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
