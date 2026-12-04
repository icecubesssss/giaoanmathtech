#!/usr/bin/env python3
"""Hình TikZ cho phiếu 3 ch.IX 9C (khung 02/12/2026). Toạ độ TÍNH, có assert kiểm cấu hình đúng đề.
Dùng bởi scripts/dung_phieu_3_ch9_9c_0212.py.  Chạy riêng: in kiểm tra số đo.
"""
import math


def P(a, R=1.5, c=(0.0, 0.0)):
    return (c[0] + R * math.cos(math.radians(a)), c[1] + R * math.sin(math.radians(a)))


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def add(p, q, k=1.0):
    return (p[0] + k * q[0], p[1] + k * q[1])


def unit(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n)


def inter(p1, p2, p3, p4):
    d1, d2, r = sub(p2, p1), sub(p4, p3), sub(p3, p1)
    den = d1[0] * (-d2[1]) + d2[0] * d1[1]
    t = (r[0] * (-d2[1]) + d2[0] * r[1]) / den
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])


def foot(p, a, b):
    d = sub(b, a)
    t = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + t * d[0], a[1] + t * d[1])


def ang(v, p, q):
    a, b = sub(p, v), sub(q, v)
    return math.degrees(math.acos(max(-1, min(1, (a[0] * b[0] + a[1] * b[1]) / math.hypot(*a) / math.hypot(*b)))))


def side(p, a, b):
    """dấu của p so với đường thẳng ab"""
    return math.copysign(1, (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))


