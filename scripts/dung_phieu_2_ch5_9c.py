#!/usr/bin/env python3
"""Dựng phiếu 2 ch.V Hình 9C (bốn điểm cùng thuộc một đường tròn; tiếp tuyến và góc vuông) — 16/12/2026.

Khung: PHIEU[1] của scripts/khung_ch5_9c_luat_30_11.py. Claude chốt đề (đã đối chiếu ảnh PDF nguồn), đáp số,
toạ độ hình; Gemini viết chữ (scripts/gemini/viec_1612_p2_ch5_9c.py).

  .venv/bin/python scripts/dung_phieu_2_ch5_9c.py --kiem    # kiểm toạ độ hình bằng số
  .venv/bin/python scripts/dung_phieu_2_ch5_9c.py --ghi     # ghép kết quả Gemini ra seed
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/"
              "phieu-2-bon-diem-cung-thuoc-duong-tron-tiep-tuyen.json")
GEM = REPO / "storage/gemini/xong"

# ── Hình: toạ độ tính bằng giải tích ─────────────────────────────────────────
P = tuple[float, float]


def cong(a: P, b: P, k=1.0) -> P:
    return a[0] + k * b[0], a[1] + k * b[1]


def tru(a: P, b: P) -> P:
    return a[0] - b[0], a[1] - b[1]


def cham(a: P, b: P) -> float:
    return a[0] * b[0] + a[1] * b[1]


def dai(a: P, b: P) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def giua(a: P, b: P) -> P:
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def chan(p: P, a: P, b: P) -> P:
    """Chân đường vuông góc kẻ từ p tới đường thẳng ab."""
    d = tru(b, a)
    return cong(a, d, cham(tru(p, a), d) / cham(d, d))


def cuc(r: float, g: float) -> P:
    return r * math.cos(math.radians(g)), r * math.sin(math.radians(g))


def dv(a: P) -> P:
    n = math.hypot(*a)
    return a[0] / n, a[1] / n


def s(p: P) -> str:
    return f"({p[0]:.3f},{p[1]:.3f})"


def net(*ps: P, kieu="ink") -> str:
    return rf"\draw[{kieu}] " + " -- ".join(s(p) for p in ps) + ";"


def vuong(o: P, a: P, b: P, c=0.17) -> str:
    u, v = dv(tru(a, o)), dv(tru(b, o))
    assert abs(cham(u, v)) < 1e-9, ("góc không vuông", o, a, b)
    p, q = cong(o, u, c), cong(o, v, c)
    return net(p, cong(p, v, c), q, kieu="ink, line width=0.55pt")


def tron(o: P, r: float, kieu="ink") -> str:
    return rf"\draw[{kieu}] {s(o)} circle ({r:.3f});"


def nhan(p: P, ten: str, g: float, k=0.26) -> str:
    """Chấm điểm + nhãn đặt theo hướng góc g (độ)."""
    return rf"\fill[ink] {s(p)} circle (1.2pt);\node[inner sep=0pt] at {s(cong(p, cuc(k, g)))} {{${ten}$}};"


def chu(p: P, t: str, kieu="") -> str:
    return rf"\node[inner sep=0pt, font=\scriptsize{kieu}] at {s(p)} {{{t}}};"


def vach(a: P, b: P, so=1) -> str:
    m, u = giua(a, b), dv(tru(b, a))
    n = (-u[1], u[0])
    out = ""
    for i in range(so):
        c = cong(m, u, 0.06 * (i - (so - 1) / 2))
        out += net(cong(c, n, 0.08), cong(c, n, -0.08), kieu="ink, line width=0.6pt")
    return out


def goc(o: P, g1: float, g2: float, r: float, kieu="brand") -> str:
    a = cong(o, cuc(r, g1))
    return rf"\draw[{kieu}] {s(a)} arc[start angle={g1:.1f}, end angle={g2:.1f}, radius={r}];"


def huong(a: P, b: P) -> float:
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def ve(*xs: str) -> str:
    return r"\begin{tikzpicture}[line width=0.8pt, font=\small]" + "".join(xs) + r"\end{tikzpicture}"


def tam_giac_cao(A, B, C, D="D", E="E", tam=None):
    """△ABC, đường cao BD (xuống AC), CE (xuống AB); D, E, tam là tên chân và tâm."""
    d, e = chan(B, A, C), chan(C, A, B)
    xs = [net(A, B, C, A), net(B, d, kieu="brand"), net(C, e, kieu="brand"), vuong(d, B, C), vuong(e, C, B)]
    if tam:
        i = giua(B, C)
        assert all(abs(dai(i, x) - dai(B, C) / 2) < 1e-9 for x in (d, e))
        xs += [rf"\draw[ink, dashed, line width=0.5pt] {s(i)} circle ({dai(B, C) / 2:.3f});", nhan(i, tam, 270)]
    gA, gB, gC = 90, 200 if not tam else 180, -20 if not tam else 0
    return ve(*xs, nhan(A, "A", gA), nhan(B, "B", gB), nhan(C, "C", gC), nhan(d, D, 45), nhan(e, E, 140))


def hai_tiep_tuyen(ten_ngoai, t1, t2, r=1.15, om=2.5, xoay=180, tam=None, tron_phu=True, noi=True):
    """Đường tròn (O), điểm ngoài ở hướng xoay; tiếp điểm t1 (trên), t2 (dưới)."""
    O = (0.0, 0.0)
    M = cuc(om, xoay)
    a = math.degrees(math.acos(r / om))
    T1, T2 = cuc(r, xoay - a), cuc(r, xoay + a)
    xs = [tron(O, r), net(O, T1), net(O, T2), net(cong(M, tru(T1, M), 1.25), M, cong(M, tru(T2, M), 1.25), kieu="brand"),
          vuong(T1, O, M), vuong(T2, O, M)]
    if noi:
        xs.append(net(O, M))
    if tam:
        i = giua(O, M)
        assert abs(dai(i, T1) - om / 2) < 1e-9 and abs(dai(i, T2) - om / 2) < 1e-9
        xs += [rf"\draw[ink, dashed, line width=0.5pt] {s(i)} circle ({om / 2:.3f});", nhan(i, tam, 270)]
    return ve(*xs, nhan(O, "O", xoay + 180), nhan(M, ten_ngoai, xoay), nhan(T1, t1, xoay - a - 35), nhan(T2, t2, xoay + a + 35))


def hinh() -> dict[str, str]:
    h: dict[str, str] = {}
    O = (0.0, 0.0)
    # Kiểm tra bài cũ: △ABC vuông tại A, O trung điểm BC, BC = 10 cm
    R = 1.6
    A, B, C = cuc(R, 118), (-R, 0.0), (R, 0.0)
    h["ktbc"] = ve(net(A, B, C, A), net(A, O, kieu="brand"), vuong(A, B, C), vach(B, O), vach(O, C), nhan(A, "A", 110),
                   nhan(B, "B", 180), nhan(C, "C", 0), nhan(O, "O", 270), chu((0, -0.62), r"$BC = 10$ cm"))
    # Thẻ 1: tam giác cân OAC, trung tuyến OI
    A, C, I = cuc(1.9, 250), cuc(1.9, 290), giua(cuc(1.9, 250), cuc(1.9, 290))
    Om = (0.0, 0.0)
    h["can"] = ve(net(Om, A, C, Om), net(Om, I, kieu="brand"), vuong(I, Om, C), vach(A, I, 2), vach(I, C, 2), vach(Om, A), vach(Om, C),
                  goc(Om, 250, 270, 0.42), goc(Om, 270, 290, 0.42), nhan(Om, "O", 90), nhan(A, "A", 200), nhan(C, "C", -20), nhan(I, "I", 270))
    # Thẻ 2: hai tiếp tuyến cắt nhau
    h["tt"] = hai_tiep_tuyen("A", "B", "C", r=1.1, om=2.35)
    # Dạng 1: hai tam giác vuông chung cạnh huyền AB
    R = 1.35
    A, B, C, D = (-R, 0.0), (R, 0.0), cuc(R, 62), cuc(R, 128)
    h["dang1"] = ve(r"\draw[ink, dashed, line width=0.5pt] " + f"{s(O)} circle ({R});", net(A, B), net(A, C, B), net(A, D, B, kieu="brand"),
                    vuong(C, A, B), vuong(D, A, B), vach(A, O), vach(O, B), nhan(O, "I", 270), nhan(A, "B", 180), nhan(B, "C", 0), nhan(C, "D", 62), nhan(D, "E", 128))
    # Dạng 2: đường kính AB, C thuộc (O), trung tuyến CO
    C = cuc(R, 58)
    h["dang2"] = ve(tron(O, R), net(A, B), net(A, C, B), net(C, O, kieu="brand"), vach(A, O), vach(O, B), vach(C, O),
                    nhan(O, "O", 270), nhan(A, "A", 180), nhan(B, "B", 0), nhan(C, "C", 58))
    # Bài 1 (in ra là Bài 2: tam giác ABC vuông tại A, trung tuyến AO)
    A, B, C = cuc(1.7, 62), (-1.7, 0.0), (1.7, 0.0)
    h["b1"] = ve(net(A, B, C, A), net(A, O, kieu="brand"), vuong(A, B, C), vach(B, O), vach(O, C),
                 nhan(A, "A", 80), nhan(B, "B", 200), nhan(C, "C", -20), nhan(O, "O", 270))
    h["b2"] = tam_giac_cao((1.9, 2.5), (0.0, 0.0), (3.3, 0.0))
    # Bài 3: OM : ON = 5 : 3
    r = 1.1
    N = cuc(r, 0)
    M = (r, -r * 4 / 3)
    assert abs(dai(O, M) / r - 5 / 3) < 1e-9
    h["b3"] = ve(tron(O, r), net((r, 0.75), (r, -r * 4 / 3 - 0.3), kieu="brand"), net(N, O, M), nhan(O, "O", 160), nhan(N, "N", 25), nhan(M, "M", 0))
    # Bài 4: BA, BC là hai tiếp tuyến (Hình 12 SGK CTST tr. 88)
    D, r, bd = O, 1.05, 2.6
    a = math.degrees(math.acos(r / bd))
    B = cuc(bd, 25)
    A, C = cuc(r, 25 + a), cuc(r, 25 - a)
    assert abs(dai(A, B) - dai(B, C)) < 1e-9
    h["b4"] = ve(tron(D, r), net(A, D, C), net(A, B, C, kieu="brand"), vuong(A, D, B), vuong(C, D, B), nhan(D, "D", 205), nhan(A, "A", 25 + a + 15),
                 nhan(B, "B", 25), nhan(C, "C", 25 - a), chu(cong(giua(A, B), cuc(0.26, 25 + a)), "$4x - 9$"), chu(cong(giua(B, C), cuc(0.28, 25 - a)), "$15$"))
    # Bài 6: góc COD = 100°
    r = 1.05
    C, D, N = cuc(r, 50), cuc(r, -50), (r / math.cos(math.radians(50)), 0.0)
    h["b6"] = ve(tron(O, r), net(C, O, D), net(O, N), net(cong(N, tru(C, N), 1.3), N, cong(N, tru(D, N), 1.3), kieu="brand"), vuong(C, O, N), vuong(D, O, N),
                 goc(O, -50, 50, 0.3), chu((0.58, 0.22), r"$100^\circ$"), nhan(O, "O", 215), nhan(C, "C", 85), nhan(D, "D", -85), nhan(N, "N", 0))
    # Ví dụ 1, Bài 7 — tam giác nhọn AB < AC
    h["vd1"] = tam_giac_cao((1.25, 2.75), (0.0, 0.0), (3.5, 0.0))
    h["b7"] = tam_giac_cao((1.4, 2.5), (0.0, 0.0), (3.3, 0.0), D="E", E="F", tam="I")
    h["vd2"] = hai_tiep_tuyen("A", "B", "C", r=1.2, om=2.6)
    h["b11"] = hai_tiep_tuyen("M", "A", "B", r=1.15, om=2.7, tam="I")
    # Bài 8: nửa đường tròn đường kính AB, tiếp tuyến Ax, tiếp tuyến tại M cắt Ax tại C
    R = 1.6
    A, B, M = (-R, 0.0), (R, 0.0), cuc(R, 75)
    # tiếp tuyến tại M: x cos75 + y sin75 = R; tại x = -R
    C = (-R, (R + R * math.cos(math.radians(75))) / math.sin(math.radians(75)))
    assert abs(dai(C, A) - dai(C, M)) < 1e-9
    i = giua(O, C)
    h["b8"] = ve(rf"\draw[ink, dashed, line width=0.5pt] {s(i)} circle ({dai(O, C) / 2:.3f});", rf"\draw[ink] {s(B)} arc[start angle=0, end angle=180, radius={R}];", net(A, B), net(A, (-R, 2.9), kieu="brand"),
                 net(C, cong(C, tru(M, C), 1.5), kieu="brand"), net(O, M), net(O, C), vuong(A, O, C), vuong(M, O, C), nhan(A, "A", 225), nhan(B, "B", -45), nhan(O, "O", 270), nhan(M, "M", 60),
                 nhan(C, "C", 160), nhan(i, "I", 20), chu((-R - 0.2, 2.8), "$x$"))
    # Ví dụ 3: đường kính AB, I trung điểm dây AC, OI cắt tiếp tuyến tại A ở M
    R = 1.35
    A, B, C = (-R, 0.0), (R, 0.0), cuc(R, 98)
    I = giua(A, C)
    t = -R / I[0]
    M = (-R, I[1] * t)
    assert t > 1 and abs(cham(tru(M, O), tru(C, A))) < 1e-9
    h["vd3"] = ve(tron(O, R), net(A, B), net(A, C, B), net(O, C), net(O, M, kieu="brand"), net(A, (-R, M[1] + 0.75), kieu="brand"), vuong(A, O, M), vach(A, I, 2), vach(I, C, 2),
                  nhan(O, "O", 270), nhan(A, "A", 215), nhan(B, "B", 0), nhan(C, "C", 70), nhan(I, "I", 274, 0.27), nhan(M, "M", 180), chu((-R - 0.2, M[1] + 0.65), "$x$"))
    # Bài 9: BA = R trên nửa đường tròn đường kính BC
    R = 1.7
    B, C, A = (-R, 0.0), (R, 0.0), cuc(R, 120)
    assert abs(dai(A, B) - R) < 1e-9
    h["b9"] = ve(rf"\draw[ink] {s(C)} arc[start angle=0, end angle=180, radius={R}];", net(B, C), net(B, A, C), net(A, O, kieu="brand"), vuong(A, B, C), vach(B, A), vach(A, O), vach(B, O), vach(O, C),
                 nhan(O, "O", 270), nhan(A, "A", 120), nhan(B, "B", 200), nhan(C, "C", -20))
    h["b10"] = ve(net((0, 0), (1.5, 0), (0, 2.1), (0, 0)), net((0, 0), (0.75, 1.05), kieu="brand"),
                  vuong((0, 0), (1.5, 0), (0, 2.1)), vach((1.5, 0), (0.75, 1.05)), vach((0.75, 1.05), (0, 2.1)),
                  nhan((0, 0), "A", 225), nhan((1.5, 0), "B", -45), nhan((0, 2.1), "C", 90), nhan((0.75, 1.05), "O", 35))
    # Bài 12
    A, B, C = (1.3, 2.7), (0.0, 0.0), (3.6, 0.0)
    D = (1.3, 0.0)
    E, F, i = chan(D, A, B), chan(D, A, C), giua(A, D)
    assert abs(dai(i, E) - 1.35) < 1e-9 and abs(dai(i, F) - 1.35) < 1e-9
    h["b12"] = ve(rf"\draw[ink, dashed, line width=0.5pt] {s(i)} circle (1.35);", net(A, B, C, A), net(A, D), net(E, D, F, kieu="brand"), vuong(D, A, C), vuong(E, A, D), vuong(F, A, D),
                  nhan(A, "A", 90), nhan(B, "B", 200), nhan(C, "C", -20), nhan(D, "D", 270), nhan(E, "E", 185, 0.28), nhan(F, "F", 30), nhan(i, "O", 0))
    # Bài 13
    R = 1.8
    A, B, C = (-R, 0.0), (R, 0.0), cuc(R, 115)
    H = cong(B, tru(C, B), 0.36)
    K, i = (H[0], 0.0), giua(A, H)
    assert dai(A, C) < dai(B, C) and all(abs(dai(i, x) - dai(A, H) / 2) < 1e-9 for x in (K, C))
    h["b13"] = ve(rf"\draw[ink, dashed, line width=0.5pt] {s(i)} circle ({dai(A, H) / 2:.3f});", rf"\draw[ink] {s(B)} arc[start angle=0, end angle=180, radius={R}];", net(A, B), net(A, C, B), net(O, C), net(H, K, kieu="brand"), net(A, H),
                  vuong(C, A, B), vuong(K, H, B), nhan(O, "O", 270, 0.24), nhan(A, "A", 200), nhan(B, "B", -20), nhan(C, "C", 110), nhan(H, "H", 35), nhan(K, "K", 308, 0.3), nhan(i, "I", 150, 0.22))
    return h


# ── Đề (đối chiếu ảnh PDF nguồn 16/12) ───────────────────────────────────────
def bai(so, muc, dang, de, nguon, dap, tier="onclass", kieu="tl", options=None, hinh=None, cap=None, rong="0.28", yc=""):
    return dict(nhan=f"Bài {so}.", muc=muc, dang=dang, de=de, nguon=nguon, dap=dap, tier=tier, kieu=kieu,
                options=options or [], hinh=hinh, cap=cap, rong=rong, yc=yc)


BAI = [
    bai(1, "NB", "NB1", r"Cho tam giác $ABC$ vuông tại $A$ có đường trung tuyến $AO$ (Hình 2). Chứng minh rằng điểm $A$ thuộc đường tròn đường kính $BC$.",
        "Tài liệu 1. Đường tròn, Dạng 2, Ví dụ 1 (tr.7)", r"$OA = OB = OC = \dfrac{BC}{2}$ với $O$ là trung điểm của $BC$", hinh="b1", cap="Hình 2",
        yc=r"Đây là bài GỐC của cả phiếu, viết bằng trung tuyến: 'Xét $\triangle ABC$ vuông tại $A$, trung tuyến $AO$ ($O$ là trung điểm của $BC$).' / '$\Rightarrow OA = \dfrac{BC}{2} = OB = OC$ (trung tuyến ứng với cạnh huyền).' / 'Vậy điểm $A$ thuộc đường tròn tâm $O$, đường kính $BC$.'"),
    bai(2, "NB", "NB2", r"Cho tam giác $ABC$ có các đường cao $BD$, $CE$ (Hình 1). Chọn khẳng định đúng.",
        "Tài liệu 1. Đường tròn, Dạng 2, Trắc nghiệm Câu 1 (tr.7)", "A", kieu="tn",
        options=[r"Bốn điểm $B$, $E$, $D$, $C$ cùng nằm trên một đường tròn.", r"Năm điểm $A$, $B$, $E$, $D$, $C$ cùng nằm trên một đường tròn.",
                 r"Cả A, B đều sai.", r"Cả A, B đều đúng."], hinh="b2", cap="Hình 1", rong="0.30",
        yc=r"2–3 dòng: $\triangle BEC$ vuông tại $E$, $\triangle BDC$ vuông tại $D$ có chung cạnh huyền $BC$ nên $E$, $D$ thuộc đường tròn đường kính $BC$; phương án B sai vì $\widehat{BAC}$ là góc nhọn (Hình 1) nên $A$ không thuộc đường tròn đó."),
    bai(3, "NB", "NB3", r"Cho điểm $M$ nằm ngoài đường tròn $(O)$. Đường thẳng $MN$ đi qua $M$ và tiếp xúc với đường tròn $(O)$ tại $N$ (Hình 3). Tam giác $OMN$ có phải là tam giác vuông hay không? Vì sao?",
        "Tài liệu 4. Tiếp tuyến của đường tròn, Ví dụ 1a (tr.1)", r"Có, vuông tại $N$", hinh="b3", cap="Hình 3", rong="0.24",
        yc=r"Căn cứ: $MN$ là tiếp tuyến của $(O)$ tại $N$ nên $MN \perp ON$ (tiếp tuyến vuông góc với bán kính tại tiếp điểm)."),
    bai(4, "NB", "NB4", r"Tìm giá trị của $x$ trong Hình 4.", "SGK Toán 9 CTST tập 1, Thực hành 4 (tr.88)", r"$x = 6$", hinh="b4", cap="Hình 4",
        yc=r"Hình 4: đường tròn tâm $D$; $BA \perp DA$ tại $A$, $BC \perp DC$ tại $C$ ($A$, $C$ thuộc đường tròn) nên $BA$, $BC$ là hai tiếp tuyến của $(D)$ cắt nhau tại $B$ $\Rightarrow$ $BA = BC$; $AB = 4x - 9$, $BC = 15$. Giải từng dòng: $4x - 9 = 15$ / $4x = 24$ / $x = 6$."),
    bai(5, "NB", "NB5", r"Cho hai tiếp tuyến của một đường tròn cắt nhau tại một điểm. Chọn khẳng định \textbf{sai}.",
        "Trương Ngọc Vỹ, Hình học 9 -- Chương 5, Bài 16, Phần B.I, Câu 7 (tr.232 PDF)", "B", kieu="tn",
        options=["Khoảng cách từ điểm đó đến hai tiếp điểm là bằng nhau.", "Tia nối điểm đó tới tâm là tia phân giác của góc tạo bởi hai bán kính.",
                 "Tia nối từ tâm tới điểm đó là tia phân giác của góc tạo bởi hai bán kính.", "Tia nối từ điểm đó tới tâm là tia phân giác của góc tạo bởi hai tiếp tuyến."],
        yc="1–2 dòng: tia nối điểm đó tới tâm là tia phân giác của góc tạo bởi hai tiếp tuyến, không phải góc tạo bởi hai bán kính."),
    bai(6, "NB", "NB6", r"Cho hai tiếp tuyến tại $C$ và $D$ của đường tròn $(O)$ cắt nhau tại $N$, biết $\widehat{COD} = 100^\circ$ (Hình 5). Số đo của $\widehat{CON}$ bằng bao nhiêu độ?",
        "Trương Ngọc Vỹ, Hình học 9 -- Chương 5, Bài 16, Phần B.III, Câu 59 (tr.252 PDF)", r"$50^\circ$", hinh="b6", cap="Hình 5",
        yc=r"$ON$ là tia phân giác của $\widehat{COD}$ (tính chất hai tiếp tuyến cắt nhau) nên $\widehat{CON} = \dfrac{\widehat{COD}}{2} = 50^\circ$."),
    bai(7, "TH", "TH1", r"Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), các đường cao $BE$, $CF$. Chứng minh bốn điểm $B$, $C$, $E$, $F$ cùng thuộc một đường tròn.",
        "Đề giữa kì I THCS Giảng Võ 2, 2026--2027, Bài III.2a", r"đường tròn tâm $I$ là trung điểm của $BC$, bán kính $\dfrac{BC}{2}$", hinh="b7"),
    bai(8, "TH", "TH2", r"Cho nửa đường tròn $(O; R)$ có đường kính $AB$. Vẽ tiếp tuyến $Ax$ về cùng một phía với nửa đường tròn. Lấy điểm $M$ bất kì trên nửa đường tròn $(O)$, tiếp tuyến tại $M$ của $(O)$ cắt $Ax$ tại $C$. Chứng minh bốn điểm $A$, $C$, $M$, $O$ cùng thuộc một đường tròn.",
        "Đề học kì I THCS Marie Curie, 2024--2025, Bài 4a", r"đường tròn tâm $I$ là trung điểm của $OC$, bán kính $\dfrac{OC}{2}$", hinh="b8"),
    bai(9, "TH", "TH3", r"Trên nửa đường tròn $(O; R)$ đường kính $BC$, lấy điểm $A$ sao cho $BA = R$. Chứng minh tam giác $ABC$ vuông tại $A$ và tính số đo góc $B$, góc $C$ của tam giác vuông $ABC$.",
        "Tài liệu 3. Bài tập tổng hợp về đường tròn, Bài 30a (tr.8)", r"$\widehat{B} = 60^\circ$, $\widehat{C} = 30^\circ$", hinh="b9",
        yc=r"$O$ là trung điểm của $BC$ nên $AO$ là trung tuyến của $\triangle ABC$; $AO = R = \dfrac{BC}{2}$ nên $\triangle ABC$ vuông tại $A$. Rồi $OA = OB = BA = R$ nên $\triangle OAB$ đều $\Rightarrow$ $\widehat{B} = 60^\circ$; $\triangle ABC$ vuông tại $A$ nên $\widehat{C} = 90^\circ - 60^\circ = 30^\circ$. KHÔNG dùng tỉ số lượng giác."),
    bai(10, "NB", "NB7", r"Cho tam giác $ABC$ vuông tại $A$ có đường trung tuyến $AO$ (Hình 9). Chứng minh rằng các điểm $A$, $B$, $C$ cùng thuộc một đường tròn.",
        "Đề giữa kì I THCS Ngọc Lâm, 2024--2025 (mã T901), Bài 4.2b", r"đường tròn đường kính $BC$", tier="btvn", hinh="b10", cap="Hình 9", rong="0.20",
        yc=r"Hai dòng: '$\triangle ABC$ vuông tại $A$ $\Rightarrow$ $A$ thuộc đường tròn đường kính $BC$.' / 'Vậy các điểm $A$, $B$, $C$ cùng thuộc đường tròn đường kính $BC$ (tâm là trung điểm của $BC$, bán kính $\dfrac{BC}{2}$).'"),
    bai(11, "TH", "TH4", r"Từ một điểm $M$ nằm ngoài đường tròn $(O; R)$ kẻ hai tiếp tuyến $MA$ và $MB$ ($A$ và $B$ là các tiếp điểm). Chứng minh rằng bốn điểm $M$, $B$, $O$, $A$ cùng thuộc một đường tròn.",
        "Đề cuối kì I THCS Ngô Sĩ Liên, 2025--2026, Bài 5a", r"đường tròn tâm $I$ là trung điểm của $OM$, bán kính $\dfrac{OM}{2}$", tier="btvn", hinh="b11"),
    bai(12, "TH", "TH5", r"Cho tam giác $ABC$ nhọn ($AB < AC$), đường cao $AD$ ($D \in BC$). Gọi $E$, $F$ lần lượt là hình chiếu vuông góc của $D$ lên $AB$ và $AC$. Chứng minh bốn điểm $A$, $E$, $D$, $F$ cùng thuộc một đường tròn, chỉ rõ tâm $O$ và bán kính của đường tròn này.",
        "Đề giữa kì I THCS\\&THPT Lương Thế Vinh, 2025--2026, Bài 4.2a", r"tâm $O$ là trung điểm của $AD$, bán kính $\dfrac{AD}{2}$", tier="btvn", hinh="b12",
        yc="Tâm tên là $O$ (theo đề)."),
    bai(13, "TH", "TH6", r"Cho nửa đường tròn $(O)$ đường kính $AB$. Trên nửa đường tròn lấy điểm $C$ sao cho $AC < BC$. Trên đoạn $BC$ lấy điểm $H$, gọi $K$ là chân đường vuông góc kẻ từ $H$ tới $AB$. Chứng minh bốn điểm $A$, $K$, $H$, $C$ cùng thuộc một đường tròn.",
        "Đề học kì II Phòng GD\\&ĐT Hai Bà Trưng, 2024--2025, Bài IV.2a", r"đường tròn tâm $I$ là trung điểm của $AH$, bán kính $\dfrac{AH}{2}$", tier="btvn", hinh="b13",
        yc=r"Trước hết: $O$ là trung điểm của $AB$ nên $CO$ là trung tuyến của $\triangle ABC$; $CO = OA = OB = \dfrac{AB}{2}$ nên $\triangle ABC$ vuông tại $C$ $\Rightarrow$ $\widehat{ACB} = 90^\circ$. $H \in BC$ nên $\widehat{ACH} = 90^\circ$ $\Rightarrow$ $\triangle ACH$ vuông tại $C$. $HK \perp AB$ tại $K$ nên $\triangle AKH$ vuông tại $K$. Cạnh huyền chung là $AH$."),
]
# dan_dat_gate (chặn): trong một mạch, câu chọn đứng trước câu tự trình bày ⇒ xếp lại sáu câu NB, giữ mã dòng TM (dang_id).
# Nhãn cũ = thứ tự khung = nhãn trong kết quả Gemini.
THU_TU_NB = ["NB2", "NB1", "NB5", "NB3", "NB4", "NB6"]
for k in BAI:
    k["nhan_cu"] = k["nhan"]
    if k["dang"] in THU_TU_NB:
        k["nhan"] = f"Bài {THU_TU_NB.index(k['dang']) + 1}."
BAI.sort(key=lambda k: int(k["nhan"][4:-1]))
SUA_GV = [("Bài 1, 2 chuẩn bị cho Bài 7, 8; Bài 3 dùng cho Bài 8; Bài 4–6 ôn tính chất hai tiếp tuyến cắt nhau. Lưu ý lỗi hay gặp: HS dễ nhầm tia phân giác ở Bài 5.",
           "Bài 1, 2 chuẩn bị cho Bài 7, 8; Bài 4 dùng cho Bài 8; Bài 3, 5, 6 ôn tính chất hai tiếp tuyến cắt nhau. Lưu ý lỗi hay gặp: HS dễ nhầm tia phân giác ở Bài 3.")]
VIDU = [
    dict(nhan="Ví dụ 1", truoc="Bài 7.", de=r"Cho tam giác $ABC$ nhọn ($AB < AC$), các đường cao $BD$, $CE$ (Hình 6). Chứng minh bốn điểm $B$, $E$, $D$, $C$ cùng thuộc một đường tròn.",
         nguon="Đề giữa kì I THCS Nghĩa Tân, 2025--2026, Bài IV.1", dap=r"đường tròn đường kính $BC$, tâm là trung điểm của $BC$, bán kính $\dfrac{BC}{2}$", hinh="vd1", cao="3.2cm", cap="Hình 6",
         yc=r"$BD \perp AC$ tại $D$ nên $\triangle BDC$ vuông tại $D$; $CE \perp AB$ tại $E$ nên $\triangle BEC$ vuông tại $E$; hai cạnh huyền cùng là $BC$."),
    dict(nhan="Ví dụ 2", truoc="Bài 8.", de=r"Cho đường tròn $(O; R)$. Từ điểm $A$ nằm ngoài đường tròn kẻ các tiếp tuyến $AB$, $AC$ với đường tròn ($B$, $C$ là các tiếp điểm) (Hình 7). Chứng minh bốn điểm $A$, $B$, $O$, $C$ cùng thuộc một đường tròn.",
         nguon="Đề học kì I THCS Marie Curie, 2025--2026, Bài 4a", dap=r"đường tròn đường kính $OA$, tâm là trung điểm của $OA$, bán kính $\dfrac{OA}{2}$", hinh="vd2", cao="3.2cm", cap="Hình 7",
         yc=r"$AB$ là tiếp tuyến của $(O)$ tại $B$ nên $AB \perp OB$ $\Rightarrow$ $\triangle ABO$ vuông tại $B$; tương tự viết đủ cho $AC$ tại $C$ (không viết 'tương tự')."),
    dict(nhan="Ví dụ 3", truoc="Bài 9.", de=r"Cho đường tròn $(O; R)$ có đường kính $AB$. Vẽ dây $AC$. Gọi $I$ là trung điểm dây $AC$. Đường thẳng $OI$ cắt tiếp tuyến $Ax$ tại $M$ (Hình 8). Chứng minh rằng:[[br]]a) $\widehat{ACB}$ có số đo $90^\circ$;[[br]]b) $OM$ là tia phân giác của $\widehat{COA}$.",
         nguon="Tài liệu 4. Tiếp tuyến của đường tròn, Dạng 3, Bài 23a, b (tr.12)", dap=r"a) $\widehat{ACB} = 90^\circ$; b) $OM$ là tia phân giác của $\widehat{COA}$", hinh="vd3", cap="Hình 8",
         yc=r"a) $O$ là trung điểm của $AB$ nên $CO$ là trung tuyến của $\triangle ABC$; $CO = R = \dfrac{AB}{2}$ nên $\triangle ABC$ vuông tại $C$ (trung tuyến bằng nửa cạnh tương ứng) $\Rightarrow$ $\widehat{ACB} = 90^\circ$. b) $OA = OC = R$ nên $\triangle OAC$ cân tại $O$; $OI$ là trung tuyến ($I$ là trung điểm của $AC$) nên đồng thời là tia phân giác của $\widehat{COA}$; $M$ thuộc tia $OI$ (Hình 8) nên $OM$ là tia phân giác của $\widehat{COA}$."),
]
MLG = r"{\sffamily\bfseries\color{brand}Lời giải}"


def doc(id_: str) -> dict:
    return json.loads((GEM / f"{id_}.json").read_text(encoding="utf-8"))["ket_qua"]


def sach(t: str) -> str:
    t = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", (t or "").strip())
    return re.sub(r"^(\[\[br\]\])+|(\[\[br\]\])+$", "", t)


def the_hinh(chu_, tz, w=0.63, canh=9, cao="3.4cm"):
    """`canh` ý đầu đứng cạnh hình; các ý sau trải hết bề ngang, ngoài minipage để thẻ ngắt trang được (don_trang)."""
    y = chu_.split("[[br]]")
    chu_, duoi = "[[br]]".join(y[:canh]), ("[[br]]\\par\\noindent " if y[canh:] else "") + r"\\[3pt] ".join(y[canh:])
    return (rf"\noindent\begin{{minipage}}[t]{{{w}\linewidth}}\vspace{{0pt}}\setlength{{\parskip}}{{2pt}}{chu_}\end{{minipage}}\hfill"
            rf"\begin{{minipage}}[t]{{{0.97 - w:.2f}\linewidth}}\vspace{{0pt}}\centering\adjustbox{{width=0.95\linewidth,max totalheight={cao}}}{{{tz}}}\end{{minipage}}" + duoi)


def build() -> dict:
    h = hinh()
    a, b = doc("p2ch5-1612-a"), doc("p2ch5-1612-b")
    LG = {x["label"].strip().rstrip(".") + ".": x["solution"] for x in b["bai"]}
    VG = {x["label"].strip().rstrip("."): x["solution"] for x in a["vi_du"]}
    for f in sorted(GEM.glob("p2ch5-1612-sua*.json")):
        g = doc(f.stem)
        LG.update({x["label"].strip().rstrip(".") + ".": x["solution"] for x in g.get("bai", [])})
        VG.update({x["label"].strip().rstrip("."): x["solution"] for x in g.get("vi_du", [])})
        for k in ("the", "ktbc", "ktbc_dap", "gv", "so_do"):
            if k in g:
                a[k] = g[k]

    LG["Bài 2."] = LG["Bài 2."].replace("(Hình 2)", "(Hình 1)")   # nhãn cũ: câu hai đường cao
    LG["Bài 10."] = (
        r"Xét $\triangle ABC$ vuông tại $A$, trung tuyến $AO$ ($O$ là trung điểm của $BC$).[[br]]"
        r"$\Rightarrow OA = \dfrac{BC}{2} = OB = OC$ (trung tuyến ứng với cạnh huyền).[[br]]"
        r"Vậy các điểm $A$, $B$, $C$ cùng thuộc đường tròn tâm $O$, đường kính $BC$ (bán kính $\dfrac{BC}{2}$)."
    )
    for a_, b_ in SUA_GV:
        assert a_ in a["gv"]["practice1"], a_
        a["gv"]["practice1"] = a["gv"]["practice1"].replace(a_, b_)

    def problem(k):
        d = {"type": "problem", "label": k["nhan"], "level": {"NB": 1, "TH": 2}[k["muc"]], "tier": k["tier"], "dang_id": k["dang"],
             "statement": f"[{k['muc']}] {k['de']} [[nguon:{k['nguon']}]]", "solution": sach(LG[k["nhan_cu"]])}
        if k["kieu"] == "tn":
            d["options"] = k["options"]
        if k["kieu"] == "tn" or k["dang"] in ("NB4", "NB6"):
            d["answer"] = k["dap"]
        if k["hinh"]:
            d["figure"] = {"tikz": h[k["hinh"]], "caption": k["cap"] or "Hình vẽ " + k["nhan"].rstrip("."), "width": k["rong"], "pos": "ben"}
        if k["muc"] == "TH":
            d["draw"] = True
            d["figure"]["width"] = "0.30"
        return d

    def vd(v):
        hh = (rf"\begin{{minipage}}[t]{{0.35\linewidth}}\vspace{{0pt}}\centering\adjustbox{{width=0.96\linewidth,max totalheight={v.get('cao', '4.2cm')}}}{{{h[v['hinh']]}}}"
              rf"\par\vspace{{2pt}}{{\sffamily\scriptsize\itshape\color{{muted}}{v['cap']}}}\end{{minipage}}")
        t = (rf"\noindent\begin{{minipage}}[t]{{0.62\linewidth}}\vspace{{0pt}}\textbf{{{v['nhan']}.}} {v['de']} [[nguon:{v['nguon']}]]\end{{minipage}}\hfill{hh}"
             rf"\par\smallskip {MLG}[[br]]" + sach(VG[v["nhan"]]))
        return {"type": "noted", "variant": "example", "text": t}

    def dau(t):
        return {"type": "para", "variant": "heading", "text": t}

    vt = {v["truoc"]: v for v in VIDU}
    nb = []
    for k in BAI:
        if k["tier"] == "onclass" and k["muc"] == "NB":
            if k["dang"] in ("NB2", "NB5"):
                nb.append(dau({"NB2": "Nhận biết: điểm thuộc đường tròn", "NB5": "Nhận biết: tiếp tuyến"}[k["dang"]]))
            nb.append(problem(k))
    th = []
    for k in BAI:
        if k["tier"] == "onclass" and k["muc"] == "TH":
            th += [vd(vt[k["nhan"]]), problem(k)]
    bt = [problem(k) for k in BAI if k["tier"] == "btvn"]
    gv, mm = a["gv"], a["so_do"]
    # Thẻ 1: ba ý về tam giác cân, đều đứng cạnh hình của nó; hai ý trung tuyến xuống dưới (chỉ đổi thứ tự).
    y1 = sach(a["the"][0]["text"]).split("[[br]]")
    assert len(y1) == 5
    a["the"][0]["text"] = "[[br]]".join(y1[i] for i in (2, 3, 4, 0, 1)).replace(" (Toán 8)", "")   # bỏ nhãn lớp cho vừa một dòng
    the = [{"type": "noted", "variant": "theory", "title": t["title"].strip(), "text": the_hinh(sach(t["text"]), h[k], w, n)}
           for t, (k, w, n) in zip(a["the"], [("can", 0.74, 3), ("tt", 0.66, 3), ("dang1", 0.67, 3), ("dang2", 0.65, 9)])]
    return {
        "slug": OUT.stem, "title": "Bốn điểm cùng thuộc một đường tròn. Tiếp tuyến: góc vuông", "eyebrow": "HÌNH HỌC — CHƯƠNG V · PHIẾU 2",
        "grade_label": "Lớp 9 • Hình học", "class_tier": "C", "chuong": "chuong-05-duong-tron", "btvn_phieu_rieng": True, "luat_16_11": True,
        "luat_30_11": True, "khuon": "khong_vd", "ve_vao_vo": True, "hinh_to": True, "don_trang": True,
        "stages": [
            {"kind": "review", "number": 1, "title": "Khám phá", "teacher_note": sach(gv["review"]) + "[[br]]" + sach(a["ktbc_dap"]),
             "blocks": [{"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": sach(a["ktbc"]), "tikz": h["ktbc"]}]},
            {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": sach(gv["concept"]), "blocks": the},
            {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "teacher_note": sach(gv["practice1"]),
             "blocks": [{"type": "para", "text": r"\textbf{Đích của buổi học:} Bài 9 — chứng minh tam giác vuông khi có đường kính; Bài 7, Bài 8 — chứng minh bốn điểm cùng thuộc một đường tròn."}] + nb},
            {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu", "teacher_note": sach(gv["practice2"]), "blocks": th},
            {"kind": "reflection", "number": 5, "title": "Tổng kết", "teacher_note": sach(gv["reflection"]), "solution": mm["dap_an"].strip(),
             "blocks": [{"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": mm["root"],
                         "branches": [{"label": x["label"], "children": [{"label": c} for c in x["children"]]} for x in mm["branches"]]},
                        {"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}] + bt},
        ]}


def main():
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(build(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(REPO))
        return
    h = hinh()
    print("Hình đúng số liệu:", len(h))
    if "--hinh" in sys.argv:
        tex = (r"\documentclass{article}\usepackage[margin=1cm]{geometry}\usepackage{tikz}\usetikzlibrary{calc}\definecolor{ink}{gray}{0.1}"
               r"\definecolor{brand}{rgb}{.7,.1,.15}\pagestyle{empty}\begin{document}\noindent ")
        tex += " ".join(rf"\parbox{{0.32\linewidth}}{{\centering {k}\par {t}\par\bigskip}}" for k, t in h.items()) + r"\end{document}"
        p = REPO / "storage/preview/dung-ch5-9c/p2/hinh.tex"
        p.write_text(tex)
        print(p)


if __name__ == "__main__":
    main()
