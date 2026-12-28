#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 03 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_03.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-03/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Bể chứa nước hình cầu (d = 8,4 m)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.60, line width=0.85pt]
  % Bể chứa nước hình cầu tâm O, đường kính AB = 8,4 m
  \shade[ball color=cyan!22, opacity=0.45] (0,0) circle (1.50cm);
  \draw[line width=0.85pt] (0,0) circle (1.50cm);
  % Đường tròn lớn nằm ngang (nửa sau nét đứt, nửa trước nét liền)
  \draw[dashed, line width=0.7pt] (1.50,0) arc (0:180:1.50cm and 0.40cm);
  \draw (-1.50,0) arc (180:360:1.50cm and 0.40cm);
  % Đường kính AB và tâm O
  \draw[dashed, line width=0.65pt] (-1.50,0) -- (1.50,0);
  \fill (0,0) circle (1.4pt) node[above=1pt, font=\footnotesize] {$O$};
  \fill (-1.50,0) circle (1.3pt) node[left, font=\footnotesize] {$A$};
  \fill (1.50,0) circle (1.3pt) node[right, font=\footnotesize] {$B$};
  % Kích thước đường kính d = 8,4 m
  \draw[<->, >=stealth, line width=0.65pt] (-1.50,1.88) -- (1.50,1.88)
    node[midway, above, font=\footnotesize] {$d = 8{,}4\text{ m}$};
  \draw[densely dotted, line width=0.5pt] (-1.50,0) -- (-1.50,1.95);
  \draw[densely dotted, line width=0.5pt] (1.50,0) -- (1.50,1.95);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (A=124°, B=210°, C=332°)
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
    A = pt(124)
    B = pt(210)
    C = pt(332)
    M = (-A[0], -A[1])
    E = foot(C, A, B)
    K = foot(C, A, M)
    F = foot(B, A, C)
    H = intersect(B, F, C, E)
    I = intersect(E, K, B, C)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert math.hypot(*sub(A, B)) < math.hypot(*sub(A, C))
    assert math.hypot(*sub(I, mid(B, C))) < 1e-9
    assert abs(math.hypot(*sub(A, H)) - 2.0 * math.hypot(*sub(O, I))) < 1e-9
    assert abs(
        math.hypot(*sub(B, M)) * math.hypot(*sub(K, C))
        - math.hypot(*sub(C, M)) * math.hypot(*sub(K, E))
    ) < 1e-9

    pts = {
        "O": (O[0], O[1], "left"),
        "A": (A[0], A[1], "above left"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "M": (M[0], M[1], "below right"),
        "E": (E[0], E[1], "left"),
        "F": (F[0], F[1], "above right"),
        "K": (K[0], K[1], "above=2pt"),
        "H": (H[0], H[1], "below=3pt"),
        "I": (I[0], I[1], "below=2pt"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "M"),
        ("C", "E"),
        ("C", "K"),
        ("B", "F"),
        ("E", "I"),
        ("O", "I"),
    ]
    dashed = [
        ("B", "M"),
        ("C", "M"),
        ("A", "H"),
        ("H", "M"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(C, E, A, 0.16),
            "  " + vg(C, K, A, 0.16),
            "  " + vg(B, F, A, 0.16),
            "  " + vg(A, B, M, 0.16),
            "  " + vg(A, C, M, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.92, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 03
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian bơi (giây)} & $[40; 45)$ & $[45; 50)$ & $[50; 55)$ & $[55; 60)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $3$ & $7$ & $10$ & $20$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 03 (Chặng 1 — Chuẩn khuôn Sở) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Trong tiết học thể dục, thầy giáo ghi lại thời gian bơi cự li $50$ mét (tính theo giây) "
                "của toàn bộ học sinh lớp 9A và tổng hợp kết quả trong bảng tần số ghép nhóm sau:"
                + BANG_I1
                + "\n"
                "a) Lớp 9A có tổng cộng bao nhiêu học sinh?"
                + BR
                + "b) Tính tần số tương đối (\\%) của nhóm học sinh có thời gian bơi từ $55$ giây đến dưới $60$ giây."
                + BR
                + "2) Một hộp đựng $20$ tấm thẻ giống nhau (có cùng kích thước và khối lượng), "
                "được đánh số từ $1$ đến $20$ (không có hai tấm thẻ nào đánh số trùng nhau). "
                "Bạn Nam rút ngẫu nhiên một tấm thẻ trong hộp. "
                "Tính xác suất của biến cố $E$: ``Rút được tấm thẻ ghi số chia cho $3$ dư $1$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Tổng số học sinh của lớp 9A là: $N = 3 + 7 + 10 + 20 = 40$ (học sinh).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số học sinh có thời gian bơi từ $55$ giây đến dưới $60$ giây (nhóm $[55; 60)$) là $20$ học sinh.",
                            0.25,
                        ),
                        st(
                            "Tần số tương đối của nhóm học sinh có thời gian bơi từ $55$ giây đến dưới $60$ giây là: "
                            "$\\dfrac{20}{40} \\cdot 100\\% = 50\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Không gian mẫu của phép thử là $\\Omega = \\{1;\\; 2;\\; 3;\\; \\dots;\\; 20\\}$, gồm $n(\\Omega) = 20$ kết quả có thể xảy ra đồng khả năng.",
                        st(
                            "Các kết quả thuận lợi cho biến cố $E$ (số chia cho $3$ dư $1$ trong $\\Omega$) là: "
                            "$1;\\; 4;\\; 7;\\; 10;\\; 13;\\; 16;\\; 19$, gồm $n(E) = 7$ kết quả.",
                            0.25,
                        ),
                        st(
                            "Xác suất của biến cố $E$ là: $P(E) = \\dfrac{n(E)}{n(\\Omega)} = \\dfrac{7}{20} = 0{,}35$. "
                            "Vậy xác suất của biến cố $E$ là $\\dfrac{7}{20}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tính cỡ mẫu từ bảng tần số ghép nhóm", "NB", 0.5, "THCS Mỹ Đình 1 (2025–2026)"),
                ("I.1b", "Tính tần số tương đối của nhóm $[55; 60)$ giây", "NB", 0.5, "THCS Mỹ Đình 1 (2025–2026)"),
                ("I.2", "Tính xác suất biến cố cổ điển (số chia $3$ dư $1$)", "TH", 0.5, "THCS Trạm Trôi L3 (2025–2026)"),
            ],
            "note": "Câu I.2: HS lưu ý số $1$ chia $3$ dư $1$; nếu thiếu số $1$ (tính ra $6/20$) thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$M = \\dfrac{\\sqrt{x} - 1}{\\sqrt{x}}$ và "
                "$P = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 1} + \\dfrac{2 + 8\\sqrt{x}}{x - 1} - \\dfrac{2}{1 - \\sqrt{x}}$ "
                "với $x > 0,\\; x \\neq 1$."
                + BR
                + "1) Tính giá trị của biểu thức $M$ khi $x = 49$."
                + BR
                + "2) Chứng minh $P = \\dfrac{\\sqrt{x} + 6}{\\sqrt{x} - 1}$."
                + BR
                + "3) Đặt $Q = M \\cdot P + \\dfrac{x - 5}{\\sqrt{x}}$. So sánh $Q$ với $3$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 49$ (thỏa mãn điều kiện $x > 0,\\; x \\neq 1$) vào biểu thức $M$, ta được: "
                            "$M = \\dfrac{\\sqrt{49} - 1}{\\sqrt{49}} = \\dfrac{7 - 1}{7} = \\dfrac{6}{7}$. "
                            "Vậy khi $x = 49$ thì $M = \\dfrac{6}{7}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x > 0,\\; x \\neq 1$, ta có: "
                            "$P = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 1} + \\dfrac{2 + 8\\sqrt{x}}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} + \\dfrac{2}{\\sqrt{x} - 1}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} - 2)(\\sqrt{x} - 1) + 2 + 8\\sqrt{x} + 2(\\sqrt{x} + 1)}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$"
                            + BR
                            + "$= \\dfrac{(x - 3\\sqrt{x} + 2) + 2 + 8\\sqrt{x} + 2\\sqrt{x} + 2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x + 7\\sqrt{x} + 6}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} + 1)(\\sqrt{x} + 6)}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{\\sqrt{x} + 6}{\\sqrt{x} - 1}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x > 0,\\; x \\neq 1$, ta có: "
                        "$Q = M \\cdot P + \\dfrac{x - 5}{\\sqrt{x}} = \\dfrac{\\sqrt{x} - 1}{\\sqrt{x}} \\cdot \\dfrac{\\sqrt{x} + 6}{\\sqrt{x} - 1} + \\dfrac{x - 5}{\\sqrt{x}} "
                        "= \\dfrac{\\sqrt{x} + 6 + x - 5}{\\sqrt{x}} = \\dfrac{x + \\sqrt{x} + 1}{\\sqrt{x}}$.",
                        st(
                            "Xét hiệu $Q - 3 = \\dfrac{x + \\sqrt{x} + 1}{\\sqrt{x}} - 3 = \\dfrac{x - 2\\sqrt{x} + 1}{\\sqrt{x}} = \\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x}}$.",
                            0.25,
                        ),
                        st(
                            "Vì $x > 0$ và $x \\neq 1$ nên $\\sqrt{x} > 0$ và $\\sqrt{x} - 1 \\neq 0$, suy ra $(\\sqrt{x} - 1)^2 > 0$. "
                            "Do đó $Q - 3 = \\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x}} > 0$, suy ra $Q > 3$. "
                            "Vậy $Q > 3$ với mọi $x > 0,\\; x \\neq 1$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 49$", "NB", 0.25, "PGD\\&ĐT Gia Lâm (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $P$", "TH", 0.75, "PGD\\&ĐT Gia Lâm (2024–2025)"),
                ("II.3", "Rút gọn $Q$ và so sánh $Q$ với $3$ qua xét hiệu", "VD", 0.5, "PGD\\&ĐT Gia Lâm (2024–2025)"),
            ],
            "note": "Câu II.3: Nếu HS chỉ viết $Q \\ge 3$ mà không chỉ ra $x \\neq 1$ dẫn đến dấu ``$>$'' chặt thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Nhân dịp đón Tết, một trường THCS tổ chức Hội chợ Tết Ấm nhằm gây quỹ từ thiện. "
                "Các bạn học sinh lớp 9A dự định làm một số phong bao lì xì để bán trong hội chợ. "
                "Theo kế hoạch, các bạn dự kiến mỗi ngày làm $50$ chiếc phong bao lì xì. "
                "Nhưng khi thực hiện, do trong lớp có nhiều bạn khéo tay nên mỗi ngày các bạn đã làm được $57$ chiếc. "
                "Vì vậy lớp 9A không những đã hoàn thành trước kế hoạch $1$ ngày mà còn làm thêm được $13$ chiếc phong bao lì xì nữa. "
                "Hỏi theo kế hoạch, các bạn lớp 9A dự định làm bao nhiêu chiếc phong bao lì xì? "
                "\\textit{(Giả định số phong bao lì xì làm được trong mỗi ngày theo kế hoạch và khi thực hiện đều không đổi.)}"
                + BR
                + "2) Trong tháng $1$, tổng số tiền điện và tiền nước của nhà bạn Nga là $990\\,000$ đồng. "
                "Sang tháng $2$, tiền điện giảm $5\\%$ và tiền nước tăng $20\\%$ so với tháng $1$ nên tổng số tiền điện và tiền nước tháng $2$ giảm $15\\,000$ đồng so với tháng $1$. "
                "Hỏi trong tháng $2$, nhà bạn Nga phải trả bao nhiêu tiền cho mỗi loại?"
                + BR
                + "3) Cho phương trình $4x^2 - 2x - 1 = 0$ có hai nghiệm là $x_1;\\; x_2$. "
                "Không giải phương trình, hãy tính giá trị biểu thức "
                "$A = (x_1 - x_2)^2 - x_1\\left(x_1 - \\dfrac{1}{2}\\right)$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số phong bao lì xì các bạn lớp 9A dự định làm theo kế hoạch là $x$ (chiếc; điều kiện: $x \\in \\mathbb{N}^*$).",
                            0.25,
                        ),
                        "Thời gian hoàn thành theo kế hoạch là: $\\dfrac{x}{50}$ (ngày).",
                        st(
                            "Số phong bao lì xì thực tế lớp 9A đã làm được là: $x + 13$ (chiếc). "
                            "Thời gian thực tế các bạn làm xong là: $\\dfrac{x + 13}{57}$ (ngày).",
                            0.25,
                        ),
                        st(
                            "Vì lớp 9A hoàn thành trước kế hoạch $1$ ngày nên ta có phương trình: "
                            "$\\dfrac{x}{50} - \\dfrac{x + 13}{57} = 1$.",
                            0.25,
                        ),
                        "$57x - 50(x + 13) = 2\\,850$",
                        "$57x - 50x - 650 = 2\\,850$",
                        "$7x = 3\\,500$",
                        st(
                            "$x = 500$ (thỏa mãn điều kiện). "
                            "Vậy theo kế hoạch, các bạn lớp 9A dự định làm $500$ chiếc phong bao lì xì.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số tiền điện và số tiền nước nhà bạn Nga phải trả trong tháng $1$ lần lượt là "
                            "$x$ (đồng) và $y$ (đồng), với $0 < x, y < 990\\,000$.",
                            0.25,
                        ),
                        "Vì tổng tiền điện và tiền nước tháng $1$ là $990\\,000$ đồng nên ta có phương trình: $x + y = 990\\,000$ (1).",
                        st(
                            "Sang tháng $2$, tiền điện giảm $5\\%$ (giảm $0{,}05x$ đồng) và tiền nước tăng $20\\%$ (tăng $0{,}2y$ đồng) "
                            "nên tổng số tiền giảm $15\\,000$ đồng, tức là: $0{,}05x - 0{,}2y = 15\\,000$, hay $x - 4y = 300\\,000$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 990\\,000 \\\\ x - 4y = 300\\,000 \\end{cases}$. "
                            "Trừ vế theo vế (1) cho (2), ta được $5y = 690\\,000$, suy ra $y = 138\\,000$. "
                            "Thay vào (1) ta được $x = 990\\,000 - 138\\,000 = 852\\,000$ (thỏa mãn điều kiện).",
                            0.25,
                        ),
                        st(
                            "Số tiền điện tháng $2$ nhà bạn Nga phải trả là: $852\\,000 \\cdot (1 - 5\\%) = 809\\,400$ (đồng). "
                            "Số tiền nước tháng $2$ nhà bạn Nga phải trả là: $138\\,000 \\cdot (1 + 20\\%) = 165\\,600$ (đồng). "
                            "Vậy trong tháng $2$, nhà bạn Nga phải trả $809\\,400$ đồng tiền điện và $165\\,600$ đồng tiền nước.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $4x^2 - 2x - 1 = 0$ có $a = 4,\\; b' = -1,\\; c = -1$. "
                        "Ta có $\\Delta' = (-1)^2 - 4 \\cdot (-1) = 5 > 0$, nên phương trình có hai nghiệm phân biệt $x_1;\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có: $x_1 + x_2 = \\dfrac{2}{4} = \\dfrac{1}{2}$ và $x_1 x_2 = -\\dfrac{1}{4}$.",
                            0.25,
                        ),
                        "Ta có $(x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1 x_2 = \\left(\\dfrac{1}{2}\\right)^2 - 4 \\cdot \\left(-\\dfrac{1}{4}\\right) = \\dfrac{1}{4} + 1 = \\dfrac{5}{4}$.",
                        "Mặt khác, vì $x_1 + x_2 = \\dfrac{1}{2}$ nên $x_1 - \\dfrac{1}{2} = -x_2$, suy ra "
                        "$-x_1\\left(x_1 - \\dfrac{1}{2}\\right) = x_1 x_2 = -\\dfrac{1}{4}$.",
                        st(
                            "Do đó $A = \\dfrac{5}{4} - \\dfrac{1}{4} = 1$. Vậy $A = 1$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất làm phong bao lì xì", "TH", 1.0, "THCS Chu Văn An (2024–2025)"),
                ("III.2", "Lập hệ phương trình: bài toán tiền điện, nước tăng giảm \\%", "TH", 1.0, "THCS Hoàng Hoa Thám (2024–2025)"),
                ("III.3", "Định lí Viète: tính biểu thức không đối xứng qua $x_1 + x_2$", "VD", 0.5, "PGD\\&ĐT Sơn Tây L3 (2024–2025)"),
            ],
            "note": "Câu III.2: Nếu HS chỉ tìm ra tiền tháng 1 mà quên tính tiền tháng 2 thì trừ 0,25đ. Câu III.3: HS dùng $4x_1^2 - 2x_1 = 1$ suy ra $x_1(x_1 - \\tfrac{1}{2}) = \\tfrac{1}{4}$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một tháp nước có bể chứa dạng hình cầu tâm $O$, đường kính bên trong của bể đo được là $d = 8{,}4\\text{ m}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của thành bể không đáng kể; biết $1\\text{ m}^3 = 1\\,000\\text{ lít}$; "
                "làm tròn kết quả đến hàng phần trăm)}."
                + BR
                + "a) Tính thể tích phần bên trong bể chứa của tháp nước đó."
                + BR
                + "b) Biết rằng khi nước trong bể đầy, lượng nước đó đủ dùng cho một khu dân cư gồm $1\\,344$ người trong $5$ ngày. "
                "Hỏi trung bình mỗi ngày, mỗi người trong khu dân cư dùng hết bao nhiêu lít nước?"
                + BR
                + "2) Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), nội tiếp đường tròn $(O)$. "
                "Kẻ đường cao $CE$ của tam giác $ABC$ và đường kính $AM$ của đường tròn $(O)$. "
                "Gọi $K$ là chân đường vuông góc kẻ từ điểm $C$ đến đường thẳng $AM$."
                + BR
                + "a) Chứng minh tứ giác $AEKC$ là tứ giác nội tiếp."
                + BR
                + "b) Chứng minh $\\widehat{MBC} = \\widehat{KEC}$ và $BM \\cdot KC = CM \\cdot KE$."
                + BR
                + "c) Gọi $I$ là giao điểm của $EK$ và $BC$. Đường cao $BF$ của tam giác $ABC$ cắt $CE$ tại $H$. "
                "Chứng minh $AH = 2OI$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.21",
                "caption": "Minh họa bể chứa hình cầu (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính bên trong của bể chứa hình cầu là: $R = \\dfrac{d}{2} = \\dfrac{8{,}4}{2} = 4{,}2\\text{ (m)}$.",
                        st(
                            "Thể tích phần bên trong bể chứa của tháp nước là: "
                            "$V = \\dfrac{4}{3}\\pi R^3 \\approx \\dfrac{4}{3} \\cdot 3{,}14 \\cdot 4{,}2^3 = 310{,}18176 \\approx 310{,}18\\text{ (m}^3\\text{)}$. "
                            "Vậy thể tích bể chứa nước xấp xỉ $310{,}18\\text{ m}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Đổi $310{,}18176\\text{ m}^3 = 310\\,181{,}76\\text{ lít}$. "
                            "Trung bình mỗi ngày cả khu dân cư dùng lượng nước là: "
                            "$310\\,181{,}76 : 5 = 62\\,036{,}352\\text{ (lít)}$.",
                            0.25,
                        ),
                        st(
                            "Trung bình mỗi ngày, mỗi người trong khu dân cư dùng lượng nước là: "
                            "$62\\,036{,}352 : 1\\,344 = 46{,}158 \\approx 46{,}16\\text{ (lít)}$. "
                            "Vậy trung bình mỗi ngày, mỗi người dùng xấp xỉ $46{,}16$ lít nước.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $CE$ là đường cao của $\\triangle ABC$ nên $CE \\perp AB$ tại $E$, suy ra $\\widehat{AEC} = 90^\\circ$. "
                            "Vì $K$ là chân đường vuông góc kẻ từ $C$ đến $AM$ nên $CK \\perp AM$ tại $K$, suy ra $\\widehat{AKC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $J$ là trung điểm của đoạn thẳng $AC$. Xét $\\triangle AEC$ vuông tại $E$ có $J$ là trung điểm của cạnh huyền $AC$ nên "
                            "$JA = JC = JE = \\dfrac{AC}{2}$. Do đó điểm $E$ thuộc đường tròn tâm $J$ đường kính $AC$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle AKC$ vuông tại $K$ có $J$ là trung điểm của cạnh huyền $AC$ nên "
                            "$JA = JC = JK = \\dfrac{AC}{2}$. Do đó điểm $K$ thuộc đường tròn tâm $J$ đường kính $AC$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $A,\\; E,\\; K,\\; C$ cùng thuộc đường tròn tâm $J$ đường kính $AC$. "
                            "Vậy tứ giác $AEKC$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\widehat{MBC} = \\widehat{KEC}$ (0,75đ).}",
                        st(
                            "Xét đường tròn $(O)$, ta có $\\widehat{MBC} = \\widehat{MAC}$ (hai góc nội tiếp cùng chắn cung $MC$).",
                            0.25,
                        ),
                        st(
                            "Xét đường tròn ngoại tiếp tứ giác $AEKC$ (theo câu 2a), ta có $\\widehat{KEC} = \\widehat{KAC}$ "
                            "(hai góc nội tiếp cùng chắn cung $KC$).",
                            0.25,
                        ),
                        st(
                            "Vì điểm $K$ thuộc đường thẳng $AM$ (nằm trên đoạn $AM$ do $\\triangle ABC$ nhọn) nên $\\widehat{KAC} = \\widehat{MAC}$. "
                            "Từ đó suy ra $\\widehat{MBC} = \\widehat{KEC}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $BM \\cdot KC = CM \\cdot KE$ (0,75đ).}",
                        st(
                            "Xét đường tròn $(O)$, ta có $\\widehat{MCB} = \\widehat{MAB}$ (hai góc nội tiếp cùng chắn cung $MB$).",
                            0.25,
                        ),
                        st(
                            "Xét đường tròn ngoại tiếp tứ giác $AEKC$, ta có $\\widehat{KCE} = \\widehat{KAE}$ "
                            "(hai góc nội tiếp cùng chắn cung $KE$). "
                            "Vì $E \\in AB$ và $K \\in AM$ nên $\\widehat{KAE} = \\widehat{MAB}$, suy ra $\\widehat{MCB} = \\widehat{KCE}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle MBC$ và $\\triangle KEC$ có $\\widehat{MBC} = \\widehat{KEC}$ và $\\widehat{MCB} = \\widehat{KCE}$ (chứng minh trên). "
                            "Suy ra $\\triangle MBC \\backsim \\triangle KEC$ (g.g), suy ra $\\dfrac{BM}{KE} = \\dfrac{CM}{KC}$ (tỉ số các cạnh tương ứng). "
                            "Do đó $BM \\cdot KC = CM \\cdot KE$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì $AM$ là đường kính của đường tròn $(O)$ nên $\\widehat{ABM} = 90^\\circ$ và $\\widehat{ACM} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), "
                        "suy ra $BM \\perp AB$ và $CM \\perp AC$.",
                        "Mà $CE \\perp AB$ (giả thiết) nên $CE /\\!/ BM$, hay $CH /\\!/ BM$. "
                        "Tương tự, $BF \\perp AC$ (giả thiết) nên $BF /\\!/ CM$, hay $BH /\\!/ CM$. "
                        "Do đó tứ giác $BHCM$ là hình bình hành.",
                        st(
                            "Vì $CE /\\!/ BM$ nên $\\widehat{ICE} = \\widehat{MBC}$ (hai góc so le trong). "
                            "Kết hợp với $\\widehat{MBC} = \\widehat{KEC}$ (câu 2b), suy ra $\\widehat{ICE} = \\widehat{IEC}$, "
                            "nên $\\triangle IEC$ cân tại $I$, suy ra $IE = IC$ (1). "
                            "Mặt khác, $\\triangle BEC$ vuông tại $E$ nên $\\widehat{IBE} + \\widehat{ICE} = 90^\\circ$ và $\\widehat{IEB} + \\widehat{IEC} = 90^\\circ$. "
                            "Vì $\\widehat{ICE} = \\widehat{IEC}$ nên $\\widehat{IBE} = \\widehat{IEB}$, do đó $\\triangle IBE$ cân tại $I$, suy ra $IB = IE$ (2). "
                            "Từ (1) và (2) suy ra $IB = IC$, tức $I$ là trung điểm của $BC$.",
                            0.25,
                        ),
                        st(
                            "Vì $BHCM$ là hình bình hành có $I$ là trung điểm của đường chéo $BC$ nên $I$ cũng là trung điểm của đường chéo $HM$. "
                            "Xét $\\triangle AHM$ có $O$ là trung điểm của $AM$ và $I$ là trung điểm của $HM$, nên $OI$ là đường trung bình của $\\triangle AHM$. "
                            "Suy ra $OI = \\dfrac{1}{2}AH$, hay $AH = 2OI$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích hình cầu thực tế (bể chứa tháp nước)", "NB", 0.5, "THCS Nguyễn Trường Tộ (2024–2025)"),
                ("IV.1b", "Đổi đơn vị $\\text{m}^3 \\to \\text{lít}$ và tính lượng nước/người/ngày", "TH", 0.5, "THCS Nguyễn Trường Tộ (2024–2025)"),
                ("IV.2a", "Chứng minh tứ giác $AEKC$ nội tiếp (đường kính $AC$)", "TH", 1.0, "Phường Ba Đình (2025–2026)"),
                ("IV.2b", "Chứng minh góc bằng nhau và hệ thức $BM \\cdot KC = CM \\cdot KE$", "VD", 1.5, "Phường Ba Đình (2025–2026)"),
                ("IV.2c", "Chứng minh $I$ là trung điểm $BC$ và $AH = 2OI$", "VDC", 0.5, "Phường Ba Đình (2025–2026)"),
            ],
            "note": "Bài IV.1b: HS lấy giá trị đã làm tròn $310{,}18\\text{ m}^3$ tính tiếp vẫn ra $46{,}16$ lít và cho điểm tối đa. Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một doanh nghiệp sản xuất độc quyền một loại sản phẩm. "
                "Giả sử khi sản xuất và bán hết $x$ sản phẩm đó (với $0 < x \\le 400$), tổng số tiền doanh nghiệp thu được là "
                "$f(x) = 400x - x^2$ (đơn vị: chục nghìn đồng) và tổng chi phí doanh nghiệp chi ra là "
                "$g(x) = x^2 + 280x + 10$ (đơn vị: chục nghìn đồng). "
                "Mức thuế phụ thu trên một đơn vị sản phẩm bán được là $t$ (chục nghìn đồng), với $0 < t < 100$. "
                "Tìm mức thuế phụ thu $t$ sao cho nhà nước nhận được số tiền thuế phụ thu lớn nhất và doanh nghiệp cũng thu được lợi nhuận lớn nhất theo mức thuế phụ thu đó. "
                "\\textit{(Biết rằng: Lợi nhuận $=$ Tổng doanh thu $-$ Chi phí $-$ Thuế.)}"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Khi bán hết $x$ sản phẩm với mức thuế phụ thu $t$ (chục nghìn đồng/sản phẩm), tổng số tiền thuế phụ thu là $t \\cdot x$ (chục nghìn đồng). "
                        "Lợi nhuận của doanh nghiệp (tính theo chục nghìn đồng) là: "
                        "$L(x) = f(x) - g(x) - tx = (400x - x^2) - (x^2 + 280x + 10) - tx = -2x^2 + (120 - t)x - 10$.",
                        st(
                            "Biến đổi $L(x)$ bằng cách tách bình phương hoàn chỉnh: "
                            "$L(x) = -2\\left[x^2 - 2 \\cdot x \\cdot \\dfrac{120 - t}{4} + \\left(\\dfrac{120 - t}{4}\\right)^2\\right] + \\dfrac{(120 - t)^2}{8} - 10 "
                            "= -2\\left(x - \\dfrac{120 - t}{4}\\right)^2 + \\dfrac{(120 - t)^2}{8} - 10 \\le \\dfrac{(120 - t)^2}{8} - 10$. "
                            "Vì $0 < t < 100$ nên $5 < \\dfrac{120 - t}{4} < 30$ (thỏa mãn $0 < x \\le 400$). "
                            "Do đó doanh nghiệp đạt lợi nhuận lớn nhất khi $x = \\dfrac{120 - t}{4}$.",
                            0.25,
                        ),
                        "Khi đó, tổng số tiền thuế phụ thu nhà nước nhận được (tính theo chục nghìn đồng) là: "
                        "$T(t) = t \\cdot x = t \\cdot \\dfrac{120 - t}{4} = \\dfrac{-t^2 + 120t}{4} = \\dfrac{-(t - 60)^2 + 3\\,600}{4} = 900 - \\dfrac{(t - 60)^2}{4}$.",
                        st(
                            "Vì $(t - 60)^2 \\ge 0$ với mọi $t$ nên $T(t) \\le 900$. "
                            "Dấu ``$=$'' xảy ra khi $t - 60 = 0$, tức $t = 60$ (thỏa mãn điều kiện $0 < t < 100$; khi đó số sản phẩm là $x = \\dfrac{120 - 60}{4} = 15$, thỏa mãn $0 < x \\le 400$). "
                            "Vậy mức thuế phụ thu cần tìm là $t = 60$ (chục nghìn đồng), tức $600\\,000$ đồng trên mỗi đơn vị sản phẩm.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu kinh tế hai tầng (lợi nhuận doanh nghiệp \\& thuế nhà nước)", "VDC", 0.5, "THCS Mỹ Đình 2 L1 (2025–2026)"),
            ],
            "note": "HS phải dùng biến đổi tam thức bậc hai (tách bình phương hoàn chỉnh) để tìm $x = \\tfrac{120 - t}{4}$ và $t = 60$; chỉ rõ dấu bằng và kiểm tra điều kiện $0 < x \\le 400$, $0 < t < 100$.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(3, DATA)
