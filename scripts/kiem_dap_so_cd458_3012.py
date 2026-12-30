#!/usr/bin/env python3
"""Soát CĐ vào 10 (30/12): tự kiểm mọi đáp số phiếu 4, 5, 8 bằng SymPy (rút gọn, tập x, GTLN/GTNN, Viète)."""
from sympy import *
t = symbols('t', nonnegative=True)  # t = sqrt(x)
x = t**2
def eq(a, b): return simplify(a - b) == 0
def chk(name, ok): print(('OK ' if ok else '!! ') + name)
def int_x(expr, xs, cond=lambda v: True):
    """các x nguyên trong xs (thỏa cond) làm expr nguyên"""
    r = []
    for v in xs:
        if not cond(v): continue
        val = nsimplify(expr.subs(t, sqrt(v)))
        if val.is_integer: r.append(v)
    return r
def real_x_int(expr, lo_open, domain_ok):
    """x thực: giải expr = k cho các k nguyên trong ảnh (quét k)"""
    r = set()
    for k in range(-60, 60):
        for s in solve(Eq(expr, k), t):
            if s.is_real and s >= 0:
                v = nsimplify(s**2)
                if domain_ok(v): r.add(v)
    return sorted(r)
print("=== PHIẾU 4")
P = 6/(t+1); chk("KTBC x∈{0,1,4,25}", int_x(P, range(0, 2000)) == [0,1,4,25]); chk("KTBC x=1/4 → 4", P.subs(t, Rational(1,2)) == 4)
# VD1
A = (x-7)/t; B = 1/(t+2) + 1/(2-t) + (x-2*t+4)/(x-4)
chk("VD1 A(9)=2/3", A.subs(t,3)==Rational(2,3)); chk("VD1 B", eq(B, t/(t+2)))
chk("VD1 x∈{1,7}", int_x(A*B, range(1,3000), lambda v: v!=4) == [1,7])
# Bài 1
A = (t+3)/(t+1); B = 5/(t-3) - (t+27)/(x-9)
chk("B1 A(25)=4/3", A.subs(t,5)==Rational(4,3)); chk("B1 B", eq(B, 4/(t+3)))
chk("B1 x=1", int_x(A*B, range(1,3000), lambda v: v!=9) == [1])
# VD2
A = (t-1)/(t+1); B = (t+3)/(t+1) - 5/(1-t) + 4/(x-1)
chk("VD2 A(25)=2/3", A.subs(t,5)==Rational(2,3)); chk("VD2 B", eq(B,(t+6)/(t-1)))
chk("VD2 x", real_x_int(simplify(A*B), 0, lambda v: v!=1) == sorted([0, Rational(1,16), Rational(4,9), Rational(9,4), 16]))
# Bài 2
A = 7/(t+8); B = t/(t-3) + (2*t-24)/(x-9)
chk("B2 A(4)=7/10", A.subs(t,2)==Rational(7,10)); chk("B2 B", eq(B,(t+8)/(t+3)))
chk("B2 x", real_x_int(simplify(A*B),0, lambda v: v!=9) == [Rational(1,4), 16])
# Bài 3
A = 8/t; B = 1/t - t/(2-t) - (t+2)/(t*(t-2))
chk("B3 A(4/9)=12", A.subs(t,Rational(2,3))==12); chk("B3 B", eq(B,(t+2)/t))
C = simplify(A/B); xs = real_x_int(C,0, lambda v: v>0 and v!=4)
chk(f"B3 C max nguyên: x={xs[0]} C={C.subs(t,sqrt(xs[0]))}", xs[0]==Rational(4,9) and C.subs(t,Rational(2,3))==3 and all(C.subs(t,sqrt(v))<=3 for v in xs))
# Bài 4
A = 1/(t-1) + t/(x-1); B = (2*t+1)/(x+2*t+1)
chk("B4 B(9)=7/16", B.subs(t,3)==Rational(7,16)); M = simplify(A/B); chk("B4 M", eq(M,(t+1)/(t-1)))
chk("B4 x∈{0,4,9}", int_x(M, range(0,3000), lambda v: v!=1) == [0,4,9])
# Bài 5
A = (x-5)/t; B = (2*x+2*t)/(x-1) - t/(t-1)
chk("B5 A(36)=31/6", A.subs(t,6)==Rational(31,6)); chk("B5 B", eq(B, t/(t-1)))
P = simplify(A*B); chk("B5 x∈{5,9,25}", [v for v in int_x(P, range(1,3000), lambda v: v!=1) if P.subs(t,sqrt(v))>=0] == [5,9,25])
# Bài 6
Pp = 5/(t-2); Q = t/(t+2) - 2/(t-2) + 8/(x-4)
chk("B6 P(25)=5/3", Pp.subs(t,5)==Rational(5,3)); chk("B6 Q", eq(Q,(t-2)/(t+2)))
M = simplify(Pp*Q); xs = [v for v in real_x_int(M,0,lambda v: v!=4) if isprime(int(M.subs(t,sqrt(v))))]; chk(f"B6 nguyên tố x={xs}", xs==[Rational(1,4)])
# Bài 7
A = t/(t+2); B = (t-3)/(x-1) - 3/(t+1) - t/(1-t)
chk("B7 A(4/9)=1/4", A.subs(t,Rational(2,3))==Rational(1,4)); chk("B7 B", eq(B, t/(t+1)))
M = simplify(2*A/B); chk("B7 M không nguyên", real_x_int(M,0,lambda v: v>0 and v!=1)==[] and eq(M, 2*(t+1)/(t+2)))
# Bài 8
A = (2*t+5)/t; B = (x-4*t+1)/(x-1) + 2/(t+1) - 1/(1-t)
chk("B8 A(36)=17/6", A.subs(t,6)==Rational(17,6)); chk("B8 B", eq(B, t/(t+1)))
chk("B8 x", real_x_int(simplify(A*B),0,lambda v: v>0 and v!=1)==[Rational(1,4),4])

