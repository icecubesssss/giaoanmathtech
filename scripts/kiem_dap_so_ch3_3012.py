#!/usr/bin/env python3
"""Kiểm đáp số rút gọn phiếu ch.III 9C bằng SymPy (thay vài x thoả ĐKXĐ) — soát 30/12/2026."""
from sympy import sqrt, Rational as R, nsimplify, simplify, cbrt, symbols, pi, N, real_root
t = symbols('t', positive=True)  # t = sqrt(x)
def kiem(ten, goc, kq, ts=(R(1,4), 2, 5, 7, R(9,2), 11)):
    sai = [v for v in ts if simplify(goc.subs(t, v) - kq.subs(t, v)) != 0]
    print(("OK " if not sai else "SAI"), ten, sai)
x = t**2
# P3
kiem("P3 B7 N", (1/t + t/(t+1))*(x+t)/t, (x+t+1)/t)
kiem("P3 VD3 K", (1+x*t)/(1+t), x-t+1)
kiem("P3 B8", (x+4)/(x-4) - 2/(t-2), t/(t+2), (1, 3, 5, 9))
kiem("P3 B9", t/(t-3) - 6*t/(x-9) - 3/(t+3), (t-3)/(t+3), (1, 2, 4, 5))
kiem("P3 B10", t/(t-2) + (x-2*t)/(4-x) + t/(t+2), t/(t-2), (1, 3, 5))
kiem("P3 B11", (t+1)/(t-2) + 2*t/(t+2) + (2+5*t)/(4-x), 3*t/(t+2), (1, 3, 5))
kiem("P3 B12", (3-2*t)/(t-2) + (2*x-4)/(x-4), -1/(t+2), (1, 4, 5))
kiem("P3 B13", t/(t+2) + t/(t-2) + 4*t/(x-4), 2*t/(t-2), (1, 3, 5))
kiem("P3 B14 A", 2/(t+4) + t/(t-4) - (10*t-8)/(x-16), t/(t+4), (1, 2, 5))
kiem("P3 VD2", t/(t+1) + t/(t-1), 2*x/(x-1), (2, 3, 5))
kiem("P3 B21", (t+2)/(t-2) - 4/(t+2), (x+12)/(x-4), (1, 3, 5))
a, b = symbols('a b', positive=True)
print("P3 B22", simplify((a**3+b**3)/(a+b) - (a**2-a*b+b**2)))
kiem("P3 B23", (1/(x+t) - 1/(t+1)) / ((t-1)/(x+2*t+1)), -(t+1)/t, (2, 3, 5))
kiem("P3 B25", (t-1)/(t+2) + (5*t-2)/(x-4), t/(t-2), (1, 4, 5))
kiem("P3 B26", 3/(t-2) - (t+10)/(x-4), 2/(t+2), (1, 3, 5))
kiem("P3 B27", t/(t+1) + (2*t+4)/(1-x) + 4/(t-1), t/(t-1), (2, 3, 5))
kiem("P3 B28", 2*t/(t+3) + t/(t-3) + 2*x/(9-x), t/(t+3), (1, 2, 4))
kiem("P3 B29 B", (2*t-3)/(t-1) + (3-t)/(x-1), 2*t/(t+1), (2, 3, 5))
kiem("P3 B30 B", 4/(t+1) - (2-3*t)/t + (t+2)/(x+t), 3*(t+2)/(t+1))
kiem("P4 B11", (x-8)/(t-3), t+3+1/(t-3), (1, 2, 4))
kiem("P4 B26 P", (t/(t-3)) / (t/(3*t+1)), (3*t+1)/(t-3), (1, 2, 4))
kiem("KT 5b", 5/(t-2) - (16+2*t)/(x-4), 3/(t+2), (1, 3, 5))
kiem("KT 9 B", t/(t+6) + 1/(t-6) + (17*t+30)/(x-36), (t+6)/(t-6), (1, 2, 7))
# Biểu thức số
for ten, e, kq in [
  ("P2 B13", 4/(3-sqrt(7)) - 6*sqrt(2)/sqrt(4-sqrt(7)), 4),
  ("P2 B10b", (sqrt(10)-sqrt(20))/(sqrt(4)-sqrt(8)), sqrt(10)/2),
  ("P2 B10d", 3/(sqrt(10)+sqrt(7)) - sqrt(10), -sqrt(7)),
  ("P2 B24c", 14/(3+sqrt(2)) + abs(1-2*sqrt(2)), 5),
  ("P2 B24d", 1/(sqrt(2)-1) - sqrt(8) + abs(2-sqrt(2)) - 3, -2*sqrt(2)),
  ("P2 VD3", sqrt((2-sqrt(3))/(2+sqrt(3))), 2-sqrt(3)),
  ("P2 B26", sqrt(63**3+1)/sqrt(63**2-62), 8),
  ("P4 B22a", 14*sqrt(125) - 4*sqrt(15)/sqrt(3) - 13*sqrt(15)*sqrt(3), 27*sqrt(5)),
  ("P4 B22b", abs(2-sqrt(3)) - sqrt(75) + (3-sqrt(3))/(sqrt(3)-1) + sqrt(75), 2),
  ("P4 B22c", sqrt(20) - sqrt(45)/3 + 2*abs(1-sqrt(5)), 3*sqrt(5)-2),
  ("P1 B34b", sqrt(9-4*sqrt(5)) - sqrt(9+4*sqrt(5)), -4),
  ("P1 B37", 2*sqrt(24)*sqrt(40), 16*sqrt(15)),
  ("KT 6a", sqrt(39)/sqrt(13) - R(3,4)*sqrt(48) + abs(2-2*sqrt(3)), -2),
  ("KT 6b", ((sqrt(6)+sqrt(2))/(1+sqrt(3)) + 3/(sqrt(5)-sqrt(2)))*(sqrt(5)-sqrt(8)), -3)]:
    print("OK " if abs(N(e - kq, 30)) < 1e-20 else "SAI", ten, N(e, 12))
print("P4 B10 r =", N(real_root(R(75,16), 3), 10), " KT8 a =", N(real_root(220348, 3), 10), " sqrt21 =", N(sqrt(21), 6))
