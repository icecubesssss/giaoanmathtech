#!/usr/bin/env python3
"""Tự kiểm đáp số phiếu chương II 9C bằng SymPy (đợt soát 30/12/2026).
    .venv/bin/python scripts/kiem_dap_so_ch2_3012.py
Mỗi dòng: (nhãn, biểu thức hai vế hoặc bất phương trình, tập nghiệm/ nghiệm seed ghi).
"""
from sympy import Eq, Rational as R, S, simplify, solve, solveset, symbols, sqrt, Interval, oo
from sympy import sympify

x, t, a = symbols("x t a", real=True)

PT = [  # (nhãn, vế trái, vế phải, nghiệm seed)
    ("P1 B1", "(x+1)*(2-3*x)", "0", [-1, R(2, 3)]),
    ("P1 B3e", "4-3*x", "11", [R(-7, 3)]),
    ("P1 B4c", "(2*x/3-1)*(x/2+3)", "0", [R(3, 2), -6]),
    ("P1 B4d", "(R(5,2)*x-R(15,2))*(R(1,5)*x+5)", "0", [3, -25]),
    ("P1 B4e", "(x-sqrt(3))*(2*x-4)", "0", [sqrt(3), 2]),
    ("P1 VD1a", "(2*x-3)**2", "(x+7)**2", [10, R(-4, 3)]),
    ("P1 VD1b", "x**2-9", "3*(x+3)", [-3, 6]),
    ("P1 VD2a", "(x+3)/(x-3)+(x-2)/x", "2", [R(-3, 2)]),
    ("P1 VD2b", "3/(x-2)+2/(x+1)", "(2*x+5)/((x-2)*(x+1))", []),
    ("P1 B11a", "x*(x-6)+2*(x-6)", "0", [6, -2]),
    ("P1 B11b", "x**2-4+(x-2)*(2*x+1)", "0", [2, -1]),
    ("P1 B11c", "(3*x-4)**2-(x+2)**2", "0", [3, R(1, 2)]),
    ("P1 B11d", "x**2*(x-3)+4*(3-x)", "0", [3, 2, -2]),
    ("P1 B12a", "60/x", "90/(x+20)", [40]),
    ("P1 B12b", "(x-1)/(x-2)+3", "(x-8)/(2-x)", [3]),
    ("P1 B12c", "(x+3)/(x-3)-3/x", "18/(x**2-3*x)", [-3]),
    ("P1 B12d", "2*x/(2*x-1)-(3-x)/((2*x-1)*(x+2))", "3/(x+2)", [0]),
    ("P1 VD3", "14/x", "21/(x+3)", [6]),
    ("P1 VD4", "6/x", "7/(x+2)", [12]),
    ("P1 B13", "3*x+7*(x+5)", "335", [30]),
    ("P1 B14", "60/(x+5)+60/(x-4)", "120/x", [40]),
    ("P1 B16c", "(R(13,10)*x+R(26,100))*(R(2,10)*x-4)", "0", [R(-1, 5), 20]),
    ("P1 B16e", "(x-1)*(3-2*x)*(3*x+7)", "0", [1, R(3, 2), R(-7, 3)]),
    ("P1 B21", "x/(x-2)", "1/(x+1)+1", None),  # kiểm riêng x=-4
    ("P1 B23a", "3*x*(x+1)-5*(x+1)", "0", [-1, R(5, 3)]),
    ("P1 B23b", "(3*x-1)**2-(x+3)*(3*x-1)", "0", [R(1, 3), 2]),
    ("P1 B23c", "3*x*(x+4)+x**2-16", "0", [-4, 1]),
    ("P1 B23d", "(3*x-2)**2-(2*x+5)**2", "0", [7, R(-3, 5)]),
    ("P1 B23e", "(3*x-2)*(x+1)", "x**2-1", [-1, R(1, 2)]),
    ("P1 B24a", "x/(2*x-1)", "(x-2)/(2*x+5)", [R(1, 5)]),
    ("P1 B24b", "2/(x+2)-5/(x-2)", "(x+6)/(x**2-4)", [-5]),
    ("P1 B24c", "(x+2)/(x-2)-(x-2)/(2+x)", "(x**2+16)/(x**2-4)", [4]),
    ("P1 B24d", "x/(x-5)-2/(x+5)", "x**2/(x**2-25)", [R(-10, 3)]),
    ("P1 B24e", "1+(2*x-5)/(x-2)-(3*x-5)/(x-1)", "0", [3]),
    ("P1 B25", "x/40-(x+30)/50", "3", [720]),
    ("P1 B26", "1800/(x+6)", "R(8,10)*1800/x", [24]),
    ("P4 B10a", "10*(2*x-1)", "(3*x+7)*(2*x-1)", [R(1, 2), 1]),
    ("P4 B10b", "3/(x+2)-4/(2-x)", "7/(x**2-4)", [R(5, 7)]),
    ("P4 B13", "x/30-x/40", "R(3,4)", [90]),
    ("P4 B26a", "2*x*(x+5)-(x**2-25)", "0", [-5]),
    ("P4 B26b", "(x-3)*(x+2)-x**2+9", "0", [3]),
    ("P4 B26c", "(2*x-2)/(x-3)-(x-5)/(x+3)", "-21/(x**2-9)", [0, -12]),
    ("P4 B27", "x*(x+3)-x**2", "21", [7]),
    ("P4 B31", "x/8-x/12", "R(1,6)", [4]),
    ("KT C1", "(x+1)*(2*x-3)", "0", [-1, R(3, 2)]),
    ("KT C7", "(x-2)**2-5*x*(2-x)", "0", [2, R(1, 3)]),
    ("KT C8", "1/(x-1)-4*x/(x**2-1)", "(x-1)/(x+1)", [0]),
    ("KT C12", "x/12-x/15", "R(3,4)", [45]),
]

