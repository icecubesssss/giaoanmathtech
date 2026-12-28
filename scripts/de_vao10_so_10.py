#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 10 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_10.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-10/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ cột Bài I.1: Mật độ dân số của 37 tỉnh, thành phố (năm 2021)
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\vspace{-4pt}\\begin{center}\n"
    "\\begin{tikzpicture}[xscale=0.84, yscale=0.68, line width=0.75pt]\n"
    "  \\foreach \\y/\\lbl in {0.5/5, 1.0/10, 1.5/15, 2.0/20} {\n"
    "    \\draw[dashed, gray!45, line width=0.45pt] (0,\\y) -- (9.6,\\y);\n"
    "    \\draw (0,\\y) -- (-0.08,\\y) node[left, font=\\scriptsize] {\\lbl};\n"
    "  }\n"
    "  \\node[below left, font=\\scriptsize] at (0,0) {$0$};\n"
    "  \\draw[->, >=stealth] (0,0) -- (9.9,0) node[right, font=\\scriptsize] {Mật độ (người/km$^2$)};\n"
    "  \\draw[->, >=stealth] (0,0) -- (0,2.40) node[above, font=\\scriptsize] {Tần số (tỉnh/TP)};\n"
    "  \\foreach \\x/\\h/\\val/\\nhom in {\n"
    "    0.45/2.00/20/{$[100; 280)$},\n"
    "    2.30/0.50/5/{$[280; 460)$},\n"
    "    4.15/0.60/6/{$[460; 640)$},\n"
    "    6.00/0.30/3/{$[640; 820)$},\n"
    "    7.85/0.30/3/{$[820; 1000)$}\n"
    "  } {\n"
    "    \\fill[cyan!32] (\\x,0) rectangle (\\x+0.88,\\h);\n"
    "    \\draw[blue!70!black] (\\x,0) rectangle (\\x+0.88,\\h);\n"
    "    \\node[above, font=\\scriptsize\\bfseries] at (\\x+0.44,\\h) {\\val};\n"
    "    \\node[below, font=\\scriptsize] at (\\x+0.44,-0.06) {\\nhom};\n"
    "  }\n"
    "\\end{tikzpicture}\n"
    "\\end{center}\\vspace{-6pt}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Hai lọ thủy tinh hình trụ (Lọ 1 & Lọ 2)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.62, line width=0.8pt]
  \fill[cyan!18] (-0.82,0) -- (-0.82,1.58) arc (180:360:0.82cm and 0.19cm) -- (0.82,0) arc (0:-180:0.82cm and 0.19cm);
  \fill[cyan!28] (0,1.58) ellipse (0.82cm and 0.19cm);
  \draw[dashed, line width=0.65pt] (0.82,0) arc (0:180:0.82cm and 0.19cm);
  \draw (-0.82,0) arc (180:360:0.82cm and 0.19cm);
  \draw (-0.82,0) -- (-0.82,1.58);
  \draw (0.82,0) -- (0.82,1.58);
  \draw (0,1.58) ellipse (0.82cm and 0.19cm);
  \fill (0,1.58) circle (1.1pt);
  \draw[dashed, line width=0.6pt] (0,1.58) -- (0.82,1.58);
  \draw[<->, >=stealth, line width=0.55pt] (0,1.96) -- (0.82,1.96)
    node[midway, above, font=\scriptsize] {$7\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (0,1.58) -- (0,2.02);
  \draw[densely dotted, line width=0.45pt] (0.82,1.58) -- (0.82,2.02);
  \draw[<->, >=stealth, line width=0.55pt] (-1.20,0) -- (-1.20,1.58)
    node[midway, left, font=\scriptsize] {$8\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (-0.82,0) -- (-1.26,0);
  \draw[densely dotted, line width=0.45pt] (-0.82,1.58) -- (-1.26,1.58);
  \node[font=\footnotesize\bfseries] at (0,-0.46) {Lọ 1};

  \begin{scope}[xshift=3.05cm]
    \fill[gray!6] (-0.94,0) -- (-0.94,1.20) arc (180:360:0.94cm and 0.22cm) -- (0.94,0) arc (0:-180:0.94cm and 0.22cm);
    \draw[dashed, line width=0.65pt] (0.94,0) arc (0:180:0.94cm and 0.22cm);
    \draw (-0.94,0) arc (180:360:0.94cm and 0.22cm);
    \draw (-0.94,0) -- (-0.94,1.20);
    \draw (0.94,0) -- (0.94,1.20);
    \draw (0,1.20) ellipse (0.94cm and 0.22cm);
    \fill (0,1.20) circle (1.1pt);
    \draw[dashed, line width=0.6pt] (0,1.20) -- (0.94,1.20);
    \draw[<->, >=stealth, line width=0.55pt] (0,1.60) -- (0.94,1.60)
      node[midway, above, font=\scriptsize] {$8\text{ cm}$};
    \draw[densely dotted, line width=0.45pt] (0,1.20) -- (0,1.66);
    \draw[densely dotted, line width=0.45pt] (0.94,1.20) -- (0.94,1.66);
    \draw[<->, >=stealth, line width=0.55pt] (1.32,0) -- (1.32,1.20)
      node[midway, right, font=\scriptsize] {$6\text{ cm}$};
    \draw[densely dotted, line width=0.45pt] (0.94,0) -- (1.38,0);
    \draw[densely dotted, line width=0.45pt] (0.94,1.20) -- (1.38,1.20);
    \node[font=\footnotesize\bfseries] at (0,-0.46) {Lọ 2};
  \end{scope}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (M = 132°)
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def intersect(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    def angle_deg(u, v):
        c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    R = 3.0
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    C = (0.0, R)
    deg = 132.0
    M = (R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg)))
    H = intersect(M, B, A, C)
    K = (H[0], 0.0)
    AP = R * dist(M, A) / dist(M, B)
    P = (-R, AP)
    E = intersect(B, M, A, P)
    I = intersect(P, B, H, K)

    # Tự kiểm chứng 100% tính chất hình học
    assert abs(dist(C, A) * dist(C, B) - 2.0 * R * R) < 1e-9
    assert abs(angle_deg(sub(M, C), sub(A, C)) - angle_deg(sub(K, C), sub(A, C))) < 1e-9
    assert abs(dist(A, E) - 2.0 * AP) < 1e-9
    assert abs(I[0] - H[0]) < 1e-9 and abs(I[1] - H[1] / 2.0) < 1e-9

    pts = {
        "O": (O[0], O[1], "below"),
        "A": (A[0], A[1], "below left"),
        "B": (B[0], B[1], "below right"),
        "C": (C[0], C[1], "above"),
        "M": (M[0], M[1], "above"),
        "H": (H[0], H[1], "above"),
        "K": (K[0], K[1], "below"),
        "P": (P[0], P[1], "left"),
        "E": (E[0], E[1], "left"),
        "I": (I[0], I[1], "above right"),
    }
    segs = [
        ("A", "B"),
        ("C", "O"),
        ("A", "C"),
        ("B", "C"),
        ("B", "E"),
        ("A", "E"),
        ("H", "K"),
        ("P", "B"),
        ("M", "A"),
    ]
    dashed = [
        ("M", "C"),
        ("C", "K"),
    ]
    x_top = (A[0], E[1] + 0.55)
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw (E)--({x_top[0]:.3f},{x_top[1]:.3f}) node[left, font=\\footnotesize] {{$x$}};",
            "  " + vg(C, O, B, 0.16),
            "  " + vg(H, K, B, 0.16),
            "  " + vg(E, A, B, 0.16),
            "  " + vg(A, M, B, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.88, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Hình minh họa Bài V: Tấm tôn 1 m x 40 cm gò thành máng thoát nước chữ U
# ---------------------------------------------------------------------------
HINH_V = r"""\begin{tikzpicture}[scale=0.54, line width=0.75pt]
  \fill[gray!10] (0,0) rectangle (2.4,2.00);
  \draw (0,0) rectangle (2.4,2.00);
  \draw[dashed, line width=0.65pt] (0.56,0) -- (0.56,2.00);
  \draw[dashed, line width=0.65pt] (1.84,0) -- (1.84,2.00);
  \draw[<->, >=stealth, line width=0.5pt] (0,2.24) -- (0.56,2.24)
    node[midway, above, font=\scriptsize] {$x$};
  \draw[<->, >=stealth, line width=0.5pt] (1.84,2.24) -- (2.4,2.24)
    node[midway, above, font=\scriptsize] {$x$};
  \draw[<->, >=stealth, line width=0.5pt] (0,-0.28) -- (2.4,-0.28)
    node[midway, below, font=\scriptsize] {$40\text{ cm}$};
  \draw[<->, >=stealth, line width=0.5pt] (2.68,0) -- (2.68,2.00)
    node[midway, right, font=\scriptsize] {$1\text{ m}$};
  \draw[->, >=stealth, line width=0.8pt] (3.85,1.00) -- (4.50,1.00);
  \begin{scope}[xshift=5.05cm, yshift=0.06cm]
    \fill[gray!16] (0,0) -- (1.30,0) -- (2.55,1.10) -- (1.25,1.10) -- cycle;
    \fill[gray!8] (0,0) -- (0,0.68) -- (1.25,1.78) -- (1.25,1.10) -- cycle;
    \fill[gray!12] (1.30,0) -- (1.30,0.68) -- (2.55,1.78) -- (2.55,1.10) -- cycle;
    \draw (0,0.68) -- (0,0) -- (1.30,0) -- (1.30,0.68);
    \draw (0,0.68) -- (1.25,1.78);
    \draw (1.30,0.68) -- (2.55,1.78);
    \draw (1.30,0) -- (2.55,1.10) -- (2.55,1.78);
    \draw (1.25,1.78) -- (1.25,1.10) -- (2.55,1.10);
    \draw[dashed, line width=0.55pt] (0,0) -- (1.25,1.10);
    \node[left, font=\scriptsize] at (-0.04,0.34) {$x$};
    \node[below, font=\scriptsize] at (0.65,-0.04) {$40-2x$};
    \node[below right, font=\scriptsize] at (1.92,0.50) {$1\text{ m}$};
  \end{scope}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 10
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 10 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Sau khi điều tra mật độ dân số (đơn vị: người/km$^2$) của $37$ tỉnh, thành phố thuộc các vùng "
                "Bắc Trung Bộ và Duyên hải miền Trung, Tây Nguyên, Đông Nam Bộ, Đồng bằng sông Cửu Long "
                "(không kể Thành phố Hồ Chí Minh) ở năm 2021, người ta thu được biểu đồ tần số ghép nhóm dưới đây:"
                + BIEU_DO_I1
                + "\n"
                "a) Tìm tần số ghép nhóm của nhóm $[460; 640)$."
                + BR
                + "b) Tính tần số tương đối ghép nhóm (\\%) của nhóm $[100; 280)$ "
                "\\textit{(làm tròn kết quả đến chữ số thập phân thứ hai)}."
                + BR
                + "2) Một hộp có $25$ thẻ cùng loại (giống nhau về hình dáng, kích thước và khối lượng), mỗi thẻ được ghi "
                "một trong các số $1;\\; 2;\\; 3;\\; \\ldots;\\; 25$; hai thẻ khác nhau thì ghi số khác nhau. "
                "Rút ngẫu nhiên một thẻ trong hộp. Tính xác suất của biến cố $A$: "
                "``Số xuất hiện trên thẻ được rút ra là số có hai chữ số với tổng các chữ số bằng $5$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Từ biểu đồ tần số ghép nhóm, tần số ghép nhóm của nhóm $[460; 640)$ là $6$ (tỉnh, thành phố).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Tổng số tỉnh, thành phố được điều tra là $N = 20 + 5 + 6 + 3 + 3 = 37$. "
                            "Tần số ghép nhóm của nhóm $[100; 280)$ là $20$.",
                            0.25,
                        ),
                        st(
                            "Tần số tương đối ghép nhóm của nhóm $[100; 280)$ là: "
                            "$\\dfrac{20}{37} \\cdot 100\\% \\approx 54{,}05\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Vì các thẻ cùng loại và rút ngẫu nhiên một thẻ nên có $25$ kết quả có thể xảy ra, đồng khả năng.",
                        st(
                            "Các số có hai chữ số không vượt quá $25$ có tổng các chữ số bằng $5$ là $14$ (vì $1 + 4 = 5$) và $23$ (vì $2 + 3 = 5$). "
                            "Suy ra có $2$ kết quả thuận lợi cho biến cố $A$.",
                            0.25,
                        ),
                        st(
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{2}{25} = 0{,}08$. "
                            "Vậy xác suất cần tìm là $\\dfrac{2}{25}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc tần số ghép nhóm từ biểu đồ cột", "NB", 0.5, "THCS Lê Ngọc Hân (2025–2026)"),
                ("I.1b", "Tính tần số tương đối ghép nhóm từ biểu đồ cột", "NB", 0.5, "THCS Lê Ngọc Hân (2025–2026)"),
                ("I.2", "Tính xác suất cổ điển (rút thẻ số hai chữ số)", "NB", 0.5, "THCS Phú La (2024–2025)"),
            ],
            "note": "Câu I.1b: Nếu HS viết $\\approx 54{,}1\\%$ do làm tròn đến chữ số thập phân thứ nhất thì trừ 0,25đ nếu đề đã quy định đến chữ số thập phân thứ hai. Câu I.2: HS viết $0{,}08$ hay $8\\%$ đều cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} - 3}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2} + \\dfrac{3}{\\sqrt{x} + 2} + \\dfrac{9\\sqrt{x} - 10}{4 - x}$ "
                "với $x \\ge 0,\\; x \\neq 4,\\; x \\neq 9$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 64$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2}$."
                + BR
                + "3) Tìm tất cả các giá trị của $x$ để biểu thức $P = B : A$ nhận giá trị nguyên."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 64$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 4,\\; x \\neq 9$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{64} - 2}{\\sqrt{64} - 3} = \\dfrac{8 - 2}{8 - 3} = \\dfrac{6}{5}$. "
                            "Vậy khi $x = 64$ thì $A = \\dfrac{6}{5}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 4,\\; x \\neq 9$, ta có: "
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2} + \\dfrac{3}{\\sqrt{x} + 2} - \\dfrac{9\\sqrt{x} - 10}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} + 2) + 3(\\sqrt{x} - 2) - (9\\sqrt{x} - 10)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{x + 2\\sqrt{x} + 3\\sqrt{x} - 6 - 9\\sqrt{x} + 10}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{x - 4\\sqrt{x} + 4}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{(\\sqrt{x} - 2)^2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 4,\\; x \\neq 9$, ta có: "
                        "$P = B : A = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2} : \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} - 3} "
                        "= \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2} \\cdot \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} - 2} "
                        "= \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 2} = 1 - \\dfrac{5}{\\sqrt{x} + 2}$.",
                        st(
                            "Vì $x \\ge 0$ nên $\\sqrt{x} \\ge 0$, suy ra $\\sqrt{x} + 2 \\ge 2$, suy ra "
                            "$0 < \\dfrac{5}{\\sqrt{x} + 2} \\le \\dfrac{5}{2}$. "
                            "Do đó $1 - \\dfrac{5}{2} \\le 1 - \\dfrac{5}{\\sqrt{x} + 2} < 1$, tức $-\\dfrac{3}{2} \\le P < 1$.",
                            0.25,
                        ),
                        "Vì $P$ nhận giá trị nguyên và $-1{,}5 \\le P < 1$ nên $P \\in \\{-1;\\; 0\\}$.",
                        "-- Với $P = -1$, ta có $1 - \\dfrac{5}{\\sqrt{x} + 2} = -1$, suy ra $\\dfrac{5}{\\sqrt{x} + 2} = 2$, "
                        "suy ra $\\sqrt{x} + 2 = \\dfrac{5}{2}$, suy ra $\\sqrt{x} = \\dfrac{1}{2}$, suy ra $x = \\dfrac{1}{4}$ (thỏa mãn ĐKXĐ).",
                        "-- Với $P = 0$, ta có $\\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 2} = 0$, suy ra $\\sqrt{x} = 3$, "
                        "suy ra $x = 9$ (không thỏa mãn ĐKXĐ $x \\neq 9$, loại).",
                        st(
                            "Vậy $x = \\dfrac{1}{4}$ là giá trị duy nhất cần tìm.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 64$", "NB", 0.25, "THCS Gia Quất – Ngọc Thụy (2025–2026)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Gia Quất – Ngọc Thụy (2025–2026)"),
                ("II.3", "Tìm $x \\in \\mathbb{R}$ để $P = B : A$ nhận giá trị nguyên (kẹp khoảng)", "VD", 0.5, "THCS Gia Quất – Ngọc Thụy (2025–2026)"),
            ],
            "note": "Câu II.3: Nếu HS không loại $x = 9$ (vi phạm ĐKXĐ) trừ 0,25đ. Nếu HS chỉ xét $x \\in \\mathbb{Z}$ (tìm ước của $5$) sẽ sót nghiệm $x = \\frac{1}{4}$ nên không cho điểm phần giải phương trình.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một xe tải dự định đi từ $A$ đến $B$ với vận tốc $50\\text{ km/h}$. Nhưng sau khi đi được $40\\text{ km}$ "
                "thì xe dừng lại $12$ phút. Vì vậy, để đến $B$ đúng thời gian dự định, xe tải phải tăng vận tốc thêm $10\\text{ km/h}$ "
                "trên đoạn đường còn lại. Tính độ dài quãng đường $AB$."
                + BR
                + "2) Trong Hội chợ Tết, bạn Dương đề xuất với bố mẹ cho bán thêm mặt hàng bánh chưng trong gian hàng của gia đình. "
                "Mỗi chiếc bánh chưng có giá mua vào là $40$ nghìn đồng và giá bán ra là $50$ nghìn đồng "
                "\\textit{(coi các chi phí phát sinh khác không đáng kể)}. "
                "Để nhận được từ $500$ nghìn đồng tiền lãi trở lên thì bạn Dương phải bán được ít nhất bao nhiêu chiếc bánh chưng?"
                + BR
                + "3) Cho phương trình $x^2 - (m + 1)x + m = 0$ (1) ($m$ là tham số). "
                "Tìm $m$ để phương trình (1) có hai nghiệm $x_1;\\; x_2$ lần lượt là độ dài bán kính đáy và đường cao "
                "(cùng đơn vị đo) của một hình nón có độ dài đường sinh là $\\sqrt{2}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Đổi $12\\text{ phút} = \\dfrac{1}{5}\\text{ giờ}$. "
                            "Gọi độ dài quãng đường $AB$ là $x$ (km; điều kiện: $x > 40$).",
                            0.25,
                        ),
                        "Thời gian xe tải dự định đi hết quãng đường $AB$ là: $\\dfrac{x}{50}$ (giờ).",
                        st(
                            "Thời gian xe tải đi $40\\text{ km}$ đầu là: $\\dfrac{40}{50} = \\dfrac{4}{5}$ (giờ). "
                            "Vận tốc của xe trên đoạn đường còn lại là: $50 + 10 = 60\\text{ (km/h)}$. "
                            "Thời gian xe đi đoạn đường còn lại là: $\\dfrac{x - 40}{60}$ (giờ).",
                            0.25,
                        ),
                        st(
                            "Vì xe tải đến $B$ đúng thời gian dự định nên ta có phương trình: "
                            "$\\dfrac{4}{5} + \\dfrac{1}{5} + \\dfrac{x - 40}{60} = \\dfrac{x}{50}$.",
                            0.25,
                        ),
                        "$1 + \\dfrac{x - 40}{60} = \\dfrac{x}{50}$",
                        "$\\dfrac{x + 20}{60} = \\dfrac{x}{50}$",
                        "$5(x + 20) = 6x$",
                        st(
                            "$x = 100$ (thỏa mãn điều kiện $x > 40$). "
                            "Vậy độ dài quãng đường $AB$ là $100\\text{ km}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số chiếc bánh chưng bạn Dương bán được là $x$ (chiếc; điều kiện: $x \\in \\mathbb{N}^*$).",
                            0.25,
                        ),
                        st(
                            "Tiền lãi thu được khi bán mỗi chiếc bánh chưng là: $50 - 40 = 10$ (nghìn đồng). "
                            "Tổng số tiền lãi thu được khi bán $x$ chiếc bánh chưng là: $10x$ (nghìn đồng).",
                            0.25,
                        ),
                        st(
                            "Để nhận được từ $500$ nghìn đồng tiền lãi trở lên, ta có bất phương trình: "
                            "$10x \\ge 500$.",
                            0.25,
                        ),
                        st(
                            "Giải bất phương trình ta được $x \\ge 50$. "
                            "Vì $x \\in \\mathbb{N}^*$ nên giá trị nhỏ nhất của $x$ là $50$. "
                            "Vậy bạn Dương phải bán được ít nhất $50$ chiếc bánh chưng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - (m + 1)x + m = 0$ (1) có $\\Delta = [-(m + 1)]^2 - 4 \\cdot 1 \\cdot m = m^2 - 2m + 1 = (m - 1)^2 \\ge 0$ với mọi $m$, "
                        "nên phương trình (1) luôn có hai nghiệm $x_1;\\; x_2$ với mọi $m$.",
                        st(
                            "Theo định lí Viète, ta có: $x_1 + x_2 = m + 1$ và $x_1 x_2 = m$. "
                            "Để $x_1;\\; x_2$ là độ dài bán kính đáy và đường cao của một hình nón thì $x_1 > 0$ và $x_2 > 0$, "
                            "tức $x_1 + x_2 > 0$ và $x_1 x_2 > 0$, suy ra $m + 1 > 0$ và $m > 0$, suy ra $m > 0$.",
                            0.25,
                        ),
                        "Trong hình nón có bán kính đáy $r = x_1$, chiều cao $h = x_2$ và độ dài đường sinh $l = \\sqrt{2}$, "
                        "áp dụng định lí Pythagore ta có: $x_1^2 + x_2^2 = (\\sqrt{2})^2 = 2$.",
                        "Biến đổi: $(x_1 + x_2)^2 - 2x_1 x_2 = 2$, suy ra $(m + 1)^2 - 2m = 2$, suy ra $m^2 + 1 = 2$, suy ra $m^2 = 1$, "
                        "nên $m = 1$ hoặc $m = -1$.",
                        st(
                            "Đối chiếu với điều kiện $m > 0$, ta nhận $m = 1$ (khi đó $x_1 = x_2 = 1 > 0$, thỏa mãn). "
                            "Vậy $m = 1$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán chuyển động có thời gian nghỉ", "TH", 1.0, "THCS Nguyễn Trường Tộ (2024–2025)"),
                ("III.2", "Lập bất phương trình bậc nhất: bài toán lợi nhuận bán hàng", "TH", 1.0, "PGD\\&ĐT Nam Từ Liêm (2024–2025)"),
                ("III.3", "Định lí Viète kết hợp hệ thức hình nón $r^2 + h^2 = l^2$", "VD", 0.5, "THCS Chương Dương (2024–2025)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS giải trực tiếp ra hai nghiệm $x_1 = 1$, $x_2 = m$ rồi xét $m > 0$ và $1^2 + m^2 = 2$ vẫn cho điểm tối đa; quên loại $m = -1$ trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Có hai lọ thủy tinh hình trụ: lọ thứ nhất có bán kính đáy là $7\\text{ cm}$, chiều cao $8\\text{ cm}$ "
                "đựng đầy nước; lọ thứ hai có bán kính đáy là $8\\text{ cm}$, chiều cao $6\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$ và coi độ dày của thành bình, đáy bình không đáng kể)}."
                + BR
                + "a) Tính thể tích nước trong lọ thứ nhất."
                + BR
                + "b) Nếu đổ hết nước từ lọ thứ nhất sang lọ thứ hai thì nước có bị tràn ra ngoài không? Tại sao?"
                + BR
                + "2) Cho đường tròn $(O; R)$ đường kính $AB$. Bán kính $CO$ vuông góc với $AB$, $M$ là điểm bất kì "
                "trên cung nhỏ $AC$ ($M$ khác $A$ và $C$), $MB$ cắt $AC$ tại $H$. Gọi $K$ là hình chiếu của $H$ trên $AB$."
                + BR
                + "a) Chứng minh bốn điểm $C,\\; B,\\; H,\\; K$ cùng thuộc một đường tròn."
                + BR
                + "b) Chứng minh $CA \\cdot CB = 2R^2$ và $CA$ là tia phân giác của $\\widehat{MCK}$."
                + BR
                + "c) Kẻ tia tiếp tuyến $Ax$ của đường tròn $(O; R)$ tại $A$ (tia $Ax$ và điểm $C$ nằm cùng phía đối với đường thẳng $AB$). "
                "Lấy điểm $P$ thuộc tia $Ax$ sao cho $\\dfrac{AP \\cdot MB}{MA} = R$. "
                "Chứng minh $PB$ đi qua trung điểm của đoạn thẳng $HK$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.28",
                "caption": "Minh họa hai lọ thủy tinh hình trụ (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Thể tích nước trong lọ thứ nhất là: "
                            "$V_1 = \\pi R_1^2 h_1 = \\pi \\cdot 7^2 \\cdot 8 = 392\\pi \\approx 392 \\cdot 3{,}14 = 1\\,230{,}88\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích nước trong lọ thứ nhất xấp xỉ $1\\,230{,}88\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Thể tích của lọ thứ hai là: "
                            "$V_2 = \\pi R_2^2 h_2 = \\pi \\cdot 8^2 \\cdot 6 = 384\\pi \\approx 384 \\cdot 3{,}14 = 1\\,205{,}76\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Vì $V_1 > V_2$ (do $392\\pi > 384\\pi$, hay $1\\,230{,}88 > 1\\,205{,}76$) "
                            "nên nếu đổ hết nước từ lọ thứ nhất sang lọ thứ hai thì nước sẽ bị tràn ra ngoài.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì điểm $C$ thuộc đường tròn $(O; R)$ đường kính $AB$ nên $\\widehat{ACB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Do $H \\in AC$ nên $\\widehat{HCB} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì $K$ là hình chiếu của $H$ trên $AB$ nên $HK \\perp AB$ tại $K$, suy ra $\\widehat{HKB} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $J$ là trung điểm của $HB$. Xét $\\triangle HCB$ vuông tại $C$ có $J$ là trung điểm cạnh huyền $HB$ "
                            "nên $JC = JH = JB = \\dfrac{HB}{2}$. "
                            "Tương tự, $\\triangle HKB$ vuông tại $K$ có $J$ là trung điểm cạnh huyền $HB$ nên $JK = JH = JB = \\dfrac{HB}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $JC = JB = JH = JK = \\dfrac{HB}{2}$. "
                            "Vậy bốn điểm $C,\\; B,\\; H,\\; K$ cùng thuộc đường tròn tâm $J$ đường kính $HB$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $CA \\cdot CB = 2R^2$ (0,75đ).}",
                        st(
                            "Vì $CO \\perp AB$ tại $O$ nên $\\widehat{AOC} = \\widehat{BOC} = 90^\\circ$. "
                            "Xét $\\triangle AOC$ vuông tại $O$ có $OA = OC = R$, theo định lí Pythagore ta có: "
                            "$CA^2 = OA^2 + OC^2 = R^2 + R^2 = 2R^2$, suy ra $CA = R\\sqrt{2}$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, xét $\\triangle BOC$ vuông tại $O$ có $OB = OC = R$, theo định lí Pythagore ta có: "
                            "$CB^2 = OB^2 + OC^2 = R^2 + R^2 = 2R^2$, suy ra $CB = R\\sqrt{2}$.",
                            0.25,
                        ),
                        st(
                            "Do đó $CA \\cdot CB = R\\sqrt{2} \\cdot R\\sqrt{2} = 2R^2$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $CA$ là tia phân giác của $\\widehat{MCK}$ (0,75đ).}",
                        st(
                            "Xét đường tròn $(O; R)$ có $\\widehat{MCA} = \\widehat{MBA}$ (hai góc nội tiếp cùng chắn cung nhỏ $MA$), "
                            "tức $\\widehat{MCA} = \\widehat{HBK}$.",
                            0.25,
                        ),
                        st(
                            "Mặt khác, theo câu 2a, bốn điểm $C,\\; H,\\; K,\\; B$ cùng thuộc đường tròn đường kính $HB$ nên "
                            "$\\widehat{HCK} = \\widehat{HBK}$ (hai góc nội tiếp cùng chắn cung nhỏ $HK$), tức $\\widehat{ACK} = \\widehat{HBK}$.",
                            0.25,
                        ),
                        st(
                            "Từ đó suy ra $\\widehat{MCA} = \\widehat{ACK}$ (cùng bằng $\\widehat{HBK}$). "
                            "Vì tia $CA$ nằm giữa hai tia $CM$ và $CK$ nên $CA$ là tia phân giác của $\\widehat{MCK}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Gọi $E$ là giao điểm của tia $BM$ và tia tiếp tuyến $Ax$. "
                        "Vì $Ax$ là tiếp tuyến của $(O; R)$ tại $A$ nên $AE \\perp AB$, suy ra $\\widehat{EAB} = 90^\\circ$. "
                        "Vì $M$ thuộc đường tròn $(O; R)$ đường kính $AB$ nên $\\widehat{AMB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn).",
                        st(
                            "Xét $\\triangle EAB$ và $\\triangle MAB$ có $\\widehat{EAB} = \\widehat{AMB} = 90^\\circ$ và $\\widehat{EBA}$ chung, "
                            "suy ra $\\triangle EAB \\backsim \\triangle MAB$ (g.g). "
                            "Suy ra $\\dfrac{AE}{MA} = \\dfrac{AB}{MB}$, suy ra $\\dfrac{AE \\cdot MB}{MA} = AB = 2R$.",
                            0.25,
                        ),
                        "Theo giả thiết, $\\dfrac{AP \\cdot MB}{MA} = R = \\dfrac{1}{2} \\cdot 2R = \\dfrac{1}{2} \\cdot \\dfrac{AE \\cdot MB}{MA}$, "
                        "suy ra $AP = \\dfrac{1}{2} AE$. Vì $P$ và $E$ cùng thuộc tia $Ax$ nên $P$ là trung điểm của đoạn thẳng $AE$.",
                        st(
                            "Gọi $I$ là giao điểm của $PB$ và $HK$. Vì $HK \\perp AB$ và $AE \\perp AB$ nên $HK /\\!/ AE$. "
                            "Áp dụng hệ quả của định lí Thalès trong $\\triangle BAE$ (với $HK /\\!/ AE$) và trong $\\triangle BAP$ (với $IK /\\!/ AP$), "
                            "ta có $\\dfrac{HK}{AE} = \\dfrac{BK}{BA} = \\dfrac{IK}{AP}$, suy ra $\\dfrac{IK}{HK} = \\dfrac{AP}{AE} = \\dfrac{1}{2}$. "
                            "Do $I$ nằm giữa $H$ và $K$ nên $I$ là trung điểm của $HK$. Vậy $PB$ đi qua trung điểm của đoạn thẳng $HK$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính thể tích nước trong hình trụ (lọ thứ nhất)", "NB", 0.5, "PGD\\&ĐT Bắc Từ Liêm (2024–2025)"),
                ("IV.1b", "So sánh thể tích hai hình trụ (tràn nước)", "TH", 0.5, "PGD\\&ĐT Bắc Từ Liêm (2024–2025)"),
                ("IV.2a", "Chứng minh bốn điểm $C, B, H, K$ cùng thuộc một đường tròn", "TH", 1.0, "THCS Tản Hồng (2025–2026)"),
                ("IV.2b", "Chứng minh $CA \\cdot CB = 2R^2$ và $CA$ là phân giác $\\widehat{MCK}$", "VD", 1.5, "THCS Tản Hồng (2025–2026)"),
                ("IV.2c", "Chứng minh $PB$ đi qua trung điểm $HK$ (đồng dạng \\& Thalès)", "VDC", 0.5, "THCS Tản Hồng (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ở ý b1, HS tính diện tích $\\triangle ABC$ theo hai cách suy ra $CA \\cdot CB = CO \\cdot AB = 2R^2$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)}\n"
                "\\par\\noindent\\begin{minipage}[c]{0.66\\linewidth}\n"
                "Để làm một chiếc máng thoát nước, từ một tấm tôn hình chữ nhật có chiều dài $1\\text{ m}$ và chiều rộng $40\\text{ cm}$, "
                "người thợ đánh dấu hai đường chia song song với chiều dài $1\\text{ m}$ (cách mỗi mép một đoạn $x\\text{ cm}$) "
                "rồi gò vuông góc hai bên lên thành một chiếc máng có dạng hình hộp chữ nhật (không có mặt đáy trên và hai mặt đầu) như hình bên "
                "\\textit{(coi độ dày của tấm tôn không đáng kể)}. "
                "Tìm giá trị của $x$ (đơn vị: cm) để thể tích của chiếc máng là lớn nhất.\n"
                "\\end{minipage}\\hfill\\begin{minipage}[c]{0.32\\linewidth}\\centering\n"
                "\\adjustbox{max width=\\linewidth}{" + HINH_V + "}\n"
                "\\end{minipage}\\vspace{-6pt}"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Đổi $1\\text{ m} = 100\\text{ cm}$. "
                        "Chiều rộng mặt đáy của chiếc máng là $40 - 2x$ (cm) và chiều cao của chiếc máng là $x$ (cm). "
                        "Điều kiện: $x > 0$ và $40 - 2x > 0$, suy ra $0 < x < 20$.",
                        st(
                            "Thể tích của chiếc máng thoát nước dạng hình hộp chữ nhật là: "
                            "$V(x) = 100 \\cdot x \\cdot (40 - 2x) = 200x(20 - x) = -200x^2 + 4\\,000x$ (cm$^3$).",
                            0.25,
                        ),
                        "Biến đổi: $V(x) = -200(x^2 - 20x + 100) + 20\\,000 = 20\\,000 - 200(x - 10)^2$.",
                        "Vì $(x - 10)^2 \\ge 0$ với mọi $x$, nên $-200(x - 10)^2 \\le 0$, suy ra $V(x) \\le 20\\,000\\text{ (cm}^3\\text{)}$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $x - 10 = 0$, tức $x = 10$ (thỏa mãn điều kiện $0 < x < 20$). "
                            "Vậy để thể tích chiếc máng thoát nước lớn nhất (bằng $20\\,000\\text{ cm}^3$) thì $x = 10\\text{ cm}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu thể tích máng nước hình hộp chữ nhật (hằng đẳng thức)", "VDC", 0.5, "THCS Vật Lại (2025–2026)"),
            ],
            "note": "HS có thể dùng bất đẳng thức $ab \\le \\dfrac{(a+b)^2}{4}$ cho $x(20 - x) \\le 100$ vẫn cho điểm tối đa; thiếu điều kiện $0 < x < 20$ hoặc không chỉ ra dấu bằng tại $x = 10$ trừ 0,25đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(10, DATA)
