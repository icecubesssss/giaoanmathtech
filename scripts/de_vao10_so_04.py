#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 04 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_04.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-04/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ tần số ghép nhóm Bài I.1 (Cụm THCS Quận Ba Đình, 2024–2025)
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\vspace{-6pt}\\begin{center}\n"
    "\\begin{tikzpicture}[xscale=0.84, yscale=0.078, line width=0.75pt]\n"
    "  \\draw[fill=cyan!22, draw=black] (0.9,0) rectangle (1.9,10);\n"
    "  \\draw[fill=cyan!22, draw=black] (1.9,0) rectangle (2.9,18);\n"
    "  \\draw[fill=cyan!22, draw=black] (2.9,0) rectangle (3.9,14);\n"
    "  \\draw[fill=cyan!22, draw=black] (3.9,0) rectangle (4.9,6);\n"
    "  \\draw[fill=cyan!22, draw=black] (4.9,0) rectangle (5.9,2);\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (1.4,10) {$10$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (2.4,18) {$18$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (3.4,14) {$14$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (4.4,6) {$6$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (5.4,2) {$2$};\n"
    "  \\draw[->, >=stealth, line width=0.8pt] (0,0) -- (6.6,0) node[below=1pt, font=\\scriptsize] {Số giờ};\n"
    "  \\draw[->, >=stealth, line width=0.8pt] (0,0) -- (0,22) node[right=2pt, font=\\scriptsize] {Tần số ($n$)};\n"
    "  \\foreach \\yv in {4,8,12,16,20} {\n"
    "    \\draw (-0.08,\\yv) -- (0.08,\\yv);\n"
    "    \\node[left=1.5pt, font=\\scriptsize] at (0,\\yv) {$\\yv$};\n"
    "  }\n"
    "  \\node[below left=1pt, font=\\scriptsize] at (0,0) {$0$};\n"
    "  \\foreach \\xv/\\lbl in {0.9/2, 1.9/9, 2.9/16, 3.9/23, 4.9/30, 5.9/37} {\n"
    "    \\draw (\\xv,-0.5) -- (\\xv,0.5);\n"
    "    \\node[below=1.5pt, font=\\scriptsize] at (\\xv,0) {$\\lbl$};\n"
    "  }\n"
    "\\end{tikzpicture}\n"
    "\\end{center}\\vspace{-6pt}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Thùng đựng đồ hình trụ (R = 11 cm, h = 30 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.48, line width=0.85pt]
  % Thùng đựng đồ hình trụ đứng: bán kính vẽ rx=1.05, ry=0.28, cao h=2.35
  \fill[gray!14] (-1.05,0) -- (-1.05,2.35) arc (180:360:1.05cm and 0.28cm) -- (1.05,0) arc (0:-180:1.05cm and 0.28cm);
  \fill[gray!26] (0,2.35) ellipse (1.05cm and 0.28cm);
  % Đáy dưới: nửa sau nét đứt, nửa trước nét liền
  \draw[dashed, line width=0.7pt] (1.05,0) arc (0:180:1.05cm and 0.28cm);
  \draw (-1.05,0) arc (180:360:1.05cm and 0.28cm);
  % Hai đường sinh
  \draw (-1.05,0) -- (-1.05,2.35);
  \draw (1.05,0) -- (1.05,2.35);
  % Đáy trên (mặt nắp)
  \draw (0,2.35) ellipse (1.05cm and 0.28cm);
  % Đường viền nắp thùng
  \draw[gray!65!black, line width=0.55pt] (-1.05,2.12) arc (180:360:1.05cm and 0.28cm);
  % Bán kính đáy trên R = 11 cm
  \draw[line width=0.7pt] (0,2.35) -- (1.05,2.35);
  \fill (0,2.35) circle (1.3pt);
  \node[above=1pt, font=\footnotesize] at (0.55,2.65) {$R = 11\text{ cm}$};
  \draw[->, >=stealth, line width=0.55pt] (0.55,2.65) -- (0.55,2.38);
  % Kích thước chiều cao h = 30 cm
  \draw[<->, >=stealth, line width=0.65pt] (1.48,0) -- (1.48,2.35)
    node[midway, right, font=\footnotesize] {$h = 30\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (1.05,0) -- (1.56,0);
  \draw[densely dotted, line width=0.5pt] (1.05,2.35) -- (1.56,2.35);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# Nửa đường tròn (O; R) đường kính AB, E ở 105°, F trên OA
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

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
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    ang = math.radians(105)
    E = (R * math.cos(ang), R * math.sin(ang))
    F = (-1.10, 0.0)

    ef = sub(E, F)
    d_dir = (-ef[1], ef[0])
    E2 = add(E, d_dir)
    C = intersect(E, E2, A, (A[0], 10.0))
    D = intersect(E, E2, B, (B[0], 10.0))
    M = intersect(C, F, A, E)
    N = intersect(F, D, B, E)
    H = intersect(E, (E[0] + 1.0, E[1]), O, M)
    K = intersect(E, (E[0] + 1.0, E[1]), O, N)
    I = intersect(O, E, M, N)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert abs(dist(C, A) * dist(B, D) - dist(A, F) * dist(F, B)) < 1e-9
    assert abs(M[1] - N[1]) < 1e-9
    assert abs(dot(sub(M, E), sub(N, E))) < 1e-9
    assert abs(dot(sub(M, F), sub(N, F))) < 1e-9
    assert dist(I, ((M[0] + N[0]) / 2.0, (M[1] + N[1]) / 2.0)) < 1e-9
    assert dist(E, ((H[0] + K[0]) / 2.0, (H[1] + K[1]) / 2.0)) < 1e-9

    pts = {
        "O": (O[0], O[1], "below"),
        "A": (A[0], A[1], "below left"),
        "B": (B[0], B[1], "below right"),
        "F": (F[0], F[1], "below"),
        "E": (E[0], E[1], "above"),
        "C": (C[0], C[1], "above left"),
        "D": (D[0], D[1], "above right"),
        "M": (M[0], M[1], "left=3pt"),
        "N": (N[0], N[1], "above=3pt"),
        "H": (H[0], H[1], "above left"),
        "K": (K[0], K[1], "above"),
        "I": (I[0], I[1], "below right"),
    }
    segs = [
        ("A", "B"),
        ("C", "D"),
        ("E", "F"),
        ("A", "E"),
        ("B", "E"),
        ("C", "F"),
        ("D", "F"),
        ("H", "K"),
        ("O", "H"),
        ("O", "K"),
    ]
    dashed = [
        ("M", "N"),
        ("O", "E"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] ({R:.3f},0) arc (0:180:{R:.3f});",
            f"  \\draw[line width=0.8pt] (A) -- ({A[0]:.3f},{C[1] + 0.75:.3f}) node[left] {{$x$}};",
            f"  \\draw[line width=0.8pt] (B) -- ({B[0]:.3f},{D[1] + 0.90:.3f}) node[right] {{$y$}};",
            "  " + vg(C, A, B, 0.16),
            "  " + vg(D, B, A, 0.16),
            "  " + vg(C, E, F, 0.16),
            "  " + vg(A, E, B, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.84, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Bảng tần số ghép nhóm trong đáp án Bài I.1a
# ---------------------------------------------------------------------------
BANG_DA_I1A = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian tự học (giờ)} & $[2; 9)$ & $[9; 16)$ & $[16; 23)$ & $[23; 30)$ & $[30; 37)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $10$ & $18$ & $14$ & $6$ & $2$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 04
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 04 (Chặng 1 — Chuẩn khuôn Sở) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "\\textit{(1,5 điểm)}"
                + BR
                + "1) Thời gian tự học trong tuần (đơn vị: giờ) của $50$ học sinh lớp 9A được biểu diễn "
                "trong biểu đồ tần số ghép nhóm bên dưới:"
                + BIEU_DO_I1
                + "\n"
                "a) Lập bảng tần số ghép nhóm cho dữ liệu được biểu diễn trên biểu đồ."
                + BR
                + "b) Có ý kiến cho rằng $56\\%$ số học sinh của lớp 9A có thời gian tự học trong tuần ít hơn $16$ giờ. "
                "Thông tin đó có chính xác không? Vì sao?"
                + BR
                + "2) Một hộp kín có chứa $10$ chiếc thẻ cùng loại (có cùng kích thước và khối lượng), "
                "mỗi thẻ được ghi một trong các số tự nhiên từ $1$ đến $10$; hai thẻ khác nhau được ghi hai số khác nhau. "
                "Rút ngẫu nhiên một thẻ trong hộp. Tính xác suất của biến cố $B$: ``Số ghi trên thẻ rút được là một số không phải là số nguyên tố''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Từ biểu đồ tần số ghép nhóm, ta lập được bảng tần số ghép nhóm (với cỡ mẫu $N = 10 + 18 + 14 + 6 + 2 = 50$):"
                            + BANG_DA_I1A,
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số học sinh lớp 9A có thời gian tự học trong tuần ít hơn $16$ giờ (gồm hai nhóm $[2; 9)$ và $[9; 16)$) là: "
                            "$10 + 18 = 28$ (học sinh).",
                            0.25,
                        ),
                        st(
                            "Tỉ lệ phần trăm số học sinh lớp 9A có thời gian tự học trong tuần ít hơn $16$ giờ là: "
                            "$\\dfrac{28}{50} \\cdot 100\\% = 56\\%$. Vậy thông tin nêu trên là chính xác.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Không gian mẫu gồm $10$ kết quả có thể xảy ra (đồng khả năng) khi rút ngẫu nhiên một thẻ: "
                            "$\\Omega = \\{1;\\; 2;\\; 3;\\; 4;\\; 5;\\; 6;\\; 7;\\; 8;\\; 9;\\; 10\\}$, nên $n(\\Omega) = 10$.",
                            0.25,
                        ),
                        "Trong các số từ $1$ đến $10$, các số nguyên tố là $2;\\; 3;\\; 5;\\; 7$. "
                        "Do đó các kết quả thuận lợi cho biến cố $B$ (số không phải là số nguyên tố) là: "
                        "$\\{1;\\; 4;\\; 6;\\; 8;\\; 9;\\; 10\\}$, gồm $n(B) = 6$ kết quả.",
                        st(
                            "Xác suất của biến cố $B$ là: $P(B) = \\dfrac{6}{10} = \\dfrac{3}{5} = 0{,}6$. "
                            "Vậy xác suất của biến cố $B$ là $\\dfrac{3}{5}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc biểu đồ tần số ghép nhóm, lập bảng tần số", "NB", 0.5, "Cụm THCS Quận Ba Đình (2024–2025)"),
                ("I.1b", "Tính tỉ lệ phần trăm nhóm gộp ($< 16$ giờ) \\& kiểm chứng", "TH", 0.5, "Cụm THCS Quận Ba Đình (2024–2025)"),
                ("I.2", "Tính xác suất cổ điển (rút thẻ không ghi số nguyên tố)", "NB", 0.5, "THCS Lê Quý Đôn L3 (2025–2026)"),
            ],
            "note": "Câu I.2: Lưu ý số $1$ không phải là số nguyên tố; HS đếm sót số $1$ (ra $5/10 = 1/2$) không cho 0,25đ bước tính $P(B)$.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{x}{\\sqrt{x} - 3}$ và "
                "$B = \\dfrac{2x - 3}{x - 3\\sqrt{x}} - \\dfrac{1}{\\sqrt{x}}$ "
                "với $x > 0;\\; x \\neq 9$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 16$."
                + BR
                + "2) Chứng minh $B = \\dfrac{2\\sqrt{x} - 1}{\\sqrt{x} - 3}$."
                + BR
                + "3) Tìm tất cả các giá trị nguyên của $x$ để $A - B < 0$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 16$ (thỏa mãn điều kiện $x > 0;\\; x \\neq 9$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{16}{\\sqrt{16} - 3} = \\dfrac{16}{4 - 3} = 16$. "
                            "Vậy khi $x = 16$ thì $A = 16$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x > 0;\\; x \\neq 9$, ta có: "
                            "$B = \\dfrac{2x - 3}{\\sqrt{x}(\\sqrt{x} - 3)} - \\dfrac{1}{\\sqrt{x}}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{2x - 3 - (\\sqrt{x} - 3)}{\\sqrt{x}(\\sqrt{x} - 3)} = \\dfrac{2x - \\sqrt{x}}{\\sqrt{x}(\\sqrt{x} - 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(2\\sqrt{x} - 1)}{\\sqrt{x}(\\sqrt{x} - 3)} = \\dfrac{2\\sqrt{x} - 1}{\\sqrt{x} - 3}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Với $x > 0;\\; x \\neq 9$, ta có: "
                            "$A - B = \\dfrac{x}{\\sqrt{x} - 3} - \\dfrac{2\\sqrt{x} - 1}{\\sqrt{x} - 3} "
                            "= \\dfrac{x - 2\\sqrt{x} + 1}{\\sqrt{x} - 3} = \\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x} - 3}$.",
                            0.25,
                        ),
                        "Vì $(\\sqrt{x} - 1)^2 \\ge 0$ với mọi $x > 0$, nên để $A - B < 0$ (tức $\\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x} - 3} < 0$) "
                        "thì cần đồng thời $(\\sqrt{x} - 1)^2 > 0$ và $\\sqrt{x} - 3 < 0$.",
                        "-- Từ $(\\sqrt{x} - 1)^2 > 0$, suy ra $\\sqrt{x} \\neq 1$, suy ra $x \\neq 1$.",
                        "-- Từ $\\sqrt{x} - 3 < 0$, suy ra $\\sqrt{x} < 3$, suy ra $x < 9$.",
                        st(
                            "Kết hợp với điều kiện $x > 0;\\; x \\neq 9$, ta được $0 < x < 9$ và $x \\neq 1$. "
                            "Vì $x$ là số nguyên nên $x \\in \\{2;\\; 3;\\; 4;\\; 5;\\; 6;\\; 7;\\; 8\\}$. "
                            "Vậy các giá trị nguyên cần tìm là $x \\in \\{2;\\; 3;\\; 4;\\; 5;\\; 6;\\; 7;\\; 8\\}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 16$", "NB", 0.25, "PGD\\&ĐT Sóc Sơn (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "PGD\\&ĐT Sóc Sơn (2024–2025)"),
                ("II.3", "Giải bất phương trình $A - B < 0$ tìm $x$ nguyên (loại $x = 1$)", "VD", 0.5, "PGD\\&ĐT Sóc Sơn (2024–2025)"),
            ],
            "note": "Câu II.3: Nếu HS quên loại giá trị $x = 1$ (làm tử thức bằng $0$) thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}"
                + BR
                + "1) Một tổ sản xuất theo kế hoạch phải làm xong $600$ sản phẩm trong một thời gian quy định "
                "(năng suất mỗi ngày không đổi). Thực tế, nhờ cải tiến kỹ thuật, mỗi ngày tổ làm thêm được $10$ sản phẩm so với kế hoạch. "
                "Vì vậy, tổ không những hoàn thành sớm hơn kế hoạch $2$ ngày mà còn làm thêm được $50$ sản phẩm nữa. "
                "Hỏi theo kế hoạch, mỗi ngày tổ phải làm bao nhiêu sản phẩm?"
                + BR
                + "2) Trong kỳ thi học kì I môn Toán lớp 9, một phòng thi của trường có $24$ thí sinh dự thi. "
                "Các thí sinh đều phải làm bài trên giấy thi của trường phát cho, mỗi thí sinh chỉ làm $1$ tờ, $2$ tờ hoặc $3$ tờ giấy thi. "
                "Cuối buổi thi, sau khi thu bài, giám thị coi thi đếm được tổng cộng $42$ tờ giấy thi. "
                "Hỏi trong phòng thi đó có bao nhiêu thí sinh làm bài $1$ tờ giấy thi, bao nhiêu thí sinh làm bài $2$ tờ giấy thi? "
                "Biết rằng có $3$ thí sinh làm $3$ tờ giấy thi."
                + BR
                + "3) Cho phương trình $x^2 + 5x - 10 = 0$ có hai nghiệm là $x_1,\\; x_2$ thỏa mãn $x_1 > x_2$. "
                "Tìm các giá trị của $m$ thỏa mãn phương trình $m|x_1| - x_2^2 = m|x_2| + x_1^2$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số sản phẩm mỗi ngày tổ sản xuất phải làm theo kế hoạch là $x$ (sản phẩm; điều kiện: $x \\in \\mathbb{N}^*$).",
                            0.25,
                        ),
                        "Thời gian hoàn thành $600$ sản phẩm theo kế hoạch là: $\\dfrac{600}{x}$ (ngày).",
                        st(
                            "Thực tế, mỗi ngày tổ làm được $x + 10$ (sản phẩm) và tổng số sản phẩm làm được là $600 + 50 = 650$ (sản phẩm), "
                            "nên thời gian làm thực tế là: $\\dfrac{650}{x + 10}$ (ngày).",
                            0.25,
                        ),
                        st(
                            "Vì tổ hoàn thành sớm hơn kế hoạch $2$ ngày nên ta có phương trình: "
                            "$\\dfrac{600}{x} - \\dfrac{650}{x + 10} = 2$.",
                            0.25,
                        ),
                        "Quy đồng và khử mẫu (với $x > 0$), ta được: "
                        "$600(x + 10) - 650x = 2x(x + 10)$, suy ra $6\\,000 - 50x = 2x^2 + 20x$, "
                        "suy ra $2x^2 + 70x - 6\\,000 = 0$, hay $x^2 + 35x - 3\\,000 = 0$.",
                        "Ta có $\\Delta = 35^2 - 4 \\cdot 1 \\cdot (-3\\,000) = 1\\,225 + 12\\,000 = 13\\,225 > 0$, "
                        "$\\sqrt{\\Delta} = 115$.",
                        st(
                            "Phương trình có hai nghiệm: $x_1 = \\dfrac{-35 + 115}{2} = 40$ (thỏa mãn điều kiện) "
                            "và $x_2 = \\dfrac{-35 - 115}{2} = -75$ (loại). "
                            "Vậy theo kế hoạch, mỗi ngày tổ phải làm $40$ sản phẩm.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số thí sinh làm $1$ tờ giấy thi và số thí sinh làm $2$ tờ giấy thi lần lượt là "
                            "$x$ (thí sinh) và $y$ (thí sinh), với $x,\\; y \\in \\mathbb{N}^*$ và $x,\\; y < 21$.",
                            0.25,
                        ),
                        "Vì phòng thi có $24$ thí sinh và có $3$ thí sinh làm $3$ tờ giấy thi nên: "
                        "$x + y + 3 = 24$, suy ra $x + y = 21$ (1).",
                        st(
                            "Vì tổng số tờ giấy thi thu được là $42$ tờ nên: "
                            "$1 \\cdot x + 2 \\cdot y + 3 \\cdot 3 = 42$, suy ra $x + 2y = 33$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 21 \\\\ x + 2y = 33 \\end{cases}$.",
                            0.25,
                        ),
                        "Trừ từng vế phương trình (2) cho phương trình (1), ta được $y = 12$.",
                        st(
                            "Thay $y = 12$ vào (1), ta được $x = 21 - 12 = 9$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy trong phòng thi đó có $9$ thí sinh làm $1$ tờ giấy thi và $12$ thí sinh làm $2$ tờ giấy thi.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 + 5x - 10 = 0$ có $\\Delta = 5^2 - 4 \\cdot 1 \\cdot (-10) = 65 > 0$, "
                        "nên phương trình luôn có hai nghiệm phân biệt $x_1,\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có $x_1 + x_2 = -5$ và $x_1 x_2 = -10$. "
                            "Vì $x_1 x_2 = -10 < 0$ nên $x_1$ và $x_2$ trái dấu; lại có $x_1 > x_2$ nên $x_1 > 0$ và $x_2 < 0$. "
                            "Suy ra $|x_1| = x_1$ và $|x_2| = -x_2$.",
                            0.25,
                        ),
                        "Thay $|x_1| = x_1$ và $|x_2| = -x_2$ vào phương trình đã cho, ta được: "
                        "$m x_1 - x_2^2 = m(-x_2) + x_1^2$, suy ra $m(x_1 + x_2) = x_1^2 + x_2^2$.",
                        st(
                            "Mà $x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = (-5)^2 - 2(-10) = 25 + 20 = 45$. "
                            "Do đó $m \\cdot (-5) = 45$, suy ra $m = -9$. Vậy $m = -9$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất làm vượt kế hoạch", "TH", 1.0, "THCS Giảng Võ 2 (Tháng 1/2026)"),
                ("III.2", "Lập hệ phương trình: bài toán số thí sinh \\& tờ giấy thi", "TH", 1.0, "THCS Cầu Giấy L1 (2024–2025)"),
                ("III.3", "Định lí Viète: biểu thức chứa giá trị tuyệt đối nghiệm", "VD", 0.5, "Xã Đông Anh (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS không lập luận dấu $x_1 > 0,\\; x_2 < 0$ mà phá dấu giá trị tuyệt đối trực tiếp thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}"
                + BR
                + "1) Nhà bạn An có một thùng đựng đồ dạng hình trụ có bán kính đáy bằng $11\\text{ cm}$ "
                "và chiều cao bằng $30\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$ và coi độ dày của thành thùng, đáy thùng không đáng kể)}."
                + BR
                + "a) Tính thể tích thùng đựng đồ."
                + BR
                + "b) Để giữ vệ sinh, bạn An sơn mặt xung quanh bên ngoài và một mặt đáy (mặt nắp) của thùng đồ. "
                "Biết một thùng sơn có thể sơn được $1\\text{ m}^2$ đồ vật. "
                "Hỏi để sơn thùng đựng đồ đó thì cần ít nhất bao nhiêu thùng sơn?"
                + BR
                + "2) Cho nửa đường tròn tâm $O$ đường kính $AB$. Vẽ các tia tiếp tuyến $Ax$ và $By$ của $(O)$ "
                "(nằm cùng một nửa mặt phẳng bờ $AB$ chứa nửa đường tròn). "
                "Lấy điểm $E$ trên nửa đường tròn ($E$ khác $A$ và $B$), điểm $F$ trên đoạn thẳng $OA$ ($F$ khác $A$ và $O$). "
                "Vẽ đường thẳng $d$ đi qua $E$ và vuông góc với $EF$, đường thẳng $d$ cắt $Ax$ và $By$ lần lượt tại $C$ và $D$."
                + BR
                + "a) Chứng minh các tứ giác $CEFA$, $BDEF$ nội tiếp."
                + BR
                + "b) Chứng minh $\\triangle AEB \\backsim \\triangle CFD$ và $CA \\cdot BD = AF \\cdot FB$."
                + BR
                + "c) Gọi $M$ là giao điểm của $CF$ và $AE$, $N$ là giao điểm của $FD$ và $BE$. "
                "Qua $E$ kẻ đường thẳng song song với $AB$, đường thẳng này cắt các đường thẳng $OM$ và $ON$ lần lượt tại $H$ và $K$. "
                "Chứng minh $E$ là trung điểm của $HK$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.17",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Thể tích của thùng đựng đồ hình trụ là: "
                            "$V = \\pi R^2 h \\approx 3{,}14 \\cdot 11^2 \\cdot 30 = 11\\,398{,}2\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích thùng đựng đồ xấp xỉ $11\\,398{,}2\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Diện tích cần sơn (gồm diện tích xung quanh và diện tích một mặt đáy) là: "
                            "$S = 2\\pi R h + \\pi R^2 \\approx 2 \\cdot 3{,}14 \\cdot 11 \\cdot 30 + 3{,}14 \\cdot 11^2 = 2\\,072{,}4 + 379{,}94 = 2\\,452{,}34\\text{ (cm}^2\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Đổi $2\\,452{,}34\\text{ cm}^2 = 0{,}245234\\text{ m}^2$. "
                            "Vì $0{,}245234\\text{ m}^2 < 1\\text{ m}^2$ nên để sơn thùng đựng đồ đó, bạn An cần ít nhất $1$ thùng sơn.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $Ax$ là tiếp tuyến của $(O)$ tại $A$ nên $Ax \\perp AB$ tại $A$, suy ra $\\widehat{CAF} = 90^\\circ$. "
                            "Vì $d \\perp EF$ tại $E$ và $C \\in d$ nên $\\widehat{CEF} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét hai tam giác vuông $\\triangle CAF$ (vuông tại $A$) và $\\triangle CEF$ (vuông tại $E$) có chung cạnh huyền $CF$, "
                            "nên bốn điểm $C,\\; E,\\; F,\\; A$ cùng thuộc đường tròn đường kính $CF$. Vậy tứ giác $CEFA$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                        st(
                            "Tương tự, vì $By$ là tiếp tuyến của $(O)$ tại $B$ nên $By \\perp AB$ tại $B$, suy ra $\\widehat{DBF} = 90^\\circ$; "
                            "và vì $D \\in d$ nên $\\widehat{DEF} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Hai tam giác vuông $\\triangle DBF$ (vuông tại $B$) và $\\triangle DEF$ (vuông tại $E$) có chung cạnh huyền $DF$, "
                            "nên bốn điểm $B,\\; D,\\; E,\\; F$ cùng thuộc đường tròn đường kính $DF$. Vậy tứ giác $BDEF$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\triangle AEB \\backsim \\triangle CFD$ (0,75đ).}",
                        st(
                            "Vì tứ giác $CEFA$ nội tiếp (theo câu 2a) nên $\\widehat{ECF} = \\widehat{EAF}$ (hai góc nội tiếp cùng chắn cung $EF$), "
                            "hay $\\widehat{DCF} = \\widehat{EAB}$.",
                            0.25,
                        ),
                        st(
                            "Vì tứ giác $BDEF$ nội tiếp (theo câu 2a) nên $\\widehat{EDF} = \\widehat{EBF}$ (hai góc nội tiếp cùng chắn cung $EF$), "
                            "hay $\\widehat{CDF} = \\widehat{EBA}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AEB$ và $\\triangle CFD$ có $\\widehat{EAB} = \\widehat{DCF}$ và $\\widehat{EBA} = \\widehat{CDF}$ (chứng minh trên). "
                            "Suy ra $\\triangle AEB \\backsim \\triangle CFD$ (g.g).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $CA \\cdot BD = AF \\cdot FB$ (0,75đ).}",
                        st(
                            "Vì $E$ thuộc nửa đường tròn đường kính $AB$ nên $\\widehat{AEB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Từ $\\triangle AEB \\backsim \\triangle CFD$ suy ra $\\widehat{CFD} = \\widehat{AEB} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì $F$ nằm giữa $A$ và $B$ nên $\\widehat{AFC} + \\widehat{CFD} + \\widehat{BFD} = 180^\\circ$, "
                            "suy ra $\\widehat{AFC} + \\widehat{BFD} = 90^\\circ$. "
                            "Lại có trong $\\triangle CAF$ vuông tại $A$ thì $\\widehat{ACF} + \\widehat{AFC} = 90^\\circ$, "
                            "suy ra $\\widehat{ACF} = \\widehat{BFD}$ (cùng phụ với $\\widehat{AFC}$).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle CAF$ và $\\triangle FBD$ có $\\widehat{CAF} = \\widehat{FBD} = 90^\\circ$ và $\\widehat{ACF} = \\widehat{BFD}$ (chứng minh trên), "
                            "suy ra $\\triangle CAF \\backsim \\triangle FBD$ (g.g). "
                            "Do đó $\\dfrac{CA}{FB} = \\dfrac{AF}{BD}$ (tỉ số các cạnh tương ứng), suy ra $CA \\cdot BD = AF \\cdot FB$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Ta có $\\widehat{MEN} = \\widehat{AEB} = 90^\\circ$ và $\\widehat{MFN} = \\widehat{CFD} = 90^\\circ$. "
                        "Hai tam giác vuông $\\triangle MEN$ (vuông tại $E$) và $\\triangle MFN$ (vuông tại $F$) có chung cạnh huyền $MN$, "
                        "nên tứ giác $EMFN$ nội tiếp đường tròn đường kính $MN$. Suy ra $\\widehat{ENM} = \\widehat{EFM}$ (hai góc nội tiếp cùng chắn cung $EM$).",
                        st(
                            "Mặt khác, vì tứ giác $CEFA$ nội tiếp nên $\\widehat{EFM} = \\widehat{EFC} = \\widehat{EAC}$ (hai góc nội tiếp cùng chắn cung $EC$). "
                            "Lại có $\\widehat{EAC} = 90^\\circ - \\widehat{EAB} = \\widehat{EBA}$ (vì $\\widehat{CAB} = 90^\\circ$ và $\\triangle AEB$ vuông tại $E$). "
                            "Suy ra $\\widehat{ENM} = \\widehat{EBA}$, mà hai góc này ở vị trí đồng vị nên $MN /\\!/ AB$.",
                            0.25,
                        ),
                        "Gọi $I$ là giao điểm của $OE$ và $MN$. Vì $MN /\\!/ AB$ nên $\\widehat{EMI} = \\widehat{EAB}$ và $\\widehat{ENI} = \\widehat{EBA}$ (các cặp góc đồng vị). "
                        "Vì $OA = OE = OB = R$ nên $\\triangle OAE$ và $\\triangle OBE$ lần lượt cân tại $O$, suy ra $\\widehat{MEI} = \\widehat{EAB} = \\widehat{EMI}$ "
                        "và $\\widehat{NEI} = \\widehat{EBA} = \\widehat{ENI}$. "
                        "Do đó $\\triangle IEM$ và $\\triangle IEN$ cân tại $I$, suy ra $IM = IE = IN$, tức $I$ là trung điểm của $MN$.",
                        st(
                            "Vì $HK /\\!/ AB$ và $MN /\\!/ AB$ nên $MN /\\!/ HK$ (tức $IM /\\!/ EH$ và $IN /\\!/ EK$). "
                            "Áp dụng hệ quả định lí Thalès cho $\\triangle OEH$ ($IM /\\!/ EH$) và $\\triangle OEK$ ($IN /\\!/ EK$), ta được: "
                            "$\\dfrac{IM}{EH} = \\dfrac{OI}{OE} = \\dfrac{IN}{EK}$. "
                            "Vì $IM = IN$ nên $EH = EK$. Mà $E$ nằm giữa $H$ và $K$, vậy $E$ là trung điểm của $HK$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính thể tích hình trụ (thùng đựng đồ)", "NB", 0.5, "THCS Trưng Vương (Tháng 5/2025)"),
                ("IV.1b", "Tính $S_{xq} + S_{\\text{đáy}}$, đổi $\\text{cm}^2 \\to \\text{m}^2$ \\& số thùng sơn", "TH", 0.5, "THCS Trưng Vương (Tháng 5/2025)"),
                ("IV.2a", "Chứng minh các tứ giác $CEFA$, $BDEF$ nội tiếp", "TH", 1.0, "Phường Ngọc Hà (2025–2026)"),
                ("IV.2b", "Chứng minh $\\triangle AEB \\backsim \\triangle CFD$ và $CA \\cdot BD = AF \\cdot FB$", "VD", 1.5, "Phường Ngọc Hà (2025–2026)"),
                ("IV.2c", "Chứng minh $MN /\\!/ AB$ và $E$ là trung điểm $HK$ (Thalès)", "VDC", 0.5, "Phường Ngọc Hà (2025–2026)"),
            ],
            "note": "Bài IV.1b: HS quên đổi $\\text{cm}^2$ sang $\\text{m}^2$ không cho 0,25đ bước cuối. Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một công ty sản xuất dụng cụ thể thao nhận được một đơn đặt hàng sản xuất $10\\,000$ quả bóng pickleball. "
                "Công ty này sở hữu một số máy móc, mỗi máy móc có thể sản xuất $40$ quả bóng pickleball trong một giờ (các máy hoạt động đồng thời với năng suất không đổi). "
                "Chi phí thiết lập các máy này là $100$ nghìn đồng cho mỗi máy. Khi được thiết lập, hoạt động sản xuất sẽ hoàn toàn diễn ra tự động dưới sự giám sát. "
                "Số tiền phải trả cho người giám sát là $160$ nghìn đồng một giờ (người này sẽ giám sát tất cả các máy hoạt động). "
                "Biết tổng chi phí sản xuất gồm chi phí thiết lập máy và tiền trả cho người giám sát. "
                "Hỏi công ty nên sử dụng bao nhiêu máy móc để chi phí sản xuất là thấp nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi số máy móc công ty sử dụng là $x$ (máy; điều kiện: $x \\in \\mathbb{N}^*$). "
                        "Trong một giờ, $x$ máy sản xuất được $40x$ (quả bóng).",
                        "Thời gian để sản xuất hết $10\\,000$ quả bóng là: $\\dfrac{10\\,000}{40x} = \\dfrac{250}{x}$ (giờ).",
                        st(
                            "Chi phí thiết lập $x$ máy là $100x$ (nghìn đồng); "
                            "tiền trả cho người giám sát là $160 \\cdot \\dfrac{250}{x} = \\dfrac{40\\,000}{x}$ (nghìn đồng). "
                            "Do đó tổng chi phí sản xuất (tính theo nghìn đồng) là: "
                            "$C(x) = 100x + \\dfrac{40\\,000}{x}$.",
                            0.25,
                        ),
                        "Với $x > 0$, ta biến đổi: "
                        "$C(x) = \\left(10\\sqrt{x}\\right)^2 - 2 \\cdot 10\\sqrt{x} \\cdot \\dfrac{200}{\\sqrt{x}} + \\left(\\dfrac{200}{\\sqrt{x}}\\right)^2 + 4\\,000 "
                        "= \\left(10\\sqrt{x} - \\dfrac{200}{\\sqrt{x}}\\right)^2 + 4\\,000$.",
                        "Vì $\\left(10\\sqrt{x} - \\dfrac{200}{\\sqrt{x}}\\right)^2 \\ge 0$ với mọi $x > 0$, nên $C(x) \\ge 4\\,000$ (nghìn đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $10\\sqrt{x} = \\dfrac{200}{\\sqrt{x}}$, suy ra $10x = 200$, suy ra $x = 20$ (thỏa mãn $x \\in \\mathbb{N}^*$). "
                            "Vậy công ty nên sử dụng $20$ máy móc để chi phí sản xuất là thấp nhất (khi đó chi phí là $4\\,000\\,000$ đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu tổng chi phí $C(x) = 100x + \\dfrac{40\\,000}{x}$ (bình phương hiệu / AM-GM)", "VDC", 0.5, "THCS Gia Quất – Ngọc Thụy (Tháng 4/2026)"),
            ],
            "note": "HS dùng bất đẳng thức Cô-si ($a + b \\ge 2\\sqrt{ab}$ với $a, b > 0$, có chứng minh hoặc áp dụng đúng và chỉ rõ dấu bằng $x = 20$) vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(4, DATA)
