#!/usr/bin/env python3
"""Kiểm SymPy đáp số phiếu 3 ch.I 9C (lập hệ — làm chung, làm riêng). Mỗi dòng: tên, hệ, nghiệm mong đợi.

    .venv/bin/python scripts/kiem_phieu_3_ch1_9c.py
"""
from sympy import Rational as R, solve, symbols

x, y, a, b = symbols("x y a b")
VIEC = [  # (nhãn TM, hệ, ẩn, nghiệm mong đợi) — a = 1/x, b = 1/y ở bài làm chung
    ("Ví dụ 1 ca nô", [R(3, 2) * (x + y) - 42, R(21, 10) * (x - y) - 42], (x, y), (24, 4)),
    ("Ví dụ 2 hai đội", [a + b - R(1, 8), 3 * a + 4 * b - R(5, 12)], (a, b), (R(1, 12), R(1, 24))),
    ("TM7 ca nô Đức Giang", [x - 30 * y, x - 24 * (y + R(1, 2))], (x, y), (60, 2)),
    ("TM8 hai đoạn đường", [50 * x + 45 * y - 165, y - x - R(1, 2)], (x, y), (R(3, 2), 2)),
    ("TM9 hai ô tô gặp nhau", [x - y - R(3, 2), 30 * x + 35 * y - 175], (x, y), (R(7, 2), 2)),
    ("TM10 xe tải, xe du lịch", [y - 60 * x, y - 40 * (x + R(3, 2))], (x, y), (3, 180)),
    ("TM11 xe khách, ô tô con", [y - 55 * x, y - 40 * (x + R(7, 4))], (x, y), (R(14, 3), R(770, 3))),
    ("TM12 may áo", [7 * x + 5 * y - 1540, y - x - 20], (x, y), (120, 140)),
    ("TM13 linh kiện", [5 * x + 4 * y - 1900, x - y - 20], (x, y), (220, 200)),
    ("TM14 Cầu Giấy", [x + y - 600, R(11, 10) * x + R(6, 5) * y - 685], (x, y), (350, 250)),
    ("TM15 Ngô Gia Tự", [x + y - 350, R(1, 5) * x + R(1, 10) * y - 50], (x, y), (150, 200)),
    ("TM16 vòi HHT", [a + b - R(1, 3), R(1, 3) * a + R(1, 2) * b - R(1, 8)], (a, b), (R(1, 4), R(1, 12))),
    ("TM17 Đức Giang", [a + b - R(1, 18), 6 * a + 8 * b - R(2, 5)], (a, b), (R(1, 45), R(1, 30))),
    ("TM18 Đa Trí Tuệ", [a + b - R(5, 24), 9 * a + R(6, 5) * (a + b) - 1], (a, b), (R(1, 12), R(1, 8))),
    ("TM19 Trưng Vương", [a + b - R(1, 6), 10 * a + 2 * (a + b) - 1], (a, b), (R(1, 15), R(1, 10))),
    ("TM23 xe con, xe tải", [2 * x + 2 * y - 200, x - y - 20], (x, y), (60, 40)),
    ("TM24 sông, bộ", [y - x - 17, 2 * y - R(7, 3) * x - 10], (x, y), (72, 89)),
    ("TM25 dự định 9 giờ", [x - 30 * (y + 1), x - 60 * (y - 1)], (x, y), (120, 3)),
    ("TM26 thép", [x + y - 1000, R(1, 10) * x + R(1, 5) * y - 160], (x, y), (400, 600)),
    ("TM27 Ngọc Lâm", [x + y - 9, R(4, 5) * x + R(9, 10) * y - R(37, 5)], (x, y), (7, 2)),
    ("TM28 ô tô đuổi xe máy", [y - 54 * x, y - 36 * (x + R(5, 2))], (x, y), (5, 270)),
    ("TM29 Hà Nội, Hải Phòng", [x - R(5, 2) * y, x - R(10, 3) * (y - 10)], (x, y), (100, 40)),
    ("TM30 Ngôi Sao", [a + b - R(1, 24), 10 * a + 15 * b - R(1, 2)], (a, b), (R(1, 40), R(1, 60))),
    ("TM31 Giảng Võ", [a + b - R(1, 4), 9 * a + (a + b) - 1], (a, b), (R(1, 12), R(1, 6))),
    ("TM32 Ái Mộ", [a + b - R(1, 6), 5 * a + 4 * b - R(7, 9)], (a, b), (R(1, 9), R(1, 18))),
    ("TM33 Ngô Sĩ Liên", [a + b - R(1, 12), 5 * a + 2 * b - R(1, 4)], (a, b), (R(1, 36), R(1, 18))),
]
loi = 0
for ten, he, an, mong in VIEC:
    s = solve(he, an, dict=True)
    ok = len(s) == 1 and tuple(s[0][v] for v in an) == tuple(mong)
    loi += not ok
    print("OK " if ok else "SAI", ten, s)
print(f"{len(VIEC) - loi}/{len(VIEC)} đúng")
