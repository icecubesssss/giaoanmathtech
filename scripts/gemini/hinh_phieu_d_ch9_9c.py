#!/usr/bin/env python3
"""Hình (TikZ, toạ độ TÍNH) cho phiếu D ch.IX 9C — buổi 9.4 "Bài 29. Tứ giác nội tiếp" (sửa 27/11/2026).

Mỗi hình dựng bằng scripts/tikz_geo.Fig và tự kiểm KẾT LUẬN của đề bằng số (±0,01°), kiểm cả vị trí
so le trong / đồng vị (hai điểm cùng phía / khác phía cát tuyến).

    python3 scripts/gemini/hinh_phieu_d_ch9_9c.py      # dựng + kiểm, ghi storage/gemini/hinh-phieu-d-ch9-9c.json
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hinh_phieu_g_ch9_9c import bang, giao_dt, giao_tron, goc, khung  # noqa: E402
from scripts.tikz_geo import Fig, add, dist, foot, mul, polar  # noqa: E402

R = 1.5
OUT = REPO / "storage/gemini/hinh-phieu-d-ch9-9c.json"


def phia(p, a, b):
    """Dấu của p so với đường thẳng ab."""
    return math.copysign(1, (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))


def giua(p, a, b):
    """p nằm giữa a và b (trên đoạn ab)."""
    return abs(dist(a, p) + dist(p, b) - dist(a, b)) < 1e-6


# ─────────────── Lý thuyết 1: tứ giác nội tiếp (SGK H.9.31) ───────────────
def lt1():
    f = Fig()
    O = (0, 0)
    A, B, C, D = polar(115, R), polar(200, R), polar(-50, R), polar(15, R)
    f.circle(O, R)
    f.pt("O", O)
    for n, p in (("A", A), ("B", B), ("C", C), ("D", D)):
        f.pt(n, p)
    f.poly("A", "B", "C", "D")
    f.angle(A, B, D, r=0.32); f.angle(C, D, B, r=0.32)
    assert abs(goc(B, A, D) + goc(B, C, D) - 180) < 1e-6
    return f.tikz()


# ─────────────── Lý thuyết 2: hình chữ nhật nội tiếp (SGK H.9.33) ───────────────
def lt2():
    f = Fig()
    M = (0, 0)
    A, D, C, B = polar(145, R), polar(35, R), polar(-35, R), polar(-145, R)
    f.circle(M, R)
    for n, p in (("A", A), ("B", B), ("C", C), ("D", D)):
        f.pt(n, p)
    f.pt("M", M, where=-90)
    f.poly("A", "B", "C", "D"); f.seg("A", "C"); f.seg("B", "D")
    f.right("A", "B", "D"); f.right("B", "A", "C"); f.right("C", "B", "D"); f.right("D", "A", "C")
    return f.tikz()


# ─────────────── Ví dụ 1: SGK H.9.30 (a: một đỉnh trong, b: một đỉnh ngoài, c: nội tiếp) ───────────────
def vd1():
    r = 0.95
    out = ["\\begin{tikzpicture}[line width=0.8pt, font=\\small]"]
    hinh = {
        "a)": [polar(105, 0.62), polar(0, r), polar(-110, r), polar(160, r)],     # đỉnh trên nằm TRONG
        "b)": [polar(115, r), polar(30, r), polar(-35, 1.22), polar(-115, r)],    # đỉnh phải dưới nằm NGOÀI
        "c)": [polar(110, r), polar(15, r), polar(-75, r), polar(-165, r)],       # cả bốn đỉnh trên đường tròn
    }
    for i, (ten, pts) in enumerate(hinh.items()):
        dx = 2.7 * i
        q = [add(p, (dx, 0)) for p in pts]
        out.append(f"  \\draw[ink] ({dx:.4f},0) circle ({r:.4f});")
        out.append(f"  \\fill[ink] ({dx:.4f},0) circle (1.1pt);")
        out.append("  \\draw[ink] " + " -- ".join(f"({x:.4f},{y:.4f})" for x, y in q) + " -- cycle;")
        out.append(f"  \\node at ({dx:.4f},-1.25) {{{ten}}};")
    out.append("\\end{tikzpicture}")
    return "\n".join(out)


# ─────────────── Ví dụ 2: SGK H.9.32 (DAB = 70°, ABC = 130°) ───────────────
def vd2():
    O = (0, 0)
    # cung AB = 80°, BC = 20°, CD = 120°, DA = 140°  ⇒  DAB = (20+120)/2 = 70°, ABC = (120+140)/2 = 130°
    A, B, C, D = polar(220, R), polar(300, R), polar(320, R), polar(80, R)
    X = giao_dt(A, B, D, C)
    assert abs(goc(D, A, B) - 70) < 1e-6 and abs(goc(A, B, C) - 130) < 1e-6
    assert abs(goc(B, X, C) - 60) < 1e-6 and abs(goc(B, C, D) - 110) < 1e-6
    f = Fig()
    f.circle(O, R)
    f.pt("O", O)
    for n, p in (("A", A), ("B", B), ("C", C), ("D", D), ("X", X)):
        f.pt(n, p)
    f.seg("A", "X"); f.seg("D", "X"); f.seg("A", "D"); f.seg("B", "C")
    f.text(add(A, polar(15, 0.62)), "$70^\\circ$")
    f.text(add(B, polar(95, 0.5)), "$130^\\circ$")
    return f.tikz()


# ─────────────── Bài 4: Ba Đình (hình in đủ, câu NB đọc hình) ───────────────
def bai4():
    O = (0, 0)
    A, B, C = polar(120, R), polar(175, R), polar(20, R)
    K = mul(A, -1)
    D = foot(A, B, C)
    E = foot(B, A, K)
    assert dist(A, B) < dist(A, C)
    bang("B4 AED+ABD=180", goc(A, E, D) + goc(A, B, D), 180)
    bang("B4 KED=ABC", goc(K, E, D), goc(A, B, C))
    bang("B4 AKC=ABC", goc(A, K, C), goc(A, B, C))
    assert giua(E, A, K) and phia(D, A, K) != phia(C, A, K)        # KED, AKC so le trong
    f = Fig()
    f.circle(O, R)
    for n, p in (("O", O), ("A", A), ("B", B), ("C", C), ("K", K), ("D", D), ("E", E)):
        f.pt(n, p)
    f.poly("A", "B", "C"); f.seg("A", "K"); f.seg("A", "D"); f.seg("B", "E"); f.seg("K", "C")
    f.seg("D", "E", style="brand, line width=0.95pt")
    f.right("D", "A", "C"); f.right("E", "B", "K")
    return f.tikz()


# ─────────────── Bài 5: Ngô Gia Tự ───────────────
def bai5():
    O = (0, 0)
    A, B = (-R, 0), (R, 0)
    D, C = polar(62, R), polar(128, R)
    E = giao_dt(A, C, B, D)
    H = giao_dt(A, D, B, C)
    assert giua(C, A, E) and giua(D, B, E) and giua(H, A, D) and giua(H, B, C)
    bang("B5 DEH=DCH", goc(D, E, H), goc(D, C, H))
    bang("B5 DAB=DCB", goc(D, A, B), goc(D, C, B))
    bang("B5 DAB=DEH", goc(D, A, B), goc(D, E, H))

    def ve(full):
        f = Fig()
        f.arc(O, R, 0, 180)
        f.pt("O", O, where=-90)
        for n, p in (("A", A), ("B", B), ("C", C), ("D", D)):
            f.pt(n, p)
        f.seg(A, B)
        if full:
            f.pt("E", E); f.pt("H", H, where=-90)
            f.seg("A", "E"); f.seg("B", "E"); f.seg("A", "D"); f.seg("B", "C"); f.seg("E", "H")
            f.right("C", "A", "B"); f.right("D", "A", "B")
        return f
    gv = ve(True)
    return khung(list(gv.P.values()) + [(-R, 0), (R, R)], ve(False).tikz()), gv.tikz()


# ─────────────── Bài 6: Nghĩa Tân ───────────────
def bai6():
    O = (0, 0)
    A, B, C = polar(110, R), polar(205, R), polar(-20, R)
    K = mul(A, -1)
    H = foot(A, B, C)
    M = foot(C, A, K)
    assert dist(A, B) < dist(A, C) and max(goc(B, A, C), goc(A, B, C), goc(A, C, B)) < 90
    bang("B6 AMH=ACH", goc(A, M, H), goc(A, C, H))
    bang("B6 AKB=ACB", goc(A, K, B), goc(A, C, B))
    bang("B6 AMH=AKB", goc(A, M, H), goc(A, K, B))
    assert giua(M, A, K) and phia(H, A, K) == phia(B, A, K)         # AMH, AKB đồng vị
    def ve(full):
        f = Fig()
        f.circle(O, R)
        f.pt("O", O)
        for n, p in (("A", A), ("B", B), ("C", C)):
            f.pt(n, p)
        f.poly("A", "B", "C")
        if full:
            f.pt("K", K); f.pt("H", H); f.pt("M", M)
            f.seg("A", "K"); f.seg("A", "H"); f.seg("C", "M"); f.seg("H", "M"); f.seg("B", "K")
            f.right("H", "A", "C"); f.right("M", "C", "K")
        return f
    gv = ve(True)
    return khung(list(gv.P.values()) + [(-R, -R), (R, R)], ve(False).tikz()), gv.tikz()


# ─────────────── Bài 7 (đích): Đoàn Thị Điểm ───────────────
def bai7():
    O = (0, 0)
    A, B, C = polar(105, R), polar(210, R), polar(-30, R)
    E = foot(B, A, C)
    F = foot(C, A, B)
    H = giao_dt(B, E, C, F)
    D = giao_dt(A, H, B, C)
    assert dist(A, B) < dist(A, C) and max(goc(B, A, C), goc(A, B, C), goc(A, C, B)) < 90
    bang("B7 DEH=DCH", goc(D, E, H), goc(D, C, H))
    bang("B7 FEB=FCB", goc(F, E, B), goc(F, C, B))
    bang("B7 DEH=FEH", goc(D, E, H), goc(F, E, H))
    def ve(full):
        f = Fig()
        f.circle(O, R)
        f.pt("O", O)
        for n, p in (("A", A), ("B", B), ("C", C)):
            f.pt(n, p)
        f.poly("A", "B", "C")
        if full:
            f.pt("E", E); f.pt("F", F); f.pt("H", H); f.pt("D", D)
            f.seg("B", "E"); f.seg("C", "F"); f.seg("A", "D"); f.seg("D", "E"); f.seg("E", "F")
            f.right("E", "B", "C"); f.right("F", "C", "B"); f.right("D", "A", "C")
        return f
    gv = ve(True)
    return khung(list(gv.P.values()) + [(-R, -R), (R, R)], ve(False).tikz()), gv.tikz()


# ─────────────── Bài 10 (BTVN): Thanh Oai ───────────────
def bai10():
    O = (0, 0)
    A, B = (-R, 0), (R, 0)
    C, D = polar(100, R), polar(50, R)
    E = giao_dt(A, C, B, D)
    H = foot(E, A, B)
    F = giao_tron(D, H, O, R)
    assert giua(C, A, E) and giua(D, B, E) and giua(H, D, F) and giua(H, A, B)
    bang("B10 EHD=EAD", goc(E, H, D), goc(E, A, D))
    bang("B10 CAD=CFD", goc(C, A, D), goc(C, F, D))
    bang("B10 EHD=CFD", goc(E, H, D), goc(C, F, D))
    assert phia(E, D, F) == phia(C, D, F)                            # EHD, CFD đồng vị (tia HD, FD cùng hướng)
    def ve(full):
        f = Fig()
        f.circle(O, R)
        for n, p in (("O", O), ("A", A), ("B", B), ("C", C), ("D", D)):
            f.pt(n, p)
        f.seg("A", "B")
        if full:
            f.pt("E", E); f.pt("H", H); f.pt("F", F)
            f.seg("A", "E"); f.seg("B", "E"); f.seg("E", "H"); f.seg("D", "F"); f.seg("C", "F"); f.seg("A", "D")
            f.right("H", "E", "B"); f.right("D", "A", "E")
        return f
    gv = ve(True)
    return khung(list(gv.P.values()) + [(-R, -R), (R, R)], ve(False).tikz()), gv.tikz()


# ─────────────── Bài 12 (BTVN): Sơn Tây ───────────────
def bai12():
    O = (0, 0)
    A, B, C = polar(75, R), polar(205, R), polar(-25, R)
    M = mul(add(B, C), 0.5)
    E = foot(M, A, B)
    F = foot(M, A, C)
    K = giao_tron(A, M, O, R)
    assert dist(A, B) > dist(A, C)
    bang("B12 MEF=MAF", goc(M, E, F), goc(M, A, F))
    bang("B12 KAC=KBC", goc(K, A, C), goc(K, B, C))
    bang("B12 KBC=MEF", goc(K, B, C), goc(M, E, F))
    def ve(full):
        f = Fig()
        f.circle(O, R)
        f.pt("O", O)
        for n, p in (("A", A), ("B", B), ("C", C)):
            f.pt(n, p)
        f.poly("A", "B", "C")
        if full:
            f.pt("M", M); f.pt("E", E); f.pt("F", F); f.pt("K", K)
            f.seg("M", "E"); f.seg("M", "F"); f.seg("E", "F"); f.seg("A", "K"); f.seg("B", "K")
            f.right("E", "M", "A"); f.right("F", "M", "C")
        return f
    gv = ve(True)
    return khung(list(gv.P.values()) + [(-R, -R), (R, R)], ve(False).tikz()), gv.tikz()


def main():
    H = {"lt1": lt1(), "lt2": lt2(), "vd1": vd1(), "vd2": vd2(), "bai4": bai4()}
    for k, fn in (("bai5", bai5), ("bai6", bai6), ("bai7", bai7), ("bai10", bai10), ("bai12", bai12)):
        H[k], H[k + "_gv"] = fn()
    for ten, g1, g2 in bang.__globals__["KIEM"]:
        print(f"  ✓ {ten:22s} {g1:8.3f} = {g2:8.3f}")
    OUT.write_text(json.dumps(H, ensure_ascii=False, indent=1))
    print("Đã ghi", OUT.relative_to(REPO), len(H), "hình")


if __name__ == "__main__":
    main()