print("=== PHIẾU 5")
def minmax(expr, dom):  # trên lưới t
    import numpy as np
    f = lambdify(t, expr); vals = [(f(float(s)), s) for s in dom]
    return min(vals), max(vals)
A=(t-2)/(t+1); B = x/(x-4)+1/(t-2)+1/(t+2)
chk("VD1 A(25)=1/2", A.subs(t,5)==Rational(1,2)); chk("VD1 B", eq(B,t/(t-2))); P=simplify(A*B); chk("VD1 P=√x/(√x+1), min 0 tại 0", eq(P,t/(t+1)) and P.subs(t,0)==0)
A=(x-2*t)/(t+1); B=(t-1)/(t+2)-(5*t-2)/(4-x)
chk("B1 A(9)=3/4", A.subs(t,3)==Rational(3,4)); chk("B1 B", eq(B,t/(t-2))); P=simplify(A*B); chk("B1 P=x/(√x+1)", eq(P,x/(t+1)))
A=(t-7)/t; B=2*t/(t-3)-(x+9*t)/(x-9)
chk("B2 A(25)=-2/5", A.subs(t,5)==Rational(-2,5)); chk("B2 B", eq(B,t/(t+3))); P=simplify(A*B)
vals=[(P.subs(t,sqrt(n)),n) for n in range(1,5000) if n!=9]; chk(f"B2 min {min(vals)}", min(vals)==(Rational(-3,2),1))
A=(t-2)/(2*t+1); B=(t+1)/(t+2)+t/(t-2)+(x-t-2)/(4-x)
chk("VD2 A(4+2√3)", simplify(A.subs(t,sqrt(3)+1)-(9-5*sqrt(3))/3)==0); chk("VD2 B", eq(B,t/(t-2)))
P=expand(x-3*t/(t-2)*(t-2)+5); chk("VD2 P min 11/4 tại x=9/4", eq(P,(t-Rational(3,2))**2+Rational(11,4)))
A=(x+5)/(t-2); B=1/(t+2)-2/(t-2)+(x-3*t+10)/(x-4)
chk("B3 A(64)=23/2", A.subs(t,8)==Rational(23,2)); chk("B3 B", eq(B,(t-2)/(t+2))); P=simplify(A*B)
cp=solve(diff(P,t),t); chk(f"B3 min: t*={cp}, P={P.subs(t,1)}", cp==[1] and P.subs(t,1)==2 and P.subs(t,0)>2)
A=2025/(t+8); B=t/(t-3)+(t-21)/(x-9)+1/(t+3)
chk("B4 A(289)=81", A.subs(t,17)==81); chk("B4 B", eq(B,(t+8)/(t+3))); P=simplify(A*B); chk("B4 max 675 tại 0", eq(P,2025/(t+3)) and P.subs(t,0)==675)
Pp=t/(t+1); Q=(t+1)/(t-1)+(t-2)/(1-x)
chk("B5 P(144)=12/13", Pp.subs(t,12)==Rational(12,13)); chk("B5 P+Q", eq(Pp+Q,(2*x+3)/(x-1)))
vals=[((2*n+3)/Rational(n-1),n) for n in range(2,3000)]; chk(f"B5 max {max(vals)}", max(vals)==(7,2))
A=(t+3)/(t-2); B=t/(t+3)-2/(3-t)+(7*t+3)/(x-9)
chk("B6 A(16)=7/2", A.subs(t,4)==Rational(7,2)); chk("B6 B", eq(B,(t+3)/(t-3))); M=simplify(B/A)
vals=[(N(M.subs(t,sqrt(n)),30),n) for n in range(0,5000) if n not in (4,9)]; mx=max(vals); chk(f"B6 max tại x={mx[1]}, M=4+√10", mx[1]==10 and simplify(M.subs(t,sqrt(10))-(4+sqrt(10)))==0)
A=(2*t-1)/(t+3); B=t/(t+3)-4/(t-3)+(x+t+12)/(x-9)
chk("B7 A(16)=1", A.subs(t,4)==1); chk("B7 B", eq(B,2*t/(t+3))); P=simplify(A/B)
vals=[(N(P.subs(t,sqrt(n))),n) for n in range(1,5000) if n!=9]; chk(f"B7 min {min(vals)}", min(vals)[1]==1 and P.subs(t,1)==Rational(1,2))
A=(t+1)/(x+t+1); B=(t+1)/(x-1)-(x+2)/(x*t-1)
chk("B8 A(9)=4/13", A.subs(t,3)==Rational(4,13)); P=simplify(B-A); chk("B8 P", eq(P,-t/(x+t+1)))
Q=simplify(2/P+t); cp=[c for c in solve(diff(Q,t),t) if c.is_positive]; chk(f"B8 max t*={cp} Q={simplify(Q.subs(t,cp[0]))}", cp==[sqrt(2)] and simplify(Q.subs(t,sqrt(2))-(-2*sqrt(2)-2))==0)