def c(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def dir_(v, p):
    return math.degrees(math.atan2(p[1] - v[1], p[0] - v[0]))


def vuong(v, p, q, s=0.16):
    assert abs(ang(v, p, q) - 90) < 1e-6, ang(v, p, q)
    u1, u2 = unit(sub(p, v)), unit(sub(q, v))
    a = add(v, u1, s)
    b = add(a, u2, s)
    d = add(v, u2, s)
    return f"\\draw[ink, line width=0.55pt] {c(a)} -- {c(b)} -- {c(d)};"


def cung(v, p, q, r=0.28, mau="brand", dem=1):
    """cung đánh dấu góc pvq (góc < 180)"""
    a1, a2 = dir_(v, p), dir_(v, q)
    d = (a2 - a1) % 360
    if d > 180:
        a1, a2 = a2, a1
        d = 360 - d
    out = ""
    for i in range(dem):
        rr = r + 0.06 * i
        out += f"\\draw[{mau}] {c(add(v, (math.cos(math.radians(a1)), math.sin(math.radians(a1))), rr))} arc[start angle={a1:.1f}, end angle={a1 + d:.1f}, radius={rr}];"
    return out


def coords(**k):
    return "".join(f"\\coordinate ({n}) at {c(p)};" for n, p in k.items())


def nhan(**k):
    """k: ten=(p, vị trí)"""
    return "".join(f"\\node[{pos}] at ({n}) {{${n}$}};" for n, (pos) in k.items())


def cham(*ten):
    return "\\foreach \\p in {" + ",".join(ten) + "}{\\fill[ink] (\\p) circle (1.2pt);}"


MO = "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
DONG = "\\end{tikzpicture}"

# ---------- KTBC: tứ giác ABCD nội tiếp, ∠BAD = 70°, hai đường chéo ----------
R0 = 1.25
kA, kB, kC, kD = P(125, R0), P(220, R0), P(295, R0), P(0, R0)
assert abs(ang(kA, kB, kD) - 70) < 1e-6
_bis = unit(add(unit(sub(kB, kA)), unit(sub(kD, kA))))
HINH_KTBC = (MO + f"\\draw[ink] (0,0) circle ({R0});\\coordinate (O) at (0,0);" + coords(A=kA, B=kB, C=kC, D=kD)
             + "\\draw[ink] (A)--(B)--(C)--(D)--cycle;\\draw[ink, dashed] (A)--(C) (B)--(D);"
             + cung(kA, kB, kD, 0.3)
             + f"\\node[brand, font=\\scriptsize] at {c(add(kA, _bis, 0.58))} {{$70^\\circ$}};"
             + cham("O", "A", "B", "C", "D")
             + "\\node[below=2pt] at (O) {$O$};\\node[above left=1pt] at (A) {$A$};\\node[below left=1pt] at (B) {$B$};"
               "\\node[below right=1pt] at (C) {$C$};\\node[right=1pt] at (D) {$D$};" + DONG)

# ---------- LT1: C, D cùng nhìn AB dưới góc vuông ----------
lA, lB, lC, lD = P(180, 1.2), P(0, 1.2), P(62, 1.2), P(128, 1.2)
HINH_LT1 = (MO + "\\draw[ink, dashed] (0,0) circle (1.2);" + coords(O=(0, 0), A=lA, B=lB, C=lC, D=lD)
            + "\\draw[ink] (A)--(B) (A)--(C)--(B) (A)--(D)--(B);" + vuong(lC, lA, lB) + vuong(lD, lA, lB)
            + cham("O", "A", "B", "C", "D")
            + "\\node[below=2pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};\\node[right=1pt] at (B) {$B$};"
              "\\node[above right=1pt] at (C) {$C$};\\node[above left=1pt] at (D) {$D$};" + DONG)

# ---------- LT2: ABCD nội tiếp, ∠ABD = ∠ACD ----------
tA, tB, tC, tD = P(150, 1.25), P(235, 1.25), P(300, 1.25), P(30, 1.25)
assert abs(ang(tB, tA, tD) - ang(tC, tA, tD)) < 1e-6
HINH_LT2 = (MO + "\\draw[ink] (0,0) circle (1.25);" + coords(A=tA, B=tB, C=tC, D=tD)
            + "\\draw[ink] (A)--(B)--(C)--(D)--cycle;\\draw[ink] (B)--(D) (A)--(C);"
            + cung(tB, tA, tD, 0.32) + cung(tC, tA, tD, 0.32)
            + cham("A", "B", "C", "D")
            + "\\node[above left=1pt] at (A) {$A$};\\node[below left=1pt] at (B) {$B$};"
              "\\node[below right=1pt] at (C) {$C$};\\node[above right=1pt] at (D) {$D$};" + DONG)

# ---------- NB Bài 5 (Hình 1): MNPQ nội tiếp, không đối xứng ----------
nM, nN, nP, nQ = P(120, 1.2), P(200, 1.2), P(290, 1.2), P(10, 1.2)
_g = {"MNQ": ang(nN, nM, nQ), "MPQ": ang(nP, nM, nQ), "MPN": ang(nP, nM, nN), "NQP": ang(nQ, nN, nP), "PMQ": ang(nM, nP, nQ)}
assert abs(_g["MNQ"] - _g["MPQ"]) < 1e-6 and all(abs(_g[k] - _g["MNQ"]) > 5 for k in ("MPN", "NQP", "PMQ")), _g
HINH_NB5 = (MO + "\\draw[ink] (0,0) circle (1.2);" + coords(M=nM, N=nN, P=nP, Q=nQ)
            + "\\draw[ink] (M)--(N)--(P)--(Q)--cycle (M)--(P) (N)--(Q);" + cham("M", "N", "P", "Q")
            + "\\node[above=1pt] at (M) {$M$};\\node[left=1pt] at (N) {$N$};"
              "\\node[below=1pt] at (P) {$P$};\\node[right=1pt] at (Q) {$Q$};" + DONG)

# ---------- Ví dụ 1 (Hình 2): tam giác nhọn, đường cao AF, BD, CE, trực tâm H ----------
vA, vB, vC = (0.55, 2.6), (-1.5, 0.0), (1.9, 0.0)
assert all(ang(*t) < 90 for t in ((vA, vB, vC), (vB, vA, vC), (vC, vA, vB)))
vF, vD, vE = foot(vA, vB, vC), foot(vB, vA, vC), foot(vC, vA, vB)
vH = inter(vA, vF, vB, vD)
assert abs(math.dist(inter(vC, vE, vA, vF), vH)) < 1e-9
HINH_VD1 = (MO + coords(A=vA, B=vB, C=vC, F=vF, D=vD, E=vE, H=vH)
            + "\\draw[ink] (A)--(B)--(C)--cycle (A)--(F) (B)--(D) (C)--(E);"
            + vuong(vE, vA, vC) + vuong(vD, vA, vB) + vuong(vF, vA, vC)
            + cham("A", "B", "C", "D", "E", "F", "H")
            + "\\node[above=1pt] at (A) {$A$};\\node[below left=1pt] at (B) {$B$};\\node[below right=1pt] at (C) {$C$};"
              "\\node[below=1pt] at (F) {$F$};\\node[right=1pt] at (D) {$D$};\\node[left=1pt] at (E) {$E$};"
              "\\node[right=2pt] at (H) {$H$};" + DONG)

# ---------- Ví dụ 2 (Hình 3): (O), AB ⊥ CD, M trên tia đối tia CA, CH ⊥ BM ----------
R2 = 1.4
wA, wB, wC, wD, wO = P(180, R2), P(0, R2), P(90, R2), P(270, R2), (0.0, 0.0)
wM = add(wC, sub(wC, wA), 0.9)  # tia đối của tia CA
wH = foot(wC, wB, wM)
assert abs(ang(wH, wB, wC) - 90) < 1e-6 and side(wO, wB, wC) != side(wH, wB, wC)  # HO nằm giữa HB, HC
assert abs(ang(wH, wB, wO) - ang(wH, wO, wC)) < 1e-6 and abs(ang(wH, wB, wO) - 45) < 1e-6
assert 0 < (wH[0] - wB[0]) / (wM[0] - wB[0]) < 1  # H nằm trên đoạn BM
HINH_VD2 = (MO + f"\\draw[ink] (0,0) circle ({R2});" + coords(O=wO, A=wA, B=wB, C=wC, D=wD, M=wM, H=wH)
            + "\\draw[ink] (A)--(B) (C)--(D) (A)--(M) (B)--(M) (B)--(C);\\draw[brand] (C)--(H) (H)--(O);"
            + vuong(wH, wC, wB) + vuong(wO, wB, wC)
            + cham("O", "A", "B", "C", "D", "M", "H")
            + "\\node[below left=1pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};\\node[right=1pt] at (B) {$B$};"
              "\\node[above left=1pt] at (C) {$C$};\\node[below=1pt] at (D) {$D$};\\node[above=1pt] at (M) {$M$};"
              "\\node[above right=1pt] at (H) {$H$};" + DONG)

# ---------- Ví dụ 3 (Hình 4): (O), AB ⊥ MN, C trên tia đối tia MA, MH ⊥ BC ----------
R3 = 1.4
uA, uB, uM, uN, uO = P(180, R3), P(0, R3), P(90, R3), P(270, R3), (0.0, 0.0)
uC = add(uM, sub(uM, uA), 0.9)
uH = foot(uM, uB, uC)
assert 0 < (uH[0] - uB[0]) / (uC[0] - uB[0]) < 1
assert side(uH, uM, uO) == side(uB, uM, uO)  # H, B cùng phía MO ⇒ cùng chắn cung MO
assert abs(ang(uH, uM, uO) - ang(uN, uM, uA)) < 1e-6, (ang(uH, uM, uO), ang(uN, uM, uA))
HINH_VD3 = (MO + f"\\draw[ink] (0,0) circle ({R3});" + coords(O=uO, A=uA, B=uB, M=uM, N=uN, C=uC, H=uH)
            + "\\draw[ink] (A)--(B) (M)--(N) (A)--(C) (B)--(C) (M)--(B) (N)--(A);\\draw[brand] (M)--(H) (H)--(O);"
            + vuong(uH, uM, uB) + vuong(uO, uM, uB)
            + cham("O", "A", "B", "M", "N", "C", "H")
            + "\\node[below left=1pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};\\node[right=1pt] at (B) {$B$};"
              "\\node[above left=1pt] at (M) {$M$};\\node[below=1pt] at (N) {$N$};\\node[above=1pt] at (C) {$C$};"
              "\\node[above right=1pt] at (H) {$H$};" + DONG)


def kiem_bai():
    """Kiểm số cho các bài HS tự vẽ (không in hình): cấu hình đúng, kết luận đúng."""
    # Bài 10: ∠ABC = ∠ANM
    A, B, C = (0.3, 2.4), (-1.4, 0), (1.8, 0)
    H = foot(A, B, C); M = foot(H, A, B); N = foot(H, A, C)
    assert abs(ang(B, A, C) - ang(N, A, M)) < 1e-6
    # Bài 11: ∠KMH = ∠NMB
    A, B = P(180), P(0); M, N = P(120), P(45)
    H = foot(M, A, B); K = foot(M, A, N)
    assert abs(ang(M, K, H) - ang(M, N, B)) < 1e-6
    # Bài 16: ∠CFD = ∠CBA
    A, B = P(180), P(0); C = P(130); D = (-0.7, 0)
    assert math.dist(C, A) < math.dist(C, B)
    u = (-(C[1] - D[1]), C[0] - D[0])  # hướng ⊥ CD
    E = inter(C, add(C, u), A, add(A, (0, 1))); F = inter(C, add(C, u), B, add(B, (0, 1)))
    assert abs(ang(F, C, D) - ang(B, C, A)) < 1e-6
    # Bài 15: 5 điểm
    return True


if __name__ == "__main__":
    print("VD2 ∠BHO=", ang(wH, wB, wO), "VD3 ∠MHO=", ang(uH, uM, uO), "∠MNA=", ang(uN, uM, uA), "NB5", _g)
    print("kiểm bài:", kiem_bai())
