#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 12 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_12.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-12/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Bình thủy tinh hình trụ (r = 5 cm, h = 20 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.68, line width=0.85pt]
  % Bình thủy tinh hình trụ đứng: bán kính vẽ rx=1.00, ry=0.25, cao h=2.10
  \fill[cyan!10] (-1.00,0) -- (-1.00,2.10) arc (180:360:1.00cm and 0.25cm) -- (1.00,0) arc (0:-180:1.00cm and 0.25cm);
  \fill[cyan!18] (0,2.10) ellipse (1.00cm and 0.25cm);
  % Đáy dưới: nửa sau nét đứt, nửa trước nét liền
  \draw[dashed, line width=0.7pt] (1.00,0) arc (0:180:1.00cm and 0.25cm);
  \draw (-1.00,0) arc (180:360:1.00cm and 0.25cm);
  % Hai đường sinh
  \draw (-1.00,0) -- (-1.00,2.10);
  \draw (1.00,0) -- (1.00,2.10);
  % Đáy trên
  \draw (0,2.10) ellipse (1.00cm and 0.25cm);
  % Bán kính đáy trên r = 5 cm
  \draw[dashed, line width=0.65pt] (0,2.10) -- (1.00,2.10);
  \fill (0,2.10) circle (1.3pt);
  \draw[<->, >=stealth, line width=0.65pt] (0,2.55) -- (1.00,2.55)
    node[midway, above, font=\footnotesize] {$r = 5\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (0,2.10) -- (0,2.60);
  \draw[densely dotted, line width=0.5pt] (1.00,2.10) -- (1.00,2.60);
  % Chiều cao h = 20 cm
  \draw[<->, >=stealth, line width=0.65pt] (1.48,0) -- (1.48,2.10)
    node[midway, right, font=\footnotesize] {$h = 20\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (1.00,0) -- (1.55,0);
  \draw[densely dotted, line width=0.5pt] (1.00,2.10) -- (1.55,2.10);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# Đường tròn (O; R = 2.6), M = (-5.6, 0), tiếp tuyến MA, MB, cát tuyến MCD
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def mul(k, a):
        return (k * a[0], k * a[1])

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    def cross(a, b):
        return a[0] * b[1] - a[1] * b[0]

    def norm(a):
        return math.hypot(a[0], a[1])

    def line_circle(p, q, radius):
        d = sub(q, p)
        a = dot(d, d)
        b = 2.0 * dot(p, d)
        c = dot(p, p) - radius * radius
        disc = b * b - 4.0 * a * c
        t1 = (-b - math.sqrt(disc)) / (2.0 * a)
        t2 = (-b + math.sqrt(disc)) / (2.0 * a)
        return add(p, mul(t1, d)), add(p, mul(t2, d))

    R = 2.6
    OM = 5.6
    O = (0.0, 0.0)
    M = (-OM, 0.0)
    alpha = math.acos(R / OM)
    A = (-R * math.cos(alpha), R * math.sin(alpha))
    B = (-R * math.cos(alpha), -R * math.sin(alpha))

    # Chọn C thuộc cung nhỏ AB (phía dưới OM) để các tia tỏa rộng, không chồng nhãn
    ang_C = math.pi + 0.32 * alpha
    C = (R * math.cos(ang_C), R * math.sin(ang_C))
    p1, p2 = line_circle(M, C, R)
    D = p2 if norm(sub(p1, C)) < 1e-6 else p1
    I = ((C[0] + D[0]) / 2.0, (C[1] + D[1]) / 2.0)

    q1, q2 = line_circle(B, I, R)
    H = q2 if norm(sub(q1, B)) < 1e-6 else q1

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert abs(dot(sub(O, A), sub(M, A))) < 1e-9
    assert abs(dot(sub(O, B), sub(M, B))) < 1e-9
    assert abs(dot(sub(O, I), sub(D, C))) < 1e-9
    assert abs(cross(sub(H, A), sub(D, C))) < 1e-9
    assert dot(sub(M, I), sub(A, H)) > 0

    K_mid = ((O[0] + M[0]) / 2.0, (O[1] + M[1]) / 2.0)
    r_om = OM / 2.0

    pts = {
        "O": (O[0], O[1], "above right=1pt"),
        "M": (M[0], M[1], "left=2pt"),
        "A": (A[0], A[1], "above=2pt"),
        "B": (B[0], B[1], "below=2pt"),
        "C": (C[0], C[1], "below left=2pt"),
        "D": (D[0], D[1], "below right=2pt"),
        "I": (I[0], I[1], "below right=1pt"),
        "H": (H[0], H[1], "right=2pt"),
    }
    segs = [
        ("M", "A"),
        ("M", "B"),
        ("M", "D"),
        ("O", "A"),
        ("O", "B"),
        ("O", "M"),
        ("O", "I"),
        ("B", "H"),
        ("A", "H"),
    ]
    dashed = [
        ("M", "H"),
        ("H", "D"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw[dashed, gray!70, line width=0.55pt] ({K_mid[0]:.3f},{K_mid[1]:.3f}) circle ({r_om:.3f});",
            "  " + vg(O, A, M, 0.17),
            "  " + vg(O, B, M, 0.17),
            "  " + vg(O, I, D, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.86, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Bảng số liệu Bài I.1 (40 số liệu cân nặng, xếp 10 cột x 4 hàng gọn gàng)
# ---------------------------------------------------------------------------
BANG_I1_THO = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|*{10}{c|}}\n\\hline\n"
    "$62$ & $59$ & $68$ & $53$ & $50$ & $57$ & $72$ & $65$ & $62$ & $58$ \\\\ \\hline\n"
    "$62$ & $52$ & $65$ & $69$ & $60$ & $52$ & $65$ & $63$ & $74$ & $68$ \\\\ \\hline\n"
    "$69$ & $53$ & $64$ & $67$ & $72$ & $74$ & $63$ & $56$ & $66$ & $66$ \\\\ \\hline\n"
    "$59$ & $68$ & $64$ & $69$ & $56$ & $72$ & $67$ & $58$ & $62$ & $60$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_I1_DA = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Cân nặng (kg)} & $[50; 55)$ & $[55; 60)$ & $[60; 65)$ & $[65; 70)$ & $[70; 75)$ & \\textbf{Cộng} \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $5$ & $7$ & $10$ & $13$ & $5$ & $40$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 12
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 12 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Cân nặng (đơn vị: kilogam) của $40$ học sinh lớp 9A được cho trong bảng sau:"
                + BANG_I1_THO
                + "\n"
                "Mẫu số liệu thống kê ở trên được ghép thành năm nhóm ứng với năm nửa khoảng "
                "$[50; 55)$, $[55; 60)$, $[60; 65)$, $[65; 70)$, $[70; 75)$. "
                "Lập bảng tần số ghép nhóm của mẫu số liệu ghép nhóm đó."
                + BR
                + "2) Một hộp có $20$ quả bóng được đánh số từ $1$ đến $20$, trong đó các quả bóng đánh số từ $1$ đến $10$ được sơn màu đỏ "
                "và các quả bóng còn lại được sơn màu xanh; các quả bóng có kích cỡ và khối lượng như nhau. "
                "Lấy ngẫu nhiên một quả bóng trong hộp. "
                "Tính xác suất của biến cố $A$: ``Quả bóng được lấy ra được sơn màu xanh và ghi số chia hết cho $3$''."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Đếm số học sinh thuộc hai nhóm đầu tiên: "
                            "nhóm $[50; 55)$ gồm $53;\\; 50;\\; 52;\\; 52;\\; 53$ có $5$ học sinh; "
                            "nhóm $[55; 60)$ gồm $59;\\; 57;\\; 58;\\; 56;\\; 59;\\; 56;\\; 58$ có $7$ học sinh.",
                            0.25,
                        ),
                        st(
                            "Đếm số học sinh thuộc hai nhóm tiếp theo: "
                            "nhóm $[60; 65)$ có $10$ học sinh; "
                            "nhóm $[65; 70)$ có $13$ học sinh.",
                            0.25,
                        ),
                        st(
                            "Nhóm $[70; 75)$ gồm $72;\\; 74;\\; 72;\\; 74;\\; 72$ có $5$ học sinh. "
                            "Kiểm tra tổng tần số: $5 + 7 + 10 + 13 + 5 = 40$ (đúng bằng cỡ mẫu $N = 40$).",
                            0.25,
                        ),
                        st(
                            "Ta có bảng tần số ghép nhóm của mẫu số liệu:" + BANG_I1_DA,
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Vì các quả bóng có kích cỡ và khối lượng như nhau và lấy ngẫu nhiên $1$ quả bóng trong hộp có $20$ quả nên "
                            "có $20$ kết quả có thể xảy ra và các kết quả này đồng khả năng.",
                            0.25,
                        ),
                        st(
                            "Các quả bóng màu xanh được đánh số từ $11$ đến $20$. "
                            "Trong đó các số chia hết cho $3$ là $12;\\; 15;\\; 18$, nên có $3$ kết quả thuận lợi cho biến cố $A$. "
                            "Vậy xác suất của biến cố $A$ là $P(A) = \\dfrac{3}{20}$ (hay $0{,}15$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1", "Lập bảng tần số ghép nhóm từ $40$ số liệu cân nặng", "NB", 1.0, "THCS Chu Văn An (2025–2026)"),
                ("I.2", "Tính xác suất biến cố thỏa mãn đồng thời $2$ điều kiện", "NB", 0.5, "THCS Ngô Sĩ Liên (2024–2025)"),
            ],
            "note": "Câu I.1: Sai tần số $1$ nhóm trừ 0,25đ; sai từ $2$ nhóm trở lên trừ 0,5đ. Câu I.2: Thiếu nhận xét đồng khả năng hoặc đếm thiếu số thuận lợi trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{x}{\\sqrt{x} + 1}$ và "
                "$B = \\dfrac{3}{\\sqrt{x} + 1} + \\dfrac{1}{1 - \\sqrt{x}} + \\dfrac{x + 5}{x - 1}$ "
                "với $x \\ge 0,\\; x \\neq 1$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 4$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 1}$."
                + BR
                + "3) Đặt $P = A \\cdot B$. Tìm tất cả các giá trị của $x$ thỏa mãn $P \\le 4$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 4$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 1$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{4}{\\sqrt{4} + 1} = \\dfrac{4}{2 + 1} = \\dfrac{4}{3}$. "
                            "Vậy khi $x = 4$ thì $A = \\dfrac{4}{3}$.",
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
                            "$B = \\dfrac{3}{\\sqrt{x} + 1} - \\dfrac{1}{\\sqrt{x} - 1} + \\dfrac{x + 5}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{3(\\sqrt{x} - 1) - (\\sqrt{x} + 1) + x + 5}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x + 2\\sqrt{x} + 1}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} + 1)^2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 1}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 1$, ta có: "
                        "$P = A \\cdot B = \\dfrac{x}{\\sqrt{x} + 1} \\cdot \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 1} = \\dfrac{x}{\\sqrt{x} - 1}$.",
                        st(
                            "Để $P \\le 4$ thì $\\dfrac{x}{\\sqrt{x} - 1} - 4 \\le 0$, suy ra "
                            "$\\dfrac{x - 4\\sqrt{x} + 4}{\\sqrt{x} - 1} \\le 0$, hay $\\dfrac{(\\sqrt{x} - 2)^2}{\\sqrt{x} - 1} \\le 0$.",
                            0.25,
                        ),
                        "Vì $(\\sqrt{x} - 2)^2 \\ge 0$ với mọi $x \\ge 0$ nên xét hai trường hợp:",
                        "-- Trường hợp 1: $(\\sqrt{x} - 2)^2 = 0$, suy ra $\\sqrt{x} = 2$, suy ra $x = 4$ (thỏa mãn ĐKXĐ).",
                        "-- Trường hợp 2: $(\\sqrt{x} - 2)^2 > 0$ (tức $x \\neq 4$), khi đó cần $\\sqrt{x} - 1 < 0$, "
                        "suy ra $\\sqrt{x} < 1$, suy ra $0 \\le x < 1$ (thỏa mãn ĐKXĐ).",
                        st(
                            "Kết hợp cả hai trường hợp, các giá trị của $x$ cần tìm là $0 \\le x < 1$ hoặc $x = 4$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 4$", "NB", 0.25, "PGD\\&ĐT Bắc Từ Liêm (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$ (đổi dấu mẫu)", "TH", 0.75, "PGD\\&ĐT Bắc Từ Liêm (2024–2025)"),
                ("II.3", "Giải bất phương trình $P \\le 4$ (lưu ý nghiệm rời $x = 4$)", "VD", 0.5, "PGD\\&ĐT Bắc Từ Liêm (2024–2025)"),
            ],
            "note": "Câu II.3: Học sinh bỏ sót trường hợp dấu bằng tại $x = 4$ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một khu vườn hình chữ nhật có chiều dài lớn hơn chiều rộng là $5\\text{ m}$. "
                "Người ta để một lối đi rộng $1\\text{ m}$ chạy xung quanh phía bên trong khu vườn. "
                "Phần đất còn lại dùng để trồng cây có diện tích $644\\text{ m}^2$. "
                "Tính chiều dài và chiều rộng của khu vườn đó."
                + BR
                + "2) Một mảnh vườn hình chữ nhật có chiều dài lớn hơn chiều rộng $15\\text{ m}$. "
                "Nếu giảm chiều dài $2\\text{ m}$ và tăng chiều rộng $3\\text{ m}$ thì diện tích mảnh vườn tăng thêm $44\\text{ m}^2$. "
                "Tính diện tích mảnh vườn ban đầu."
                + BR
                + "3) Cho phương trình $x^2 - 30x + 9 = 0$ (1). Gọi $x_1,\\; x_2$ là hai nghiệm của phương trình (1). "
                "Không giải phương trình, hãy tìm tất cả các giá trị của $m$ thỏa mãn: "
                "$m\\sqrt{x_1} = 9\\bigl|\\tfrac{1}{x_1} + \\tfrac{1}{x_2}\\bigr| - m\\sqrt{x_2}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi chiều rộng của khu vườn hình chữ nhật là $x$ (m; điều kiện: $x > 2$). "
                            "Khi đó chiều dài của khu vườn là $x + 5$ (m).",
                            0.25,
                        ),
                        st(
                            "Vì lối đi rộng $1\\text{ m}$ chạy xung quanh phía bên trong khu vườn nên phần đất trồng cây là hình chữ nhật có "
                            "chiều rộng $x - 2$ (m) và chiều dài $(x + 5) - 2 = x + 3$ (m).",
                            0.25,
                        ),
                        st(
                            "Vì diện tích phần đất trồng cây là $644\\text{ m}^2$ nên ta có phương trình: "
                            "$(x - 2)(x + 3) = 644$.",
                            0.25,
                        ),
                        "$x^2 + x - 6 = 644$, suy ra $x^2 + x - 650 = 0$.",
                        "Ta có $\\Delta = 1^2 - 4 \\cdot 1 \\cdot (-650) = 2\\,601 > 0$ và $\\sqrt{\\Delta} = 51$, "
                        "nên phương trình có hai nghiệm phân biệt: $x_1 = \\dfrac{-1 + 51}{2} = 25$ (thỏa mãn) và $x_2 = \\dfrac{-1 - 51}{2} = -26$ (loại).",
                        st(
                            "Với $x = 25$ thì chiều dài khu vườn là $25 + 5 = 30$ (m). "
                            "Vậy khu vườn có chiều dài $30\\text{ m}$ và chiều rộng $25\\text{ m}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi chiều dài và chiều rộng của mảnh vườn hình chữ nhật ban đầu lần lượt là $x$ (m) và $y$ (m), với điều kiện $x > 15,\\; y > 0$.",
                            0.25,
                        ),
                        "Vì chiều dài lớn hơn chiều rộng $15\\text{ m}$ nên ta có phương trình: $x - y = 15$ (1).",
                        st(
                            "Nếu giảm chiều dài $2\\text{ m}$ và tăng chiều rộng $3\\text{ m}$ thì chiều dài mới là $x - 2$ (m), "
                            "chiều rộng mới là $y + 3$ (m) và diện tích tăng thêm $44\\text{ m}^2$, nên ta có phương trình: "
                            "$(x - 2)(y + 3) = xy + 44$, suy ra $3x - 2y = 50$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x - y = 15 \\\\ 3x - 2y = 50 \\end{cases}$. "
                            "Nhân hai vế của (1) với $2$ được $2x - 2y = 30$; lấy (2) trừ vế theo vế cho phương trình này được $x = 20$.",
                            0.25,
                        ),
                        st(
                            "Thay $x = 20$ vào (1) ta được $y = 20 - 15 = 5$ (cả $x = 20,\\; y = 5$ đều thỏa mãn điều kiện). "
                            "Vậy diện tích mảnh vườn ban đầu là $20 \\cdot 5 = 100\\text{ (m}^2\\text{)}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - 30x + 9 = 0$ có $\\Delta' = (-15)^2 - 1 \\cdot 9 = 216 > 0$, nên phương trình luôn có hai nghiệm phân biệt $x_1,\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có $x_1 + x_2 = 30 > 0$ và $x_1 x_2 = 9 > 0$. "
                            "Do đó $x_1 > 0$ và $x_2 > 0$, nên $\\sqrt{x_1}$ và $\\sqrt{x_2}$ đều có nghĩa. "
                            "Ta có $(\\sqrt{x_1} + \\sqrt{x_2})^2 = x_1 + x_2 + 2\\sqrt{x_1 x_2} = 30 + 2\\sqrt{9} = 36$; "
                            "vì $\\sqrt{x_1} + \\sqrt{x_2} > 0$ nên $\\sqrt{x_1} + \\sqrt{x_2} = 6$.",
                            0.25,
                        ),
                        st(
                            "Biến đổi hệ thức đã cho: $m(\\sqrt{x_1} + \\sqrt{x_2}) = 9\\bigl|\\tfrac{x_1 + x_2}{x_1 x_2}\\bigr|$. "
                            "Thay $\\sqrt{x_1} + \\sqrt{x_2} = 6$, $x_1 + x_2 = 30$ và $x_1 x_2 = 9$ vào, ta được: "
                            "$6m = 9 \\cdot \\bigl|\\tfrac{30}{9}\\bigr| = 30$, suy ra $m = 5$. Vậy $m = 5$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình bậc hai: diện tích khu vườn có lối đi", "TH", 1.0, "Cụm THCS Quận Ba Đình (2024–2025)"),
                ("III.2", "Lập hệ phương trình: tăng giảm kích thước hình chữ nhật", "TH", 1.0, "THCS Thái Thịnh (2024–2025)"),
                ("III.3", "Định lí Viète: hệ thức chứa $\\sqrt{x_1},\\; \\sqrt{x_2}$ và trị tuyệt đối", "VD", 0.5, "THCS Lê Quý Đôn (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: Học sinh không kiểm tra $x_1 > 0,\\; x_2 > 0$ (để căn có nghĩa) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một bình thủy tinh dạng hình trụ có bán kính đáy $r = 5\\text{ cm}$, chiều cao $h = 20\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của bình không đáng kể; biết $1\\text{ lít} = 1\\,000\\text{ cm}^3$)}."
                + BR
                + "a) Tính thể tích của bình."
                + BR
                + "b) Biết lúc đầu bình không chứa gì bên trong. Nếu đổ $1{,}5\\text{ lít}$ nước vào trong bình thì bình đã đầy chưa? Vì sao?"
                + BR
                + "2) Cho đường tròn $(O; R)$ và một điểm $M$ cố định nằm ngoài đường tròn. Từ $M$ kẻ hai tiếp tuyến $MA$ và $MB$ với đường tròn $(O; R)$ "
                "($A,\\; B$ là các tiếp điểm). Lấy điểm $C$ bất kỳ thuộc cung nhỏ $AB$ ($C$ khác $A,\\; B$ và đường thẳng $MC$ không đi qua $O$). "
                "Đường thẳng $MC$ cắt đường tròn $(O; R)$ tại điểm thứ hai là $D$ ($C$ nằm giữa $M$ và $D$). Gọi $I$ là trung điểm của dây $CD$."
                + BR
                + "a) Chứng minh năm điểm $A,\\; B,\\; I,\\; O,\\; M$ cùng thuộc một đường tròn."
                + BR
                + "b) Gọi $H$ là giao điểm thứ hai của đường thẳng $BI$ với đường tròn $(O; R)$. Chứng minh $\\widehat{MOA} = \\widehat{AHB}$. Từ đó chứng minh $AH /\\!/ CD$."
                + BR
                + "c) Xác định vị trí điểm $C$ trên cung nhỏ $AB$ để diện tích tam giác $MHD$ lớn nhất."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.23",
                "caption": "Minh họa bình thủy tinh hình trụ (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Thể tích của bình thủy tinh hình trụ là: "
                            "$V = \\pi r^2 h \\approx 3{,}14 \\cdot 5^2 \\cdot 20 = 1\\,570\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích của bình xấp xỉ $1\\,570\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Đổi $1{,}5\\text{ lít} = 1{,}5 \\cdot 1\\,000 = 1\\,500\\text{ cm}^3$ "
                            "(hoặc $1\\,570\\text{ cm}^3 = 1{,}57\\text{ lít}$).",
                            0.25,
                        ),
                        st(
                            "Vì $1\\,500\\text{ cm}^3 < 1\\,570\\text{ cm}^3$ (tức $1{,}5\\text{ lít} < 1{,}57\\text{ lít}$) "
                            "nên khi đổ $1{,}5\\text{ lít}$ nước vào trong bình thì bình chưa đầy.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $MA,\\; MB$ là các tiếp tuyến của đường tròn $(O; R)$ tại $A,\\; B$ nên $OA \\perp MA$ và $OB \\perp MB$, "
                            "suy ra $\\widehat{OAM} = 90^\\circ$ và $\\widehat{OBM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle OCD$ có $OC = OD = R$ nên $\\triangle OCD$ cân tại $O$. "
                            "Vì $I$ là trung điểm của dây $CD$ (và đường thẳng $CD$ không đi qua $O$) nên đường trung tuyến $OI$ đồng thời là đường cao, "
                            "suy ra $OI \\perp CD$ tại $I$, tức $\\widehat{OIM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $K$ là trung điểm của đoạn thẳng $OM$. "
                            "Xét các tam giác vuông $OAM$ (vuông tại $A$), $OBM$ (vuông tại $B$) và $OIM$ (vuông tại $I$) có chung cạnh huyền $OM$, "
                            "nên đường trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền: $KA = KB = KI = KO = KM = \\dfrac{OM}{2}$.",
                            0.25,
                        ),
                        st(
                            "Vậy năm điểm $A,\\; B,\\; I,\\; O,\\; M$ cùng thuộc đường tròn tâm $K$ đường kính $OM$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\widehat{MOA} = \\widehat{AHB}$ (0,75đ).}",
                        st(
                            "Vì $MA,\\; MB$ là hai tiếp tuyến của $(O; R)$ cắt nhau tại $M$ nên $OM$ là tia phân giác của $\\widehat{AOB}$, "
                            "suy ra $\\widehat{MOA} = \\widehat{MOB} = \\dfrac{1}{2}\\widehat{AOB}$.",
                            0.25,
                        ),
                        st(
                            "Vì $I$ là trung điểm dây $CD$ nên $I$ nằm bên trong đường tròn $(O; R)$; do $C$ thuộc cung nhỏ $AB$ nên giao điểm thứ hai $H$ "
                            "của tia $BI$ với $(O; R)$ nằm trên cung lớn $AB$. "
                            "Xét đường tròn $(O; R)$, góc nội tiếp $\\widehat{AHB}$ và góc ở tâm $\\widehat{AOB}$ cùng chắn cung nhỏ $AB$, "
                            "nên $\\widehat{AHB} = \\dfrac{1}{2}\\widehat{AOB}$.",
                            0.25,
                        ),
                        st(
                            "Từ hai đẳng thức trên suy ra $\\widehat{MOA} = \\widehat{AHB}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $AH /\\!/ CD$ (0,75đ).}",
                        st(
                            "Theo câu 2a, năm điểm $A,\\; B,\\; I,\\; O,\\; M$ cùng thuộc đường tròn đường kính $OM$. "
                            "Vì toàn bộ đường tròn $(O; R)$ (chứa điểm $I$ và tâm $O$) nằm cùng một phía đối với tiếp tuyến $MB$, "
                            "nên hai góc nội tiếp $\\widehat{MIB}$ và $\\widehat{MOB}$ của đường tròn đường kính $OM$ cùng chắn cung $MB$. "
                            "Suy ra $\\widehat{MIB} = \\widehat{MOB}$.",
                            0.25,
                        ),
                        st(
                            "Kết hợp với $\\widehat{MOB} = \\widehat{MOA} = \\widehat{AHB}$ (chứng minh ở Ý 1), "
                            "ta suy ra $\\widehat{MIB} = \\widehat{AHB}$.",
                            0.25,
                        ),
                        st(
                            "Mà $\\widehat{MIB}$ và $\\widehat{AHB}$ là hai góc ở vị trí đồng vị (do $I$ nằm giữa $B$ và $H$, hai tia $IM$ và $HA$ cùng nằm về một phía đối với đường thẳng $BH$), "
                            "suy ra $MI /\\!/ AH$, hay $AH /\\!/ CD$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        st(
                            "Vì $AH /\\!/ CD$ (theo câu 2b) nên $AH /\\!/ MD$. "
                            "Do đó khoảng cách từ $H$ đến đường thẳng $MD$ bằng khoảng cách từ $A$ đến đường thẳng $MD$, "
                            "suy ra $S_{\\triangle MHD} = S_{\\triangle MAD}$ (cùng đáy $MD$ và cùng chiều cao tương ứng).",
                            0.25,
                        ),
                        "Kẻ $DK \\perp MA$ tại $K$. Khi đó $S_{\\triangle MAD} = \\dfrac{1}{2} \\cdot MA \\cdot DK$. "
                        "Vì $M$ và đường tròn $(O; R)$ cố định nên độ dài tiếp tuyến $MA$ không đổi; do đó $S_{\\triangle MHD}$ lớn nhất khi và chỉ khi $DK$ lớn nhất.",
                        "Xét $\\triangle DKA$ vuông tại $K$ (hoặc khi $K \\equiv A$) có $DK \\le DA$; "
                        "lại có $DA$ là dây của đường tròn $(O; R)$ nên $DA \\le 2R$. "
                        "Suy ra $DK \\le 2R$, do đó $S_{\\triangle MHD} \\le \\dfrac{1}{2} \\cdot MA \\cdot 2R = R \\cdot MA$ (không đổi).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $K \\equiv A$ và $DA = 2R$, tức $AD$ là đường kính của đường tròn $(O; R)$ (khi đó $AD \\perp MA$ tại $A$). "
                            "Vậy để diện tích $\\triangle MHD$ lớn nhất thì điểm $C$ là giao điểm thứ hai của đường thẳng $MD$ với đường tròn $(O; R)$ "
                            "(thuộc cung nhỏ $AB$), trong đó $D$ là điểm đối xứng với $A$ qua tâm $O$ (tức $AD$ là đường kính của $(O; R)$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính thể tích bình thủy tinh hình trụ", "NB", 0.5, "THCS Sài Đồng (2024–2025)"),
                ("IV.1b", "Đổi đơn vị $\\text{lít} \\leftrightarrow \\text{cm}^3$ và so sánh sức chứa", "TH", 0.5, "THCS Sài Đồng (2024–2025)"),
                ("IV.2a", "Chứng minh năm điểm $A, B, I, O, M$ cùng thuộc một đường tròn", "TH", 1.0, "THCS Ngọc Thụy (2025–2026)"),
                ("IV.2b", "Chứng minh $\\widehat{MOA} = \\widehat{AHB}$ và $AH /\\!/ CD$", "VD", 1.5, "THCS Ngọc Thụy (2025–2026)"),
                ("IV.2c", "Tìm vị trí điểm $C$ để diện tích $\\triangle MHD$ lớn nhất", "VDC", 0.5, "THCS Ngọc Thụy (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý c học sinh nêu tương đương $C$ là hình chiếu vuông góc của $A$ lên $MD$ với $AD$ là đường kính $(O; R)$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một cửa hàng bán $3$ loại trái cây: táo, cam và quýt. "
                "Mỗi ngày, số lượng hộp quả táo, hộp quả cam và hộp quả quýt nhập về được ký hiệu lần lượt là $x,\\; y,\\; z$ ($x,\\; y,\\; z$ là các số tự nhiên). "
                "Cửa hàng có các thông tin và điều kiện như sau:"
                + BR
                + "1) Chi phí nhập mỗi hộp quả táo là $100\\,000$ đồng, mỗi hộp quả cam là $200\\,000$ đồng và mỗi hộp quả quýt là $100\\,000$ đồng."
                + BR
                + "2) Tổng chi phí nhập không được vượt quá $1\\,000\\,000$ đồng."
                + BR
                + "3) Cửa hàng phải nhập đủ cả $3$ loại trái cây."
                + BR
                + "4) Cửa hàng cần nhập ít nhất $3$ hộp quả táo và cam cộng lại."
                + BR
                + "Lợi nhuận (lãi) thu về từ việc bán mỗi loại trái cây là $200\\,000$ đồng cho mỗi hộp quả táo, $300\\,000$ đồng cho mỗi hộp quả cam và $100\\,000$ đồng cho mỗi hộp quả quýt. "
                "Giả định rằng tất cả số trái cây nhập về đều được bán hết trong ngày, hãy chỉ ra phương án nhập hàng giúp cửa hàng có được lợi nhuận lớn nhất."
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Vì cửa hàng phải nhập đủ cả $3$ loại trái cây nên $x,\\; y,\\; z \\in \\mathbb{N}^*$ (tức $x \\ge 1,\\; y \\ge 1,\\; z \\ge 1$).",
                        "Tổng chi phí nhập hàng không vượt quá $1\\,000\\,000$ đồng nên $100\\,000x + 200\\,000y + 100\\,000z \\le 1\\,000\\,000$, "
                        "suy ra $x + 2y + z \\le 10$ (1). Ngoài ra theo điều kiện (4), ta có $x + y \\ge 3$ (2).",
                        st(
                            "Gọi $L$ (đơn vị: trăm nghìn đồng) là tổng lợi nhuận thu được trong ngày. Ta có: "
                            "$L = 2x + 3y + z = 2(x + 2y + z) - y - z$.",
                            0.25,
                        ),
                        "Vì $x + 2y + z \\le 10$, $y \\ge 1$ và $z \\ge 1$ nên: "
                        "$L = 2(x + 2y + z) - y - z \\le 2 \\cdot 10 - 1 - 1 = 18$ (trăm nghìn đồng) $= 1\\,800\\,000$ (đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi đồng thời: $x + 2y + z = 10$, $y = 1$ và $z = 1$, suy ra $x = 10 - 2 \\cdot 1 - 1 = 7$. "
                            "Kiểm tra điều kiện (2): $x + y = 7 + 1 = 8 \\ge 3$ (thỏa mãn), và $x,\\; y,\\; z \\in \\mathbb{N}^*$. "
                            "Vậy để lợi nhuận lớn nhất (đạt $1\\,800\\,000$ đồng), cửa hàng cần nhập $7$ hộp quả táo, $1$ hộp quả cam và $1$ hộp quả quýt.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu lợi nhuận nguyên $3$ biến $x, y, z$ bằng đánh giá bất đẳng thức", "VDC", 0.5, "THCS Cầu Giấy (2025–2026)"),
            ],
            "note": "Học sinh phải chỉ rõ dấu bằng xảy ra tại $(x; y; z) = (7; 1; 1)$ và kiểm tra đủ tất cả các điều kiện (kể cả $x + y \\ge 3$) mới cho trọn 0,5đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(12, DATA)
