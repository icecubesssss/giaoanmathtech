#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 08 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_08.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-08/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài I.1: Biểu đồ cột sản lượng than ở Quảng Ninh (2017–2020)
# ---------------------------------------------------------------------------
HINH_I1 = (
    r"\begin{tikzpicture}[scale=0.62, line width=0.7pt]"
    r"  \draw[->, >=stealth] (0,0) -- (7.6,0) node[right, font=\scriptsize] {Năm};"
    r"  \draw[->, >=stealth] (0,0) -- (0,3.05) node[above, font=\scriptsize] {Triệu tấn};"
    r"  \foreach \y/\lbl in {0/0, 0.55/10, 1.1/20, 1.65/30, 2.2/40, 2.75/50} {"
    r"    \draw[gray!35, line width=0.35pt] (0,\y) -- (7.2,\y);"
    r"    \draw (-0.08,\y) -- (0,\y) node[left, font=\scriptsize] {\lbl};"
    r"  }"
    r"  \foreach \x/\yr/\val/\h in {0.8/2017/{35,5}/1.9525, 2.4/2018/38/2.09, 4.0/2019/{42,9}/2.3595, 5.6/2020/{47,5}/2.6125} {"
    r"    \fill[orange!75!red!80] (\x,0) rectangle (\x+0.85,\h);"
    r"    \draw[orange!50!black, line width=0.55pt] (\x,0) rectangle (\x+0.85,\h);"
    r"    \node[above, font=\scriptsize\bfseries] at (\x+0.425,\h) {\val};"
    r"    \node[below, font=\scriptsize] at (\x+0.425,0) {\yr};"
    r"  }"
    r"  \node[font=\footnotesize\bfseries] at (3.8,4.05) {Sản lượng sản xuất than ở Quảng Ninh};"
    r"\end{tikzpicture}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài I.2: Đĩa tròn chia 8 hình quạt đánh số 1..8
# ---------------------------------------------------------------------------
HINH_I2 = (
    r"\begin{tikzpicture}[scale=0.62, line width=0.75pt]"
    r"  \foreach \k in {1,...,8} {"
    r"    \pgfmathsetmacro{\a}{90 - (\k-1)*45}"
    r"    \pgfmathsetmacro{\b}{90 - \k*45}"
    r"    \pgfmathsetmacro{\m}{(\a+\b)/2}"
    r"    \ifodd\k"
    r"      \fill[blue!10] (0,0) -- (\a:1.6) arc (\a:\b:1.6) -- cycle;"
    r"    \else"
    r"      \fill[gray!12] (0,0) -- (\a:1.6) arc (\a:\b:1.6) -- cycle;"
    r"    \fi"
    r"    \draw (0,0) -- (\a:1.6);"
    r"    \node[font=\footnotesize\bfseries] at (\m:1.18) {\k};"
    r"  }"
    r"  \draw[line width=0.9pt] (0,0) circle (1.6);"
    r"  \draw[->, >=stealth, line width=1.2pt, red!75!black] (0,0) -- (67.5:0.86);"
    r"  \fill[black] (0,0) circle (2.2pt);"
    r"\end{tikzpicture}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài III.1: Mảnh đất hình chữ nhật và lối đi trồng rau
# ---------------------------------------------------------------------------
HINH_III1 = (
    r"\begin{tikzpicture}[scale=0.58, line width=0.75pt]"
    r"  \fill[gray!12] (0,0) rectangle (5.2,2.4);"
    r"  \fill[green!14] (0.55,0.75) rectangle (4.65,2.4);"
    r"  \draw[line width=0.85pt] (0,0) rectangle (5.2,2.4);"
    r"  \draw[line width=0.75pt] (0.55,0.75) rectangle (4.65,2.4);"
    r"  \node[font=\footnotesize\bfseries] at (2.6,1.58) {Trồng rau};"
    r"  \draw[<->, >=stealth, line width=0.55pt] (0,2.62) -- (0.55,2.62) node[midway, above, font=\scriptsize] {$1\text{ m}$};"
    r"  \draw[<->, >=stealth, line width=0.55pt] (4.65,2.62) -- (5.2,2.62) node[midway, above, font=\scriptsize] {$1\text{ m}$};"
    r"  \draw[<->, >=stealth, line width=0.55pt] (3.85,0) -- (3.85,0.75) node[midway, left, font=\scriptsize] {$2\text{ m}$};"
    r"  \node[below, font=\scriptsize] at (2.6,-0.06) {chiều dài};"
    r"  \node[rotate=90, above, font=\scriptsize] at (-0.08,1.2) {chiều rộng};"
    r"\end{tikzpicture}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Mũ chú hề hình nón + vành khuyên
# ---------------------------------------------------------------------------
HINH_IV1 = (
    r"\begin{tikzpicture}[scale=0.52, line width=0.75pt]"
    r"  \fill[orange!12] (0,0) ellipse (2.2cm and 0.52cm);"
    r"  \fill[blue!10] (-0.85,0) -- (0,2.55) -- (0.85,0) arc (0:-180:0.85cm and 0.22cm) -- cycle;"
    r"  \draw (0,0) ellipse (2.2cm and 0.52cm);"
    r"  \draw[dashed, line width=0.55pt] (0.85,0) arc (0:180:0.85cm and 0.22cm);"
    r"  \draw (-0.85,0) arc (180:360:0.85cm and 0.22cm);"
    r"  \draw (-0.85,0) -- (0,2.55) -- (0.85,0);"
    r"  \draw[blue!45!black, line width=0.45pt] (-0.56,0.88) arc (180:360:0.56cm and 0.14cm);"
    r"  \draw[blue!45!black, line width=0.45pt] (-0.28,1.72) arc (180:360:0.28cm and 0.08cm);"
    r"  \draw[<->, >=stealth, line width=0.55pt] (0.28,2.62) -- (1.13,0.08) node[midway, right, font=\scriptsize] {$30\text{ cm}$};"
    r"  \draw[<->, >=stealth, line width=0.55pt] (-2.2,0) -- (-0.85,0);"
    r"  \node[above, font=\scriptsize] at (-1.58,0.06) {$10\text{ cm}$};"
    r"  \draw[<->, >=stealth, line width=0.55pt] (-2.2,-0.80) -- (2.2,-0.80) node[midway, below, font=\scriptsize] {$32\text{ cm}$};"
    r"  \draw[densely dotted, line width=0.45pt] (-2.2,0) -- (-2.2,-0.86);"
    r"  \draw[densely dotted, line width=0.45pt] (2.2,0) -- (2.2,-0.86);"
    r"\end{tikzpicture}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài V: Hình vuông ABCD gập thành lăng trụ đứng tam giác
# ---------------------------------------------------------------------------
HINH_V = (
    r"\begin{tikzpicture}[scale=0.50, line width=0.75pt]"
    r"  \draw (0,0) rectangle (2.6,2.6);"
    r"  \draw (0.8,0) -- (0.8,2.6);"
    r"  \draw (1.8,0) -- (1.8,2.6);"
    r"  \node[above left, font=\scriptsize] at (0,2.6) {$A$};"
    r"  \node[above, font=\scriptsize] at (0.8,2.6) {$E$};"
    r"  \node[above, font=\scriptsize] at (1.8,2.6) {$G$};"
    r"  \node[above right, font=\scriptsize] at (2.6,2.6) {$B$};"
    r"  \node[below left, font=\scriptsize] at (0,0) {$D$};"
    r"  \node[below, font=\scriptsize] at (0.8,0) {$F$};"
    r"  \node[below, font=\scriptsize] at (1.8,0) {$H$};"
    r"  \node[below right, font=\scriptsize] at (2.6,0) {$C$};"
    r"  \node[below, font=\scriptsize] at (0.4,2.56) {$x$};"
    r"  \node[below, font=\scriptsize] at (2.2,2.56) {$x$};"
    r"  \node[right, font=\scriptsize] at (2.62,1.3) {$30\text{ cm}$};"
    r"  \draw[->, >=stealth, line width=0.85pt] (4.55,1.3) -- (5.10,1.3);"
    r"  \coordinate (AB) at (5.55,2.40);"
    r"  \coordinate (E2) at (6.75,2.45);"
    r"  \coordinate (G2) at (6.10,1.95);"
    r"  \coordinate (DC) at (5.55,0.20);"
    r"  \coordinate (F2) at (6.75,0.25);"
    r"  \coordinate (H2) at (6.10,-0.25);"
    r"  \draw (AB) -- (E2) -- (G2) -- cycle;"
    r"  \draw (AB) -- (DC) -- (H2) -- (F2) -- (E2);"
    r"  \draw (G2) -- (H2);"
    r"  \draw[dashed] (DC) -- (F2);"
    r"  \node[above, font=\scriptsize] at (AB) {$A{\equiv}B$};"
    r"  \node[above right, font=\scriptsize] at (E2) {$E$};"
    r"  \node[left=1pt, font=\scriptsize] at (G2) {$G$};"
    r"  \node[below left, font=\scriptsize] at (DC) {$D{\equiv}C$};"
    r"  \node[below right, font=\scriptsize] at (F2) {$F$};"
    r"  \node[below, font=\scriptsize] at (H2) {$H$};"
    r"\end{tikzpicture}"
)


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def inter(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    R = 3.0
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    M = (-1.0, 0.0)
    ang = math.radians(78)
    N = (R * math.cos(ang), R * math.sin(ang))
    mn = sub(N, M)
    N2 = (N[0] - mn[1], N[1] + mn[0])
    C = inter(N, N2, A, (-R, 1.0))
    D = inter(N, N2, B, (R, 1.0))
    I = inter(A, N, C, M)
    K = inter(B, N, D, M)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert -R < M[0] < 0.0
    assert C[1] > 0.0 and D[1] > 0.0
    assert abs(dist(A, N) * dist(C, D) - dist(A, B) * dist(C, M)) < 1e-9
    assert abs(dot(sub(C, M), sub(D, M))) < 1e-9
    assert abs(I[1] - K[1]) < 1e-9

    pts = {
        "O": (O[0], O[1], "below"),
        "A": (A[0], A[1], "below left"),
        "B": (B[0], B[1], "below right"),
        "M": (M[0], M[1], "below"),
        "N": (N[0], N[1], "above"),
        "C": (C[0], C[1], "above left"),
        "D": (D[0], D[1], "above right"),
        "I": (I[0], I[1], "left=4pt"),
        "K": (K[0], K[1], "above=2pt"),
    }
    segs = [
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D"),
        ("M", "N"),
        ("A", "N"),
        ("B", "N"),
        ("C", "M"),
        ("D", "M"),
    ]
    dashed = [
        ("I", "K"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] ({R:.3f},0) arc (0:180:{R:.3f});",
            f"  \\draw[line width=0.65pt] ({C[0]:.3f},{C[1]:.3f}) -- ({C[0]:.3f},{C[1]+0.65:.3f}) node[left] {{$x$}};",
            f"  \\draw[line width=0.65pt] ({D[0]:.3f},{D[1]:.3f}) -- ({D[0]:.3f},{D[1]+0.85:.3f}) node[right] {{$y$}};",
            "  " + vg(C, A, B, 0.20),
            "  " + vg(D, B, A, 0.20),
            "  " + vg(C, N, M, 0.20),
            "  " + vg(A, N, B, 0.20),
            "  " + vg(C, M, D, 0.18),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.88, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 08
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 08 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
        "của 9 đơn vị khác nhau tại Hà Nội (2024–2026), bám sát cấu trúc, barem và chuẩn GDPT 2018 "
        "của Sở GD\\&ĐT Hà Nội."
    ),
    "bai": [
        # ===================================================================
        # BÀI I (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài I.",
            "level": 1,
            "statement": (
                "\\textit{(1,5 điểm)}\n\n"
                "1) Sau khi thống kê sản lượng sản xuất than ở tỉnh Quảng Ninh trong các năm $2017;\\; 2018;\\; 2019;\\; 2020$, "
                "người ta có biểu đồ cột dưới đây \\textit{(Nguồn: Báo cáo của Bộ Công thương từ năm 2017 đến năm 2020)}:"
                "\n\\par\\begin{center}" + HINH_I1 + "\\end{center}\n"
                "a) Sản lượng sản xuất than của năm $2019$ chiếm bao nhiêu phần trăm so với tổng sản lượng của $4$ năm $2017;\\; 2018;\\; 2019;\\; 2020$?"
                + BR
                + "b) Sản lượng than năm $2020$ so với năm $2017$ là tăng hay giảm, bao nhiêu phần trăm? "
                "\\textit{(Làm tròn các kết quả đến hàng phần mười).}"
                "\n\\par\\smallskip\\noindent\\begin{minipage}[c]{0.72\\linewidth}\n"
                "2) Một đĩa tròn bằng bìa cứng được chia làm $8$ hình quạt bằng nhau ghi lần lượt các số $1;\\; 2;\\; 3;\\; 4;\\; 5;\\; 6;\\; 7;\\; 8$. "
                "Chiếc kim được gắn cố định vào trục quay ở tâm của đĩa (như hình vẽ bên). "
                "Giả sử sau mỗi lần quay, chiếc kim chỉ dừng lại ở đúng một hình quạt và khả năng dừng lại ở mỗi hình quạt là như nhau. "
                "Xét phép thử ``Quay đĩa tròn một lần''. Tính xác suất của biến cố $A$: ``Chiếc kim chỉ vào hình quạt ghi số là ước của $20$''."
                "\n\\end{minipage}\\hfill\\begin{minipage}[c]{0.25\\linewidth}\\centering\n"
                + HINH_I2
                + "\n\\end{minipage}"
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Tổng sản lượng sản xuất than của $4$ năm $2017;\\; 2018;\\; 2019;\\; 2020$ là: "
                            "$35{,}5 + 38 + 42{,}9 + 47{,}5 = 163{,}9$ (triệu tấn).",
                            0.25,
                        ),
                        st(
                            "Tỉ lệ phần trăm sản lượng sản xuất than năm $2019$ so với tổng sản lượng $4$ năm là: "
                            "$\\dfrac{42{,}9}{163{,}9} \\cdot 100\\% \\approx 26{,}2\\%$. "
                            "Vậy sản lượng than năm $2019$ chiếm khoảng $26{,}2\\%$ tổng sản lượng $4$ năm.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Vì $47{,}5 > 35{,}5$ nên sản lượng than năm $2020$ so với năm $2017$ là tăng. "
                            "Mức tăng là: $47{,}5 - 35{,}5 = 12$ (triệu tấn).",
                            0.25,
                        ),
                        st(
                            "Tỉ lệ phần trăm tăng của năm $2020$ so với năm $2017$ là: "
                            "$\\dfrac{12}{35{,}5} \\cdot 100\\% \\approx 33{,}8\\%$. "
                            "Vậy sản lượng than năm $2020$ tăng khoảng $33{,}8\\%$ so với năm $2017$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Phép thử ``Quay đĩa tròn một lần'' có $8$ kết quả có thể xảy ra (đồng khả năng), tương ứng với $8$ số: "
                            "$1;\\; 2;\\; 3;\\; 4;\\; 5;\\; 6;\\; 7;\\; 8$.",
                            0.25,
                        ),
                        st(
                            "Trong các số trên, các ước của $20$ là $1;\\; 2;\\; 4;\\; 5$ nên có $4$ kết quả thuận lợi cho biến cố $A$. "
                            "Vậy xác suất của biến cố $A$ là: $P(A) = \\dfrac{4}{8} = \\dfrac{1}{2}$ (hay $0{,}5$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tính tỉ số phần trăm từ biểu đồ cột (sản lượng than)", "NB", 0.5, "THCS Dịch Vọng Hậu (2025–2026)"),
                ("I.1b", "Tính phần trăm tăng/giảm từ biểu đồ cột", "NB", 0.5, "THCS Dịch Vọng Hậu (2025–2026)"),
                ("I.2", "Xác suất cổ điển: quay đĩa tròn $8$ hình quạt", "NB", 0.5, "THCS Kiêu Kỵ (2025–2026)"),
            ],
            "note": "Câu I.1: Không làm tròn đúng đến hàng phần mười trừ 0,25đ toàn câu I.1. Câu I.2: HS viết $P(A) = 50\\%$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{2}{\\sqrt{x} - 2}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} - \\dfrac{4\\sqrt{x}}{4 - x}$ "
                "với $x \\ge 0;\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2}$."
                + BR
                + "3) Xét biểu thức $P = A + B$. Tìm giá trị nhỏ nhất của biểu thức $\\dfrac{1}{P}$ (với $x \\ge 0;\\; x \\neq 4$)."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x \\ge 0;\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{2}{\\sqrt{9} - 2} = \\dfrac{2}{3 - 2} = 2$. "
                            "Vậy khi $x = 9$ thì $A = 2$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0;\\; x \\neq 4$, ta có: "
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} + \\dfrac{4\\sqrt{x}}{x - 4} "
                            "= \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} + \\dfrac{4\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 2) + 4\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{x - 2\\sqrt{x} + 4\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{x + 2\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} + 2)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Với $x \\ge 0;\\; x \\neq 4$, ta có: "
                            "$P = A + B = \\dfrac{2}{\\sqrt{x} - 2} + \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2} = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2}$. "
                            "Suy ra $\\dfrac{1}{P} = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2} = \\dfrac{(\\sqrt{x} + 2) - 4}{\\sqrt{x} + 2} = 1 - \\dfrac{4}{\\sqrt{x} + 2}$.",
                            0.25,
                        ),
                        "Vì $x \\ge 0$ nên $\\sqrt{x} \\ge 0$, suy ra $\\sqrt{x} + 2 \\ge 2 > 0$, "
                        "suy ra $\\dfrac{4}{\\sqrt{x} + 2} \\le \\dfrac{4}{2} = 2$, "
                        "do đó $\\dfrac{1}{P} = 1 - \\dfrac{4}{\\sqrt{x} + 2} \\ge 1 - 2 = -1$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $\\sqrt{x} = 0$, tức $x = 0$ (thỏa mãn điều kiện $x \\ge 0;\\; x \\neq 4$). "
                            "Vậy giá trị nhỏ nhất của biểu thức $\\dfrac{1}{P}$ là $-1$, đạt được khi $x = 0$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "THCS Nam Từ Liêm (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Nam Từ Liêm (2024–2025)"),
                ("II.3", "Tìm giá trị nhỏ nhất của biểu thức $\\dfrac{1}{P}$", "VD", 0.5, "THCS Nam Từ Liêm (2024–2025)"),
            ],
            "note": "Câu II.3: HS không kiểm tra điều kiện dấu bằng tại $x = 0$ (thỏa mãn ĐKXĐ) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "ngat_truoc": True,
            "statement": (
                "\\textit{(2,5 điểm)}\\\\[2pt]\n"
                "\\noindent\\begin{minipage}[c]{0.63\\linewidth}\n"
                "1) Một mảnh đất hình chữ nhật có chiều dài gấp $3$ lần chiều rộng. "
                "Người ta làm lối đi dọc theo hai cạnh chiều rộng (mỗi bên rộng $1\\text{ m}$) và một cạnh chiều dài (rộng $2\\text{ m}$) như hình vẽ bên, "
                "phần còn lại của mảnh đất dùng để trồng rau. Biết diện tích phần trồng rau là $340\\text{ m}^2$. "
                "Tìm chiều dài và chiều rộng của mảnh đất ban đầu."
                "\n\\end{minipage}\\hfill\\begin{minipage}[c]{0.34\\linewidth}\\centering\n"
                + HINH_III1
                + "\n\\end{minipage}\n\\par\\vspace{-3pt}\n"
                + "2) Tại một giải vô địch bóng đá, mỗi đội thi đấu tổng cộng $38$ trận. "
                "Đội $M$ đã vô địch giải đấu với $5$ trận thua và đạt được $89$ điểm. "
                "Biết mỗi trận thắng được $3$ điểm, mỗi trận hòa được $1$ điểm, mỗi trận thua được $0$ điểm. "
                "Hỏi đội $M$ có bao nhiêu trận thắng và bao nhiêu trận hòa?"
                + BR
                + "3) Biết phương trình $x^2 - 3x + 1 = 0$ có hai nghiệm $x_1;\\; x_2$. "
                "Tìm tất cả các số tự nhiên $m$ thỏa mãn $(1 - x_1)^2 - m > x_2(2 - x_2)$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi chiều rộng của mảnh đất ban đầu là $x$ (m; điều kiện: $x > 2$). "
                            "Khi đó chiều dài của mảnh đất ban đầu là $3x$ (m).",
                            0.25,
                        ),
                        st(
                            "Sau khi làm lối đi, phần đất trồng rau là hình chữ nhật có: "
                            "chiều rộng là $x - 2$ (m) và chiều dài là $3x - 1 - 1 = 3x - 2$ (m).",
                            0.25,
                        ),
                        st(
                            "Vì diện tích phần trồng rau là $340\\text{ m}^2$ nên ta có phương trình: "
                            "$(x - 2)(3x - 2) = 340$.",
                            0.25,
                        ),
                        "$3x^2 - 8x + 4 = 340$",
                        "$3x^2 - 8x - 336 = 0$.",
                        "Ta có $\\Delta' = (-4)^2 - 3 \\cdot (-336) = 16 + 1\\,008 = 1\\,024 > 0$, $\\sqrt{\\Delta'} = 32$.",
                        "Phương trình có hai nghiệm phân biệt: $x_1 = \\dfrac{4 + 32}{3} = 12$ (thỏa mãn điều kiện) "
                        "và $x_2 = \\dfrac{4 - 32}{3} = -\\dfrac{28}{3}$ (loại).",
                        st(
                            "Chiều dài của mảnh đất ban đầu là: $3 \\cdot 12 = 36$ (m). "
                            "Vậy mảnh đất ban đầu có chiều rộng là $12\\text{ m}$ và chiều dài là $36\\text{ m}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số trận thắng và số trận hòa của đội $M$ lần lượt là $x$ và $y$ (trận; điều kiện: $x,\\; y \\in \\mathbb{N};\\; x,\\; y \\le 33$).",
                            0.25,
                        ),
                        "Vì đội $M$ thi đấu tổng cộng $38$ trận và có $5$ trận thua nên số trận thắng và hòa là $38 - 5 = 33$ (trận), "
                        "ta có phương trình: $x + y = 33$ (1).",
                        st(
                            "Vì mỗi trận thắng được $3$ điểm, mỗi trận hòa được $1$ điểm, mỗi trận thua được $0$ điểm và tổng số điểm là $89$ điểm "
                            "nên ta có phương trình: $3x + y = 89$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 33 \\\\ 3x + y = 89 \\end{cases}$.",
                            0.25,
                        ),
                        "Trừ vế theo vế phương trình (2) cho phương trình (1), ta được: $2x = 56$, suy ra $x = 28$.",
                        st(
                            "Thay $x = 28$ vào (1) ta được $y = 33 - 28 = 5$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy đội $M$ có $28$ trận thắng và $5$ trận hòa.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - 3x + 1 = 0$ có $\\Delta = (-3)^2 - 4 \\cdot 1 \\cdot 1 = 5 > 0$, "
                        "nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$. "
                        "Theo định lí Viète, ta có: $x_1 + x_2 = 3$ và $x_1 x_2 = 1$.",
                        st(
                            "Biến đổi bất phương trình đã cho: "
                            "$(1 - x_1)^2 - m > x_2(2 - x_2)$, suy ra $1 - 2x_1 + x_1^2 - m > 2x_2 - x_2^2$, "
                            "suy ra $x_1^2 + x_2^2 - 2(x_1 + x_2) + 1 > m$, "
                            "hay $(x_1 + x_2)^2 - 2x_1 x_2 - 2(x_1 + x_2) + 1 > m$.",
                            0.25,
                        ),
                        st(
                            "Thay $x_1 + x_2 = 3$ và $x_1 x_2 = 1$ vào bất phương trình trên, ta được: "
                            "$3^2 - 2 \\cdot 1 - 2 \\cdot 3 + 1 > m$, suy ra $2 > m$, hay $m < 2$. "
                            "Vì $m$ là số tự nhiên ($m \\in \\mathbb{N}$) nên $m \\in \\{0;\\; 1\\}$. "
                            "Vậy các số tự nhiên $m$ cần tìm là $m = 0$ và $m = 1$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình bậc hai: mảnh đất hình chữ nhật \\& lối đi", "TH", 1.0, "THCS Tô Hoàng (2025–2026)"),
                ("III.2", "Lập hệ phương trình: tính số trận thắng, hòa giải bóng đá", "TH", 1.0, "THCS Nhật Tân (2024–2025)"),
                ("III.3", "Định lí Viète: tìm số tự nhiên $m$ thỏa mãn bất phương trình", "VD", 0.5, "THCS Yên Hòa L3 (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS quên giá trị $m = 0$ (vì $0 \\in \\mathbb{N}$) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\\\\[2pt]\n"
                "\\noindent\\begin{minipage}[c]{0.64\\linewidth}\n"
                "1) Cái mũ của chú hề gồm phần chóp dạng hình nón có đường sinh $l = 30\\text{ cm}$ "
                "và phần vành mũ dạng hình vành khuyên có bề rộng $10\\text{ cm}$, đường kính đường tròn ngoài là $32\\text{ cm}$ "
                "\\textit{(như hình vẽ bên; lấy $\\pi \\approx 3{,}14$, không kể riềm, mép và phần thừa)}."
                + BR
                + "a) Tính diện tích xung quanh phần hình nón của mũ."
                + BR
                + "b) Tính tổng diện tích vải cần có để làm nên cái mũ đó."
                "\n\\end{minipage}\\hfill\\begin{minipage}[c]{0.33\\linewidth}\\centering\n"
                + HINH_IV1
                + "\n\\end{minipage}\n\\par\\vspace{-3pt}\n"
                + "2) Cho nửa đường tròn tâm $O$ đường kính $AB$. Lấy điểm $M$ thuộc đoạn thẳng $OA$ ($M$ khác $O$ và $A$) "
                "và điểm $N$ thuộc nửa đường tròn $(O)$ ($N$ khác $A$ và $B$). "
                "Trên cùng một nửa mặt phẳng bờ $AB$ chứa nửa đường tròn $(O)$, vẽ các tiếp tuyến $Ax$ và $By$ của nửa đường tròn $(O)$. "
                "Đường thẳng qua $N$ và vuông góc với $NM$ cắt các tia $Ax,\\; By$ theo thứ tự tại $C$ và $D$."
                + BR
                + "a) Chứng minh bốn điểm $A,\\; C,\\; N,\\; M$ cùng thuộc một đường tròn."
                + BR
                + "b) Chứng minh $AN \\cdot CD = AB \\cdot CM$."
                + BR
                + "c) Gọi $I$ là giao điểm của $AN$ và $CM$, $K$ là giao điểm của $BN$ và $DM$. Chứng minh $IK /\\!/ AB$."
            ),
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Bán kính đường tròn ngoài của vành mũ là: $R = \\dfrac{32}{2} = 16\\text{ (cm)}$. "
                            "Bán kính đường tròn đáy của phần hình nón là: $r = 16 - 10 = 6\\text{ (cm)}$.",
                            0.25,
                        ),
                        st(
                            "Diện tích xung quanh phần hình nón của mũ là: "
                            "$S_{\\text{xq}} = \\pi r l \\approx 3{,}14 \\cdot 6 \\cdot 30 = 565{,}2\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích xung quanh phần hình nón của mũ xấp xỉ $565{,}2\\text{ cm}^2$.",
                            0.25,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Diện tích phần vành mũ (hình vành khuyên) là: "
                            "$S_{\\text{vành}} = \\pi (R^2 - r^2) \\approx 3{,}14 \\cdot (16^2 - 6^2) = 3{,}14 \\cdot 220 = 690{,}8\\text{ (cm}^2\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Tổng diện tích vải cần có để làm nên cái mũ là: "
                            "$S = S_{\\text{xq}} + S_{\\text{vành}} \\approx 565{,}2 + 690{,}8 = 1\\,256\\text{ (cm}^2\\text{)}$. "
                            "Vậy tổng diện tích vải cần có xấp xỉ $1\\,256\\text{ cm}^2$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $Ax$ là tiếp tuyến của nửa đường tròn $(O)$ tại $A$ nên $Ax \\perp AB$ tại $A$, "
                            "suy ra $\\widehat{CAM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì đường thẳng $CD$ vuông góc với $NM$ tại $N$ nên $\\widehat{CNM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $E$ là trung điểm của đoạn thẳng $CM$. "
                            "Xét $\\triangle CAM$ vuông tại $A$ có $AE$ là đường trung tuyến ứng với cạnh huyền $CM$, nên $EA = EC = EM = \\dfrac{CM}{2}$. "
                            "Xét $\\triangle CNM$ vuông tại $N$ có $NE$ là đường trung tuyến ứng với cạnh huyền $CM$, nên $EN = EC = EM = \\dfrac{CM}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $EA = EC = EN = EM = \\dfrac{CM}{2}$. "
                            "Vậy bốn điểm $A,\\; C,\\; N,\\; M$ cùng thuộc đường tròn tâm $E$ đường kính $CM$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        st(
                            "Vì tứ giác $ACNM$ nội tiếp (theo câu 2a) nên $\\widehat{MCN} = \\widehat{MAN}$ (hai góc nội tiếp cùng chắn cung $MN$), "
                            "hay $\\widehat{MCD} = \\widehat{NAB}$ (vì $M \\in AB$ và $N \\in CD$).",
                            0.25,
                        ),
                        st(
                            "Chứng minh tương tự câu 2a: vì $By$ là tiếp tuyến của $(O)$ tại $B$ nên $\\widehat{MBD} = 90^\\circ$; "
                            "vì $CD \\perp MN$ tại $N$ nên $\\widehat{MND} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle MBD$ vuông tại $B$ và $\\triangle MND$ vuông tại $N$ có chung cạnh huyền $MD$, "
                            "suy ra bốn điểm $B,\\; D,\\; N,\\; M$ cùng thuộc đường tròn đường kính $MD$, tức tứ giác $BDNM$ nội tiếp.",
                            0.25,
                        ),
                        st(
                            "Do tứ giác $BDNM$ nội tiếp nên $\\widehat{MDN} = \\widehat{MBN}$ (hai góc nội tiếp cùng chắn cung $MN$), "
                            "hay $\\widehat{MDC} = \\widehat{NBA}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle NAB$ và $\\triangle MCD$ có: $\\widehat{NAB} = \\widehat{MCD}$ và $\\widehat{NBA} = \\widehat{MDC}$ (chứng minh trên). "
                            "Suy ra $\\triangle NAB \\backsim \\triangle MCD$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Từ $\\triangle NAB \\backsim \\triangle MCD$ suy ra $\\dfrac{AN}{CM} = \\dfrac{AB}{CD}$ (tỉ số các cạnh tương ứng). "
                            "Do đó $AN \\cdot CD = AB \\cdot CM$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì $N$ thuộc nửa đường tròn $(O)$ đường kính $AB$ ($N$ khác $A,\\; B$) nên $\\widehat{ANB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), "
                        "tức $\\widehat{INK} = 90^\\circ$. "
                        "Theo câu 2b, $\\triangle NAB \\backsim \\triangle MCD$ nên $\\widehat{CMD} = \\widehat{ANB} = 90^\\circ$, tức $\\widehat{IMK} = 90^\\circ$.",
                        st(
                            "Xét $\\triangle IMK$ vuông tại $M$ và $\\triangle INK$ vuông tại $N$ có chung cạnh huyền $IK$, "
                            "suy ra bốn điểm $M,\\; I,\\; N,\\; K$ cùng thuộc đường tròn đường kính $IK$, tức tứ giác $MINK$ nội tiếp. "
                            "Suy ra $\\widehat{NIK} = \\widehat{NMK}$ (hai góc nội tiếp cùng chắn cung $NK$).",
                            0.25,
                        ),
                        "Vì tứ giác $BDNM$ nội tiếp (chứng minh ở câu 2b) nên $\\widehat{NMK} = \\widehat{NMD} = \\widehat{NBD}$ (hai góc nội tiếp cùng chắn cung $ND$). "
                        "Mặt khác, vì $BD \\perp AB$ tại $B$ nên $\\widehat{NBD} = 90^\\circ - \\widehat{NBA}$.",
                        st(
                            "Lại có $\\triangle ANB$ vuông tại $N$ nên $\\widehat{NAB} = 90^\\circ - \\widehat{NBA}$. "
                            "Suy ra $\\widehat{NIK} = \\widehat{NAB}$ (cùng bằng $\\widehat{NBD}$). "
                            "Mà hai góc $\\widehat{NIK}$ và $\\widehat{NAB}$ ở vị trí đồng vị (với cát tuyến $AN$), nên $IK /\\!/ AB$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Diện tích xung quanh phần hình nón (mũ chú hề)", "NB", 0.5, "THCS Mai Dịch (2025–2026)"),
                ("IV.1b", "Diện tích hình vành khuyên và tổng diện tích vải", "TH", 0.5, "THCS Mai Dịch (2025–2026)"),
                ("IV.2a", "Chứng minh bốn điểm $A, C, N, M$ cùng thuộc một đường tròn", "TH", 1.0, "PGD\\&ĐT Phúc Thọ (2024–2025)"),
                ("IV.2b", "Chứng minh $AN \\cdot CD = AB \\cdot CM$ qua $\\triangle NAB \\backsim \\triangle MCD$", "VD", 1.5, "PGD\\&ĐT Phúc Thọ (2024–2025)"),
                ("IV.2c", "Chứng minh $IK /\\!/ AB$ qua tứ giác nội tiếp $MINK$", "VDC", 0.5, "PGD\\&ĐT Phúc Thọ (2024–2025)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Câu 2c HS chứng minh $\\widehat{IKN} = \\widehat{NBA}$ (đồng vị) vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)}\\\\[2pt]\n"
                "\\noindent\\begin{minipage}[c]{0.60\\linewidth}\n"
                "Cho hình vuông $ABCD$ có cạnh là $30\\text{ cm}$. "
                "Trên cạnh $AB$ lấy hai điểm $E,\\; G$ sao cho $AE = GB = x\\text{ (cm)}$ và điểm $E$ nằm giữa điểm $A$ và điểm $G$. "
                "Qua $E$ kẻ đường thẳng vuông góc với $AB$ cắt $CD$ tại $F$; qua $G$ kẻ đường thẳng vuông góc với $AB$ cắt $CD$ tại $H$. "
                "Người ta gập hình vuông theo hai cạnh $EF$ và $GH$ sao cho cạnh $AD$ trùng cạnh $BC$ như hình vẽ để tạo thành hình lăng trụ đứng khuyết đáy. "
                "Tìm $x$ để thể tích hình lăng trụ lớn nhất."
                "\n\\end{minipage}\\hfill\\begin{minipage}[c]{0.37\\linewidth}\\centering\n"
                + HINH_V
                + "\n\\end{minipage}\\vspace{-6pt}"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Khi gập hình vuông theo hai cạnh $EF$ và $GH$ sao cho $AD$ trùng $BC$, ta được hình lăng trụ đứng có chiều cao $h = 30\\text{ cm}$ "
                        "và mặt đáy là tam giác cân có hai cạnh bên bằng $x\\text{ (cm)}$, cạnh đáy $EG = 30 - 2x\\text{ (cm)}$.",
                        "Điều kiện để tồn tại tam giác đáy: $x > 0$, $30 - 2x > 0$ và $x + x > 30 - 2x$ (bất đẳng thức tam giác), "
                        "suy ra $7{,}5 < x < 15$.",
                        st(
                            "Đường cao ứng với cạnh đáy của tam giác cân đáy là: "
                            "$h_{\\text{đáy}} = \\sqrt{x^2 - \\left(\\dfrac{30 - 2x}{2}\\right)^2} = \\sqrt{x^2 - (15 - x)^2} = \\sqrt{30x - 225} = \\sqrt{15(2x - 15)}\\text{ (cm)}$. "
                            "Diện tích đáy là: $S_{\\text{đáy}} = \\dfrac{1}{2}(30 - 2x)\\sqrt{15(2x - 15)} = (15 - x)\\sqrt{15(2x - 15)}\\text{ (cm}^2\\text{)}$. "
                            "Thể tích hình lăng trụ là: $V = S_{\\text{đáy}} \\cdot h = 30\\sqrt{15} \\cdot \\sqrt{(15 - x)^2(2x - 15)}\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        "Xét hiệu: $(15 - x)^2(2x - 15) - 125 = (225 - 30x + x^2)(2x - 15) - 125 "
                        "= 2x^3 - 75x^2 + 900x - 3\\,500 = (x - 10)^2(2x - 35)$.",
                        "Với $7{,}5 < x < 15$, ta có $(x - 10)^2 \\ge 0$ và $2x - 35 < 2 \\cdot 15 - 35 = -5 < 0$, "
                        "suy ra $(x - 10)^2(2x - 35) \\le 0$, hay $(15 - x)^2(2x - 15) \\le 125$.",
                        st(
                            "Do đó $V \\le 30\\sqrt{15 \\cdot 125} = 750\\sqrt{3}\\text{ (cm}^3\\text{)}$. "
                            "Dấu ``$=$'' xảy ra khi $(x - 10)^2 = 0$, tức $x = 10$ (thỏa mãn điều kiện $7{,}5 < x < 15$). "
                            "Vậy $x = 10\\text{ cm}$ thì thể tích hình lăng trụ lớn nhất (bằng $750\\sqrt{3}\\text{ cm}^3$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu thể tích hình lăng trụ đứng tam giác gấp từ hình vuông", "VDC", 0.5, "THCS Nguyễn Trực L1 (2025–2026)"),
            ],
            "note": "HS dùng BĐT Cauchy $3$ số dương cho $(15 - x) + (15 - x) + (2x - 15) = 15$ tìm được $x = 10$ vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(8, DATA)