print("=== PHIẾU 8")
X=symbols('X'); m=symbols('m')
def roots(p): return Poly(p,X).all_roots() if not p.free_symbols-{X} else solve(p,X)
r=solve(X**2-3*X-4,X); chk("KTBC", sum(r)==3 and r[0]*r[1]==-4)
r=solve(X**2-3*X-1,X); chk("VD1 S=-36", simplify(r[0]**2/r[1]+r[1]**2/r[0]+36)==0)
x1=sqrt(2)-1; mm=-(x1**2+x1); r=solve(X**2+X+mm,X); x2=[v for v in r if simplify(v-x1)!=0][0]; chk(f"B1 x2={simplify(x2)} A", simplify(2025*x1-2026*x2-(4051*sqrt(2)-2025))==0)
r=solve(X**2-3*X-2,X); chk("B2 m=-26", simplify((r[0]**2+r[1]**2)*r[0]*r[1]+26)==0)
r=solve(X**2-6*X+4,X); chk("VD2 A=32", all(simplify(a**2+3*b+12/a-32)==0 for a,b in [(r[0],r[1]),(r[1],r[0])]))
r=solve(3*X**2-5*X+1,X); chk("B3 M=10/9", all(simplify((a-b)**2+a*(a-Rational(5,3))-Rational(10,9))==0 for a,b in [(r[0],r[1]),(r[1],r[0])]))
r=solve(X**2+4*X-3,X); chk("VD3 m=1", all(solve(Eq(b+m*a,(19-m*b**2)/a),m)==[1] for a,b in [(r[0],r[1]),(r[1],r[0])]))
ok=set()
for mv in [Rational(k,4) for k in range(-80,81)]:
    r=solve(X**2-mv*X+2*mv-4,X)
    if len(r)==2 and all(v.is_real for v in r) and simplify(abs(r[0])+abs(r[1])-3)==0: ok.add(mv)
chk(f"B4 m={sorted(ok)}", ok=={1,3})
r=solve(2*X**2-4*X-5,X); chk("B5 A=13/2", all(simplify((a+2*b)*(a-b)+3*b**2-Rational(13,2))==0 for a,b in [(r[0],r[1]),(r[1],r[0])]))
chk("B6a", set(solve(X**2+2*X-3,X))=={1,-3}); mv=solve(9-3*m+m-1,m); chk(f"B6b m={mv}, nghiệm còn {solve(X**2-4*X+3,X)}", mv==[4])
x1=sqrt(2)+1; mv=solve(x1**2-m*x1-1,m)[0]; r=solve(X**2-mv*X-1,X); x2=[v for v in r if simplify(v-x1)!=0][0]; chk(f"B7 x2={simplify(x2)} K", simplify(x1/x2+x2/x1+6)==0)
r=solve(4*X**2-2*X-1,X); chk("B8 A=1", all(simplify((a-b)**2-a*(a-Rational(1,2))-1)==0 for a,b in [(r[0],r[1]),(r[1],r[0])]))
a_=symbols('a'); r=solve(X**2-2*X-2,X); chk("B9 a=20", solve(r[0]/r[1]+r[1]/r[0]+a_/(r[0]+r[1])-6,a_)==[20])
r=sorted(solve(X**2+2*X-9,X), key=lambda v: N(v)); chk("B10 m=1/11", solve(m*r[0]**2+m*r[1]**2-(abs(r[0])-abs(r[1])),m)==[Rational(1,11)])
ok=[]
for mv in [Rational(k,4) for k in range(-80,81)]:
    r=solve(X**2-mv*X-6,X)
    if any(simplify(2*abs(a*b)+3*abs(a)-3*b)==0 for a,b in [(r[0],r[1]),(r[1],r[0])]): ok.append(mv)
chk(f"B11 m={ok}", ok==[4])
