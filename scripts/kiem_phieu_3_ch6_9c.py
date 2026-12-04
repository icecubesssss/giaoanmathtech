#!/usr/bin/env python3
"""Kiểm SymPy đáp số các câu mới của phiếu 3 ch.VI 9C (dung_phieu_3_ch6_9c.py)."""
from sympy import Rational as R, sqrt, symbols, solve, simplify, factor, linsolve, Eq, Abs, nsimplify, expand
x, y, m = symbols("x y m")


def nghiem(p):
    return solve(p, x)


def bt(p, f):
    a, b = nghiem(p)
    return nsimplify(simplify(f(a, b)))


def ok(ten, a, b):
    assert simplify(a - b) == 0, (ten, a, b)
    print("OK", ten, b)


ok("1.23b", linsolve([R(2, 10)*x + R(1, 10)*y - R(3, 10), 3*x + y - 5], x, y).args[0][0], 2)
print(linsolve([R(1, 2)*x + 2*y + R(5, 2), R(7, 10)*x - 3*y - R(81, 10)], x, y), "1.24a (3,-2)")
print(linsolve([5*x - 3*y + 2, 14*x + 8*y - 19], x, y), "1.24b (1/2,3/2)")
print(linsolve([5*x + 7*y + 1, 3*x + 2*y + 5], x, y), "1.19 B (-3,2)")
print(linsolve([R(3, 2)*x - R(6, 10)*y - R(3, 10), -2*x + y + 2], x, y), "1.21 C (-3,-8)")
print(linsolve([R(6, 10)*x + R(3, 10)*y - R(18, 10), 2*x + y + 6], x, y), "1.22 B vô nghiệm")
print(linsolve([2*x + 5*y - 10, R(2, 5)*x + y - 1], x, y), "1.23a vô nghiệm")
print(linsolve([R(3, 2)*x - y - R(1, 2), 6*x - 4*y - 2], x, y), "1.23c vô số")
print(linsolve([2*(x-2) + 3*(1+y) + 2, 3*(x-2) - 2*(1+y) + 3], x, y), "1.24c (1,-1)")
ok("B2 đk", solve(25 - 4*m, m)[0], R(25, 4))
ok("3d", bt(x**2-7*x+5, lambda a, b: 1/(a-2)+1/(b-2)), R(-3, 5))
ok("3a", bt(x**2-7*x+5, lambda a, b: (a+1)*(b+1)), 13)
ok("7b", bt(x**2-4*x-3, lambda a, b: Abs(a-b)), 2*sqrt(7))
ok("7c", bt(x**2-4*x-3, lambda a, b: a/(b-1)+b/(a-1)), -3)
print(solve(2*x**2-5*x+1, x), solve(x**2+8*x+16, x), "LT5")
print(factor(x**2+x*y), factor(6*x**2*y-18*x*y), "2.22ab")
ok("6.43", bt(x**2-5*x+6, lambda a, b: a**2+b**2), 13)
ok("6.48a", bt(x**2-11*x+30, lambda a, b: a**2+b**2), 61)
ok("6.48b", bt(x**2-11*x+30, lambda a, b: a**3+b**3), 341)
ok("v04a", bt(x**2-x-10, lambda a, b: a**2+b**2), 21)
ok("v04b", bt(x**2-x-10, lambda a, b: 1/a+1/b), R(-1, 10))
ok("v10", bt(x**2+x-6, lambda a, b: a/b+b/a), R(-13, 6))
ok("v11", bt(3*x**2-5*x+1, lambda a, b: a**2+b**2-6*a*b), R(1, 9))
print(solve(3*x**2-11*x+8), solve(4*x**2+15*x+11), solve(x**2+2*sqrt(2)*x+2), "LT2")
print(solve(x**2-4*x), solve(2*x**3-2*x), "2.24")
print(factor(x**3-4*x), factor(x**4-8*x), factor(x**2-9+x*y+3*y), factor(x**2*y+x**2+x*y-1), "2.22cd 2.23")
ok("B5b", solve([x + y - 5, x - 4*y], [x, y])[y], 1)
ok("11b", R(6, 3), 2)
# VD tl-viete-24: m=-4
sol = []
for mv in solve((2*(m-2))*(5-(m**2+2*m-3)), m):
    p = x**2 - 2*(mv-2)*x + mv**2 + 2*mv - 3
    disc = (2*(mv-2))**2 - 4*(mv**2+2*mv-3)
    if disc > 0 and mv**2+2*mv-3 != 0:
        a, b = solve(p, x)
        if simplify(1/a+1/b-(a+b)/5) == 0:
            sol.append(mv)
ok("tl-viete-24", sol[0], -4); assert sol == [-4]
