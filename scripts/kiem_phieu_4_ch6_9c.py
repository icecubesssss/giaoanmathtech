#!/usr/bin/env python3
"""Kiểm SymPy đáp số phiếu 4 chương VI 9C (bài trên lớp + BTVN): mỗi bài một phương trình, nghiệm thoả điều kiện."""
from sympy import Rational as R, solve, symbols

x = symbols("x")
BAI = {  # nhãn: (phương trình = 0, điều kiện, đáp số)
    "Bài 13 (Sơn Đồng)": (600 / x - 600 / (x + 30) - 1, lambda v: v > 0, 120),
    "Bài 20 (Thái Thịnh HK2)": (90 / x - 90 / (x + 15) - R(1, 2), lambda v: v > 0, 45),
    "BTVN Gia Lâm": (x * (x + 2) - 24, lambda v: v > 0, 4),
    "BTVN Nguyễn Trường Tộ": ((x + 4) * (600 / x - 5) - 600, lambda v: v > 0, 20),
    "BTVN luyện đề 14": (480 / x - 480 / (x + 4) - 6, lambda v: v > 0, 16),
    "BTVN luyện đề 5": (6 / x + 6 / (x + 3) - R(9, 10), lambda v: v > 0, 12),
    "BTVN Láng Thượng": (48 / (x + 3) + R(1, 2) + 48 / (x - 3) - R(41, 10), lambda v: v > 3, 27),
    "BTVN Tô Vĩnh Diện": (144 / (x + 7) + 144 / (x - 7) - 6, lambda v: v > 7, 49),
    "Bài 10 (6.15)": (x * (x + 6) - 280, lambda v: v > 0, 14),
    "Bài 11 (Cát Linh)": (x * (x + 11) - 180, lambda v: v > 0, 9),
    "Bài 17 (Sở HN)": (300 / x - 300 / (x + 10) - 1, lambda v: v > 0, 50),
    "Bài 18 (Ba Đình)": (60 / (x - 2) - 60 / x - 1, lambda v: v > 2, 12),
    "Bài 19 (Phương Mai)": (144 / (x - 3) - 144 / x - 4, lambda v: v > 3, 12),
    "Bài 20 (ĐĐ 18)": (30 / (x + 4) + 30 / (x - 4) - 4, lambda v: v > 4, 16),
    "Bài 21 (6.31)": (1200 / x + R(8, 5) + 1200 / (x + 100) - 6, lambda v: v > 0, 500),
    "Bài 22 (Nguyễn Du)": (120 / x - 120 / (x + 20) - R(1, 2), lambda v: v > 0, 60),
    "Bài 23 (Lômônôxốp)": (100 / x - 100 / (x + 10) - R(1, 2), lambda v: v > 0, 40),
    "Bài 24 (ĐĐ 15)": (36 / x - 36 / (x + 3) - R(3, 5), lambda v: v > 0, 12),
    "Bài 25 (Ứng Hòa)": (1 / x + 1 / (x + 3) - R(5, 18), lambda v: v > R(18, 5), 6),
    "Bài 26 (Quốc Oai)": (1 / x + 1 / (x + 4) - R(3, 8), lambda v: v > R(8, 3), 4),
    "Bài 27 (Tự Lập)": (3 / x + R(1, 20) + 9 / (x + 6) - 12 / x, lambda v: v > 0, 30),
}
loi = 0
for ten, (pt, dk, dap) in BAI.items():
    ng = [v for v in solve(pt, x) if v.is_real and dk(v)]
    ok = ng == [dap]
    loi += not ok
    print(f"{'OK ' if ok else 'SAI'} {ten}: {ng} (seed {dap})")
raise SystemExit(loi)
