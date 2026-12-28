#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 16 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_16.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-16/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ tần số ghép nhóm Bài I.1 (THCS Thạch Thất, 2025–2026)
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\vspace{-4pt}\\begin{center}\n"
    "\\begin{tikzpicture}[xscale=0.86, yscale=0.070, line width=0.75pt]\n"
    "  \\draw[fill=cyan!22, draw=black] (1.0,0) rectangle (2.0,3);\n"
    "  \\draw[fill=cyan!22, draw=black] (2.0,0) rectangle (3.0,6);\n"
    "  \\draw[fill=cyan!22, draw=black] (3.0,0) rectangle (4.0,19);\n"
    "  \\draw[fill=cyan!22, draw=black] (4.0,0) rectangle (5.0,23);\n"
    "  \\draw[fill=cyan!22, draw=black] (5.0,0) rectangle (6.0,9);\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (1.5,3) {$3$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (2.5,6) {$6$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (3.5,19) {$19$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (4.5,23) {$23$};\n"
    "  \\node[above=0.5pt, font=\\scriptsize] at (5.5,9) {$9$};\n"
    "  \\draw[line width=0.8pt] (0,0) -- (0.35,0);\n"
    "  \\draw[densely dotted, line width=0.8pt] (0.35,0) -- (0.85,0);\n"
    "  \\draw[->, >=stealth, line width=0.8pt] (0.85,0) -- (6.55,0) "
    "node[right=2pt, font=\\scriptsize] {Số tiền (nghìn đồng)};\n"
    "  \\draw[->, >=stealth, line width=0.8pt] (0,0) -- (0,27) "
    "node[right=2pt, font=\\scriptsize] {Tần số ($n$)};\n"
    "  \\foreach \\yv in {5,10,15,20,25} {\n"
    "    \\draw (-0.08,\\yv) -- (0.08,\\yv);\n"
    "    \\node[left=1.5pt, font=\\scriptsize] at (0,\\yv) {$\\yv$};\n"
    "  }\n"
    "  \\node[below left=1pt, font=\\scriptsize] at (0,0) {$0$};\n"
    "  \\foreach \\xv/\\lbl in {1.0/40, 2.0/50, 3.0/60, 4.0/70, 5.0/80, 6.0/90} {\n"
    "    \\draw (\\xv,-0.55) -- (\\xv,0.55);\n"
    "    \\node[below=1.5pt, font=\\scriptsize] at (\\xv,0) {$\\lbl$};\n"
    "  }\n"
    "\\end{tikzpicture}\n"
    "\\end{center}\\vspace{-6pt}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Hộp sữa hình trụ (R = 4,5 cm, h = 2R = 9 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.58, line width=0.85pt]
  % Hộp sữa hình trụ đứng: rx=1.15, ry=0.30, cao h=2.30 (tỉ lệ d = h)
  \fill[yellow!18] (-1.15,0) -- (-1.15,2.30) arc (180:360:1.15cm and 0.30cm) -- (1.15,0) arc (0:-180:1.15cm and 0.30cm);
  \fill[gray!22] (0,2.30) ellipse (1.15cm and 0.30cm);
  % Đáy dưới: nửa sau nét đứt, nửa trước nét liền
  \draw[dashed, line width=0.7pt] (1.15,0) arc (0:180:1.15cm and 0.30cm);
  \draw (-1.15,0) arc (180:360:1.15cm and 0.30cm);
  % Hai đường sinh
  \draw (-1.15,0) -- (-1.15,2.30);
  \draw (1.15,0) -- (1.15,2.30);
  % Đáy trên
  \draw (0,2.30) ellipse (1.15cm and 0.30cm);
  % Viền nhãn hộp sữa
  \draw[orange!70!black, line width=0.55pt] (-1.15,0.45) arc (180:360:1.15cm and 0.30cm);
  \draw[orange!70!black, line width=0.55pt] (-1.15,1.85) arc (180:360:1.15cm and 0.30cm);
  % Bán kính đáy trên R = 4,5 cm
  \draw[line width=0.7pt] (0,2.30) -- (1.15,2.30);
  \fill (0,2.30) circle (1.3pt);
  \draw[<->, >=stealth, line width=0.65pt] (0,2.85) -- (1.15,2.85)
    node[midway, above, font=\footnotesize] {$R = 4{,}5\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (0,2.30) -- (0,2.92);
  \draw[densely dotted, line width=0.5pt] (1.15,2.30) -- (1.15,2.92);
  % Chiều cao h = 2R
  \draw[<->, >=stealth, line width=0.65pt] (1.62,0) -- (1.62,2.30)
    node[midway, right, font=\footnotesize] {$h = 2R$};
  \draw[densely dotted, line width=0.5pt] (1.15,0) -- (1.70,0);
  \draw[densely dotted, line width=0.5pt] (1.15,2.30) -- (1.70,2.30);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# Đường tròn (O; R), đường thẳng d: y = -3.4, H = (0, -3.4), M = (-2.6, -3.4)
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def intersect(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    R = 2.0
    O = (0.0, 0.0)
    d_y = -3.4
    H = (0.0, d_y)
    M = (-2.6, d_y)

    om = math.hypot(*sub(M, O))
    ang_om = math.atan2(M[1] - O[1], M[0] - O[0])
    alpha = math.acos(R / om)
    P = (R * math.cos(ang_om - alpha), R * math.sin(ang_om - alpha))
    Q = (R * math.cos(ang_om + alpha), R * math.sin(ang_om + alpha))

    # Đường thẳng qua O vuông góc OQ cắt MP tại N
    O_perp = (-Q[1], Q[0])
    N = intersect(O, O_perp, M, P)
    I = intersect(P, Q, O, H)
    K = intersect(P, Q, O, M)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert abs(dot(sub(M, P), sub(P, O))) < 1e-9
    assert abs(dot(sub(M, Q), sub(Q, O))) < 1e-9
    assert abs(dot(sub(N, O), sub(Q, O))) < 1e-9
    assert abs(math.hypot(*sub(O, N)) - math.hypot(*sub(M, N))) < 1e-9
    assert abs(math.hypot(*sub(O, I)) * math.hypot(*sub(O, H)) - math.hypot(*sub(O, K)) * om) < 1e-9
    assert abs(math.hypot(*sub(O, I)) * math.hypot(*sub(O, H)) - R * R) < 1e-9

    pts = {
        "O": (O[0], O[1], "above right"),
        "H": (H[0], H[1], "below"),
        "M": (M[0], M[1], "below left"),
        "P": (P[0], P[1], "above left"),
        "Q": (Q[0], Q[1], "below right"),
        "N": (N[0], N[1], "left"),
        "I": (I[0], I[1], "above right"),
        "K": (K[0], K[1], "below"),
    }
    segs = [
        ("M", "P"),
        ("M", "Q"),
        ("O", "P"),
        ("O", "Q"),
        ("O", "M"),
        ("O", "H"),
        ("O", "N"),
        ("P", "Q"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw[line width=0.85pt] (-3.55,{d_y:.3f}) -- (2.15,{d_y:.3f}) node[right] {{$d$}};",
            "  " + vg(O, P, M, 0.16),
            "  " + vg(O, Q, M, 0.16),
            "  " + vg(N, O, Q, 0.16),
            "  " + vg(O, H, M, 0.16),
            "  " + vg(O, K, P, 0.15),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.88)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Bảng tần số ghép nhóm trong đáp án Bài I.1a
# ---------------------------------------------------------------------------
BANG_DA_I1A = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Số tiền (nghìn đồng)} & $[40; 50)$ & $[50; 60)$ & $[60; 70)$ & $[70; 80)$ & $[80; 90)$ \\\\ \\hline\n"
    "\\textbf{Tần số ($n$)} & $3$ & $6$ & $19$ & $23$ & $9$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 16
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 16 (Chặng 3 — Thực chiến \\& chống mất điểm oan) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Một cửa hàng sách thống kê số tiền (đơn vị: nghìn đồng) mà $60$ khách hàng mua sách ở cửa hàng đó trong một ngày. "
                "Số liệu được biểu diễn trong biểu đồ tần số ghép nhóm dưới đây:"
                + BIEU_DO_I1
                + "\n"
                "a) Lập bảng tần số ghép nhóm từ biểu đồ trên."
                + BR
                + "b) Tìm tần số tương đối ghép nhóm của nhóm $[80; 90)$."
                + BR
                + "2) Một chiếc hộp chứa $4$ quả bóng được đánh số lần lượt là $1;\\; 2;\\; 3;\\; 4$ "
                "(các quả bóng có cùng kích thước và khối lượng). Lấy ngẫu nhiên đồng thời hai quả bóng từ hộp. "
                "Tính xác suất của biến cố $A$: ``Tổng các số ghi trên hai quả bóng bằng $5$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Từ biểu đồ, ta lập được bảng tần số ghép nhóm (với cỡ mẫu $N = 3 + 6 + 19 + 23 + 9 = 60$):"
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
                            "Nhóm $[80; 90)$ có tần số $n = 9$ trong tổng số $N = 60$ khách hàng.",
                            0.25,
                        ),
                        st(
                            "Tần số tương đối ghép nhóm của nhóm $[80; 90)$ là: "
                            "$f = \\dfrac{9}{60} \\cdot 100\\% = 15\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Vì các quả bóng có cùng kích thước và khối lượng và lấy ngẫu nhiên đồng thời hai quả bóng nên các kết quả có thể xảy ra là đồng khả năng. "
                            "Tập hợp các kết quả có thể xảy ra đối với cặp số ghi trên hai quả bóng được lấy ra là: "
                            "$\\Omega = \\{\\{1; 2\\},\\; \\{1; 3\\},\\; \\{1; 4\\},\\; \\{2; 3\\},\\; \\{2; 4\\},\\; \\{3; 4\\}\\}$, có $n(\\Omega) = 6$ kết quả.",
                            0.25,
                        ),
                        st(
                            "Các kết quả thuận lợi cho biến cố $A$ (tổng hai số bằng $5$) là $\\{1; 4\\}$ và $\\{2; 3\\}$, gồm $n(A) = 2$ kết quả. "
                            "Vậy xác suất của biến cố $A$ là: $P(A) = \\dfrac{2}{6} = \\dfrac{1}{3}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Lập bảng tần số ghép nhóm từ biểu đồ", "NB", 0.5, "THCS Thạch Thất (2025–2026)"),
                ("I.1b", "Tính tần số tương đối ghép nhóm của nhóm $[80; 90)$", "NB", 0.5, "THCS Thạch Thất (2025–2026)"),
                ("I.2", "Tính xác suất lấy đồng thời 2 quả bóng có tổng bằng 5", "TH", 0.5, "Phường Ngọc Hà (2025–2026)"),
            ],
            "note": "Câu I.1a: Bảng sai 1 giá trị trừ 0,25đ, sai từ 2 giá trị trở lên không cho điểm. Câu I.2: HS liệt kê theo cặp có thứ tự ($n(\\Omega) = 12,\\; n(A) = 4$) ra đúng $\\dfrac{1}{3}$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{3}{\\sqrt{x} - 1}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 1} + \\dfrac{6}{x - 1}$ "
                "với $x \\ge 0,\\; x \\neq 1$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 4$."
                + BR
                + "2) Đặt $P = B - A$. Chứng minh $P = \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 1}$."
                + BR
                + "3) Tìm giá trị nhỏ nhất của biểu thức $P$ với $x \\ge 0,\\; x \\neq 1$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 4$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 1$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{3}{\\sqrt{4} - 1} = \\dfrac{3}{2 - 1} = 3$. "
                            "Vậy khi $x = 4$ thì $A = 3$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 1$, ta có: "
                            "$P = B - A = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 1} + \\dfrac{6}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} - \\dfrac{3}{\\sqrt{x} - 1}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 1) + 6 - 3(\\sqrt{x} + 1)}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x - \\sqrt{x} + 6 - 3\\sqrt{x} - 3}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x - 4\\sqrt{x} + 3}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} - 1)(\\sqrt{x} - 3)}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 1}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 1$, ta biến đổi: "
                            "$P = \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 1} = \\dfrac{(\\sqrt{x} + 1) - 4}{\\sqrt{x} + 1} = 1 - \\dfrac{4}{\\sqrt{x} + 1}$.",
                            0.25,
                        ),
                        "Vì $x \\ge 0$ nên $\\sqrt{x} \\ge 0$, suy ra $\\sqrt{x} + 1 \\ge 1 > 0$.",
                        "Do đó $\\dfrac{4}{\\sqrt{x} + 1} \\le 4$, suy ra $-\\dfrac{4}{\\sqrt{x} + 1} \\ge -4$, "
                        "suy ra $P = 1 - \\dfrac{4}{\\sqrt{x} + 1} \\ge 1 - 4 = -3$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $\\sqrt{x} = 0$, tức $x = 0$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 1$). "
                            "Vậy giá trị nhỏ nhất của biểu thức $P$ là $-3$, đạt được khi $x = 0$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức $A$ tại $x = 4$", "NB", 0.25, "PGD\\&ĐT Hoài Đức (2024–2025)"),
                ("II.2", "Chứng minh rút gọn $P = B - A = \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 1}$", "TH", 0.75, "PGD\\&ĐT Hoài Đức (2024–2025)"),
                ("II.3", "Tìm giá trị nhỏ nhất của $P$ bằng đánh giá phân thức", "VD", 0.5, "PGD\\&ĐT Hoài Đức (2024–2025)"),
            ],
            "note": "Câu II.3: Nếu HS không chỉ ra dấu bằng xảy ra tại $x = 0$ hoặc không đối chiếu ĐKXĐ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Cô Dương gửi tiết kiệm $100$ triệu đồng kì hạn $1$ năm ở một ngân hàng. "
                "Sau kì hạn $1$ năm, do chưa có nhu cầu sử dụng nên cô Dương không rút tiền ra mà tiếp tục đem cả tiền gốc và tiền lãi sau năm đầu tiên gửi thêm $1$ năm nữa với lãi suất như cũ. "
                "Sau $2$ năm, cô Dương rút toàn bộ tiền ra thì nhận được $110\\,250\\,000$ đồng cả gốc lẫn lãi. "
                "Hỏi lãi suất gửi tiết kiệm kì hạn $1$ năm của ngân hàng đó là bao nhiêu phần trăm một năm?"
                + BR
                + "2) Trong cuộc thi ``Đố vui để học'', mỗi thí sinh phải trả lời đủ $15$ câu hỏi của ban tổ chức. "
                "Mỗi câu hỏi gồm bốn phương án, trong đó chỉ có một phương án đúng. "
                "Với mỗi câu hỏi, nếu trả lời đúng thì được cộng $5$ điểm, trả lời sai bị trừ $2$ điểm. "
                "Khi bắt đầu cuộc thi, mỗi thí sinh có sẵn $20$ điểm. "
                "Thí sinh nào đạt từ $90$ điểm trở lên sẽ được vào vòng tiếp theo. "
                "Hỏi thí sinh phải trả lời đúng ít nhất bao nhiêu câu để được vào vòng tiếp theo?"
                + BR
                + "3) Cho phương trình bậc hai (ẩn $x$): $x^2 - ax - a^2 - 1 = 0$ $(1)$ (với $a$ là tham số). "
                "Biết rằng phương trình $(1)$ có hai nghiệm $x_1,\\; x_2$ thỏa mãn $x_1^2 - x_2^2 + 2ax_2 = 1$. "
                "Tính giá trị của biểu thức $P = \\dfrac{x_1}{x_2} + \\dfrac{x_2}{x_1}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Đổi $110\\,250\\,000\\text{ đồng} = 110{,}25\\text{ triệu đồng}$. "
                            "Gọi lãi suất gửi tiết kiệm kì hạn $1$ năm của ngân hàng đó là $x$ (\\%/năm; điều kiện: $x > 0$).",
                            0.25,
                        ),
                        "Số tiền cả gốc lẫn lãi cô Dương có sau năm thứ nhất là: "
                        "$100 + 100 \\cdot \\dfrac{x}{100} = 100\\left(1 + \\dfrac{x}{100}\\right)$ (triệu đồng).",
                        st(
                            "Số tiền cả gốc lẫn lãi cô Dương nhận được sau $2$ năm là: "
                            "$100\\left(1 + \\dfrac{x}{100}\\right)\\left(1 + \\dfrac{x}{100}\\right) = 100\\left(1 + \\dfrac{x}{100}\\right)^2$ (triệu đồng).",
                            0.25,
                        ),
                        st(
                            "Vì sau $2$ năm cô Dương nhận được $110{,}25$ triệu đồng nên ta có phương trình: "
                            "$100\\left(1 + \\dfrac{x}{100}\\right)^2 = 110{,}25$.",
                            0.25,
                        ),
                        "$\\left(1 + \\dfrac{x}{100}\\right)^2 = 1{,}1025 = 1{,}05^2$.",
                        "Vì $x > 0$ nên $1 + \\dfrac{x}{100} > 1 > 0$, suy ra $1 + \\dfrac{x}{100} = 1{,}05$, "
                        "suy ra $\\dfrac{x}{100} = 0{,}05$, suy ra $x = 5$ (thỏa mãn điều kiện).",
                        st(
                            "Vậy lãi suất gửi tiết kiệm kì hạn $1$ năm của ngân hàng đó là $5\\%$/năm.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số câu hỏi thí sinh trả lời đúng là $x$ (câu; điều kiện: $x \\in \\mathbb{N},\\; 0 \\le x \\le 15$). "
                            "Vì thí sinh phải trả lời đủ $15$ câu nên số câu trả lời sai là $15 - x$ (câu).",
                            0.25,
                        ),
                        st(
                            "Số điểm thí sinh đạt được sau $15$ câu hỏi (kể cả $20$ điểm có sẵn) là: "
                            "$20 + 5x - 2(15 - x) = 7x - 10$ (điểm).",
                            0.25,
                        ),
                        st(
                            "Để được vào vòng tiếp theo thì thí sinh phải đạt từ $90$ điểm trở lên, nên ta có bất phương trình: "
                            "$7x - 10 \\ge 90$.",
                            0.25,
                        ),
                        "Suy ra $7x \\ge 100$, suy ra $x \\ge \\dfrac{100}{7} \\approx 14{,}29$.",
                        st(
                            "Vì $x \\in \\mathbb{N}$ và $0 \\le x \\le 15$ nên giá trị nhỏ nhất của $x$ là $15$ "
                            "(khi đó thí sinh đạt $7 \\cdot 15 - 10 = 95 \\ge 90$ điểm). "
                            "Vậy thí sinh phải trả lời đúng ít nhất $15$ câu để được vào vòng tiếp theo.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - ax - a^2 - 1 = 0$ $(1)$ có "
                        "$\\Delta = (-a)^2 - 4 \\cdot 1 \\cdot (-a^2 - 1) = 5a^2 + 4 > 0$ với mọi $a \\in \\mathbb{R}$. "
                        "Do đó phương trình $(1)$ luôn có hai nghiệm phân biệt $x_1,\\; x_2$ với mọi $a$.",
                        "Theo định lí Viète, ta có: $x_1 + x_2 = a$ và $x_1 x_2 = -a^2 - 1$. "
                        "Vì $x_1 x_2 = -a^2 - 1 \\le -1 < 0$ nên $x_1 \\neq 0$ và $x_2 \\neq 0$ (biểu thức $P$ luôn xác định).",
                        st(
                            "Thay $a = x_1 + x_2$ vào giả thiết $x_1^2 - x_2^2 + 2ax_2 = 1$, ta được: "
                            "$x_1^2 - x_2^2 + 2(x_1 + x_2)x_2 = 1$, suy ra $x_1^2 + 2x_1 x_2 + x_2^2 = 1$, "
                            "hay $(x_1 + x_2)^2 = 1$, suy ra $a^2 = 1$.",
                            0.25,
                        ),
                        st(
                            "Ta có: $P = \\dfrac{x_1}{x_2} + \\dfrac{x_2}{x_1} = \\dfrac{x_1^2 + x_2^2}{x_1 x_2} "
                            "= \\dfrac{(x_1 + x_2)^2 - 2x_1 x_2}{x_1 x_2} = \\dfrac{a^2 - 2(-a^2 - 1)}{-a^2 - 1} = \\dfrac{3a^2 + 2}{-a^2 - 1}$. "
                            "Thay $a^2 = 1$ vào $P$, ta được $P = \\dfrac{3 \\cdot 1 + 2}{-1 - 1} = -\\dfrac{5}{2}$. "
                            "Vậy $P = -\\dfrac{5}{2}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán lãi suất kép kì hạn 1 năm", "TH", 1.0, "THCS Nam Từ Liêm (2024–2025)"),
                ("III.2", "Lập bất phương trình bậc nhất: tính điểm thi trắc nghiệm", "TH", 1.0, "THCS Trạm Trôi (2025–2026)"),
                ("III.3", "Định lí Viète: biến đổi $x_1^2 - x_2^2 + 2ax_2 = 1$ và tính $P$", "VD", 0.5, "THCS Lê Ngọc Hân (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS không chỉ ra $\\Delta > 0$ và $x_1 x_2 \\neq 0$ nhắc nhở (không trừ quá 0,25đ nếu tính đúng $P = -\\dfrac{5}{2}$).",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một hộp sữa có dạng hình trụ với bán kính đáy $R = 4{,}5\\text{ cm}$ và chiều cao hộp sữa gấp đôi bán kính đáy "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi bề dày của vỏ hộp sữa không đáng kể và làm tròn kết quả đến hàng phần trăm)}."
                + BR
                + "a) Tính diện tích xung quanh của hộp sữa."
                + BR
                + "b) Tính thể tích lượng sữa chứa bên trong hộp, biết rằng để đảm bảo chất lượng khi đóng gói và vận chuyển, "
                "lượng sữa trong hộp chiếm $90\\%$ thể tích của hộp sữa."
                + BR
                + "2) Cho đường tròn $(O; R)$ và đường thẳng $d$ cố định nằm ngoài $(O)$. "
                "Gọi $H$ là hình chiếu vuông góc của $O$ trên đường thẳng $d$. "
                "Từ điểm $M$ tùy ý thuộc đường thẳng $d$ ($M \\neq H$), kẻ hai tiếp tuyến $MP,\\; MQ$ tới $(O)$ ($P,\\; Q$ là các tiếp điểm). "
                "Đường thẳng vuông góc với $OQ$ tại $O$ cắt đường thẳng $MP$ tại $N$."
                + BR
                + "a) Chứng minh bốn điểm $M,\\; P,\\; O,\\; Q$ cùng thuộc một đường tròn."
                + BR
                + "b) Gọi $I,\\; K$ lần lượt là giao điểm của dây $PQ$ với $OH$ và $OM$. "
                "Chứng minh $ON = MN$ và $OI \\cdot OH = OK \\cdot OM$."
                + BR
                + "c) Chứng minh đường thẳng $PQ$ luôn đi qua một điểm cố định khi $M$ di động trên đường thẳng $d$ ($M \\neq H$)."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.24",
                "caption": "Minh họa hộp sữa hình trụ (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Chiều cao của hộp sữa là: $h = 2R = 2 \\cdot 4{,}5 = 9\\text{ (cm)}$.",
                        st(
                            "Diện tích xung quanh của hộp sữa hình trụ là: "
                            "$S_{\\text{xq}} = 2\\pi R h \\approx 2 \\cdot 3{,}14 \\cdot 4{,}5 \\cdot 9 = 254{,}34\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích xung quanh của hộp sữa xấp xỉ $254{,}34\\text{ cm}^2$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Thể tích của hộp sữa hình trụ là: "
                            "$V_{\\text{hộp}} = \\pi R^2 h \\approx 3{,}14 \\cdot 4{,}5^2 \\cdot 9 = 572{,}265\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Thể tích lượng sữa chứa bên trong hộp là: "
                            "$V_{\\text{sữa}} = 90\\% \\cdot V_{\\text{hộp}} \\approx 0{,}9 \\cdot 572{,}265 = 515{,}0385 \\approx 515{,}04\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích lượng sữa chứa bên trong hộp xấp xỉ $515{,}04\\text{ cm}^3$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $MP,\\; MQ$ là hai tiếp tuyến của đường tròn $(O; R)$ tại các tiếp điểm $P,\\; Q$ nên "
                            "$MP \\perp OP$ tại $P$ và $MQ \\perp OQ$ tại $Q$, suy ra $\\widehat{OPM} = 90^\\circ$ và $\\widehat{OQM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $E$ là trung điểm của $OM$. Xét $\\triangle OPM$ vuông tại $P$ có $PE$ là đường trung tuyến ứng với cạnh huyền $OM$ "
                            "nên $EP = EO = EM = \\dfrac{OM}{2}$. Do đó điểm $P$ thuộc đường tròn tâm $E$ đường kính $OM$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle OQM$ vuông tại $Q$ có $QE$ là đường trung tuyến ứng với cạnh huyền $OM$ "
                            "nên $EQ = EO = EM = \\dfrac{OM}{2}$. Do đó điểm $Q$ thuộc đường tròn tâm $E$ đường kính $OM$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $M,\\; P,\\; O,\\; Q$ cùng thuộc đường tròn tâm $E$ đường kính $OM$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $ON = MN$ (0,75đ).}",
                        st(
                            "Ta có $MQ \\perp OQ$ (tính chất tiếp tuyến) và $ON \\perp OQ$ (giả thiết), suy ra $ON /\\!/ MQ$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\widehat{NOM} = \\widehat{OMQ}$ (hai góc so le trong). "
                            "Mặt khác, theo tính chất hai tiếp tuyến cắt nhau $MP,\\; MQ$ của $(O; R)$, tia $MO$ là tia phân giác của $\\widehat{PMQ}$, "
                            "nên $\\widehat{OMQ} = \\widehat{OMP} = \\widehat{OMN}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\widehat{NOM} = \\widehat{OMN}$. Xét $\\triangle MNO$ có $\\widehat{NOM} = \\widehat{OMN}$ nên $\\triangle MNO$ cân tại $N$, "
                            "suy ra $ON = MN$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $OI \\cdot OH = OK \\cdot OM$ (0,75đ).}",
                        st(
                            "Ta có $MP = MQ$ (tính chất hai tiếp tuyến cắt nhau) và $OP = OQ = R$, "
                            "nên $OM$ là đường trung trực của đoạn thẳng $PQ$, suy ra $OM \\perp PQ$ tại $K$, hay $\\widehat{OKI} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Lại có $OH \\perp d$ tại $H$ nên $\\widehat{OHM} = 90^\\circ$. "
                            "Xét $\\triangle OIK$ và $\\triangle OMH$ có: $\\widehat{OKI} = \\widehat{OHM} = 90^\\circ$ và $\\widehat{IOK} = \\widehat{MOH}$ (góc chung). "
                            "Suy ra $\\triangle OIK \\backsim \\triangle OMH$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Từ $\\triangle OIK \\backsim \\triangle OMH$ suy ra $\\dfrac{OI}{OM} = \\dfrac{OK}{OH}$ (tỉ số các cạnh tương ứng), "
                            "do đó $OI \\cdot OH = OK \\cdot OM$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        st(
                            "Xét $\\triangle OKP$ và $\\triangle OPM$ có: $\\widehat{OKP} = \\widehat{OPM} = 90^\\circ$ và $\\widehat{POM}$ chung. "
                            "Suy ra $\\triangle OKP \\backsim \\triangle OPM$ (g.g), suy ra $\\dfrac{OK}{OP} = \\dfrac{OP}{OM}$, "
                            "do đó $OK \\cdot OM = OP^2 = R^2$.",
                            0.25,
                        ),
                        st(
                            "Kết hợp với $OI \\cdot OH = OK \\cdot OM$ (theo câu 2b), ta được $OI \\cdot OH = R^2$, suy ra $OI = \\dfrac{R^2}{OH}$. "
                            "Vì đường tròn $(O; R)$ và đường thẳng $d$ cố định nên hình chiếu $H$ của $O$ trên $d$ cố định, tia $OH$ cố định và độ dài $OH$ không đổi. "
                            "Hơn nữa, $\\triangle OIK$ vuông tại $K$ có $\\widehat{IOK} = \\widehat{MOH} < 90^\\circ$ nên điểm $I$ nằm trên tia $OH$ "
                            "và cách $O$ một khoảng không đổi $OI = \\dfrac{R^2}{OH}$. "
                            "Do đó $I$ là điểm cố định. Vậy đường thẳng $PQ$ luôn đi qua điểm cố định $I$ khi $M$ di động trên đường thẳng $d$ ($M \\neq H$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Diện tích xung quanh hình trụ (hộp sữa $R = 4{,}5\\text{ cm},\\; h = 2R$)", "NB", 0.5, "Cụm CM Số 14 (2025–2026)"),
                ("IV.1b", "Thể tích hình trụ và tính $90\\%$ thể tích lượng sữa", "TH", 0.5, "Cụm CM Số 14 (2025–2026)"),
                ("IV.2a", "Chứng minh bốn điểm $M,\\; P,\\; O,\\; Q$ cùng thuộc đường tròn", "TH", 1.0, "PGD\\&ĐT Đống Đa L1 (2024–2025)"),
                ("IV.2b", "Chứng minh $ON = MN$ và $OI \\cdot OH = OK \\cdot OM$", "VD", 1.5, "PGD\\&ĐT Đống Đa L1 (2024–2025)"),
                ("IV.2c", "Chứng minh dây $PQ$ luôn đi qua điểm cố định $I$ ($OI = R^2/OH$)", "VDC", 0.5, "PGD\\&ĐT Đống Đa L1 (2024–2025)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Câu 2c bắt buộc chứng minh $\\triangle OKP \\backsim \\triangle OPM$ để suy ra $OK \\cdot OM = R^2$, không dùng thẳng hệ thức lượng.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một xưởng sản xuất hai loại sản phẩm. "
                "Mỗi kilôgam sản phẩm loại I cần $2\\text{ kg}$ nguyên liệu và $30$ giờ làm việc, đem lại mức lợi nhuận $40\\,000$ đồng. "
                "Mỗi kilôgam sản phẩm loại II cần $4\\text{ kg}$ nguyên liệu và $15$ giờ làm việc, đem lại mức lợi nhuận $30\\,000$ đồng. "
                "Xưởng có $200\\text{ kg}$ nguyên liệu và $1\\,200$ giờ làm việc. "
                "Hỏi xưởng nên sản xuất mỗi loại sản phẩm bao nhiêu kilôgam để đạt mức lợi nhuận lớn nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi số kilôgam sản phẩm loại I và sản phẩm loại II mà xưởng sản xuất lần lượt là $x$ (kg) và $y$ (kg), với $x \\ge 0,\\; y \\ge 0$.",
                        "Do xưởng có $200\\text{ kg}$ nguyên liệu và $1\\,200$ giờ làm việc nên ta có các điều kiện ràng buộc:",
                        "-- Về nguyên liệu: $2x + 4y \\le 200$, suy ra $x + 2y \\le 100$ (1).",
                        "-- Về thời gian làm việc: $30x + 15y \\le 1\\,200$, suy ra $2x + y \\le 80$ (2).",
                        st(
                            "Tổng lợi nhuận xưởng thu được (tính theo đơn vị nghìn đồng) là: $L = 40x + 30y$. "
                            "Ta phân tích $L$ theo hai vế trái của (1) và (2): "
                            "$L = 40x + 30y = \\dfrac{20}{3}(x + 2y) + \\dfrac{50}{3}(2x + y)$.",
                            0.25,
                        ),
                        "Từ (1) và (2), suy ra: "
                        "$L \\le \\dfrac{20}{3} \\cdot 100 + \\dfrac{50}{3} \\cdot 80 = \\dfrac{2\\,000 + 4\\,000}{3} = 2\\,000$ (nghìn đồng) $= 2\\,000\\,000$ (đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi và chỉ khi đồng thời xảy ra dấu ``$=$'' ở (1) và (2), tức là: "
                            "$\\begin{cases} x + 2y = 100 \\\\ 2x + y = 80 \\end{cases}$, "
                            "giải ra được $x = 20$ và $y = 40$ (thỏa mãn $x \\ge 0,\\; y \\ge 0$). "
                            "Vậy xưởng nên sản xuất $20\\text{ kg}$ sản phẩm loại I và $40\\text{ kg}$ sản phẩm loại II để đạt mức lợi nhuận cao nhất là $2\\,000\\,000$ đồng.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu tổ hợp tuyến tính $40x + 30y$ dưới hai ràng buộc nguyên liệu \\& thời gian", "VDC", 0.5, "Xã Đông Anh (2025–2026)"),
            ],
            "note": "HS phải lập được cả hai bất đẳng thức ràng buộc, phân tích đúng tổ hợp tuyến tính (hệ số dương) và chỉ rõ dấu bằng tại $(x; y) = (20; 40)$ mới cho trọn 0,5đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(16, DATA)
