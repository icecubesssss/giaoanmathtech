#!/usr/bin/env python3
"""Dựng Phiếu 5 chương V Hình 9C: Ôn tập chương V (45 phút) + Kiểm tra chương V (45 phút).

Khung nguồn sự thật: PHIEU[4] trong scripts/khung_ch5_9c_luat_30_11.py và
inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/thuyet-minh.json (phieu[4]).

Chạy:
  .venv/bin/python scripts/dung_phieu_5_ch5_9c.py          # kiểm hình, kiểm đẳng thức và đáp số
  .venv/bin/python scripts/dung_phieu_5_ch5_9c.py --ghi    # ghi seed JSON
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.tikz_geo import Fig, dist, foot, lerp, polar, tangent_points  # noqa: E402

SLUG = "phieu-5-on-tap-chuong-v"
SEED = ROOT / f"inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/{SLUG}.json"
R = 1.75


# ── công cụ kiểm hình học ──
def goc(v, a, b):
    u, w = (a[0] - v[0], a[1] - v[1]), (b[0] - v[0], b[1] - v[1])
    return math.degrees(math.acos(max(-1.0, min(1.0, (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))))


def dong_dang(P, t1, t2):
    """Kiểm tra △t1 ∽ △t2 đúng thứ tự đỉnh."""
    a, b = [P[x] for x in t1], [P[x] for x in t2]
    k = [dist(a[i], a[j]) / dist(b[i], b[j]) for i, j in ((0, 1), (1, 2), (0, 2))]
    assert max(k) - min(k) < 1e-6, (t1, t2, k)


def tich(P, *ves):
    v = [math.prod(dist(P[s[0]], P[s[1]]) for s in ve) for ve in ves]
    assert max(v) - min(v) < 1e-6, (ves, v)


def giao(a, b, c, d):
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d
    m = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    p, q = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((p * (x3 - x4) - (x1 - x2) * q) / m, (p * (y3 - y4) - (y1 - y2) * q) / m)


# ── các hình TikZ ──
def h_ktbc():
    """Hình mở màn: đường tròn (O) đường kính AB, C trên (O), trung tuyến OC, tiếp tuyến Ax."""
    r = 1.48
    f, O = Fig(), (0, 0)
    A, B = (-r, 0), (r, 0)
    C = polar(120, r, O)
    X = (-r, 1.65)
    f.circle(O, r)
    f.poly(A, B, C)
    f.seg(O, C, "brand")
    f.seg((-r, -0.55), X, "ink")
    f.tick(O, A); f.tick(O, B); f.tick(O, C)
    f.right(A, O, X)
    f.angle(O, C, A, r=0.32)
    f.pt("O", O, where=-90)
    f.pt("A", A, where=215)
    f.pt("B", B, where=0)
    f.pt("C", C, where=120)
    f.text((-r - 0.22, 1.56), "$x$", 180)
    f.cmds.append(r"  \node[brand, font=\scriptsize] at (-0.60, 0.30) {$60^\circ$};")
    assert abs(goc(C, A, B) - 90.0) < 1e-6
    return f.tikz()


def h_lt_cung():
    """Thẻ LT 1: Hình quạt tròn (trái) + Hình vành khuyên (phải), không dùng scope xshift."""
    cx = 3.05
    return (
        r"\begin{tikzpicture}[line width=0.75pt, font=\scriptsize]"
        # Hình quạt tròn tại (0, 0)
        r"\fill[brand!14] (0,0) -- (1.15,0) arc[start angle=0, end angle=70, radius=1.15] -- cycle;"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\draw[brand, line width=1.1pt] (1.15,0) arc[start angle=0, end angle=70, radius=1.15];"
        r"\draw[ink] (0,0) -- (1.15,0) (0,0) -- (0.3933,1.0806);"
        r"\draw[brand] (0.25,0) arc[start angle=0, end angle=70, radius=0.25];"
        r"\fill[ink] (0,0) circle (1.1pt);"
        r"\node[below left=2pt] at (0,0) {$O$};"
        r"\node[below=3pt] at (0.62,0) {$R$};"
        r"\node[brand] at (0.58,0.40) {$n^\circ$};"
        r"\node[brand] at (1.14,0.78) {$l$};"
        # Hình vành khuyên tại (3.05, 0)
        rf"\fill[brand!14, even odd rule] ({cx},0) circle (1.15) ({cx},0) circle (0.58);"
        rf"\draw[ink] ({cx},0) circle (1.15) ({cx},0) circle (0.58);"
        rf"\draw[ink] ({cx},0) -- ({cx + 0.58:.2f},0) ({cx},0) -- ({cx - 0.8809:.4f},0.7392);"
        rf"\fill[ink] ({cx},0) circle (1.1pt);"
        rf"\node[below=2pt] at ({cx},0) {{$O$}};"
        rf"\node[above=2pt] at ({cx + 0.30:.2f},0) {{$r$}};"
        rf"\node[above right=1pt] at ({cx - 0.44:.2f},0.46) {{$R$}};"
        r"\end{tikzpicture}"
    )


def h_lt_tt():
    """Thẻ LT 2: Hai tiếp tuyến PA, PB cắt nhau tại P, bốn điểm P, A, O, B."""
    r = 1.15
    f, O, P_ = Fig(font=r"\scriptsize", lw="0.75pt"), (0, 0), (2.75, 0)
    A, B = tangent_points(O, r, P_)
    f.circle(O, r)
    f.seg(P_, A); f.seg(P_, B); f.seg(O, A); f.seg(O, B); f.seg(O, P_, "brand, dashed")
    f.right(A, O, P_); f.right(B, O, P_)
    f.tick(P_, A); f.tick(P_, B)
    for n, p in dict(O=O, P=P_, A=A, B=B).items():
        f.pt(n, p)
    return f.tikz()


def h_lt_vgss():
    """Thẻ LT 3: Đường kính BD, hai tiếp tuyến AB, AC cắt nhau tại A, OA ⊥ BC tại H, OA ∥ CD."""
    r = 1.15
    f, O, A = Fig(font=r"\scriptsize", lw="0.75pt"), (0, 0), (2.75, 0)
    B, C = tangent_points(O, r, A)
    D = (-B[0], -B[1])
    H = foot(B, O, A)
    f.circle(O, r)
    f.seg(A, B); f.seg(A, C); f.seg(O, A); f.seg(B, C); f.seg(B, D); f.seg(C, D, "brand")
    f.right(H, O, B); f.right(C, B, D)
    for n, p in dict(O=O, A=A, B=B, C=C, D=D, H=H).items():
        f.pt(n, p)
    assert abs(goc(C, B, D) - 90.0) < 1e-6
    return f.tikz()


def h_lt_tich():
    """Thẻ LT 4: △ABC nhọn, hai đường cao BD, CE; △ABD ∽ △ACE và △ADE ∽ △ABC."""
    f = Fig(font=r"\scriptsize", lw="0.75pt")
    A, B, C = (1.15, 2.05), (0, 0), (2.85, 0)
    D, E = foot(B, A, C), foot(C, A, B)
    f.poly(A, B, C); f.seg(B, D); f.seg(C, E); f.seg(D, E, "brand, dashed")
    f.right(D, B, C); f.right(E, C, B)
    P = dict(A=A, B=B, C=C, D=D, E=E)
    for n, p in P.items():
        f.pt(n, p)
    dong_dang(P, "ABD", "ACE")
    dong_dang(P, "ADE", "ABC")
    return f.tikz()


def h_bai1():
    """Bài 1 (NB): PA, PB là hai tiếp tuyến của (O; R), nối AB."""
    r = 1.30
    f, O, P_ = Fig(), (0, 0), (3.15, 0)
    A, B = tangent_points(O, r, P_)
    f.circle(O, r)
    f.seg(P_, A); f.seg(P_, B); f.seg(O, A); f.seg(O, B); f.seg(A, B)
    f.right(A, O, P_); f.right(B, O, P_)
    for n, p in dict(O=O, P=P_, A=A, B=B).items():
        f.pt(n, p)
    assert abs(dist(P_, A) - dist(P_, B)) < 1e-9
    return f.tikz()


def h_bai2(co_duong_cheo=False):
    """Bài 2 (TH): Cổng hình tròn ngoại tiếp hình chữ nhật đứng ABCD (AB = 2 m, BC = 1,2 m)."""
    # Tỉ lệ thực: AB = 2.0, BC = 1.2 -> bán kính R = sqrt(5.44)/2 ≈ 1.1662
    s = 1.15
    w, h = 1.2 * s, 2.0 * s
    r = math.hypot(w, h) / 2
    A, B, C, D = (-w / 2, h / 2), (-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2)
    O = (0.0, 0.0)
    f = Fig()
    f.cmds.append(f"  \\fill[brand!10] ({A[0]:.4f},{A[1]:.4f}) rectangle ({C[0]:.4f},{C[1]:.4f});")
    f.circle(O, r)
    f.poly(A, B, C, D)
    if co_duong_cheo:
        f.seg(A, C, "brand, dashed")
        f.right(B, A, C)
        f.pt("O", O, where=-45)
    f.pt("A", A, where=135)
    f.pt("B", B, where=225)
    f.pt("C", C, where=-45)
    f.pt("D", D, where=45)
    f.text((-w / 2 - 0.36, 0.0), r"\scriptsize$2\,\text{m}$", 180)
    f.text((0.0, -h / 2 - 0.24), r"\scriptsize$1{,}2\,\text{m}$", -90)
    assert abs(dist(A, O) - r) < 1e-9 and abs(dist(B, O) - r) < 1e-9
    return f.tikz()


def h_vd1():
    """Ví dụ 1 (VD): Nửa đường tròn (O) đường kính AB, C trên nửa ĐT, K trung điểm BC, tiếp tuyến tại B cắt OK tại D, nối DC."""
    r = 1.75
    f, O = Fig(), (0, 0)
    A, B = (-r, 0), (r, 0)
    C = polar(112, r, O)
    K = lerp(B, C, 0.5)
    # Tiếp tuyến tại B là đường thẳng x = r; tia OK cắt x = r tại D
    t = r / K[0]
    D = (r, K[1] * t)
    f.arc(O, r, 0, 180)
    f.seg(A, B); f.seg(B, C); f.seg(O, C); f.seg(O, D); f.seg(B, D); f.seg(D, C, "ink")
    f.right(B, O, D)
    f.tick(K, B); f.tick(K, C)
    P = dict(O=O, A=A, B=B, C=C, K=K, D=D)
    f.pt("O", O, where=-90)
    f.pt("A", A, where=180)
    f.pt("B", B, where=-45)
    f.pt("C", C, where=120)
    f.pt("K", K, where=-65)
    f.pt("D", D, where=45)
    assert abs(dist(C, O) - r) < 1e-9
    assert abs(goc(B, O, D) - 90.0) < 1e-6
    assert abs(goc(C, O, D) - 90.0) < 1e-6
    assert abs(dist(D, B) - dist(D, C)) < 1e-6
    return f.tikz()


def h_bai3():
    """Bài 3 (VD): (O; R), A ngoài (O), tiếp tuyến AB, AC, E = OA ∩ BC, đường kính CD, DA cắt (O) tại M và BC tại K."""
    r = 1.65
    f, O, A = Fig(), (0, 0), (3.85, 0)
    B, C = tangent_points(O, r, A)
    E = foot(B, O, A)
    D = (-C[0], -C[1])
    # Đường thẳng DA cắt (O) tại M khác D -> M là chân đường vuông góc từ C lên DA
    M = foot(C, D, A)
    K = giao(D, A, B, C)
    f.circle(O, r)
    f.seg(A, B); f.seg(A, C); f.seg(O, A); f.seg(B, C)
    f.seg(C, D); f.seg(D, A); f.seg(C, M); f.seg(O, M, "brand, dashed")
    f.right(C, O, A); f.right(E, O, B); f.right(M, C, A)
    P = dict(O=O, A=A, B=B, C=C, D=D, E=E, M=M, K=K)
    for n, p in P.items():
        if n == "K":
            f.pt(n, p, where=155)
        elif n == "E":
            f.pt(n, p, where=-45)
        elif n == "M":
            f.pt(n, p, where=-60)
        elif n == "O":
            f.pt(n, p, where=150)
        else:
            f.pt(n, p)
    assert abs(dist(M, O) - r) < 1e-9
    assert abs(goc(M, C, D) - 90.0) < 1e-6
    dong_dang(P, "AEC", "ACO")
    dong_dang(P, "AMC", "ACD")
    tich(P, ("AE", "AO"), ("AM", "AD"), ("AC", "AC"))
    return f.tikz()


def h_bai6():
    """Bài 6 (BTVN TH): (O; R) đường kính AB, tiếp tuyến Ax, P trên Ax (AP > R), tiếp tuyến PM; OP ⊥ AM và OP ∥ MB."""
    r = 1.55
    f, O = Fig(), (0, 0)
    A, B = (-r, 0), (r, 0)
    P_ = (-r, 2.35)
    t1, t2 = tangent_points(O, r, P_)
    M = t1 if dist(t1, A) > 0.2 else t2
    H = foot(A, O, P_)
    f.circle(O, r)
    f.seg(A, B); f.seg((-r, -0.55), (-r, 2.85)); f.seg(P_, M); f.seg(O, P_)
    f.seg(O, M, "brand, dashed"); f.seg(A, M); f.seg(M, B)
    f.right(A, O, P_); f.right(M, O, P_); f.right(H, O, A)
    P = dict(O=O, A=A, B=B, P=P_, M=M)
    f.pt("O", O, where=-90)
    f.pt("A", A, where=225)
    f.pt("B", B, where=0)
    f.pt("P", P_, where=135)
    f.pt("M", M, where=45)
    f.text((-r - 0.22, 2.75), "$x$", 180)
    assert abs(goc(M, A, B) - 90.0) < 1e-6
    assert abs(goc(H, O, A) - 90.0) < 1e-6
    return f.tikz()


def h_bai7():
    """Bài 7 (BTVN VD): △ABC nhọn (AB < AC), hai đường cao BE, CF cắt nhau tại H; AE·AC = AF·AB và ∠AEF = ∠ABC."""
    f = Fig()
    A, B, C = (1.35, 2.85), (0, 0), (4.25, 0)
    E, F = foot(B, A, C), foot(C, A, B)
    H = giao(B, E, C, F)
    f.poly(A, B, C); f.seg(B, E); f.seg(C, F); f.seg(E, F, "brand, dashed")
    f.right(E, B, C); f.right(F, C, B)
    P = dict(A=A, B=B, C=C, E=E, F=F, H=H)
    for n, p in P.items():
        if n == "H":
            f.pt(n, p, where=-90)
        else:
            f.pt(n, p)
    assert max(goc(A, B, C), goc(B, A, C), goc(C, A, B)) < 89
    assert dist(A, B) < dist(A, C)
    dong_dang(P, "AEB", "AFC")
    dong_dang(P, "AEF", "ABC")
    tich(P, ("AE", "AC"), ("AF", "AB"))
    return f.tikz()


def kiem_so_lieu():
    """Kiểm tra độc lập mọi đáp số tính toán của Bài 2, Bài 4, Bài 5."""
    # Bài 2: HCN 2m x 1.2m, pi ≈ 3.14, làm tròn chữ số thập phân thứ hai
    ac2 = 2.0 ** 2 + 1.2 ** 2
    r2 = ac2 / 4.0
    s2 = 3.14 * r2
    assert abs(ac2 - 5.44) < 1e-12
    assert abs(r2 - 1.36) < 1e-12
    assert round(s2, 2) == 4.27

    # Bài 4: vành khuyên R = 1m, r = 0.6m, pi ≈ 3.14, làm tròn chữ số thập phân thứ hai
    s4 = 3.14 * (1.0 ** 2 - 0.6 ** 2)
    assert round(s4, 2) == 2.01

    # Bài 5: đèn vành khuyên D = 90cm (R = 45), d = 60cm (r = 30), làm tròn hàng phần trăm
    diff5 = 45 ** 2 - 30 ** 2
    assert diff5 == 1125
    assert round(math.pi * diff5, 2) == 3534.29
    assert round(3.14 * diff5, 2) == 3532.50


def ghep_hinh(sol: str, tikz: str, so_dong: int) -> str:
    """Lời giải GV: hình bên phải, `so_dong` dòng đầu bên trái, phần còn lại chạy hết bề ngang."""
    dg = sol.split("[[br]]")
    trai, sau = "[[br]]".join(dg[:so_dong]), "[[br]]".join(dg[so_dong:])
    return (
        r"\par\noindent\begin{minipage}[c]{0.60\linewidth}" + trai + r"\end{minipage}\hfill"
        r"\begin{minipage}[c]{0.38\linewidth}\centering"
        r"\adjustbox{max width=\linewidth,max totalheight=4.3cm}{" + tikz + r"}\end{minipage}"
        + (r"\par\smallskip " + sau if sau else "")
    )


def hai_cot(chu: str, tikz: str, cap: str, trai: float = 0.58, cao: str = "4.0cm") -> str:
    phai = 0.975 - trai
    return (
        rf"\noindent\begin{{minipage}}[c]{{{trai}\linewidth}}" + chu + r"\end{minipage}\hfill"
        rf"\begin{{minipage}}[c]{{{phai:.3f}\linewidth}}\centering"
        rf"\adjustbox{{width=0.96\linewidth,max totalheight={cao}}}{{" + tikz + r"}"
        + (rf"\par\vspace{{2pt}}{{\sffamily\scriptsize\itshape\color{{muted}}{cap}}}" if cap else "")
        + r"\end{minipage}\par\smallskip "
    )


def build() -> dict:
    kiem_so_lieu()
    H = {
        "ktbc": h_ktbc(),
        "lt1": h_lt_cung(),
        "lt2": h_lt_tt(),
        "lt3": h_lt_vgss(),
        "lt4": h_lt_tich(),
        "b1": h_bai1(),
        "b2": h_bai2(co_duong_cheo=False),
        "b2_gv": h_bai2(co_duong_cheo=True),
        "vd1": h_vd1(),
        "b3": h_bai3(),
        "b6": h_bai6(),
        "b7": h_bai7(),
    }

    # ── Chặng 1: Khám phá (Kiểm tra bài cũ + nhắc kiến thức nền) ──
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    r"Quan sát hình bên (đường tròn $(O)$ bán kính $3\text{ cm}$, đường kính $AB$, điểm $C \in (O)$ có $\widehat{AOC} = 60^\circ$, $Ax$ là tiếp tuyến tại $A$), trả lời nhanh:[[br]]"
                    r"1) Độ dài cung nhỏ $AC$ bằng bao nhiêu (theo $\pi$)?[[br]]"
                    r"2) Vì sao $\triangle ABC$ vuông tại $C$?[[br]]"
                    r"3) Số đo góc $\widehat{OAx}$ bằng bao nhiêu độ?"
                ),
                "tikz": H["ktbc"],
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    r"\textbf{Nhắc lại kiến thức nền hay dùng khi kiểm tra chương V.}[[br]]"
                    r"$\bullet$\; \textbf{Định lí Pythagore} (Toán 8): $\triangle ABC$ vuông tại $B \Rightarrow AC^2 = AB^2 + BC^2$.[[br]]"
                    r"$\bullet$\; \textbf{Đường trung trực} (Toán 7): hai điểm phân biệt cùng cách đều hai đầu mút $B$, $C$ thì đường thẳng qua hai điểm đó là đường trung trực của $BC$ (vuông góc tại trung điểm).[[br]]"
                    r"$\bullet$\; \textbf{Quan hệ song song} (Toán 7): hai đường thẳng phân biệt cùng vuông góc với đường thẳng thứ ba thì song song.[[br]]"
                    r"$\bullet$\; \textbf{Tam giác đồng dạng} (Toán 8): trường hợp góc -- góc (g.g) suy ra đẳng thức tích; trường hợp cạnh -- góc -- cạnh (c.g.c) từ đẳng thức tích suy ra hai góc bằng nhau."
                ),
            },
        ],
        "solution": (
            r"1) Số đo cung nhỏ $AC$ bằng $\widehat{AOC} = 60^\circ$. Độ dài cung $AC$ là $l = \dfrac{60}{180} \cdot \pi \cdot 3 = \pi\text{ (cm)}$.[[br]]"
            r"2) $O$ là trung điểm của đường kính $AB$ nên $CO$ là trung tuyến của $\triangle ABC$; lại có $CO = OA = OB = \dfrac{AB}{2}$ nên $\triangle ABC$ vuông tại $C$ (tam giác có trung tuyến bằng nửa cạnh tương ứng).[[br]]"
            r"3) Vì $Ax$ là tiếp tuyến của $(O)$ tại $A$ nên $Ax \perp OA$ tại $A \Rightarrow \widehat{OAx} = 90^\circ$."
        ),
        "teacher_note": (
            r"Buổi 90 phút: 45 phút ôn tập chương V (Bài 1--3 và Ví dụ 1) rồi 45 phút kiểm tra chương V (đề phát riêng).[[br]]"
            r"3--5 phút đầu: HS trả lời miệng 3 câu khởi động; GV nhấn mạnh lại cách chứng minh góc vuông từ đường kính bằng đường trung tuyến (KHÔNG dùng góc nội tiếp)."
        ),
    }

    # ── Chặng 2: Kiến thức cần nhớ (4 mảng chương V có hình + bẫy hay gặp) ──
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Độ dài cung, diện tích hình quạt và hình vành khuyên",
                "text": (
                    r"$\bullet$\; \textbf{Đường tròn $(O; R)$:} chu vi $C = 2\pi R$, diện tích $S = \pi R^2$.[[br]]"
                    r"$\bullet$\; \textbf{Cung và hình quạt tròn} bán kính $R$, số đo cung $n^\circ$: "
                    r"$l = \dfrac{n}{180}\pi R$;\quad $S_q = \dfrac{n}{360}\pi R^2 = \dfrac{l \cdot R}{2}$.[[br]]"
                    r"$\bullet$\; \textbf{Hình vành khuyên} tạo bởi hai đường tròn đồng tâm bán kính $R > r$: "
                    r"$S_{vk} = \pi(R^2 - r^2)$."
                ),
                "figure": {
                    "tikz": H["lt1"],
                    "caption": "Hình quạt tròn và hình vành khuyên",
                    "pos": "right",
                    "width": "0.38",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Bốn điểm cùng thuộc một đường tròn và tiếp tuyến",
                "text": (
                    r"$\bullet$\; \textbf{Bốn điểm thuộc đường tròn:} hai tam giác vuông chung cạnh huyền $\Rightarrow$ bốn đỉnh cùng thuộc đường tròn đường kính là cạnh huyền đó.[[br]]"
                    r"$\bullet$\; \textbf{Tiếp tuyến tại tiếp điểm:} $PA$ là tiếp tuyến của $(O)$ tại $A \Rightarrow PA \perp OA$ tại $A$.[[br]]"
                    r"$\bullet$\; \textbf{Hai tiếp tuyến cắt nhau} tại $P$: $PA = PB$; $PO$ là tia phân giác của $\widehat{APB}$; $OP$ là tia phân giác của $\widehat{AOB}$."
                ),
                "figure": {
                    "tikz": H["lt2"],
                    "caption": "Hai tiếp tuyến cắt nhau tại $P$",
                    "pos": "right",
                    "width": "0.32",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "3. Chứng minh vuông góc, song song và chứng minh tiếp tuyến",
                "text": (
                    r"$\bullet$\; \textbf{Vuông góc:} $AB = AC$ và $OB = OC \Rightarrow OA$ là đường trung trực của $BC \Rightarrow OA \perp BC$.[[br]]"
                    r"$\bullet$\; \textbf{Song song:} chỉ ra $\triangle BCD$ vuông tại $C$ (trung tuyến $CO = \tfrac{1}{2}BD$) $\Rightarrow CD \perp BC$, kết hợp $OA \perp BC \Rightarrow OA \parallel CD$.[[br]]"
                    r"$\bullet$\; \textbf{Chứng minh $DC$ là tiếp tuyến:} chứng minh $\triangle OCD = \triangle OBD$ (c.g.c) $\Rightarrow \widehat{OCD} = \widehat{OBD} = 90^\circ$, mà $C \in (O) \Rightarrow DC$ là tiếp tuyến."
                ),
                "figure": {
                    "tikz": H["lt3"],
                    "caption": "$OA \perp BC$ và $OA \parallel CD$",
                    "pos": "right",
                    "width": "0.32",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "4. Chứng minh đẳng thức tích và hai góc bằng nhau",
                "text": (
                    r"$\bullet$\; \textbf{Đẳng thức tích:} viết tỉ lệ thức $\Rightarrow$ chọn hai tam giác vuông đồng dạng (g.g) $\Rightarrow$ nhân chéo. Hai tích không cùng một cặp tam giác thì chứng minh cùng bằng một bình phương thứ ba.[[br]]"
                    r"$\bullet$\; \textbf{Hai góc bằng nhau:} từ $AE \cdot AC = AF \cdot AB \Rightarrow \dfrac{AE}{AB} = \dfrac{AF}{AC}$, thêm góc $A$ chung $\Rightarrow \triangle AEF \backsim \triangle ABC$ (c.g.c) $\Rightarrow \widehat{AEF} = \widehat{ABC}$."
                ),
                "figure": {
                    "tikz": H["lt4"],
                    "caption": r"$\triangle ABD \backsim \triangle ACE$ (g.g)",
                    "pos": "right",
                    "width": "0.30",
                },
            },
            {
                "type": "noted",
                "variant": "trap",
                "text": (
                    r"- Đề cho \textbf{đường kính} nhưng thay thẳng vào công thức bán kính; viết nhầm $S_{vk} = \pi(R - r)^2$.[[br]]"
                    r"- Chứng minh tiếp tuyến đã có góc $90^\circ$ nhưng quên nêu điểm đó thuộc đường tròn $(O)$.[[br]]"
                    r"- Dùng thẳng hệ thức lượng hoặc viết ``góc nội tiếp chắn nửa đường tròn'', ``tứ giác nội tiếp'' khi chưa học chương IX."
                ),
            },
        ],
        "teacher_note": (
            r"Khoảng 5--6 phút: rà nhanh 4 mảng trọng tâm của chương V và các lỗi mất điểm hay gặp trước khi luyện tập."
        ),
    }

    # ── Chặng 3: Luyện tập 1 (Nhận biết) ──
    bai1 = {
        "type": "problem",
        "label": "Bài 1.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB1",
        "figure_given": True,
        "statement": (
            r"[NB] Từ điểm $P$ nằm ngoài đường tròn $(O; R)$ vẽ hai tiếp tuyến $PA$, $PB$ với $A$ và $B$ là các tiếp điểm (Hình 1). "
            r"Chứng minh rằng $\widehat{PBA} = \widehat{PAB}$. "
            r"[[nguon:Sách tham khảo Hình học 9 -- Chương 5 (Trương Ngọc Vỹ), Bài 16, Phần A, Bài 9 (tr.229), ý b]]"
            r"\rule[-2.1cm]{0pt}{0pt}"
        ),
        "solution": (
            r"Vì $PA$, $PB$ là hai tiếp tuyến của đường tròn $(O)$ cắt nhau tại $P$ nên $PA = PB$ (tính chất hai tiếp tuyến cắt nhau).[[br]]"
            r"Xét $\triangle PAB$ có $PA = PB$ nên $\triangle PAB$ cân tại $P$.[[br]]"
            r"$\Rightarrow \widehat{PBA} = \widehat{PAB}$ (hai góc ở đáy của tam giác cân).[[br]]"
            r"Vậy $\widehat{PBA} = \widehat{PAB}$."
        ),
        "figure": {
            "tikz": H["b1"],
            "caption": "Hình 1",
            "pos": "ben",
            "width": "0.34",
        },
    }

    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1",
        "blocks": [
            {
                "type": "para",
                "text": (
                    r"\textbf{Đích của buổi học:} Bài 3 — chứng minh tam giác vuông khi có đường kính (bằng đường trung tuyến) "
                    r"và chứng minh đẳng thức tích qua hai cặp tam giác đồng dạng."
                ),
            },
            {"type": "para", "variant": "heading", "text": "Nhận biết"},
            bai1,
        ],
        "teacher_note": r"Khoảng 3 phút: HS làm nhanh Bài 1 để khởi động tính chất hai tiếp tuyến cắt nhau.",
    }

    # ── Chặng 4: Luyện tập 2 (Thông hiểu + Vận dụng) ──
    bai2 = {
        "type": "problem",
        "label": "Bài 2.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH1",
        "figure_given": True,
        "statement": (
            r"[TH] Người ta muốn xây dựng cổng một ngôi nhà có dạng đường tròn ngoại tiếp một hình chữ nhật (Hình 2). "
            r"Nếu muốn cửa ra vào hình chữ nhật $ABCD$ có $AB = 2\text{ m}$ và $BC = 1{,}2\text{ m}$ thì diện tích của hình tròn đó bằng bao nhiêu mét vuông? "
            r"(Cho $\pi \approx 3{,}14$ và kết quả làm tròn đến chữ số thập phân thứ hai, coi độ dày của gỗ không đáng kể). "
            r"[[nguon:Đề giữa kì II THCS Chương Dương 2025--2026, Bài IV.1]]"
        ),
        "solution": (
            r"Vì $ABCD$ là hình chữ nhật nên $\triangle ABC$ vuông tại $B$ và $\triangle ADC$ vuông tại $D$ có chung cạnh huyền $AC$.[[br]]"
            r"$\Rightarrow$ Bốn điểm $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $AC$.[[br]]"
            r"Xét $\triangle ABC$ vuông tại $B$, theo định lí Pythagore ta có:[[br]]"
            r"$AC^2 = AB^2 + BC^2 = 2^2 + 1{,}2^2 = 4 + 1{,}44 = 5{,}44 \Rightarrow AC = \sqrt{5{,}44}\text{ (m)}$.[[br]]"
            r"Bán kính của hình tròn là $R = \dfrac{AC}{2} = \dfrac{\sqrt{5{,}44}}{2}\text{ (m)}$, nên $R^2 = \dfrac{5{,}44}{4} = 1{,}36\text{ (m}^2\text{)}$.[[br]]"
            r"Diện tích của hình tròn đó là: $S = \pi R^2 \approx 3{,}14 \cdot 1{,}36 = 4{,}2704 \approx 4{,}27\text{ (m}^2\text{)}$.[[br]]"
            r"Vậy diện tích của hình tròn đó khoảng $4{,}27\text{ m}^2$."
        ),
        "figure": {
            "tikz": H["b2"],
            "caption": "Hình 2",
            "pos": "ben",
            "width": "0.30",
        },
    }

    vd1 = {
        "type": "noted",
        "variant": "example",
        "title": "Ví dụ 1",
        "text": (
            hai_cot(
                r"\textbf{Ví dụ 1.} Cho nửa đường tròn $(O)$ đường kính $AB$. Lấy điểm $C$ nằm trên nửa đường tròn $(O)$ ($C$ khác $A$, $B$). "
                r"Gọi $K$ là trung điểm của dây cung $BC$. Qua $B$ dựng tiếp tuyến với $(O)$ cắt $OK$ tại $D$ (Hình 3). "
                r"Chứng minh $DC$ là tiếp tuyến của đường tròn $(O)$. "
                r"[[nguon:Bộ đề minh hoạ tuyển sinh 10 Phòng GD\&ĐT Đống Đa 2025--2026, Đề 04, Câu IV.2, ý b]]",
                H["vd1"],
                "Hình 3",
                trai=0.56,
                cao="3.7cm",
            )
            + r"{\sffamily\bfseries\color{brand}Phân tích}[[br]]"
            r"\hspace*{1.4em}Muốn chứng minh $DC$ là tiếp tuyến của $(O)$ tại $C$ ($C \in (O)$), ta cần chứng minh $[[fill:\widehat{OCD} = 90^\circ]]$.[[br]]"
            r"\hspace*{1.4em}Ta đã có $BD$ là tiếp tuyến tại $B$ nên $\widehat{OBD} = 90^\circ$, do đó chứng minh $\triangle OCD = [[fill:\triangle OBD]]$ (c.g.c) bằng cách chỉ ra $\widehat{COD} = \widehat{BOD}$ từ $\triangle OBC$ cân tại $O$.[[br]]"
            r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
            r"\hspace*{1.4em}Xét $\triangle OBC$ có $OB = OC$ (bán kính của $(O)$) nên $\triangle OBC$ [[fill:cân tại]] $O$.[[br]]"
            r"\hspace*{1.4em}Vì $K$ là trung điểm của $BC$ nên $OK$ là đường trung tuyến, đồng thời là [[fill:tia phân giác]] của $\widehat{BOC}$.[[br]]"
            r"\hspace*{1.4em}$\Rightarrow \widehat{BOD} = [[fill:\widehat{COD}]]$ (vì $D$ thuộc tia $OK$).[[br]]"
            r"\hspace*{1.4em}Xét $\triangle OBD$ và $\triangle OCD$ có:[[br]]"
            r"\hspace*{1.4em}$OB = OC$ (bán kính của $(O)$); \quad $\widehat{BOD} = \widehat{COD}$ (chứng minh trên); \quad $[[fill:OD]]$ là cạnh chung.[[br]]"
            r"\hspace*{1.4em}$\Rightarrow \triangle OBD = \triangle OCD$ ([[fill:c.g.c]]) $\Rightarrow \widehat{OCD} = [[fill:\widehat{OBD}]]$ (hai góc tương ứng).[[br]]"
            r"\hspace*{1.4em}Vì $BD$ là tiếp tuyến của $(O)$ tại $B$ nên $BD \perp OB$ tại $B$, hay $\widehat{OBD} = [[fill:90^\circ]]$.[[br]]"
            r"\hspace*{1.4em}$\Rightarrow \widehat{OCD} = 90^\circ$, hay $DC \perp [[fill:OC]]$ tại $C$.[[br]]"
            r"\hspace*{1.4em}Mà $C \in (O)$ nên $DC$ là tiếp tuyến của đường tròn $(O)$ (dấu hiệu nhận biết tiếp tuyến).[[br]]"
            r"\hspace*{1.4em}Vậy $DC$ là [[fill:tiếp tuyến]] của đường tròn $(O)$."
        ),
    }

    sol_b3 = (
        r"$\bullet$\; \textbf{Chứng minh $\triangle CMD$ vuông tại $M$:}\quad Vì $CD$ là đường kính của $(O)$ nên $O$ là trung điểm của $CD$, hay $MO$ là đường trung tuyến của $\triangle CMD$.[[br]]"
        r"Ta có $OM = OC = OD = R \Rightarrow MO = \dfrac{CD}{2}$.[[br]]"
        r"$\Rightarrow \triangle CMD$ vuông tại $M$ (tam giác có đường trung tuyến bằng nửa cạnh tương ứng).[[br]]"
        r"$\bullet$\; \textbf{Chứng minh $AM \cdot AD = AE \cdot AO$:}\quad Ta có $AB = AC$ (tính chất hai tiếp tuyến cắt nhau) và $OB = OC = R$.[[br]]"
        r"$\Rightarrow OA$ là đường trung trực của $BC$, nên $OA \perp BC$ tại $E$, hay $\widehat{AEC} = 90^\circ$.[[br]]"
        r"Vì $AC$ là tiếp tuyến của $(O)$ tại $C$ nên $AC \perp OC$ tại $C$, hay $\widehat{ACO} = \widehat{ACD} = 90^\circ$ (vì $O \in CD$).[[br]]"
        r"Xét $\triangle AEC$ và $\triangle ACO$ có:[[br]]"
        r"$\widehat{AEC} = \widehat{ACO} = 90^\circ$ (chứng minh trên);[[br]]"
        r"$\widehat{OAC}$ là góc chung.[[br]]"
        r"$\Rightarrow \triangle AEC \backsim \triangle ACO$ (g.g).[[br]]"
        r"$\Rightarrow \dfrac{AE}{AC} = \dfrac{AC}{AO}$ (tỉ số các cạnh tương ứng).[[br]]"
        r"$\Rightarrow AE \cdot AO = AC^2$. \quad (1)[[br]]"
        r"Vì $\triangle CMD$ vuông tại $M$ nên $CM \perp DM$ tại $M$, hay $\widehat{AMC} = 90^\circ$ (vì $M \in AD$).[[br]]"
        r"Xét $\triangle AMC$ và $\triangle ACD$ có:[[br]]"
        r"$\widehat{AMC} = \widehat{ACD} = 90^\circ$ (chứng minh trên);[[br]]"
        r"$\widehat{DAC}$ là góc chung.[[br]]"
        r"$\Rightarrow \triangle AMC \backsim \triangle ACD$ (g.g).[[br]]"
        r"$\Rightarrow \dfrac{AM}{AC} = \dfrac{AC}{AD}$ (tỉ số các cạnh tương ứng).[[br]]"
        r"$\Rightarrow AM \cdot AD = AC^2$. \quad (2)[[br]]"
        r"Từ (1) và (2) $\Rightarrow AM \cdot AD = AE \cdot AO$.[[br]]"
        r"Vậy $\triangle CMD$ là tam giác vuông và $AM \cdot AD = AE \cdot AO$."
    )

    bai3 = {
        "type": "problem",
        "label": "Bài 3.",
        "level": 3,
        "tier": "onclass",
        "dang_id": "VD1",
        "draw": True,
        "statement": (
            r"[VD] Cho đường tròn $(O; R)$ và một điểm $A$ nằm ngoài đường tròn. "
            r"Kẻ tiếp tuyến $AB$, $AC$ với đường tròn $(O)$ ($B$, $C$ là các tiếp điểm). "
            r"Gọi giao điểm của đường thẳng $OA$ và đường thẳng $BC$ là điểm $E$. "
            r"Vẽ đường kính $CD$ của đường tròn $(O)$. Đường thẳng $DA$ cắt đường tròn $(O)$ tại điểm thứ hai là $M$ ($M \ne D$) và cắt đoạn thẳng $BC$ tại điểm $K$. "
            r"Chứng minh tam giác $CMD$ là tam giác vuông và $AM \cdot AD = AE \cdot AO$. "
            r"[[nguon:Đề học kì I phường Giảng Võ 2025--2026, Bài IV.2, ý b]]"
        ),
        "solution": ghep_hinh(sol_b3, H["b3"], 6),
    }

    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2",
        "blocks": [
            {"type": "para", "variant": "heading", "text": "Thông hiểu"},
            bai2,
            {"type": "para", "variant": "heading", "text": "Vận dụng"},
            vd1,
            bai3,
        ],
        "teacher_note": (
            r"Khoảng 32 phút: HS làm Bài 2 (10 phút, tính bán kính qua Pythagore), GV giảng nhanh Ví dụ 1 (8 phút, ôn chứng minh tiếp tuyến), "
            r"rồi HS tự vẽ hình và làm Bài 3 (14 phút, ôn góc vuông đường kính bằng trung tuyến + đẳng thức tích qua $AC^2$). Sau đó chuyển sang kiểm tra chương V (45 phút)."
        ),
    }

    # ── Chặng 5: Tổng kết + BTVN ──
    bai4 = {
        "type": "problem",
        "label": "Bài 4.",
        "level": 1,
        "tier": "btvn",
        "dang_id": "NB2",
        "statement": (
            r"[NB] Người ta xây một cái giếng nước, miệng giếng hình vành khuyên có bán kính vòng tròn ngoài là $1\text{ m}$, "
            r"bán kính vòng tròn trong là $0{,}6\text{ m}$. Tính diện tích thành giếng (làm tròn kết quả đến chữ số thập phân thứ hai, biết $\pi \approx 3{,}14$). "
            r"[[nguon:Đề giữa kì II THCS Cầu Diễn (Hà Nội) 2025--2026, Bài 4.1]]"
        ),
        "solution": (
            r"Diện tích thành giếng hình vành khuyên có bán kính $R = 1\text{ m}$ và $r = 0{,}6\text{ m}$ là:[[br]]"
            r"$S = \pi(R^2 - r^2) \approx 3{,}14 \cdot (1^2 - 0{,}6^2) = 3{,}14 \cdot (1 - 0{,}36) = 3{,}14 \cdot 0{,}64 = 2{,}0096 \approx 2{,}01\text{ (m}^2\text{)}$.[[br]]"
            r"Vậy diện tích thành giếng khoảng $2{,}01\text{ m}^2$."
        ),
    }

    bai5 = {
        "type": "problem",
        "label": "Bài 5.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH2",
        "statement": (
            r"[TH] Một chiếc đèn thả hình vành khuyên, rỗng ở giữa. Tính diện tích bề mặt của chiếc đèn biết đường kính đường tròn lớn là $90\text{ cm}$, "
            r"đường kính đường tròn nhỏ là $60\text{ cm}$ (làm tròn kết quả đến hàng phần trăm). "
            r"[[nguon:Đề cuối kì I Liên cấp Ngôi Sao Hà Nội 2024--2025 (mã 01), Bài 4.1]]"
        ),
        "solution": (
            r"Vì chiếc đèn có dạng hình vành khuyên với đường kính lớn $90\text{ cm}$ và đường kính nhỏ $60\text{ cm}$ nên:[[br]]"
            r"Bán kính đường tròn lớn là $R = 90 : 2 = 45\text{ (cm)}$, bán kính đường tròn nhỏ là $r = 60 : 2 = 30\text{ (cm)}$.[[br]]"
            r"Áp dụng công thức tính diện tích hình vành khuyên, ta có:[[br]]"
            r"$S = \pi(R^2 - r^2) = \pi(45 + 30)(45 - 30) = 1125\pi \approx 3534{,}29\text{ (cm}^2\text{)}$.[[br]]"
            r"(Nếu thay $\pi \approx 3{,}14$ thì $S \approx 3532{,}50\text{ cm}^2$.)[[br]]"
            r"Vậy diện tích bề mặt của chiếc đèn khoảng $3534{,}29\text{ cm}^2$."
        ),
    }

    sol_b6 = (
        r"$\bullet$\; \textbf{Chứng minh $OP \perp AM$:}\quad Vì $PA$, $PM$ là hai tiếp tuyến của $(O)$ cắt nhau tại $P$ nên $PA = PM$ (tính chất hai tiếp tuyến cắt nhau).[[br]]"
        r"Lại có $OA = OM = R$ nên $O$ và $P$ cùng thuộc đường trung trực của đoạn thẳng $AM$.[[br]]"
        r"$\Rightarrow OP$ là đường trung trực của $AM \Rightarrow OP \perp AM$.[[br]]"
        r"$\bullet$\; \textbf{Chứng minh $OP \parallel MB$:}\quad Xét $\triangle AMB$ có $O$ là trung điểm của đường kính $AB$ nên $MO$ là đường trung tuyến của $\triangle AMB$.[[br]]"
        r"Ta có $MO = OA = OB = R \Rightarrow MO = \dfrac{AB}{2}$.[[br]]"
        r"$\Rightarrow \triangle AMB$ vuông tại $M$ (tam giác có đường trung tuyến bằng nửa cạnh tương ứng), nên $MB \perp AM$.[[br]]"
        r"Ta có $OP \perp AM$ và $MB \perp AM$ (hai đường thẳng phân biệt cùng vuông góc với $AM$) $\Rightarrow OP \parallel MB$.[[br]]"
        r"Vậy $OP \perp AM$ và $OP \parallel MB$."
    )

    bai6 = {
        "type": "problem",
        "label": "Bài 6.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH3",
        "draw": True,
        "statement": (
            r"[TH] Cho đường tròn $(O; R)$ đường kính $AB$. Kẻ tiếp tuyến $Ax$, lấy $P$ trên $Ax$ ($AP > R$). "
            r"Từ $P$ kẻ tiếp tuyến $PM$ với $(O)$ ($M$ là tiếp điểm khác $A$). "
            r"Chứng minh $OP \perp AM$ và $OP \parallel MB$. "
            r"[[nguon:Đề cuối kì I THCS Đống Đa 2025--2026, Bài IV.2, ý b]]"
        ),
        "solution": ghep_hinh(sol_b6, H["b6"], 5),
    }

    sol_b7 = (
        r"$\bullet$\; \textbf{Chứng minh $AE \cdot AC = AF \cdot AB$:}\quad Vì $BE$, $CF$ là hai đường cao của $\triangle ABC$ nên $BE \perp AC$ tại $E$ và $CF \perp AB$ tại $F$, hay $\widehat{AEB} = \widehat{AFC} = 90^\circ$.[[br]]"
        r"Xét $\triangle AEB$ và $\triangle AFC$ có:[[br]]"
        r"$\widehat{AEB} = \widehat{AFC} = 90^\circ$ (chứng minh trên); \quad $\widehat{BAC}$ là góc chung.[[br]]"
        r"$\Rightarrow \triangle AEB \backsim \triangle AFC$ (g.g).[[br]]"
        r"$\Rightarrow \dfrac{AE}{AF} = \dfrac{AB}{AC}$ (tỉ số các cạnh tương ứng) $\Rightarrow AE \cdot AC = AF \cdot AB$.[[br]]"
        r"$\bullet$\; \textbf{Chứng minh $\widehat{AEF} = \widehat{ABC}$:}\quad Từ $AE \cdot AC = AF \cdot AB \Rightarrow \dfrac{AE}{AB} = \dfrac{AF}{AC}$.[[br]]"
        r"Xét $\triangle AEF$ và $\triangle ABC$ có:[[br]]"
        r"$\dfrac{AE}{AB} = \dfrac{AF}{AC}$ (chứng minh trên); \quad $\widehat{BAC}$ là góc chung (xen giữa hai cặp cạnh tỉ lệ).[[br]]"
        r"$\Rightarrow \triangle AEF \backsim \triangle ABC$ (c.g.c).[[br]]"
        r"$\Rightarrow \widehat{AEF} = \widehat{ABC}$ (hai góc tương ứng).[[br]]"
        r"Vậy $AE \cdot AC = AF \cdot AB$ và $\widehat{AEF} = \widehat{ABC}$."
    )

    bai7 = {
        "type": "problem",
        "label": "Bài 7.",
        "level": 3,
        "tier": "btvn",
        "dang_id": "VD2",
        "draw": True,
        "statement": (
            r"[VD] Cho tam giác $ABC$ nhọn ($AB < AC$). Hai đường cao $BE$ và $CF$ của tam giác $ABC$ cắt nhau tại điểm $H$. "
            r"Chứng minh $AE \cdot AC = AF \cdot AB$ và $\widehat{AEF} = \widehat{ABC}$. "
            r"[[nguon:Đề cuối kì II THCS\&THPT M.V. Lô-mô-nô-xốp (Nam Từ Liêm) 2024--2025, Bài IV.2, ý b]]"
        ),
        "solution": ghep_hinh(sol_b7, H["b7"], 5),
    }

    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "blocks": [
            {
                "type": "mindmap",
                "caption": "Điền các ô trống để tự tóm tắt chương V trước giờ kiểm tra",
                "root": "Chương V: Đường tròn",
                "branches": [
                    {
                        "label": "Cung, quạt, vành khuyên",
                        "children": [
                            {"label": r"$l = \dfrac{n}{180}\pi R$;\; $S_{vk} = \pi($[[blank:1.4cm]]$)$"},
                        ],
                    },
                    {
                        "label": r"Bốn điểm \& Tiếp tuyến",
                        "children": [
                            {"label": r"Hai $\triangle$ vuông chung [[blank:1.6cm]]"},
                            {"label": r"$PA = PB$; $PO$ là [[blank:1.6cm]]"},
                        ],
                    },
                    {
                        "label": r"Vuông góc \& CM tiếp tuyến",
                        "children": [
                            {"label": r"Góc $90^\circ$ tại $C$ và $C \in$ [[blank:1.1cm]]"},
                        ],
                    },
                    {
                        "label": r"Đẳng thức tích \& Góc",
                        "children": [
                            {"label": r"Hai $\triangle$ đồng dạng ([[blank:1.1cm]] / c.g.c)"},
                        ],
                    },
                ],
            },
            {"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
            bai4,
            bai5,
            bai6,
            bai7,
        ],
        "solution": r"Đáp án sơ đồ tư duy: $R^2 - r^2$; cạnh huyền; tia phân giác; $(O)$; g.g.",
        "teacher_note": (
            r"1 phút chốt sơ đồ tư duy rồi phát đề kiểm tra chương V (45 phút). "
            r"BTVN (Bài 4--7) in thành phiếu riêng; HS tự vẽ hình Bài 6, Bài 7 vào vở."
        ),
    }

    return {
        "slug": SLUG,
        "title": r"Ôn tập chương V (45 phút) \& Kiểm tra chương V (45 phút)",
        "eyebrow": "HÌNH HỌC — CHƯƠNG V · PHIẾU 5",
        "grade_label": "Lớp 9 • Hình học",
        "class_tier": "C",
        "chuong": "chuong-05-duong-tron-ban-2",
        "kiem_tra_phut": 45,
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "ve_vao_vo": True,
        "hinh_to": True,
        "stages": [stage1, stage2, stage3, stage4, stage5],
    }


if __name__ == "__main__":
    data = build()
    if "--ghi" in sys.argv:
        SEED.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", SEED)
    else:
        print("Kiểm tra hình học và đáp số thành công (chạy kèm --ghi để xuất seed).")
