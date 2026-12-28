#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 17 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_17.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-17/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Trục lăn sơn hình trụ (d = 6 cm, h = 25 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.72, line width=0.85pt]
  % Ống lăn sơn hình trụ nằm ngang: dài 3.2, bán kính vẽ ry=0.50, rx=0.20
  % Nền thân ống
  \fill[gray!18] (0,-0.50) -- (3.2,-0.50) arc (-90:90:0.20cm and 0.50cm) -- (0,0.50) arc (90:270:0.20cm and 0.50cm);
  \fill[gray!30] (0,0) ellipse (0.20cm and 0.50cm);
  % Lỗ trục bên trong mặt trái
  \fill[gray!55] (0,0) ellipse (0.07cm and 0.17cm);
  % Mặt đáy trái (nhìn thấy)
  \draw (0,0) ellipse (0.20cm and 0.50cm);
  % Hai đường sinh trên và dưới
  \draw (0,0.50) -- (3.2,0.50);
  \draw (0,-0.50) -- (3.2,-0.50);
  % Mặt đáy phải: nửa trước nét liền, nửa sau nét đứt
  \draw (3.2,-0.50) arc (-90:90:0.20cm and 0.50cm);
  \draw[dashed, line width=0.65pt] (3.2,0.50) arc (90:270:0.20cm and 0.50cm);
  % Khung kim loại và tay cầm
  \draw[line width=1.1pt, gray!70!black] (3.35,0) -- (3.72,0) -- (3.72,-0.72) -- (4.12,-1.02);
  \draw[line width=3.8pt, rounded corners=2pt, black!75] (4.08,-0.99) -- (4.70,-1.46);
  % Kích thước chiều dài trục 25 cm
  \draw[<->, >=stealth, line width=0.65pt] (0,0.88) -- (3.2,0.88)
    node[midway, above, font=\footnotesize] {$25\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (0,0.50) -- (0,0.95);
  \draw[densely dotted, line width=0.5pt] (3.2,0.50) -- (3.2,0.95);
  % Kích thước đường kính 6 cm
  \draw[<->, >=stealth, line width=0.65pt] (-0.56,-0.50) -- (-0.56,0.50)
    node[midway, left, font=\footnotesize] {$6\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (0,0.50) -- (-0.63,0.50);
  \draw[densely dotted, line width=0.5pt] (0,-0.50) -- (-0.63,-0.50);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (A=124°, B=210°, C=330°)
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def mul(k, a):
        return (k * a[0], k * a[1])

    def mid(a, b):
        return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)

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

    def foot(p, a, b):
        ab = sub(b, a)
        t = dot(sub(p, a), ab) / dot(ab, ab)
        return add(a, mul(t, ab))

    def circumcenter(a, b, c):
        ax, ay = a
        bx, by = b
        cx, cy = c
        d_val = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d_val
        uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d_val
        return (ux, uy)

    def line_circle_other(p_on, p2, center, r):
        dx, dy = sub(p2, p_on)
        fx, fy = sub(p_on, center)
        t = -2.0 * (fx * dx + fy * dy) / (dx * dx + dy * dy)
        return add(p_on, mul(t, (dx, dy)))

    R = 3.2
    pt = lambda deg: (R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg)))
    O = (0.0, 0.0)
    A = pt(124)
    B = pt(210)
    C = pt(330)
    Ap = (-A[0], -A[1])
    D = foot(A, B, C)
    E = foot(C, A, B)
    H = intersect(A, D, C, E)
    M = mid(B, C)
    I = line_circle_other(Ap, H, O, R)
    O_bme = circumcenter(B, M, E)
    r_bme = dist(O_bme, M)
    N = line_circle_other(M, A, O_bme, r_bme)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert dist(A, B) < dist(A, C)
    assert abs((I[0] - H[0]) * (Ap[1] - H[1]) - (I[1] - H[1]) * (Ap[0] - H[0])) < 1e-9
    assert abs(dot(sub(H, N), sub(A, M))) < 1e-9
    assert abs((dist(A, I) / dist(M, I)) * (dist(A, D) / dist(M, D)) - dist(A, N) / dist(M, N)) < 1e-9

    pts = {
        "O": (O[0], O[1], "right"),
        "A": (A[0], A[1], "above left"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "D": (D[0], D[1], "above left"),
        "E": (E[0], E[1], "left"),
        "H": (H[0], H[1], "above right=4pt and 0pt"),
        "M": (M[0], M[1], "above right"),
        "I": (I[0], I[1], "left"),
        "N": (N[0], N[1], "above right"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "D"),
        ("C", "E"),
        ("A", "M"),
        ("A", "I"),
        ("H", "N"),
    ]
    dashed = [
        ("B", "H"),
        ("E", "N"),
    ]
    extra = "\n".join(
        [
            f"  \\coordinate (Ap) at ({Ap[0]:.3f},{Ap[1]:.3f});",
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw[dashed, gray!70, line width=0.6pt] ({O_bme[0]:.3f},{O_bme[1]:.3f}) circle ({r_bme:.3f});",
            "  \\draw (A)--(Ap);",
            "  \\draw (I)--(Ap);",
            "  \\draw[dashed] (B)--(Ap);",
            "  \\draw[dashed] (C)--(Ap);",
            "  \\fill (Ap) circle (1.5pt);\\node[below right] at (Ap) {$A'$};",
            "  " + vg(A, D, C, 0.16),
            "  " + vg(C, E, A, 0.16),
            "  " + vg(A, I, M, 0.16),
            "  " + vg(H, N, A, 0.15),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.90, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 17
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|l|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Trình độ (Khung 6 bậc)} & A1 (Bậc 1) & A2 (Bậc 2) & B1 (Bậc 3) & B2 (Bậc 4) & C1 (Bậc 5) & C2 (Bậc 6) \\\\ \\hline\n"
    "\\textbf{Cấp độ} & \\multicolumn{2}{c|}{Sơ cấp} & \\multicolumn{2}{c|}{Trung cấp} & \\multicolumn{2}{c|}{Cao cấp} \\\\ \\hline\n"
    "\\textbf{Số sinh viên (tần số)} & $45$ & $75$ & $210$ & $95$ & $5$ & $0$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 17 (Chặng 3 — Thực chiến \\& chống mất điểm oan) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Một trường đại học trên địa bàn Thành phố Hà Nội tổ chức khảo sát trình độ tiếng Anh "
                "của sinh viên cuối năm thứ nhất theo Khung năng lực ngoại ngữ 6 bậc, kết quả thu được ở bảng tần số sau:"
                + BANG_I1
                + "\n"
                "a) Tính số sinh viên cuối năm thứ nhất đã đạt trình độ tiếng Anh từ mức B1 trở lên."
                + BR
                + "b) Tính tỉ số phần trăm của số sinh viên cuối năm thứ nhất đạt trình độ tiếng Anh từ mức B1 trở lên "
                "so với tổng số sinh viên cuối năm thứ nhất tham gia khảo sát \\textit{(làm tròn kết quả đến hàng phần mười)}."
                + BR
                + "2) Trong một hộp đựng $15$ tấm thẻ giống hệt nhau (cùng kích thước và khối lượng), được đánh số từ $1$ đến $15$ "
                "(hai tấm thẻ khác nhau ghi hai số khác nhau). An rút ngẫu nhiên một tấm thẻ trong hộp. "
                "Tính xác suất của biến cố $A$: ``An rút được tấm thẻ ghi số chia hết cho $3$ và không vượt quá $10$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Số sinh viên cuối năm thứ nhất đạt trình độ tiếng Anh từ mức B1 trở lên (gồm các bậc B1, B2, C1, C2) là: "
                            "$210 + 95 + 5 + 0 = 310$ (sinh viên).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Tổng số sinh viên cuối năm thứ nhất tham gia khảo sát là: "
                            "$N = 45 + 75 + 210 + 95 + 5 + 0 = 430$ (sinh viên).",
                            0.25,
                        ),
                        st(
                            "Tỉ số phần trăm của số sinh viên đạt trình độ tiếng Anh từ mức B1 trở lên so với tổng số sinh viên tham gia khảo sát là: "
                            "$\\dfrac{310}{430} \\cdot 100\\% \\approx 72{,}1\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Vì các tấm thẻ giống hệt nhau nên có $15$ kết quả có thể khi rút ngẫu nhiên một tấm thẻ và các kết quả này đồng khả năng: "
                            "$\\Omega = \\{1;\\; 2;\\; 3;\\; \\dots;\\; 15\\}$, suy ra $n(\\Omega) = 15$.",
                            0.25,
                        ),
                        st(
                            "Các số từ $1$ đến $15$ chia hết cho $3$ và không vượt quá $10$ là $3;\\; 6;\\; 9$, nên biến cố $A$ có $3$ kết quả thuận lợi. "
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{3}{15} = \\dfrac{1}{5} = 0{,}2$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc bảng tần số, tính số lượng từ mức B1 trở lên", "NB", 0.5, "PGD\\&ĐT Gia Lâm (2024–2025)"),
                ("I.1b", "Tính cỡ mẫu và tỉ số phần trăm nhóm gộp", "NB", 0.5, "PGD\\&ĐT Gia Lâm (2024–2025)"),
                ("I.2", "Tính xác suất biến cố cổ điển (rút thẻ chia hết cho 3, $\\le 10$)", "TH", 0.5, "THCS Mỹ Đình 1 (2025–2026)"),
            ],
            "note": "Câu I.1b: HS viết $\\dfrac{310}{430} \\cdot 100\\% = 72{,}093\\dots\\% \\approx 72{,}1\\%$ vẫn cho điểm tối đa; làm tròn sai hoặc thiếu đơn vị \\% trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{2\\sqrt{x} - 6}{x - 2\\sqrt{x}} - \\dfrac{2}{2 - \\sqrt{x}} + \\dfrac{\\sqrt{x} - 3}{\\sqrt{x}}$ và "
                "$B = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 1}$ "
                "với $x > 0,\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $B$ khi $x = 9$."
                + BR
                + "2) Chứng minh $A = \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} - 2}$."
                + BR
                + "3) Đặt $P = A \\cdot B$. Tìm tất cả các số nguyên $x$ để $\\sqrt{P} < \\dfrac{2}{3}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x > 0,\\; x \\neq 4$) vào biểu thức $B$, ta được: "
                            "$B = \\dfrac{\\sqrt{9} - 2}{\\sqrt{9} + 1} = \\dfrac{3 - 2}{3 + 1} = \\dfrac{1}{4}$. "
                            "Vậy khi $x = 9$ thì $B = \\dfrac{1}{4}$.",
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
                            "$A = \\dfrac{2\\sqrt{x} - 6}{\\sqrt{x}(\\sqrt{x} - 2)} + \\dfrac{2}{\\sqrt{x} - 2} + \\dfrac{\\sqrt{x} - 3}{\\sqrt{x}}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{2\\sqrt{x} - 6 + 2\\sqrt{x} + (\\sqrt{x} - 3)(\\sqrt{x} - 2)}{\\sqrt{x}(\\sqrt{x} - 2)} "
                            "= \\dfrac{4\\sqrt{x} - 6 + x - 5\\sqrt{x} + 6}{\\sqrt{x}(\\sqrt{x} - 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{x - \\sqrt{x}}{\\sqrt{x}(\\sqrt{x} - 2)} = \\dfrac{\\sqrt{x}(\\sqrt{x} - 1)}{\\sqrt{x}(\\sqrt{x} - 2)} "
                            "= \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} - 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x > 0,\\; x \\neq 4$, ta có: "
                        "$P = A \\cdot B = \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} - 2} \\cdot \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 1} = \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} + 1}$.",
                        st(
                            "Để $\\sqrt{P}$ xác định thì $P \\ge 0$, hay $\\dfrac{\\sqrt{x} - 1}{\\sqrt{x} + 1} \\ge 0$. "
                            "Vì $\\sqrt{x} + 1 > 0$ với mọi $x > 0$ nên $\\sqrt{x} - 1 \\ge 0$, suy ra $\\sqrt{x} \\ge 1$, suy ra $x \\ge 1$.",
                            0.25,
                        ),
                        "Với $x \\ge 1,\\; x \\neq 4$, bất phương trình $\\sqrt{P} < \\dfrac{2}{3}$ kéo theo $P < \\dfrac{4}{9}$, hay "
                        "$\\dfrac{\\sqrt{x} - 1}{\\sqrt{x} + 1} - \\dfrac{4}{9} < 0$.",
                        "$\\dfrac{9(\\sqrt{x} - 1) - 4(\\sqrt{x} + 1)}{9(\\sqrt{x} + 1)} < 0$, hay $\\dfrac{5\\sqrt{x} - 13}{9(\\sqrt{x} + 1)} < 0$.",
                        "Vì $9(\\sqrt{x} + 1) > 0$ với mọi $x > 0$ nên $5\\sqrt{x} - 13 < 0$, suy ra $\\sqrt{x} < \\dfrac{13}{5}$, suy ra $x < \\dfrac{169}{25} = 6{,}76$.",
                        st(
                            "Kết hợp điều kiện $x \\ge 1,\\; x \\neq 4$ và $x$ là số nguyên, ta được $x \\in \\{1;\\; 2;\\; 3;\\; 5;\\; 6\\}$. "
                            "Vậy các số nguyên $x$ cần tìm là $1;\\; 2;\\; 3;\\; 5;\\; 6$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức $B$ tại $x = 9$", "NB", 0.25, "THCS Ngọc Lâm (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $A$", "TH", 0.75, "THCS Ngọc Lâm (2024–2025)"),
                ("II.3", "Tìm $x \\in \\mathbb{Z}$ thỏa mãn $\\sqrt{P} < \\dfrac{2}{3}$ (kèm ĐK $P \\ge 0,\\; x \\neq 4$)", "VD", 0.5, "THCS Ngọc Lâm (2024–2025)"),
            ],
            "note": "Câu II.3: Nếu HS quên điều kiện $P \\ge 0$ (lấy thêm $x = 0$) hoặc quên loại $x = 4$ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Để tham dự giải Bóng rổ, bạn Minh đi xe đạp từ nhà đến sân thi đấu trên quãng đường dài $6\\text{ km}$. "
                "Khi từ sân thi đấu trở về nhà, bạn vẫn đi theo con đường cũ nhưng đã tăng vận tốc thêm $3\\text{ km/h}$. "
                "Biết rằng tổng thời gian đạp xe cả khi đi và khi về của bạn là $54$ phút "
                "\\textit{(giả sử vận tốc lúc đi và vận tốc lúc về của bạn Minh đều không đổi trên suốt quãng đường)}. "
                "Tính vận tốc của bạn Minh khi đi từ nhà đến sân thi đấu."
                + BR
                + "2) Một phòng họp có một số dãy ghế và số ghế trong mỗi dãy là như nhau. "
                "Nếu bớt đi $2$ dãy ghế và mỗi dãy còn lại xếp thêm $3$ ghế thì tổng số ghế trong phòng giảm đi $6$ ghế. "
                "Nếu tăng thêm $1$ dãy ghế và mỗi dãy bớt đi $2$ ghế thì tổng số ghế trong phòng giảm đi $12$ ghế. "
                "Tính tổng số ghế trong phòng họp lúc ban đầu."
                + BR
                + "3) Biết phương trình bậc hai $x^2 - 5x - 2 = 0$ có hai nghiệm $x_1$ và $x_2$. "
                "Tìm tất cả các giá trị của $m$ thỏa mãn $(x_1 - m)^2 - 2mx_2 \\ge m^2 - x_2^2$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Đổi $54\\text{ phút} = \\dfrac{54}{60}\\text{ giờ} = \\dfrac{9}{10}\\text{ giờ}$. "
                            "Gọi vận tốc của bạn Minh khi đi từ nhà đến sân thi đấu là $x$ (km/h; điều kiện: $x > 0$).",
                            0.25,
                        ),
                        "Vận tốc của bạn Minh khi trở về nhà là $x + 3$ (km/h).",
                        "Thời gian lúc đi là $\\dfrac{6}{x}$ (giờ) và thời gian lúc về là $\\dfrac{6}{x + 3}$ (giờ).",
                        st(
                            "Vì tổng thời gian đạp xe cả đi và về là $\\dfrac{9}{10}$ giờ nên ta có phương trình: "
                            "$\\dfrac{6}{x} + \\dfrac{6}{x + 3} = \\dfrac{9}{10}$.",
                            0.25,
                        ),
                        "Chia hai vế cho $3$: $\\dfrac{2}{x} + \\dfrac{2}{x + 3} = \\dfrac{3}{10}$.",
                        st(
                            "Quy đồng và khử mẫu (với $x > 0$): $20(x + 3) + 20x = 3x(x + 3)$, suy ra "
                            "$3x^2 - 31x - 60 = 0$.",
                            0.25,
                        ),
                        "Ta có $\\Delta = (-31)^2 - 4 \\cdot 3 \\cdot (-60) = 961 + 720 = 1681 = 41^2 > 0$.",
                        "Phương trình có hai nghiệm phân biệt: $x_1 = \\dfrac{31 + 41}{6} = 12$ (thỏa mãn điều kiện) "
                        "và $x_2 = \\dfrac{31 - 41}{6} = -\\dfrac{5}{3}$ (loại).",
                        st(
                            "Vậy vận tốc của bạn Minh khi đi từ nhà đến sân thi đấu là $12\\text{ km/h}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số dãy ghế ban đầu là $x$ (dãy) và số ghế trong mỗi dãy ban đầu là $y$ (ghế), "
                            "với $x,\\; y \\in \\mathbb{N}^*,\\; x > 2,\\; y > 2$. Khi đó tổng số ghế ban đầu là $xy$ (ghế).",
                            0.25,
                        ),
                        "Nếu bớt đi $2$ dãy và mỗi dãy xếp thêm $3$ ghế thì tổng số ghế giảm $6$ ghế, ta có phương trình: "
                        "$(x - 2)(y + 3) = xy - 6$, rút gọn được $3x - 2y = 0$ (1).",
                        st(
                            "Nếu tăng thêm $1$ dãy và mỗi dãy bớt đi $2$ ghế thì tổng số ghế giảm $12$ ghế, ta có phương trình: "
                            "$(x + 1)(y - 2) = xy - 12$, rút gọn được $-2x + y = -10$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} 3x - 2y = 0 \\\\ -2x + y = -10 \\end{cases}$.",
                            0.25,
                        ),
                        "Từ (2) suy ra $y = 2x - 10$. Thay vào (1): $3x - 2(2x - 10) = 0$, suy ra $-x + 20 = 0$, suy ra $x = 20$.",
                        st(
                            "Thay $x = 20$ vào $y = 2x - 10$ ta được $y = 30$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy tổng số ghế trong phòng họp lúc ban đầu là $20 \\cdot 30 = 600$ (ghế).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Xét phương trình $x^2 - 5x - 2 = 0$ có $\\Delta = (-5)^2 - 4 \\cdot 1 \\cdot (-2) = 25 + 8 = 33 > 0$, "
                            "nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$. "
                            "Theo định lí Viète, ta có $x_1 + x_2 = 5$ và $x_1 x_2 = -2$.",
                            0.25,
                        ),
                        "Biến đổi bất phương trình đã cho: "
                        "$(x_1 - m)^2 - 2mx_2 \\ge m^2 - x_2^2$, suy ra $x_1^2 - 2mx_1 + m^2 - 2mx_2 \\ge m^2 - x_2^2$.",
                        "Suy ra $x_1^2 + x_2^2 - 2m(x_1 + x_2) \\ge 0$, hay $(x_1 + x_2)^2 - 2x_1 x_2 - 2m(x_1 + x_2) \\ge 0$.",
                        st(
                            "Thay $x_1 + x_2 = 5$ và $x_1 x_2 = -2$ vào bất phương trình trên: "
                            "$5^2 - 2(-2) - 2m \\cdot 5 \\ge 0$, suy ra $29 - 10m \\ge 0$, suy ra $m \\le \\dfrac{29}{10}$. "
                            "Vậy các giá trị cần tìm là $m \\le \\dfrac{29}{10}$ (hay $m \\le 2{,}9$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán chuyển động đi – về", "TH", 1.0, "PGD\\&ĐT Tây Hồ (2024–2025)"),
                ("III.2", "Lập hệ phương trình: bài toán sắp xếp dãy ghế phòng họp", "TH", 1.0, "THCS Giảng Võ 2 (2025–2026)"),
                ("III.3", "Định lí Viète: tìm $m$ thỏa mãn bất phương trình chứa $x_1,\\; x_2$", "VD", 0.5, "Phường Ba Đình (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.2: HS tìm ra $x = 20,\\; y = 30$ nhưng quên tính tích $600$ ghế trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một cái trục lăn sơn có dạng hình trụ với đường kính ống là $6\\text{ cm}$ và chiều dài trục là $25\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$ và coi diện tích phần sơn không bị chồng lấn giữa các vòng lăn)}."
                + BR
                + "a) Tính diện tích xung quanh của trục lăn sơn."
                + BR
                + "b) Tính số tiền phải trả sau khi lăn hết $2\\,000$ vòng sơn liên tiếp, biết cứ $1\\text{ m}^2$ hết $16\\,800$ đồng chi phí."
                + BR
                + "2) Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O; R)$ ($AB < AC$). "
                "Các đường cao $AD$ và $CE$ của tam giác $ABC$ cắt nhau tại $H$. "
                "Gọi $M$ là trung điểm của $BC$. Tia $MH$ cắt đường tròn $(O; R)$ tại $I$. "
                "Kẻ đường kính $AA'$ của đường tròn $(O; R)$."
                + BR
                + "a) Chứng minh tứ giác $BDHE$ nội tiếp."
                + BR
                + "b) Chứng minh ba điểm $I,\\; H,\\; A'$ thẳng hàng."
                + BR
                + "c) Đường tròn ngoại tiếp tam giác $BME$ cắt đường thẳng $AM$ tại điểm thứ hai là $N$ ($N \\neq M$). "
                "Chứng minh $\\dfrac{AI}{MI} \\cdot \\dfrac{AD}{MD} = \\dfrac{AN}{MN}$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.28",
                "caption": "Minh họa trục lăn sơn hình trụ (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính đáy của trục lăn sơn hình trụ là: $r = \\dfrac{6}{2} = 3\\text{ (cm)}$.",
                        st(
                            "Diện tích xung quanh của trục lăn sơn là: "
                            "$S_{xq} = 2\\pi r h \\approx 2 \\cdot 3{,}14 \\cdot 3 \\cdot 25 = 471\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích xung quanh của trục lăn sơn xấp xỉ $471\\text{ cm}^2$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Diện tích sơn được sau khi lăn hết $2\\,000$ vòng liên tiếp là: "
                            "$S = 2\\,000 \\cdot 471 = 942\\,000\\text{ (cm}^2\\text{)} = 94{,}2\\text{ (m}^2\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Số tiền phải trả là: $94{,}2 \\cdot 16\\,800 = 1\\,582\\,560$ (đồng). "
                            "Vậy số tiền phải trả xấp xỉ $1\\,582\\,560$ đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $AD$ và $CE$ là các đường cao của $\\triangle ABC$ nên $AD \\perp BC$ tại $D$ và $CE \\perp AB$ tại $E$, "
                            "suy ra $\\widehat{BDH} = 90^\\circ$ và $\\widehat{BEH} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $K$ là trung điểm của đoạn thẳng $BH$. Xét $\\triangle BDH$ vuông tại $D$ có $DK$ là đường trung tuyến ứng với cạnh huyền $BH$, "
                            "nên $KB = KH = KD = \\dfrac{BH}{2}$. Do đó điểm $D$ thuộc đường tròn đường kính $BH$ tâm $K$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle BEH$ vuông tại $E$ có $EK$ là đường trung tuyến ứng với cạnh huyền $BH$, "
                            "nên $KB = KH = KE = \\dfrac{BH}{2}$. Do đó điểm $E$ thuộc đường tròn đường kính $BH$ tâm $K$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $B,\\; D,\\; H,\\; E$ cùng thuộc đường tròn tâm $K$ đường kính $BH$. "
                            "Vậy tứ giác $BDHE$ nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        st(
                            "Vì $AA'$ là đường kính của đường tròn $(O; R)$ và $B,\\; C \\in (O; R)$ nên "
                            "$\\widehat{ABA'} = 90^\\circ$ và $\\widehat{ACA'} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), "
                            "suy ra $A'B \\perp AB$ và $A'C \\perp AC$.",
                            0.25,
                        ),
                        st(
                            "Vì $CE \\perp AB$ (giả thiết) và $A'B \\perp AB$ (chứng minh trên) nên $CH /\\!/ A'B$ (cùng vuông góc với $AB$).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle ABC$ có hai đường cao $AD$ và $CE$ cắt nhau tại $H$ nên $H$ là trực tâm của $\\triangle ABC$, "
                            "suy ra $BH \\perp AC$. Lại có $A'C \\perp AC$ nên $BH /\\!/ A'C$ (cùng vuông góc với $AC$).",
                            0.25,
                        ),
                        st(
                            "Xét tứ giác $BHCA'$ có $CH /\\!/ A'B$ và $BH /\\!/ A'C$ nên tứ giác $BHCA'$ là hình bình hành.",
                            0.25,
                        ),
                        st(
                            "Do $BHCA'$ là hình bình hành nên hai đường chéo $BC$ và $HA'$ cắt nhau tại trung điểm của mỗi đường. "
                            "Mà $M$ là trung điểm của $BC$ nên $M$ cũng là trung điểm của $HA'$, suy ra ba điểm $H,\\; M,\\; A'$ thẳng hàng.",
                            0.25,
                        ),
                        st(
                            "Mặt khác, theo giả thiết điểm $I$ thuộc tia $MH$ nên ba điểm $I,\\; H,\\; M$ thẳng hàng. "
                            "Từ đó bốn điểm $I,\\; H,\\; M,\\; A'$ cùng thuộc một đường thẳng. Vậy ba điểm $I,\\; H,\\; A'$ thẳng hàng (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì tứ giác $BMNE$ nội tiếp đường tròn ngoại tiếp $\\triangle BME$ nên $\\widehat{MNE} + \\widehat{MBE} = 180^\\circ$. "
                        "Mà $\\widehat{ANE} + \\widehat{MNE} = 180^\\circ$ (hai góc kề bù), suy ra $\\widehat{ANE} = \\widehat{ABM}$.",
                        "Xét $\\triangle ANE$ và $\\triangle ABM$ có $\\widehat{BAM}$ chung và $\\widehat{ANE} = \\widehat{ABM}$ (chứng minh trên), "
                        "suy ra $\\triangle ANE \\backsim \\triangle ABM$ (g.g), suy ra $\\dfrac{AN}{AB} = \\dfrac{AE}{AM}$, hay $AN \\cdot AM = AE \\cdot AB$ (1).",
                        "Xét $\\triangle AEH$ và $\\triangle ADB$ có $\\widehat{AEH} = \\widehat{ADB} = 90^\\circ$ và $\\widehat{BAD}$ chung, "
                        "suy ra $\\triangle AEH \\backsim \\triangle ADB$ (g.g), suy ra $\\dfrac{AE}{AD} = \\dfrac{AH}{AB}$, hay $AE \\cdot AB = AH \\cdot AD$ (2).",
                        st(
                            "Từ (1) và (2) suy ra $AN \\cdot AM = AH \\cdot AD$, hay $\\dfrac{AN}{AD} = \\dfrac{AH}{AM}$. "
                            "Xét $\\triangle AHN$ và $\\triangle AMD$ có $\\widehat{HAN} = \\widehat{MAD}$ (góc chung) và $\\dfrac{AN}{AD} = \\dfrac{AH}{AM}$, "
                            "suy ra $\\triangle AHN \\backsim \\triangle AMD$ (c.g.c). "
                            "Từ đó suy ra $\\widehat{ANH} = \\widehat{ADM} = 90^\\circ$ (tức $HN \\perp AM$ tại $N$) và $\\dfrac{AN}{AD} = \\dfrac{HN}{MD}$, "
                            "hay $\\dfrac{AD}{MD} = \\dfrac{AN}{HN}$ (3).",
                            0.25,
                        ),
                        "Vì $AA'$ là đường kính của $(O; R)$ và $I \\in (O; R)$ nên $\\widehat{AIA'} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                        "Do $I,\\; H,\\; M,\\; A'$ thẳng hàng (câu 2b) nên $\\widehat{AIM} = 90^\\circ$.",
                        st(
                            "Xét $\\triangle AIM$ và $\\triangle HNM$ có $\\widehat{AIM} = \\widehat{HNM} = 90^\\circ$ và $\\widehat{AMI} = \\widehat{HMN}$ (góc chung), "
                            "suy ra $\\triangle AIM \\backsim \\triangle HNM$ (g.g). "
                            "Suy ra $\\dfrac{AI}{HN} = \\dfrac{MI}{MN}$, hay $\\dfrac{AI}{MI} = \\dfrac{HN}{MN}$ (4). "
                            "Nhân vế theo vế của (4) và (3), ta được: "
                            "$\\dfrac{AI}{MI} \\cdot \\dfrac{AD}{MD} = \\dfrac{HN}{MN} \\cdot \\dfrac{AN}{HN} = \\dfrac{AN}{MN}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Diện tích xung quanh hình trụ (trục lăn sơn)", "NB", 0.5, "PGD\\&ĐT Thạch Thất (2024–2025)"),
                ("IV.1b", "Đổi đơn vị $\\text{cm}^2 \\to \\text{m}^2$ và tính chi phí sơn $2\\,000$ vòng", "TH", 0.5, "PGD\\&ĐT Thạch Thất (2024–2025)"),
                ("IV.2a", "Chứng minh tứ giác $BDHE$ nội tiếp (đường kính $BH$)", "TH", 1.0, "THCS Quang Trung (2024–2025)"),
                ("IV.2b", "Chứng minh $I,\\; H,\\; A'$ thẳng hàng qua hình bình hành $BHCA'$", "VD", 1.5, "THCS Quang Trung (2024–2025)"),
                ("IV.2c", "Chứng minh $\\dfrac{AI}{MI} \\cdot \\dfrac{AD}{MD} = \\dfrac{AN}{MN}$ qua $HN \\perp AM$", "VDC", 0.5, "THCS Quang Trung (2024–2025)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Câu 2a: HS chứng minh theo tổng hai góc đối $\\widehat{BDH} + \\widehat{BEH} = 180^\\circ$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một công ty sản xuất dụng cụ thể thao nhận được một đơn đặt hàng sản xuất $8\\,000$ quả bóng tennis. "
                "Công ty này sở hữu một số máy móc, mỗi máy móc có thể sản xuất $30$ quả bóng trong một giờ. "
                "Chi phí thiết lập các máy này là $200$ nghìn đồng cho mỗi máy. "
                "Khi được thiết lập, hoạt động sản xuất sẽ hoàn toàn diễn ra tự động dưới sự giám sát. "
                "Số tiền phải trả cho người giám sát là $192$ nghìn đồng một giờ (người này sẽ giám sát tất cả các máy hoạt động). "
                "Hỏi công ty nên sử dụng bao nhiêu máy móc để tổng chi phí sản xuất là nhỏ nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi số máy móc công ty sử dụng để sản xuất là $x$ (máy; điều kiện: $x \\in \\mathbb{N}^*$).",
                        "Trong một giờ, $x$ máy sản xuất được $30x$ (quả bóng). "
                        "Thời gian để sản xuất hết $8\\,000$ quả bóng là: $\\dfrac{8\\,000}{30x} = \\dfrac{800}{3x}$ (giờ).",
                        st(
                            "Chi phí thiết lập $x$ máy là $200x$ (nghìn đồng). "
                            "Chi phí trả cho người giám sát là $192 \\cdot \\dfrac{800}{3x} = \\dfrac{51\\,200}{x}$ (nghìn đồng). "
                            "Tổng chi phí sản xuất (tính theo nghìn đồng) là: "
                            "$C(x) = 200x + \\dfrac{51\\,200}{x} = 200\\left(x + \\dfrac{256}{x}\\right)$.",
                            0.25,
                        ),
                        "Với $x > 0$, ta biến đổi: "
                        "$x + \\dfrac{256}{x} = \\left(\\sqrt{x} - \\dfrac{16}{\\sqrt{x}}\\right)^2 + 32 \\ge 32$.",
                        "Suy ra $C(x) = 200\\left(x + \\dfrac{256}{x}\\right) \\ge 200 \\cdot 32 = 6\\,400$ (nghìn đồng) $= 6\\,400\\,000$ (đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $\\sqrt{x} - \\dfrac{16}{\\sqrt{x}} = 0$, suy ra $x = 16$ (thỏa mãn điều kiện $x \\in \\mathbb{N}^*$). "
                            "Vậy công ty nên sử dụng $16$ máy móc để tổng chi phí sản xuất là nhỏ nhất (khi đó tổng chi phí là $6\\,400\\,000$ đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu chi phí vận hành bằng hằng đẳng thức / BĐT Cauchy", "VDC", 0.5, "THCS Ninh Hiệp (2024–2025)"),
            ],
            "note": "HS áp dụng trực tiếp BĐT Cauchy (AM–GM) cho hai số dương $200x$ và $\\dfrac{51\\,200}{x}$ và chỉ rõ dấu bằng tại $x = 16$ vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(17, DATA)
