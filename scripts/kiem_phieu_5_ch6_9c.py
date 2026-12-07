#!/usr/bin/env python3
"""Kiểm SymPy đáp số phiếu 5 chương VI 9C (bài mới / bài sửa lời giải khi dựng lại theo luật 30/11)."""
from sympy import Rational as R, nsimplify, solve, sqrt, symbols, simplify

x, m = symbols("x m")
loi = 0


def ok(ten, dung):
    global loi
    loi += not dung
    print(("OK  " if dung else "SAI ") + ten)


d = lambda a, b, c: b**2 - 4 * a * c
ok("NB S2 TN1: Δ(3x²-4x+1)=4>0", d(3, -4, 1) == 4)
ok("NB Δ(x²-2x-m-1)=4m+8", simplify(d(1, -2, -m - 1) - (4 * m + 8)) == 0)
ok("NB S2 1a vô nghiệm", d(1, -3, 7) == -19)
ok("NB S2 1c {-3/2, 2/5}", set(solve(-10 * x**2 - 11 * x + 6, x)) == {R(-3, 2), R(2, 5)})
ok("NB S2 1d kép 5/3", solve(9 * x**2 - 30 * x + 25, x) == [R(5, 3)])
ok("BTVN S2 1e kép √2", solve(x**2 - 2 * sqrt(2) * x + 2, x) == [sqrt(2)])
ok("BTVN CD 4: Δ=57, S=3/2, P=-3", d(2, -3, -6) == 57)
ok("BTVN Cầu Diễn (1) {1, 3/2}", set(solve(2 * x**2 - 5 * x + 3, x)) == {1, R(3, 2)})
ok("BTVN Cầu Diễn (2) (5±√41)/2", set(solve(x**2 - 5 * x - 4, x)) == {(5 + sqrt(41)) / 2, (5 - sqrt(41)) / 2})

# TH Lê Ngọc Hân: x² + (m+2)x + 2m = 0, 2x1 + 3x2 = 1
ms = solve((-3 * m - 7) * (2 * m + 5) - 2 * m, m)
dung = set(ms) == {R(-5, 3), R(-7, 2)}
for mv in ms:
    r = solve(x**2 + (mv + 2) * x + 2 * mv, x)
    dung &= any(simplify(2 * a + 3 * b - 1) == 0 for a in r for b in r if a != b or len(r) == 1)
ok("TH Lê Ngọc Hân m ∈ {-5/3, -7/2}", dung)

ok("TH 6.51 lãi 10%", [v for v in solve(100 * (1 + x)**2 + 50 * (1 + x) - 176, x) if v > 0] == [R(1, 10)])
ok("TH S2 Bài 12 lãi 5%", [v for v in solve(150 * (1 + x)**2 - nsimplify("165.375"), x) if v > 0] == [R(1, 20)])
ok("TH luyện đề 5: m=-3, T=-16/3", R(3, -1) + R(-1, 3) - 2 == R(-16, 3) and 3 * (-1) == -3)
ok("TH Đức Giang: m>1/2, A=4", simplify(d(1, -2 * (m + 1), m**2 + 2) - (8 * m - 4)) == 0 and (36 - 12) / 6 == 4)
ok("VD Hà Đông m=5", solve((m + 1) / 3 - 2, m) == [5])
ok("TH S2 Bài 8: rộng 8, dài 10", [v for v in solve((x - 3) * (80 / x + 10) - 100, x) if v > 3] == [8])
ok("TH S2 Bài 9: dài 40", [v for v in solve(4 * (x - 8) * (62 - x) - 2816, x) if 35 <= v < 62] == [40])
raise SystemExit(loi)
