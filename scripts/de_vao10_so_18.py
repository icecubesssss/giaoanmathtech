#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 18 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_18.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-18/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Hai mẫu lon nước ngọt hình trụ (mẫu cũ & mẫu mới)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.68, line width=0.8pt]
  % --- Lon mẫu cũ (dáng thấp, đáy to): d = 7 cm, h = 7,8 cm ---
  % Vẽ rx=1.05, ry=0.28, cao=1.85, tâm đáy ở (0,0)
  \fill[red!14] (-1.05,0) -- (-1.05,1.85) arc (180:360:1.05cm and 0.28cm) -- (1.05,0) arc (0:-180:1.05cm and 0.28cm);
  \fill[gray!22] (0,1.85) ellipse (1.05cm and 0.28cm);
  \draw[dashed, line width=0.65pt] (1.05,0) arc (0:180:1.05cm and 0.28cm);
  \draw (-1.05,0) arc (180:360:1.05cm and 0.28cm);
  \draw (-1.05,0) -- (-1.05,1.85);
  \draw (1.05,0) -- (1.05,1.85);
  \draw (0,1.85) ellipse (1.05cm and 0.28cm);
  \draw[dashed, line width=0.6pt] (-1.05,1.85) -- (1.05,1.85);
  \fill (0,1.85) circle (1.2pt);
  % Kích thước mẫu cũ
  \draw[<->, >=stealth, line width=0.6pt] (-1.05,2.35) -- (1.05,2.35)
    node[midway, above, font=\scriptsize] {$d = 7\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (-1.05,1.85) -- (-1.05,2.42);
  \draw[densely dotted, line width=0.45pt] (1.05,1.85) -- (1.05,2.42);
  \draw[<->, >=stealth, line width=0.6pt] (-1.45,0) -- (-1.45,1.85)
    node[midway, left, font=\scriptsize] {$7{,}8\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (-1.05,0) -- (-1.52,0);
  \draw[densely dotted, line width=0.45pt] (-1.05,1.85) -- (-1.52,1.85);
  \node[below, font=\scriptsize] at (0,-0.40) {Mẫu cũ};

  % --- Lon mẫu mới (dáng thon dài): r = 2,8 cm, h = 12,5 cm ---
  % Vẽ rx=0.82, ry=0.22, cao=2.95, tâm đáy ở (3.15,0)
  \begin{scope}[xshift=3.15cm]
    \fill[red!18] (-0.82,0) -- (-0.82,2.95) arc (180:360:0.82cm and 0.22cm) -- (0.82,0) arc (0:-180:0.82cm and 0.22cm);
    \fill[gray!22] (0,2.95) ellipse (0.82cm and 0.22cm);
    \draw[dashed, line width=0.65pt] (0.82,0) arc (0:180:0.82cm and 0.22cm);
    \draw (-0.82,0) arc (180:360:0.82cm and 0.22cm);
    \draw (-0.82,0) -- (-0.82,2.95);
    \draw (0.82,0) -- (0.82,2.95);
    \draw (0,2.95) ellipse (0.82cm and 0.22cm);
    \draw[dashed, line width=0.6pt] (0,2.95) -- (0.82,2.95);
    \fill (0,2.95) circle (1.2pt);
    % Kích thước mẫu mới
    \draw[<->, >=stealth, line width=0.6pt] (0,3.42) -- (0.82,3.42)
      node[midway, above, font=\scriptsize] {$r = 2{,}8\text{ cm}$};
    \draw[densely dotted, line width=0.45pt] (0,2.95) -- (0,3.49);
    \draw[densely dotted, line width=0.45pt] (0.82,2.95) -- (0.82,3.49);
    \draw[<->, >=stealth, line width=0.6pt] (1.22,0) -- (1.22,2.95)
      node[midway, right, font=\scriptsize] {$12{,}5\text{ cm}$};
    \draw[densely dotted, line width=0.45pt] (0.82,0) -- (1.29,0);
    \draw[densely dotted, line width=0.45pt] (0.82,2.95) -- (1.29,2.95);
    \node[below, font=\scriptsize] at (0,-0.40) {Mẫu mới};
  \end{scope}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (R=3.0, h=1.8, D=80°)
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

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

    R = 3.0
    h = 1.8
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    H = (h, 0.0)
    I = (R * R / h, 0.0)

    deg = 80.0
    D = (R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg)))
    C = intersect(A, D, (h, 0.0), (h, 5.0))
    M = intersect(B, D, (h, 0.0), (h, 5.0))
    K = (h, (R * R - D[0] * h) / D[1])
    v = sub(M, A)
    t = -2.0 * dot(A, v) / dot(v, v)
    E = (A[0] + t * v[0], A[1] + t * v[1])
    Q = intersect(O, K, D, E)

    # Tự kiểm chứng 100% tính chất hình học trước khi sinh TikZ
    assert abs((E[0] - B[0]) * (C[1] - B[1]) - (E[1] - B[1]) * (C[0] - B[0])) < 1e-9
    assert abs(dist(K, D) - dist(K, E)) < 1e-9
    assert abs(dist(K, C) - dist(K, M)) < 1e-9
    assert abs(dot(sub(D, O), sub(K, D))) < 1e-9
    assert abs(dot(sub(E, O), sub(K, E))) < 1e-9
    assert abs(dot(sub(K, O), sub(E, D))) < 1e-9
    assert abs((E[0] - D[0]) * (I[1] - D[1]) - (E[1] - D[1]) * (I[0] - D[0])) < 1e-9
    assert abs(dist(O, H) * dist(O, I) - R * R) < 1e-9

    pts = {
        "O": (O[0], O[1], "below"),
        "A": (A[0], A[1], "below left"),
        "B": (B[0], B[1], "below"),
        "H": (H[0], H[1], "below left"),
        "I": (I[0], I[1], "below right"),
        "D": (D[0], D[1], "above left"),
        "E": (E[0], E[1], "above right"),
        "C": (C[0], C[1], "above right"),
        "M": (M[0], M[1], "below left"),
        "K": (K[0], K[1], "above left"),
        "Q": (Q[0], Q[1], "below"),
    }
    segs = [
        ("A", "I"),
        ("A", "C"),
        ("B", "C"),
        ("B", "D"),
        ("A", "E"),
        ("H", "C"),
        ("D", "K"),
        ("D", "I"),
    ]
    dashed = [
        ("O", "D"),
        ("O", "K"),
        ("K", "E"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] ({R:.3f},0) arc (0:180:{R:.3f});",
            f"  \\draw[line width=0.75pt] ({h:.3f},-0.35)--({h:.3f},4.45) node[above] {{$d$}};",
            "  " + vg(A, H, C, 0.16),
            "  " + vg(A, D, B, 0.16),
            "  " + vg(A, E, B, 0.15),
            "  " + vg(O, D, K, 0.15),
            "  " + vg(K, Q, D, 0.14),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.85, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 18
# ---------------------------------------------------------------------------
BANG_SO_LIEU_I1 = (
    "\\par\\begin{center}\\footnotesize\\setlength{\\tabcolsep}{3pt}\n"
    "\\begin{tabular}{|*{20}{c|}}\n\\hline\n"
    "$9$ & $12$ & $59$ & $47$ & $53$ & $5$ & $14$ & $32$ & $35$ & $40$ & $35$ & $10$ & $10$ & $4$ & $8$ & $20$ & $28$ & $23$ & $42$ & $44$ \\\\ \\hline\n"
    "$33$ & $39$ & $18$ & $20$ & $16$ & $25$ & $29$ & $27$ & $18$ & $17$ & $20$ & $23$ & $27$ & $29$ & $31$ & $41$ & $40$ & $40$ & $55$ & $50$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_KHUNG_I1 = (
    "\\par\\begin{center}\\footnotesize\n"
    "\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian (phút)} & $[0; 15)$ & $[15; 30)$ & $[30; 45)$ & $[45; 60)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & ? & ? & ? & ? \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_DA_I1A = (
    "\\par\\begin{center}\\footnotesize\n"
    "\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian (phút)} & $[0; 15)$ & $[15; 30)$ & $[30; 45)$ & $[45; 60)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $8$ & $15$ & $12$ & $5$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_DA_I1B = (
    "\\par\\begin{center}\\footnotesize\n"
    "\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian (phút)} & $[0; 15)$ & $[15; 30)$ & $[30; 45)$ & $[45; 60)$ \\\\ \\hline\n"
    "\\textbf{Tần số tương đối (\\%)} & $20\\%$ & $37{,}5\\%$ & $30\\%$ & $12{,}5\\%$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 18 (Chặng 3 — Thực chiến \\& chống mất điểm oan) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Thống kê thời gian đi từ nhà đến trường (đơn vị: phút) của $40$ học sinh trong một lớp, ta thu được mẫu số liệu sau:"
                + BANG_SO_LIEU_I1
                + "\n"
                "a) Hoàn thiện bảng tần số ghép nhóm sau:"
                + BANG_KHUNG_I1
                + "\n"
                "b) Lập bảng tần số tương đối ghép nhóm (tính theo \\%) cho bảng tần số ghép nhóm thu được ở câu a."
                + BR
                + "2) Một cỗ máy gieo một xúc xắc cân đối, đồng chất $30$ lần liên tiếp, thấy có $5$ lần xuất hiện mặt $4$ chấm."
                + BR
                + "a) Tính xác suất thực nghiệm của biến cố $A$: ``Mặt xuất hiện của xúc xắc là mặt $4$ chấm''."
                + BR
                + "b) Giả sử cỗ máy gieo xúc xắc đó $12\\,000$ lần liên tiếp. Hãy dự đoán số lần xuất hiện mặt $4$ chấm."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        "Đếm số học sinh thuộc mỗi nhóm (lưu ý biên nửa khoảng $[a; b)$ lấy giá trị $x$ thỏa mãn $a \\le x < b$):",
                        "-- Nhóm $[0; 15)$ gồm các giá trị: $9;\\; 12;\\; 5;\\; 14;\\; 10;\\; 10;\\; 4;\\; 8$ (có $8$ giá trị).",
                        "-- Nhóm $[15; 30)$ gồm các giá trị: $20;\\; 28;\\; 23;\\; 18;\\; 20;\\; 16;\\; 25;\\; 29;\\; 27;\\; 18;\\; 17;\\; 20;\\; 23;\\; 27;\\; 29$ (có $15$ giá trị).",
                        "-- Nhóm $[30; 45)$ gồm các giá trị: $32;\\; 35;\\; 40;\\; 35;\\; 42;\\; 44;\\; 33;\\; 39;\\; 31;\\; 41;\\; 40;\\; 40$ (có $12$ giá trị).",
                        "-- Nhóm $[45; 60)$ gồm các giá trị: $59;\\; 47;\\; 53;\\; 55;\\; 50$ (có $5$ giá trị). Kiểm tra: $8 + 15 + 12 + 5 = 40$.",
                        st("Bảng tần số ghép nhóm hoàn thiện là:" + BANG_DA_I1A, 0.5),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Cỡ mẫu là $N = 40$. Tần số tương đối của các nhóm lần lượt là: "
                            "$f_1 = \\dfrac{8}{40} \\cdot 100\\% = 20\\%$; "
                            "$f_2 = \\dfrac{15}{40} \\cdot 100\\% = 37{,}5\\%$; "
                            "$f_3 = \\dfrac{12}{40} \\cdot 100\\% = 30\\%$; "
                            "$f_4 = \\dfrac{5}{40} \\cdot 100\\% = 12{,}5\\%$.",
                            0.25,
                        ),
                        st("Ta có bảng tần số tương đối ghép nhóm:" + BANG_DA_I1B, 0.25),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "\\textbf{a) (0,25đ)} Xác suất thực nghiệm của biến cố $A$ là: "
                            "$P_{\\text{tn}}(A) = \\dfrac{5}{30} = \\dfrac{1}{6}$.",
                            0.25,
                        ),
                        st(
                            "\\textbf{b) (0,25đ)} Khi gieo xúc xắc $12\\,000$ lần liên tiếp, số lần xuất hiện mặt $4$ chấm được dự đoán khoảng: "
                            "$12\\,000 \\cdot \\dfrac{1}{6} = 2\\,000$ (lần). "
                            "Vậy dự đoán có khoảng $2\\,000$ lần xuất hiện mặt $4$ chấm.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Hoàn thiện bảng tần số ghép nhóm từ $40$ số liệu thô", "NB", 0.5, "THCS Tiến Thịnh (2025–2026)"),
                ("I.1b", "Lập bảng tần số tương đối ghép nhóm (\\%)", "NB", 0.5, "THCS Tiến Thịnh (2025–2026)"),
                ("I.2a", "Tính xác suất thực nghiệm của biến cố $A$", "NB", 0.25, "THCS Nhật Tân (2024–2025)"),
                ("I.2b", "Dự đoán số lần xuất hiện khi lặp lại $12\\,000$ phép thử", "TH", 0.25, "THCS Nhật Tân (2024–2025)"),
            ],
            "note": "Câu I.1a: Mỗi tần số sai trừ 0,25đ (sai từ 2 nhóm trở lên không cho điểm bảng I.1a). Câu I.2b: HS dùng xác suất lí thuyết $1/6$ của xúc xắc cân đối, đồng chất vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x}}{2 - \\sqrt{x}}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} + \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2} - \\dfrac{2 + 5\\sqrt{x}}{x - 4}$ "
                "với $x > 0$ và $x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$."
                + BR
                + "2) Chứng minh $B = \\dfrac{2\\sqrt{x}}{\\sqrt{x} + 2}$."
                + BR
                + "3) Xét biểu thức $P = B : A$. Tìm tất cả các giá trị nguyên của $x$ để biểu thức $P$ nhận giá trị nguyên."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x > 0,\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{9}}{2 - \\sqrt{9}} = \\dfrac{3}{2 - 3} = -3$. "
                            "Vậy khi $x = 9$ thì $A = -3$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x > 0,\\; x \\neq 4$, ta có: "
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} + \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2} - \\dfrac{2 + 5\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 2) + (\\sqrt{x} + 1)(\\sqrt{x} + 2) - (2 + 5\\sqrt{x})}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{(x - 2\\sqrt{x}) + (x + 3\\sqrt{x} + 2) - 2 - 5\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{2x - 4\\sqrt{x}}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{2\\sqrt{x}(\\sqrt{x} - 2)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{2\\sqrt{x}}{\\sqrt{x} + 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Với $x > 0,\\; x \\neq 4$, ta có: "
                            "$P = B : A = \\dfrac{2\\sqrt{x}}{\\sqrt{x} + 2} : \\dfrac{\\sqrt{x}}{2 - \\sqrt{x}} "
                            "= \\dfrac{2(2 - \\sqrt{x})}{\\sqrt{x} + 2} = \\dfrac{-2(\\sqrt{x} + 2) + 8}{\\sqrt{x} + 2} = -2 + \\dfrac{8}{\\sqrt{x} + 2}$.",
                            0.25,
                        ),
                        "Vì $x \\in \\mathbb{Z}$ và $x > 0$ nên nếu $x$ không là số chính phương thì $\\sqrt{x}$ là số vô tỉ, dẫn đến $\\dfrac{8}{\\sqrt{x} + 2}$ là số vô tỉ (không thỏa mãn $P \\in \\mathbb{Z}$). "
                        "Do đó $\\sqrt{x}$ phải là số nguyên dương, suy ra $\\sqrt{x} + 2$ là số nguyên lớn hơn $2$.",
                        "Để $P \\in \\mathbb{Z}$ thì $\\dfrac{8}{\\sqrt{x} + 2} \\in \\mathbb{Z}$, nên $\\sqrt{x} + 2 \\in \\text{Ư}(8)$ và $\\sqrt{x} + 2 > 2$, suy ra $\\sqrt{x} + 2 \\in \\{4;\\; 8\\}$.",
                        "-- Với $\\sqrt{x} + 2 = 4$, suy ra $\\sqrt{x} = 2$, suy ra $x = 4$ (không thỏa mãn ĐKXĐ $x \\neq 4$, loại).",
                        st(
                            "-- Với $\\sqrt{x} + 2 = 8$, suy ra $\\sqrt{x} = 6$, suy ra $x = 36$ (thỏa mãn ĐKXĐ $x > 0,\\; x \\neq 4$ và $x \\in \\mathbb{Z}$). "
                            "Vậy $x = 36$ là giá trị nguyên duy nhất cần tìm.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "PGD\\&ĐT Sơn Tây (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "PGD\\&ĐT Sơn Tây (2024–2025)"),
                ("II.3", "Tìm $x \\in \\mathbb{Z}$ để $P = B : A$ nguyên (bẫy loại $x = 4$)", "VD", 0.5, "PGD\\&ĐT Sơn Tây (2024–2025)"),
            ],
            "note": "Câu II.3: HS không loại nghiệm $x = 4$ (vi phạm ĐKXĐ) trừ 0,25đ. Nếu HS chỉ ghi $\\sqrt{x} + 2 \\in \\text{Ư}(8)$ mà không lập luận $\\sqrt{x} \\in \\mathbb{Z}$ vẫn châm chước nếu ra đúng $x = 36$.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một người đi xe máy từ địa điểm $A$ đến địa điểm $B$ cách nhau $90\\text{ km}$ với vận tốc dự định không đổi. "
                "Sau khi đi được một phần ba quãng đường, xe bị hỏng nên người đó phải dừng lại sửa xe mất $30$ phút. "
                "Để đến $B$ đúng thời gian dự định, người đó đã phải tăng vận tốc thêm $10\\text{ km/h}$ trên quãng đường còn lại. "
                "Tính vận tốc dự định của người đi xe máy đó."
                + BR
                + "2) Hai người thợ cùng làm một công việc trong $4$ giờ $30$ phút thì xong. "
                "Nếu người thứ nhất làm một mình trong $3$ giờ và người thứ hai làm một mình trong $2$ giờ thì cả hai làm được $50\\%$ công việc. "
                "Hỏi nếu làm một mình (với năng suất không đổi) thì mỗi người làm xong công việc đó trong bao lâu?"
                + BR
                + "3) Cho phương trình $x^2 - 4x + 2m + 1 = 0$ ($m$ là tham số). "
                "Tìm các giá trị của $m$ để phương trình đã cho có hai nghiệm phân biệt $x_1,\\; x_2$ thỏa mãn $x_1^2 + (x_1 + x_2)x_2 = 4m^2 + 3$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi vận tốc dự định của người đi xe máy là $x$ (\\text{km/h}; điều kiện: $x > 0$). "
                            "Đổi $30\\text{ phút} = \\dfrac{1}{2}\\text{ giờ}$.",
                            0.25,
                        ),
                        "Thời gian đi hết quãng đường $AB$ theo dự định là: $\\dfrac{90}{x}$ (giờ).",
                        "Quãng đường đã đi trước khi xe hỏng là $\\dfrac{1}{3} \\cdot 90 = 30\\text{ (km)}$, đi hết thời gian $\\dfrac{30}{x}$ (giờ).",
                        st(
                            "Quãng đường còn lại là $90 - 30 = 60\\text{ (km)}$, đi với vận tốc $x + 10$ (\\text{km/h}), hết thời gian $\\dfrac{60}{x + 10}$ (giờ).",
                            0.25,
                        ),
                        st(
                            "Vì người đó đến $B$ đúng thời gian dự định nên ta có phương trình: "
                            "$\\dfrac{30}{x} + \\dfrac{1}{2} + \\dfrac{60}{x + 10} = \\dfrac{90}{x}$.",
                            0.25,
                        ),
                        "$\\dfrac{60}{x} - \\dfrac{60}{x + 10} = \\dfrac{1}{2}$, suy ra $\\dfrac{600}{x(x + 10)} = \\dfrac{1}{2}$",
                        "$x^2 + 10x - 1200 = 0$, suy ra $(x - 30)(x + 40) = 0$",
                        st(
                            "Suy ra $x = 30$ (thỏa mãn $x > 0$) hoặc $x = -40$ (loại). "
                            "Vậy vận tốc dự định của người đi xe máy là $30\\text{ km/h}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Đổi $4\\text{ giờ } 30\\text{ phút} = \\dfrac{9}{2}\\text{ giờ}$ và $50\\% = \\dfrac{1}{2}$. "
                            "Gọi thời gian người thứ nhất và người thứ hai làm một mình xong công việc lần lượt là $x$ (giờ) và $y$ (giờ), "
                            "với điều kiện $x > \\dfrac{9}{2},\\; y > \\dfrac{9}{2}$.",
                            0.25,
                        ),
                        "Trong $1$ giờ, người thứ nhất làm được $\\dfrac{1}{x}$ công việc, người thứ hai làm được $\\dfrac{1}{y}$ công việc.",
                        "Vì hai người cùng làm trong $\\dfrac{9}{2}$ giờ thì xong công việc nên trong $1$ giờ cả hai làm được $\\dfrac{2}{9}$ công việc, ta có phương trình: "
                        "$\\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{2}{9}$ (1).",
                        st(
                            "Vì người thứ nhất làm $3$ giờ và người thứ hai làm $2$ giờ thì được $\\dfrac{1}{2}$ công việc nên ta có phương trình: "
                            "$\\dfrac{3}{x} + \\dfrac{2}{y} = \\dfrac{1}{2}$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2), đặt $u = \\dfrac{1}{x},\\; v = \\dfrac{1}{y}$ ($u, v > 0$), ta có hệ phương trình: "
                            "$\\begin{cases} u + v = \\dfrac{2}{9} \\\\[3pt] 3u + 2v = \\dfrac{1}{2} \\end{cases}$.",
                            0.25,
                        ),
                        "Nhân hai vế phương trình thứ nhất với $2$ rồi trừ vế theo vế với phương trình thứ hai: "
                        "$u = \\dfrac{1}{2} - \\dfrac{4}{9} = \\dfrac{1}{18}$, suy ra $v = \\dfrac{2}{9} - \\dfrac{1}{18} = \\dfrac{3}{18} = \\dfrac{1}{6}$.",
                        st(
                            "Suy ra $x = 18$ và $y = 6$ (đều thỏa mãn điều kiện). "
                            "Vậy nếu làm một mình thì người thứ nhất làm xong công việc trong $18$ giờ và người thứ hai làm xong trong $6$ giờ.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - 4x + 2m + 1 = 0$ có $\\Delta' = (-2)^2 - 1 \\cdot (2m + 1) = 3 - 2m$.",
                        st(
                            "Để phương trình có hai nghiệm phân biệt $x_1,\\; x_2$ thì $\\Delta' > 0$, suy ra $3 - 2m > 0$, suy ra $m < \\dfrac{3}{2}$ (*). "
                            "Khi đó theo định lí Viète, ta có $x_1 + x_2 = 4$ và $x_1 x_2 = 2m + 1$.",
                            0.25,
                        ),
                        "Biến đổi hệ thức đề bài: $x_1^2 + (x_1 + x_2)x_2 = 4m^2 + 3$, hay $x_1^2 + x_1 x_2 + x_2^2 = 4m^2 + 3$, "
                        "tức $(x_1 + x_2)^2 - x_1 x_2 = 4m^2 + 3$.",
                        "Thay $x_1 + x_2 = 4$ và $x_1 x_2 = 2m + 1$ vào, ta được: $4^2 - (2m + 1) = 4m^2 + 3$, "
                        "suy ra $4m^2 + 2m - 12 = 0$, hay $2m^2 + m - 6 = 0$, suy ra $(m + 2)(2m - 3) = 0$.",
                        st(
                            "Suy ra $m = -2$ (thỏa mãn (*)) hoặc $m = \\dfrac{3}{2}$ (không thỏa mãn (*) vì khi đó $\\Delta' = 0$, phương trình có nghiệm kép, loại). "
                            "Vậy $m = -2$ là giá trị cần tìm.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán chuyển động có nghỉ sửa xe", "TH", 1.0, "THCS Kim Giang (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán làm chung -- làm riêng", "TH", 1.0, "THCS Nguyễn Trực (2025–2026)"),
                ("III.3", "Định lí Viète: tìm $m$ thỏa hệ thức (bẫy loại biên $m = 3/2$)", "VD", 0.5, "THCS Cầu Giấy L3 (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS không loại $m = 3/2$ (quên điều kiện $\\Delta' > 0$) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Để đựng nước ngọt có gas, nhà sản xuất thiết kế chiếc lon hình trụ tròn (mẫu cũ, dáng thấp, đáy to) bằng nhôm "
                "có chiều cao $h_1 = 7{,}8\\text{ cm}$ và đường kính đáy $d_1 = 7\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày vỏ lon và các mép gấp không đáng kể; kết quả làm tròn đến hàng phần trăm)}."
                + BR
                + "a) Tính diện tích nhôm để làm một vỏ lon nước theo mẫu cũ."
                + BR
                + "b) Để cải tiến mẫu mã, nhà thiết kế làm theo mẫu mới có dạng hình trụ dáng thon dài với chiều cao $h_2 = 12{,}5\\text{ cm}$ "
                "và bán kính đáy $r_2 = 2{,}8\\text{ cm}$. Hỏi kiểu dáng nào sử dụng nhiều nguyên liệu hơn?"
                + BR
                + "2) Cho nửa đường tròn $(O)$ đường kính $AB = 2R$. Đường thẳng $d$ cố định vuông góc với bán kính $OB$ tại điểm $H$ cố định ($H$ khác $O$ và $B$). "
                "Trên nửa đường tròn $(O)$ lấy điểm $D$ thay đổi ($D$ khác $A,\\; B$ và $D$ không nằm trên đường thẳng $d$). "
                "Tia $AD$ cắt đường thẳng $d$ tại $C$, tia $BD$ cắt đường thẳng $d$ tại $M$. Tiếp tuyến tại $D$ của nửa đường tròn $(O)$ cắt đường thẳng $d$ tại $K$."
                + BR
                + "a) Chứng minh bốn điểm $A,\\; D,\\; M,\\; H$ cùng thuộc một đường tròn."
                + BR
                + "b) Đường thẳng $AM$ cắt nửa đường tròn $(O)$ tại điểm thứ hai $E$ ($E$ khác $A$). Chứng minh $B,\\; E,\\; C$ thẳng hàng và $KD = KE$."
                + BR
                + "c) Chứng minh đường thẳng $DE$ luôn đi qua một điểm cố định khi $D$ thay đổi trên nửa đường tròn $(O)$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.27",
                "caption": "Minh họa hai mẫu lon nước ngọt (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính đáy của chiếc lon mẫu cũ là: $r_1 = \\dfrac{d_1}{2} = \\dfrac{7}{2} = 3{,}5\\text{ (cm)}$.",
                        st(
                            "Diện tích nhôm để làm một vỏ lon mẫu cũ (diện tích toàn phần hình trụ) là: "
                            "$S_1 = 2\\pi r_1 h_1 + 2\\pi r_1^2 = 2\\pi r_1(h_1 + r_1) = 2\\pi \\cdot 3{,}5 \\cdot (7{,}8 + 3{,}5) = 79{,}1\\pi \\approx 79{,}1 \\cdot 3{,}14 = 248{,}374 \\approx 248{,}37\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích nhôm cần dùng xấp xỉ $248{,}37\\text{ cm}^2$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Diện tích nhôm để làm một vỏ lon mẫu mới là: "
                            "$S_2 = 2\\pi r_2(h_2 + r_2) = 2\\pi \\cdot 2{,}8 \\cdot (12{,}5 + 2{,}8) = 85{,}68\\pi \\approx 85{,}68 \\cdot 3{,}14 = 269{,}0352 \\approx 269{,}04\\text{ (cm}^2\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Vì $85{,}68\\pi > 79{,}1\\pi$ (hay $269{,}04 > 248{,}37$) nên $S_2 > S_1$. "
                            "Vậy lon mẫu mới (dáng thon dài) sử dụng nhiều nguyên liệu hơn mẫu cũ.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì điểm $D$ thuộc nửa đường tròn $(O)$ đường kính $AB$ ($D \\neq A,\\; B$) nên $\\widehat{ADB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Vì $M$ thuộc tia $BD$ nên $AD \\perp DM$, suy ra $\\widehat{ADM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì đường thẳng $d \\perp OB$ tại $H$ và $M \\in d$ nên $MH \\perp AB$ tại $H$, suy ra $\\widehat{AHM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $J$ là trung điểm của đoạn thẳng $AM$. Xét $\\triangle ADM$ vuông tại $D$ có trung tuyến $DJ$ ứng với cạnh huyền $AM$ nên $JD = JA = JM = \\dfrac{AM}{2}$. "
                            "Tương tự, $\\triangle AHM$ vuông tại $H$ có trung tuyến $HJ$ ứng với cạnh huyền $AM$ nên $JH = JA = JM = \\dfrac{AM}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $JA = JD = JM = JH = \\dfrac{AM}{2}$. "
                            "Vậy bốn điểm $A,\\; D,\\; M,\\; H$ cùng thuộc đường tròn tâm $J$ đường kính $AM$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $B,\\; E,\\; C$ thẳng hàng (0,75đ).}",
                        st(
                            "Vì $\\widehat{ADB} = 90^\\circ$ và $A,\\; D,\\; C$ thẳng hàng nên $BD \\perp AC$ tại $D$. "
                            "Lại có $CH \\perp AB$ tại $H$ (do $C \\in d$ và $d \\perp OB$ tại $H$).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle ABC$ có hai đường cao $BD$ và $CH$ cắt nhau tại $M$, suy ra $M$ là trực tâm của $\\triangle ABC$, do đó $AM \\perp BC$ (1).",
                            0.25,
                        ),
                        st(
                            "Mặt khác, vì $E$ thuộc nửa đường tròn $(O)$ đường kính $AB$ ($E \\neq A,\\; B$) nên $\\widehat{AEB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), "
                            "suy ra $AE \\perp BE$, hay $AM \\perp BE$ (2) (vì $A,\\; M,\\; E$ thẳng hàng). "
                            "Từ (1) và (2), qua $B$ có hai đường thẳng $BC$ và $BE$ cùng vuông góc với $AM$, nên $B,\\; E,\\; C$ thẳng hàng.",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $KD = KE$ (0,75đ).}",
                        st(
                            "Xét $\\triangle OAD$ cân tại $O$ ($OA = OD = R$) nên $\\widehat{OAD} = \\widehat{ODA}$. "
                            "Trong $\\triangle AHC$ vuông tại $H$ có $\\widehat{OAD} + \\widehat{KCD} = 90^\\circ$, suy ra $\\widehat{ODA} + \\widehat{KCD} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì $KD$ là tiếp tuyến của $(O)$ tại $D$ nên $OD \\perp KD$, suy ra $\\widehat{ODK} = 90^\\circ$, do đó $\\widehat{ODA} + \\widehat{KDC} = 90^\\circ$. "
                            "Từ hai đẳng thức trên suy ra $\\widehat{KDC} = \\widehat{KCD}$, nên $\\triangle KDC$ cân tại $K$, suy ra $KD = KC$. "
                            "Lại có $\\triangle CDM$ vuông tại $D$ nên $\\widehat{KDC} + \\widehat{KDM} = 90^\\circ$ và $\\widehat{KCD} + \\widehat{KMD} = 90^\\circ$, "
                            "suy ra $\\widehat{KDM} = \\widehat{KMD}$, nên $\\triangle KDM$ cân tại $K$, suy ra $KD = KM$. Do đó $KC = KM = KD$, tức $K$ là trung điểm của $CM$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle CEM$ vuông tại $E$ (do $AE \\perp BC$ tại $E$) có $EK$ là đường trung tuyến ứng với cạnh huyền $CM$, "
                            "nên $KE = \\dfrac{CM}{2} = KC = KD$. Vậy $KD = KE$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Gọi $I$ là giao điểm của đường thẳng $DE$ với đường thẳng $AB$, và $Q$ là giao điểm của $OK$ với $DE$.",
                        st(
                            "Vì $KD = KE$ (câu 2b) và $OD = OE = R$ nên $OK$ là đường trung trực của đoạn thẳng $DE$, suy ra $OK \\perp DE$ tại $Q$ (tức $\\widehat{OQD} = \\widehat{OQI} = 90^\\circ$). "
                            "Xét $\\triangle OQD$ và $\\triangle ODK$ có $\\widehat{DOK}$ chung và $\\widehat{OQD} = \\widehat{ODK} = 90^\\circ$, "
                            "nên $\\triangle OQD \\backsim \\triangle ODK$ (g.g), suy ra $\\dfrac{OQ}{OD} = \\dfrac{OD}{OK}$, hay $OQ \\cdot OK = OD^2 = R^2$ (3).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle OQI$ và $\\triangle OHK$ có $\\widehat{IOK}$ chung và $\\widehat{OQI} = \\widehat{OHK} = 90^\\circ$, "
                            "nên $\\triangle OQI \\backsim \\triangle OHK$ (g.g), suy ra $\\dfrac{OQ}{OH} = \\dfrac{OI}{OK}$, hay $OH \\cdot OI = OQ \\cdot OK$ (4). "
                            "Từ (3) và (4) suy ra $OH \\cdot OI = R^2$, do đó $OI = \\dfrac{R^2}{OH}$ không đổi. "
                            "Vì $O,\\; B,\\; H$ cố định và $I$ nằm trên tia $OB$ nên $I$ là điểm cố định. "
                            "Vậy đường thẳng $DE$ luôn đi qua điểm cố định $I$ khi $D$ thay đổi trên nửa đường tròn $(O)$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Diện tích toàn phần hình trụ (đổi đường kính sang bán kính)", "NB", 0.5, "THCS Gia Quất Ngọc Thụy (2025–2026)"),
                ("IV.1b", "So sánh diện tích nhôm hai mẫu lon hình trụ", "TH", 0.5, "THCS Gia Quất Ngọc Thụy (2025–2026)"),
                ("IV.2a", "Chứng minh bốn điểm $A,\\; D,\\; M,\\; H$ cùng thuộc một đường tròn", "TH", 1.0, "THCS Thị trấn Sóc Sơn L4 (2024–2025)"),
                ("IV.2b", "Chứng minh $B,\\; E,\\; C$ thẳng hàng (trực tâm) và $KD = KE$", "VD", 1.5, "THCS Thị trấn Sóc Sơn L4 (2024–2025)"),
                ("IV.2c", "Chứng minh $DE$ luôn đi qua điểm cố định $I$ ($OH \\cdot OI = R^2$)", "VDC", 0.5, "THCS Thị trấn Sóc Sơn L4 (2024–2025)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Câu IV.2c: HS bắt buộc chứng minh $\\triangle OQD \\backsim \\triangle ODK$ trước khi suy ra $OQ \\cdot OK = R^2$ (không dùng hệ thức lượng trực tiếp).",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một nhóm học sinh trong câu lạc bộ khoa học muốn thiết kế một bồn chứa nước mưa bằng inox để sử dụng trong trường học. "
                "Bồn có dạng hình hộp chữ nhật, không có nắp, có đáy là hình vuông và có thể tích bằng $18\\text{ m}^3$. Biết rằng trên thị trường: "
                "giá inox làm phần đáy bồn là $120\\,000\\text{ đồng/m}^2$ và giá inox làm các mặt xung quanh bồn là $90\\,000\\text{ đồng/m}^2$ "
                "\\textit{(coi độ dày tấm inox và phần mép hàn không đáng kể)}. "
                "Hỏi nhóm học sinh nên chọn độ dài cạnh đáy bồn bằng bao nhiêu (tính bằng mét) để tổng chi phí làm bồn là nhỏ nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi độ dài cạnh đáy hình vuông của bồn là $x$ (m) và chiều cao của bồn là $h$ (m), với điều kiện $x > 0,\\; h > 0$.",
                        "Vì thể tích của bồn là $18\\text{ m}^3$ nên $V = x^2 h = 18$, suy ra $h = \\dfrac{18}{x^2}$ (m).",
                        st(
                            "Diện tích phần đáy bồn là $S_{\\text{đáy}} = x^2\\text{ (m}^2\\text{)}$ và diện tích xung quanh bồn là "
                            "$S_{\\text{xq}} = 4xh = 4x \\cdot \\dfrac{18}{x^2} = \\dfrac{72}{x}\\text{ (m}^2\\text{)}$. "
                            "Tổng chi phí làm bồn (tính theo nghìn đồng) là: "
                            "$T(x) = 120x^2 + 90 \\cdot \\dfrac{72}{x} = 120x^2 + \\dfrac{6\\,480}{x}$.",
                            0.25,
                        ),
                        "Xét hiệu $T(x) - 3\\,240 = 120x^2 + \\dfrac{6\\,480}{x} - 3\\,240 = \\dfrac{120(x^3 - 27x + 54)}{x}$.",
                        "Phân tích tử thức thành nhân tử: $x^3 - 27x + 54 = (x^3 - 3x^2) + (3x^2 - 9x) - (18x - 54) = (x - 3)(x^2 + 3x - 18) = (x - 3)^2(x + 6)$.",
                        "Do đó $T(x) - 3\\,240 = \\dfrac{120(x - 3)^2(x + 6)}{x}$. "
                        "Vì $x > 0$ nên $x + 6 > 0$ và $(x - 3)^2 \\ge 0$, suy ra $T(x) - 3\\,240 \\ge 0$, hay $T(x) \\ge 3\\,240$ (nghìn đồng) $= 3\\,240\\,000$ (đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $(x - 3)^2 = 0$, tức $x = 3$ (thỏa mãn $x > 0$; khi đó chiều cao bồn là $h = \\dfrac{18}{3^2} = 2\\text{ m}$). "
                            "Vậy nhóm học sinh nên chọn cạnh đáy bồn bằng $3\\text{ m}$ (đáy hình vuông cạnh $3\\text{ m}$) để tổng chi phí làm bồn nhỏ nhất là $3\\,240\\,000$ đồng.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu chi phí bồn nước hình hộp chữ nhật không nắp ($V = 18\\text{ m}^3$)", "VDC", 0.5, "THPT Sóc Sơn (2024–2025)"),
            ],
            "note": "HS tách $120x^2 + \\dfrac{3\\,240}{x} + \\dfrac{3\\,240}{x}$ và chứng minh BĐT Cauchy 3 số (hoặc xét hiệu phân tích thành nhân tử $(x-3)^2(x+6)$) đều cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(18, DATA)