BPT = [  # (nhãn, bất phương trình, tập nghiệm seed)
    ("P3 VD1a", "2*x*(6*x-1) > (3*x-2)*(4*x+3)", Interval.open(-oo, 2)),
    ("P3 VD1b", "(3*x-5)/8+(1-5*x)/4 <= R(1,2)", Interval(-1, oo)),
    ("P3 B11a", "6 < x-3", Interval.open(9, oo)),
    ("P3 B11c", "9-3*x <= 0", Interval(3, oo)),
    ("P3 B17a", "5*x-1 > 3*x+3", Interval.open(2, oo)),
    ("P3 B17b", "1+(x+4)/5 < x-(x+3)/3", Interval.open(6, oo)),
    ("P3 B17c", "(x-1)/2-(7*x+3)/15 >= (2*x+1)/3+(3-2*x)/5", Interval(-oo, -7)),
    ("P3 B17d", "x*(x-2) <= x**2-5", Interval(R(5, 2), oo)),
    ("P3 B18", "3*x+1 <= 5", Interval(-oo, R(4, 3))),
    ("P3 VD2", "441-7*x <= 350", Interval(13, oo)),
    ("P3 B19", "60+35*x <= 800", Interval(-oo, R(148, 7))),
    ("P3 B20", "R(45,1000)*x >= R(18,10)", Interval(40, oo)),
    ("P3 B21", "5*x-2*(20-x) >= 30", Interval(10, oo)),
    ("P3 VD3", "12*(R(35,100)*x-410) >= 1380", Interval(1500, oo)),
    ("P3 B22", "25*(2*(2*x+9)*18)-20*(2*25*(x+1)) >= 17500", Interval(13, oo)),
    ("P3 B23", "(R(201,10)+x)/4 >= 7", Interval(R(79, 10), oo)),
    ("P3 B32b", "-5*x-11 < 13-3*x", Interval.open(-12, oo)),
    ("P3 B32c", "(1-2*x)/4-2 < (1-5*x)/8", Interval.open(-oo, 15)),
    ("P3 B32d", "(x-1)/6+(x+1)/2 <= (3*x-5)/4+R(1,2)", Interval(13, oo)),
    ("P3 B32e", "(x-2)/3+x > (2*x-1)/6+1", Interval.open(R(3, 2), oo)),
    ("P3 B33", "2*x-3 > x-5", Interval.open(-2, oo)),
    ("P3 B34", "18+13*x <= 180", Interval(-oo, R(162, 13))),
    ("P3 B35", "R(1062,1000)*x >= 318600000", Interval(300000000, oo)),
    ("P3 B36", "5+2*x-(25-x) >= 25", Interval(15, oo)),
    ("P3 B37", "2*x-(15-x) >= 15", Interval(10, oo)),
    ("P4 B9", "-2*x+6 >= 0", Interval(-oo, 3)),
    ("P4 B11", "(8-3*x)/2-x < 5", Interval.open(R(-2, 5), oo)),
    ("P4 B12", "(2*9+2*R(15,2)+x)/5 >= 8", Interval(7, oo)),
    ("P4 B29", "x**2-3*x+1 >= 2*(x-1)-x*(3-x)", Interval(-oo, R(3, 2))),
    ("P4 B30", "4*x-(25-x) > 82", Interval.open(R(107, 5), oo)),
    ("KT C10", "(4*x-2)/3+x <= (1+5*x)/4", Interval(-oo, R(11, 13))),
    ("KT C11", "12500+4500*x >= 50000", Interval(R(25, 3), oo)),
]


def main():
    loi = 0
    ns = {"R": R, "sqrt": sqrt, "x": x}
    for nhan, vt, vp, ds in PT:
        if ds is None:
            continue
        eq = Eq(sympify(vt, locals=ns), sympify(vp, locals=ns))
        kq = sorted(solve(eq, x), key=lambda v: float(v))
        mong = sorted([S(v) for v in ds], key=lambda v: float(v))
        ok = len(kq) == len(mong) and all(simplify(p - q) == 0 for p, q in zip(kq, mong))
        loi += not ok
        print(("✓" if ok else "✗"), nhan, kq, "" if ok else f"(seed {mong})")
    vt = sympify("x/(x-2) - 1/(x+1) - 1", locals=ns).subs(x, -4)
    print("✓" if vt == 0 else "✗", "P1 B21 x=-4 là nghiệm:", vt == 0)
    for nhan, bpt, ds in BPT:
        kq = solveset(sympify(bpt, locals=ns), x, S.Reals)
        ok = kq == ds
        loi += not ok
        print(("✓" if ok else "✗"), nhan, kq, "" if ok else f"(seed {ds})")
    # các phép tính số rời
    print("P3 B15", 48000 * R(75, 100), 48000 * R(110, 100), "· P4 B32", R(82) / R(165, 100) ** 2 * 1.0,
          "· P3 B35", R(3186, 10000) * 10**9 / R(1062, 1000))
    print("SAI:", loi)


if __name__ == "__main__":
    main()
