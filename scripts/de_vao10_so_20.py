#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 20 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_20.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-20/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Tháp nước có bể chứa hình cầu (R = 3 m)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.80, line width=0.85pt]
  % Chân tháp và trụ nâng
  \fill[gray!18] (-0.36,0) -- (-0.24,1.65) -- (0.24,1.65) -- (0.36,0) -- cycle;
  \draw (-0.36,0) -- (-0.24,1.65);
  \draw (0.36,0) -- (0.24,1.65);
  \draw (-0.60,0) -- (0.60,0);
  % Cổ đỡ bể cầu
  \draw[fill=gray!25] (-0.34,1.62) rectangle (0.34,1.76);
  % Bể chứa hình cầu tâm (0, 2.95), bán kính vẽ r = 1.25
  \shade[ball color=cyan!18!white, opacity=0.88] (0,2.95) circle (1.25cm);
  \draw[line width=0.9pt] (0,2.95) circle (1.25cm);
  % Đường xích đạo tạo cảm giác 3D
  \draw[dashed, line width=0.65pt] (1.25,2.95) arc (0:180:1.25cm and 0.34cm);
  \draw[line width=0.65pt] (-1.25,2.95) arc (180:360:1.25cm and 0.34cm);
  % Tâm O và bán kính R = 3 m (nhãn đặt gọn bên ngoài góc trên-phải)
  \fill (0,2.95) circle (1.4pt);
  \draw[<->, >=stealth, line width=0.7pt] (0,2.95) -- (0.985,3.720);
  \node[above right, font=\footnotesize, inner sep=1.5pt] at (1.00,3.72) {$R = 3\text{ m}$};
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (A=124°, B=206°, C=334°)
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

    R = 3.2
    pt = lambda deg: (R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg)))
    O = (0.0, 0.0)
    A = pt(118)
    B = pt(206)
    C = pt(334)
    M = (-A[0], -A[1])
    D = foot(A, B, C)
    E = foot(B, A, C)
    F = foot(C, A, B)
    H = intersect(A, D, B, E)
    K = mid(B, C)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert abs(dist(K, E) - dist(K, B)) < 1e-9
    assert abs(dist(K, F) - dist(K, B)) < 1e-9
    assert abs(dist(A, B) * dist(A, C) - dist(A, D) * dist(A, M)) < 1e-9
    assert abs(dist(A, H) - 2.0 * dist(O, K)) < 1e-9
    assert abs(dist(E, F) - dist(B, C) * dist(O, K) / R) < 1e-9

    pts = {
        "O": (O[0], O[1], "right"),
        "A": (A[0], A[1], "above left"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "D": (D[0], D[1], "below left"),
        "E": (E[0], E[1], "above right"),
        "F": (F[0], F[1], "left"),
        "H": (H[0], H[1], "below right"),
        "K": (K[0], K[1], "below"),
        "M": (M[0], M[1], "below right"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "D"),
        ("B", "E"),
        ("C", "F"),
        ("E", "F"),
        ("A", "M"),
    ]
    dashed = [
        ("B", "M"),
        ("C", "M"),
        ("O", "K"),
        ("O", "B"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(A, D, C, 0.16),
            "  " + vg(B, E, C, 0.16),
            "  " + vg(C, F, B, 0.16),
            "  " + vg(O, K, C, 0.15),
            "  " + vg(A, C, M, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.92, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 20
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian (phút)} & $[10; 13)$ & $[13; 16)$ & $[16; 19)$ & $[19; 22)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $6$ & $16$ & $5$ & $3$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 20 (Chặng 3 — Thực chiến \\& chống mất điểm oan) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Thống kê thời gian hoàn thành một bài tập (tính theo phút) "
                "của tất cả học sinh lớp 9A, kết quả được tổng hợp trong bảng tần số ghép nhóm sau:"
                + BANG_I1
                + "\n"
                "a) Hỏi lớp 9A có tất cả bao nhiêu học sinh?"
                + BR
                + "b) Tính tần số tương đối (\\%) của nhóm $[19; 22)$."
                + BR
                + "2) Một hộp có $20$ viên bi có cùng kích thước và khối lượng. "
                "Bạn An viết lên các viên bi đó các số $1,\\; 2,\\; 3,\\; \\dots,\\; 20$; hai viên bi khác nhau thì ghi hai số khác nhau. "
                "Xét phép thử ``Lấy ngẫu nhiên một viên bi trong hộp''. "
                "Tính xác suất của biến cố $A$: ``Số xuất hiện trên viên bi được lấy ra chia $6$ dư $2$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Tổng số học sinh của lớp 9A là: $N = 6 + 16 + 5 + 3 = 30$ (học sinh). "
                            "Vậy lớp 9A có tất cả $30$ học sinh.",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Nhóm $[19; 22)$ có tần số là $n = 3$ (học sinh).",
                            0.25,
                        ),
                        st(
                            "Tần số tương đối của nhóm $[19; 22)$ là: "
                            "$f = \\dfrac{3}{30} \\cdot 100\\% = 10\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Vì các viên bi có cùng kích thước và khối lượng, đồng thời lấy ngẫu nhiên một viên bi nên các kết quả là đồng khả năng. "
                        "Không gian mẫu có số phần tử là $n(\\Omega) = 20$.",
                        st(
                            "Trong các số nguyên dương từ $1$ đến $20$, các số chia $6$ dư $2$ là: $2;\\; 8;\\; 14;\\; 20$. "
                            "Do đó số kết quả thuận lợi cho biến cố $A$ là $n(A) = 4$.",
                            0.25,
                        ),
                        st(
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{4}{20} = \\dfrac{1}{5} = 0{,}2$. "
                            "Vậy xác suất của biến cố $A$ là $\\dfrac{1}{5}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tính cỡ mẫu từ bảng tần số ghép nhóm", "NB", 0.5, "THPT Ngô Quyền L2 (2024–2025)"),
                ("I.1b", "Tính tần số tương đối ghép nhóm của $[19; 22)$", "NB", 0.5, "THPT Ngô Quyền L2 (2024–2025)"),
                ("I.2", "Xác suất cổ điển: số ghi trên bi chia $6$ dư $2$", "TH", 0.5, "THCS Bế Văn Đàn (2025–2026)"),
            ],
            "note": "Câu I.2: Lưu ý số $2 = 6 \\cdot 0 + 2$ cũng là số chia $6$ dư $2$; HS bỏ sót số $2$ sẽ ra $\\dfrac{3}{20}$ (trừ 0,25đ).",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} + 5}{2\\sqrt{x} - 4}$ và "
                "$B = \\dfrac{x}{x - 4} + \\dfrac{1}{\\sqrt{x} - 2} + \\dfrac{1}{\\sqrt{x} + 2}$ "
                "với $x > 0,\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2}$."
                + BR
                + "3) Đặt $P = \\dfrac{A}{B}$. Tìm giá trị nguyên lớn nhất của $x$ để $P > 1$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x > 0,\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{9} + 5}{2\\sqrt{9} - 4} = \\dfrac{3 + 5}{2 \\cdot 3 - 4} = \\dfrac{8}{2} = 4$. "
                            "Vậy khi $x = 9$ thì $A = 4$.",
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
                            "$B = \\dfrac{x}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} + \\dfrac{1}{\\sqrt{x} - 2} + \\dfrac{1}{\\sqrt{x} + 2}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{x + (\\sqrt{x} + 2) + (\\sqrt{x} - 2)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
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
                        "Với $x > 0,\\; x \\neq 4$, ta có: "
                        "$P = \\dfrac{A}{B} = \\dfrac{\\sqrt{x} + 5}{2(\\sqrt{x} - 2)} : \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2} "
                        "= \\dfrac{\\sqrt{x} + 5}{2(\\sqrt{x} - 2)} \\cdot \\dfrac{\\sqrt{x} - 2}{\\sqrt{x}} = \\dfrac{\\sqrt{x} + 5}{2\\sqrt{x}}$.",
                        st(
                            "Để $P > 1$ thì $\\dfrac{\\sqrt{x} + 5}{2\\sqrt{x}} - 1 > 0$, suy ra "
                            "$\\dfrac{\\sqrt{x} + 5 - 2\\sqrt{x}}{2\\sqrt{x}} > 0$, hay $\\dfrac{5 - \\sqrt{x}}{2\\sqrt{x}} > 0$.",
                            0.25,
                        ),
                        "Vì $x > 0$ nên $2\\sqrt{x} > 0$. Do đó $5 - \\sqrt{x} > 0$, suy ra $\\sqrt{x} < 5$, suy ra $x < 25$.",
                        st(
                            "Kết hợp điều kiện $x > 0,\\; x \\neq 4$, ta được $0 < x < 25$ và $x \\neq 4$. "
                            "Vì $x$ là số nguyên lớn nhất nên $x = 24$ (thỏa mãn điều kiện). "
                            "Vậy giá trị nguyên lớn nhất của $x$ cần tìm là $x = 24$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "THCS Hoàng Hoa Thám (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Hoàng Hoa Thám (2024–2025)"),
                ("II.3", "Tìm $x$ nguyên lớn nhất để $P = A/B > 1$", "VD", 0.5, "THCS Hoàng Hoa Thám (2024–2025)"),
            ],
            "note": "Câu II.3: Thiếu đối chiếu điều kiện $x > 0,\\; x \\neq 4$ trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một ô tô và một xe máy cùng khởi hành từ $A$ để đi đến $B$ với vận tốc của mỗi xe không đổi "
                "trên toàn bộ quãng đường $AB$ dài $120\\text{ km}$. Do vận tốc của ô tô lớn hơn vận tốc của xe máy là $10\\text{ km/h}$ "
                "nên ô tô đến $B$ sớm hơn xe máy $36$ phút. Tính vận tốc của mỗi xe."
                + BR
                + "2) Nhân dịp khai giảng năm học mới, bạn Minh được mẹ đưa đi một siêu thị điện máy để mua một chiếc máy tính xách tay (laptop) "
                "và một chiếc điện thoại. Tổng giá niêm yết của hai món đồ trên là $30$ triệu đồng. "
                "Do chương trình ưu đãi cho học sinh, sinh viên, siêu thị giảm $30\\%$ so với giá niêm yết cho chiếc laptop "
                "và giảm $20\\%$ so với giá niêm yết cho chiếc điện thoại nên mẹ Minh chỉ phải trả tổng cộng $22$ triệu đồng cho cả hai món đồ. "
                "Hỏi giá niêm yết của mỗi món đồ trên là bao nhiêu triệu đồng?"
                + BR
                + "3) Biết rằng phương trình bậc hai $x^2 - 2x - m = 0$ (với $m$ là tham số) có một nghiệm là $x_1 = 1 - \\sqrt{2}$. "
                "Tính tổng các bình phương hai nghiệm của phương trình trên."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Đổi $36$ phút $= \\dfrac{36}{60}$ giờ $= \\dfrac{3}{5}$ giờ. "
                            "Gọi vận tốc của xe máy là $x$ (km/h; điều kiện: $x > 0$). "
                            "Khi đó vận tốc của ô tô là $x + 10$ (km/h).",
                            0.25,
                        ),
                        "Thời gian xe máy đi hết quãng đường $AB$ là $\\dfrac{120}{x}$ (giờ). "
                        "Thời gian ô tô đi hết quãng đường $AB$ là $\\dfrac{120}{x + 10}$ (giờ).",
                        st(
                            "Vì ô tô đến $B$ sớm hơn xe máy $\\dfrac{3}{5}$ giờ nên ta có phương trình: "
                            "$\\dfrac{120}{x} - \\dfrac{120}{x + 10} = \\dfrac{3}{5}$.",
                            0.25,
                        ),
                        "$\\dfrac{120(x + 10) - 120x}{x(x + 10)} = \\dfrac{3}{5}$",
                        "$\\dfrac{1\\,200}{x^2 + 10x} = \\dfrac{3}{5}$",
                        st(
                            "$x^2 + 10x = 2\\,000$, hay $x^2 + 10x - 2\\,000 = 0$.",
                            0.25,
                        ),
                        "Ta có $\\Delta' = 5^2 - 1 \\cdot (-2\\,000) = 2\\,025 > 0$, $\\sqrt{\\Delta'} = 45$. "
                        "Phương trình có hai nghiệm phân biệt: $x_1 = -5 + 45 = 40$ (thỏa mãn điều kiện) và $x_2 = -5 - 45 = -50$ (loại).",
                        st(
                            "Vậy vận tốc của xe máy là $40\\text{ km/h}$ và vận tốc của ô tô là $40 + 10 = 50\\text{ km/h}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi giá niêm yết của chiếc laptop và chiếc điện thoại lần lượt là $x$ (triệu đồng) và $y$ (triệu đồng), "
                            "với $0 < x,\\; y < 30$.",
                            0.25,
                        ),
                        "Vì tổng giá niêm yết của hai món đồ là $30$ triệu đồng nên ta có phương trình: $x + y = 30$ (1).",
                        st(
                            "Giá bán của chiếc laptop sau khi giảm $30\\%$ là $(100\\% - 30\\%)x = 0{,}7x$ (triệu đồng). "
                            "Giá bán của chiếc điện thoại sau khi giảm $20\\%$ là $(100\\% - 20\\%)y = 0{,}8y$ (triệu đồng). "
                            "Vì tổng số tiền mẹ Minh phải trả là $22$ triệu đồng nên ta có phương trình: $0{,}7x + 0{,}8y = 22$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 30 \\\\ 0{,}7x + 0{,}8y = 22 \\end{cases}$.",
                            0.25,
                        ),
                        "Nhân hai vế của (1) với $0{,}8$ rồi trừ vế theo vế cho (2): "
                        "$0{,}1x = 24 - 22 = 2$, suy ra $x = 20$.",
                        st(
                            "Thay $x = 20$ vào (1) ta được $y = 30 - 20 = 10$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy giá niêm yết của chiếc laptop là $20$ triệu đồng và của chiếc điện thoại là $10$ triệu đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Vì $x_1 = 1 - \\sqrt{2}$ là một nghiệm của phương trình $x^2 - 2x - m = 0$ nên thay $x = 1 - \\sqrt{2}$ vào phương trình, ta được:",
                        st(
                            "$(1 - \\sqrt{2})^2 - 2(1 - \\sqrt{2}) - m = 0$, suy ra $(3 - 2\\sqrt{2}) - (2 - 2\\sqrt{2}) - m = 0$, suy ra $1 - m = 0$, hay $m = 1$. "
                            "Với $m = 1$, phương trình trở thành $x^2 - 2x - 1 = 0$, có $\\Delta' = (-1)^2 - 1 \\cdot (-1) = 2 > 0$ nên phương trình có hai nghiệm phân biệt $x_1,\\; x_2$.",
                            0.25,
                        ),
                        "Theo định lí Viète, ta có $x_1 + x_2 = 2$ và $x_1 x_2 = -1$.",
                        st(
                            "Tổng các bình phương hai nghiệm của phương trình là: "
                            "$x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = 2^2 - 2 \\cdot (-1) = 4 + 2 = 6$. "
                            "Vậy tổng các bình phương hai nghiệm của phương trình là $6$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: chuyển động ô tô và xe máy", "TH", 1.0, "PGD\\&ĐT Thường Tín (2024–2025)"),
                ("III.2", "Lập hệ phương trình: giảm giá laptop \\& điện thoại", "TH", 1.0, "THCS Phương Trung L4 (2024–2025)"),
                ("III.3", "Định lí Viète: biết một nghiệm, tính $x_1^2 + x_2^2$", "VD", 0.5, "PGD\\&ĐT Nam Từ Liêm L2 (2024–2025)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS dùng Viète tìm ngay $x_2 = 2 - x_1 = 1 + \\sqrt{2}$ rồi kiểm $\\Delta' > 0$ và tính $x_1^2 + x_2^2 = 6$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một tháp nước có bể chứa dạng hình cầu với bán kính bên trong của bể đo được là $R = 3\\text{ m}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của thành bể không đáng kể; biết $1\\text{ m}^3 = 1\\,000\\text{ lít}$)}."
                + BR
                + "a) Tính thể tích của bể chứa nước trên."
                + BR
                + "b) Biết rằng lượng nước đựng đầy trong bể đủ dùng cho một khu dân cư gồm $1\\,304$ người trong $2$ ngày. "
                "Hỏi trung bình mỗi ngày một người dùng bao nhiêu lít nước \\textit{(kết quả làm tròn đến hàng phần trăm)}?"
                + BR
                + "2) Cho đường tròn $(O; R)$ và dây $BC$ cố định không đi qua $O$. "
                "Lấy điểm $A$ trên cung lớn $BC$ sao cho $\\triangle ABC$ có ba góc nhọn. "
                "Các đường cao $AD,\\; BE,\\; CF$ của $\\triangle ABC$ cắt nhau tại $H$. Gọi $K$ là trung điểm của $BC$."
                + BR
                + "a) Chứng minh bốn điểm $B,\\; C,\\; E,\\; F$ cùng thuộc một đường tròn."
                + BR
                + "b) Kẻ đường kính $AM$ của đường tròn $(O; R)$. Chứng minh $AB \\cdot AC = AD \\cdot AM$ và $AH = 2OK$."
                + BR
                + "c) Chứng minh rằng khi điểm $A$ di động trên cung lớn $BC$ (sao cho $\\triangle ABC$ nhọn) thì đoạn thẳng $EF$ có độ dài không đổi."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.28",
                "caption": "Minh họa tháp nước hình cầu (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Thể tích của bể chứa nước hình cầu bán kính $R = 3\\text{ m}$ là: "
                            "$V = \\dfrac{4}{3}\\pi R^3 \\approx \\dfrac{4}{3} \\cdot 3{,}14 \\cdot 3^3 = 36 \\cdot 3{,}14 = 113{,}04\\text{ (m}^3\\text{)}$. "
                            "Vậy thể tích của bể chứa nước xấp xỉ $113{,}04\\text{ m}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Đổi $113{,}04\\text{ m}^3 = 113\\,040\\text{ lít}$. "
                            "Lượng nước khu dân cư dùng trong $1$ ngày là: $\\dfrac{113\\,040}{2} = 56\\,520$ (lít).",
                            0.25,
                        ),
                        st(
                            "Mức nước trung bình mỗi người dùng trong một ngày là: "
                            "$\\dfrac{56\\,520}{1\\,304} \\approx 43{,}34$ (lít). "
                            "Vậy trung bình mỗi ngày một người dùng khoảng $43{,}34$ lít nước.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $BE,\\; CF$ là các đường cao của $\\triangle ABC$ nên $BE \\perp AC$ tại $E$ và $CF \\perp AB$ tại $F$, "
                            "suy ra $\\widehat{BEC} = 90^\\circ$ và $\\widehat{BFC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle BEC$ vuông tại $E$ có $K$ là trung điểm của cạnh huyền $BC$ nên $KB = KC = KE = \\dfrac{BC}{2}$. "
                            "Do đó điểm $E$ thuộc đường tròn đường kính $BC$ tâm $K$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle BFC$ vuông tại $F$ có $K$ là trung điểm của cạnh huyền $BC$ nên $KB = KC = KF = \\dfrac{BC}{2}$. "
                            "Do đó điểm $F$ thuộc đường tròn đường kính $BC$ tâm $K$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $KB = KC = KE = KF = \\dfrac{BC}{2}$. "
                            "Vậy bốn điểm $B,\\; C,\\; E,\\; F$ cùng thuộc đường tròn tâm $K$ đường kính $BC$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $AB \\cdot AC = AD \\cdot AM$ (0,75đ).}",
                        st(
                            "Vì $AM$ là đường kính của $(O; R)$ nên $\\widehat{ACM} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Vì $AD$ là đường cao của $\\triangle ABC$ nên $\\widehat{ADB} = 90^\\circ$. Do đó $\\widehat{ADB} = \\widehat{ACM} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Lại có $\\widehat{ABD} = \\widehat{AMC}$ (hai góc nội tiếp cùng chắn cung nhỏ $AC$ của đường tròn $(O; R)$).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle ABD$ và $\\triangle AMC$ có $\\widehat{ADB} = \\widehat{ACM} = 90^\\circ$ và $\\widehat{ABD} = \\widehat{AMC}$, "
                            "suy ra $\\triangle ABD \\backsim \\triangle AMC$ (g.g). "
                            "Suy ra $\\dfrac{AB}{AM} = \\dfrac{AD}{AC}$, do đó $AB \\cdot AC = AD \\cdot AM$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $AH = 2OK$ (0,75đ).}",
                        st(
                            "Vì $AM$ là đường kính của $(O; R)$ nên $\\widehat{ABM} = 90^\\circ$ và $\\widehat{ACM} = 90^\\circ$, "
                            "suy ra $BM \\perp AB$ và $CM \\perp AC$. "
                            "Mặt khác $CF \\perp AB$ (tức $CH \\perp AB$) và $BE \\perp AC$ (tức $BH \\perp AC$), "
                            "suy ra $BH /\\!/ CM$ và $CH /\\!/ BM$.",
                            0.25,
                        ),
                        st(
                            "Suy ra tứ giác $BHCM$ là hình bình hành. "
                            "Vì $K$ là trung điểm của đường chéo $BC$ nên $K$ cũng là trung điểm của đường chéo $HM$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AHM$ có $O$ là trung điểm của $AM$ (do $AM$ là đường kính của $(O)$) và $K$ là trung điểm của $HM$ (chứng minh trên), "
                            "nên $OK$ là đường trung bình của $\\triangle AHM$. "
                            "Suy ra $OK = \\dfrac{1}{2}AH$, hay $AH = 2OK$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Theo câu 2a, tứ giác $BCEF$ nội tiếp nên $\\widehat{FEC} + \\widehat{ABC} = 180^\\circ$; "
                        "mà $\\widehat{AEF} + \\widehat{FEC} = 180^\\circ$ (hai góc kề bù), suy ra $\\widehat{AEF} = \\widehat{ABC}$.",
                        st(
                            "Xét $\\triangle AEF$ và $\\triangle ABC$ có $\\widehat{BAC}$ chung và $\\widehat{AEF} = \\widehat{ABC}$, "
                            "suy ra $\\triangle AEF \\backsim \\triangle ABC$ (g.g), do đó $\\dfrac{EF}{BC} = \\dfrac{AE}{AB}$ (1).",
                            0.25,
                        ),
                        "Xét $\\triangle OBC$ cân tại $O$ (vì $OB = OC = R$) có trung tuyến $OK$ đồng thời là đường cao và đường phân giác, "
                        "nên $OK \\perp BC$ tại $K$ và $\\widehat{BOK} = \\dfrac{1}{2}\\widehat{BOC}$. "
                        "Lại có $\\widehat{BAC} = \\dfrac{1}{2}\\widehat{BOC}$ (góc nội tiếp và góc ở tâm cùng chắn cung nhỏ $BC$), "
                        "suy ra $\\widehat{BAE} = \\widehat{BOK}$.",
                        st(
                            "Xét $\\triangle ABE$ vuông tại $E$ và $\\triangle OBK$ vuông tại $K$ có $\\widehat{BAE} = \\widehat{BOK}$, "
                            "suy ra $\\triangle ABE \\backsim \\triangle OBK$ (g.g), suy ra $\\dfrac{AE}{AB} = \\dfrac{OK}{OB} = \\dfrac{OK}{R}$ (2). "
                            "Từ (1) và (2) suy ra $EF = \\dfrac{BC \\cdot OK}{R}$. "
                            "Vì đường tròn $(O; R)$ và dây $BC$ cố định nên $R,\\; BC,\\; OK$ đều không đổi. "
                            "Vậy đoạn thẳng $EF$ có độ dài không đổi khi $A$ di động trên cung lớn $BC$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích bể chứa nước hình cầu ($R = 3\\text{ m}$)", "NB", 0.5, "THCS Chu Văn An (2025–2026)"),
                ("IV.1b", "Đổi $\\text{m}^3 \\to \\text{lít}$ và tính mức dùng trung bình/người/ngày", "TH", 0.5, "THCS Chu Văn An (2025–2026)"),
                ("IV.2a", "Chứng minh bốn điểm $B,\\; C,\\; E,\\; F$ cùng thuộc đường tròn", "TH", 1.0, "THCS Thành Công (2025–2026)"),
                ("IV.2b", "Chứng minh $AB \\cdot AC = AD \\cdot AM$ và $AH = 2OK$", "VD", 1.5, "THCS Thành Công (2025–2026)"),
                ("IV.2c", "Chứng minh độ dài đoạn $EF$ không đổi khi $A$ di động", "VDC", 0.5, "THCS Thành Công (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý c HS chứng minh $EF = BC \\cdot \\cos\\widehat{BAC}$ và lập luận $\\widehat{BAC}$ không đổi vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một mảnh vườn trồng cỏ hình chữ nhật $ABCD$ có chiều rộng $AB = 25\\text{ m}$ và chiều dài $AD = 35\\text{ m}$. "
                "Người ta buộc hai con bò ở hai góc vườn $A$ và $B$ "
                "(coi kích thước của con bò không đáng kể và hai con bò chỉ ăn cỏ bên trong mảnh vườn). "
                "Biết rằng độ dài (tính theo mét) của mỗi sợi dây buộc là một số nguyên dương và tổng độ dài hai sợi dây buộc đúng bằng chiều dài cạnh $AB$. "
                "Hỏi độ dài mỗi sợi dây buộc bò bằng bao nhiêu mét thì tổng diện tích cỏ mà cả hai con bò có thể ăn được là lớn nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi độ dài sợi dây buộc con bò ở góc $A$ là $x$ (m) và ở góc $B$ là $y$ (m). "
                        "Theo đề bài, $x,\\; y$ là các số nguyên dương và $x + y = AB = 25$, suy ra $y = 25 - x$ và $x \\in \\mathbb{Z},\\; 1 \\le x \\le 24$.",
                        "Vì $x < 25 < 35 = AD$ và $y < 25 < 35 = BC$, nên vùng cỏ mà con bò ở góc $A$ (và góc $B$) có thể ăn được lần lượt là "
                        "hai hình quạt tròn tâm $A$ bán kính $x$ và tâm $B$ bán kính $y$, đều có góc ở tâm $90^\\circ$ (bằng $\\dfrac{1}{4}$ hình tròn) và nằm hoàn toàn trong hình chữ nhật $ABCD$. "
                        "Hơn nữa, vì $x + y = AB$ nên hai hình quạt tròn này tiếp xúc ngoài nhau tại một điểm trên cạnh $AB$, tức hai vùng cỏ không chồng lấn lên nhau.",
                        st(
                            "Tổng diện tích cỏ mà cả hai con bò có thể ăn được là: "
                            "$S = \\dfrac{1}{4}\\pi x^2 + \\dfrac{1}{4}\\pi y^2 = \\dfrac{\\pi}{4}\\left[x^2 + (25 - x)^2\\right] "
                            "= \\dfrac{\\pi}{4}(2x^2 - 50x + 625)$ ($\\text{m}^2$).",
                            0.25,
                        ),
                        "Ta biến đổi: $2x^2 - 50x + 625 = 2(x^2 - 25x + 24) + 577 = 2(x - 1)(x - 24) + 577$. "
                        "Vì $1 \\le x \\le 24$ nên $x - 1 \\ge 0$ và $x - 24 \\le 0$, suy ra $(x - 1)(x - 24) \\le 0$. "
                        "Do đó $2x^2 - 50x + 625 \\le 577$, suy ra $S \\le \\dfrac{577\\pi}{4}\\text{ (m}^2\\text{)}$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $(x - 1)(x - 24) = 0$, tức $x = 1$ (khi đó $y = 24$) hoặc $x = 24$ (khi đó $y = 1$); "
                            "cả hai trường hợp đều thỏa mãn điều kiện. "
                            "Vậy để tổng diện tích cỏ hai con bò ăn được là lớn nhất thì độ dài hai sợi dây buộc bò là $1\\text{ m}$ và $24\\text{ m}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu tổng diện tích hai hình quạt tròn trên miền nguyên $1 \\le x \\le 24$", "VDC", 0.5, "THCS Nhân Chính (2025–2026)"),
            ],
            "note": "Lưu ý: HS cần chỉ rõ hai vùng cỏ không chồng lấn (do $x + y = AB$) và lập luận $(x - 1)(x - 24) \\le 0$ trên miền nguyên $1 \\le x \\le 24$ cùng dấu bằng.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(20, DATA)
