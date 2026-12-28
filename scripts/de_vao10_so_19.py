#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 19 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_19.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-19/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ hình quạt tròn Bài I.1 (Các thị trường cung cấp cà phê cho Tây Ban Nha)
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\vspace{-4pt}\\begin{center}\n"
    "\\begin{tikzpicture}[scale=0.68, line width=0.7pt]\n"
    "  \\filldraw[fill=yellow!28, draw=black] (0,0) -- (90:1.42) arc (90:70.2:1.42) -- cycle;\n"
    "  \\filldraw[fill=teal!32, draw=black] (0,0) -- (70.2:1.42) arc (70.2:-38.16:1.42) -- cycle;\n"
    "  \\filldraw[fill=gray!16, draw=black] (0,0) -- (-38.16:1.42) arc (-38.16:-132.12:1.42) -- cycle;\n"
    "  \\filldraw[fill=orange!24, draw=black] (0,0) -- (-132.12:1.42) arc (-132.12:-177.48:1.42) -- cycle;\n"
    "  \\filldraw[fill=blue!18, draw=black] (0,0) -- (-177.48:1.42) arc (-177.48:-246.24:1.42) -- cycle;\n"
    "  \\filldraw[fill=purple!18, draw=black] (0,0) -- (-246.24:1.42) arc (-246.24:-270:1.42) -- cycle;\n"
    "  \\draw[line width=0.55pt] (80.1:1.15) -- (76:1.72) -- (1.45,1.67) node[right, font=\\footnotesize] {In-đô-nê-xi-a $5{,}5\\%$};\n"
    "  \\draw[line width=0.55pt] (16.0:1.15) -- (16.0:1.72) -- (1.92,0.47) node[right, font=\\footnotesize] {Việt Nam $30{,}1\\%$};\n"
    "  \\draw[line width=0.55pt] (-85.1:1.15) -- (-75:1.72) -- (1.45,-1.66) node[right, font=\\footnotesize] {Thị trường khác $26{,}1\\%$};\n"
    "  \\draw[line width=0.55pt] (-154.8:1.15) -- (-154.8:1.72) -- (-1.92,-0.73) node[left, font=\\footnotesize] {Đức $12{,}6\\%$};\n"
    "  \\draw[line width=0.55pt] (148.1:1.15) -- (148.1:1.72) -- (-1.92,0.91) node[left, font=\\footnotesize] {Bra-xin $19{,}1\\%$};\n"
    "  \\draw[line width=0.55pt] (101.9:1.15) -- (105:1.72) -- (-1.45,1.67) node[left, font=\\footnotesize] {Bỉ $6{,}6\\%$};\n"
    "\\end{tikzpicture}\n"
    "\\end{center}\\vspace{-4pt}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Chiếc ly thủy tinh phần trên hình nón (d = 12 cm, h = 8 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.64, line width=0.8pt]
  % Phần trên hình nón ngược: miệng ly tại y=2.55 (rx=1.40, ry=0.28), đỉnh nón tại (0, 0.55)
  \fill[cyan!10] (-1.40,2.55) -- (0,0.55) -- (1.40,2.55) arc (0:-180:1.40cm and 0.28cm);
  \fill[cyan!18] (0,2.55) ellipse (1.40cm and 0.28cm);
  % Đường bao hình nón và miệng ly
  \draw (-1.40,2.55) -- (0,0.55) -- (1.40,2.55);
  \draw (0,2.55) ellipse (1.40cm and 0.28cm);
  % Chân ly và đế ly
  \draw[line width=1.1pt] (0,0.55) -- (0,-0.22);
  \fill[gray!18] (0,-0.22) ellipse (0.72cm and 0.14cm);
  \draw (0,-0.22) ellipse (0.72cm and 0.14cm);
  % Trục chiều cao và đường kính miệng ly
  \draw[dashed, line width=0.6pt] (-1.40,2.55) -- (1.40,2.55);
  \draw[dashed, line width=0.6pt] (0,2.55) -- (0,0.55);
  \fill (0,2.55) circle (1.2pt);
  % Kích thước đường kính d = 12 cm
  \draw[<->, >=stealth, line width=0.65pt] (-1.40,3.12) -- (1.40,3.12)
    node[midway, above, font=\footnotesize] {$d = 12\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (-1.40,2.55) -- (-1.40,3.18);
  \draw[densely dotted, line width=0.5pt] (1.40,2.55) -- (1.40,3.18);
  % Kích thước chiều cao h = 8 cm
  \draw[<->, >=stealth, line width=0.65pt] (1.82,0.55) -- (1.82,2.55)
    node[midway, right, font=\footnotesize] {$h = 8\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (0,0.55) -- (1.88,0.55);
  \draw[densely dotted, line width=0.5pt] (1.40,2.55) -- (1.88,2.55);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (O=(0,0), R=3, C=122°, D=(-1.1,0))
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def mid(a, b):
        return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)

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
    ang = math.radians(110)
    C = (R * math.cos(ang), R * math.sin(ang))
    D = (-2.0, 0.0)
    cd = sub(D, C)
    C2 = add(C, (-cd[1], cd[0]))
    E = inter(C, C2, A, (A[0], 1.0))
    F = inter(C, C2, B, (B[0], 1.0))
    M = inter(A, C, D, E)
    N = inter(B, C, D, F)
    P = mid(D, E)
    Q = mid(D, F)
    I = mid(M, N)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert dist(C, A) < dist(C, B)
    assert abs((E[0] - D[0]) * (F[0] - D[0]) + (E[1] - D[1]) * (F[1] - D[1])) < 1e-9
    assert abs(M[1] - N[1]) < 1e-9
    assert abs(dist(P, C) - dist(P, D)) < 1e-9
    assert abs(dist(Q, C) - dist(Q, D)) < 1e-9
    assert abs(dist(I, C) - dist(I, D)) < 1e-9
    assert abs((I[0] - O[0]) * (C[1] - O[1]) - (I[1] - O[1]) * (C[0] - O[0])) < 1e-9

    pts = {
        "O": (O[0], O[1], "below"),
        "A": (A[0], A[1], "below left"),
        "B": (B[0], B[1], "below right"),
        "C": (C[0], C[1], "above left"),
        "D": (D[0], D[1], "below"),
        "E": (E[0], E[1], "above left"),
        "F": (F[0], F[1], "above right"),
        "M": (M[0], M[1], "left"),
        "N": (N[0], N[1], "above right"),
        "P": (P[0], P[1], "left"),
        "Q": (Q[0], Q[1], "below"),
        "I": (I[0], I[1], "above right"),
    }
    segs = [
        ("A", "B"),
        ("A", "C"),
        ("B", "C"),
        ("A", "E"),
        ("B", "F"),
        ("E", "F"),
        ("C", "D"),
        ("D", "E"),
        ("D", "F"),
    ]
    dashed = [
        ("M", "N"),
        ("P", "Q"),
        ("C", "O"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(E, A, B, 0.17),
            "  " + vg(F, B, A, 0.17),
            "  " + vg(E, C, D, 0.17),
            "  " + vg(E, D, F, 0.17),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.88, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 19
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 19 (Chặng 3 — Thực chiến \\& chống mất điểm oan) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Biểu đồ hình quạt tròn dưới đây biểu diễn kết quả thống kê \\textit{(tính theo tỉ số phần trăm)} "
                "các thị trường cung cấp cà phê cho Tây Ban Nha trong $7$ tháng đầu năm 2022:"
                + BIEU_DO_I1
                + "\n"
                "a) Trong $7$ tháng đầu năm 2022, thị trường nào cung cấp cà phê cho Tây Ban Nha nhiều nhất? Ít nhất?"
                + BR
                + "b) Biết tổng lượng cà phê mà tất cả các thị trường cung cấp cho Tây Ban Nha trong $7$ tháng đầu năm 2022 "
                "là $222\\,956$ tấn. Hãy cho biết lượng cà phê mà thị trường Việt Nam cung cấp cho Tây Ban Nha nhiều gấp mấy lần "
                "thị trường Bỉ? \\textit{(Làm tròn kết quả đến hàng đơn vị).}"
                + BR
                + "2) Một hộp chứa ba viên bi xanh lần lượt ghi các số $1;\\; 2;\\; 3$ và hai viên bi đỏ lần lượt ghi các số $4;\\; 5$. "
                "Các viên bi trong hộp có cùng kích thước và khối lượng như nhau. Bạn An chọn ngẫu nhiên đồng thời hai viên bi trong hộp. "
                "Gọi $A$ là biến cố ``An chọn được hai viên bi khác màu''. Tính xác suất của biến cố $A$."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Quan sát biểu đồ hình quạt tròn, trong $7$ tháng đầu năm 2022: "
                            "thị trường cung cấp cà phê cho Tây Ban Nha nhiều nhất là Việt Nam ($30{,}1\\%$); "
                            "thị trường cung cấp ít nhất là In-đô-nê-xi-a ($5{,}5\\%$).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Lượng cà phê thị trường Việt Nam cung cấp chiếm $30{,}1\\%$ tổng lượng cà phê và thị trường Bỉ chiếm $6{,}6\\%$ tổng lượng cà phê. "
                            "Tỉ số lượng cà phê thị trường Việt Nam cung cấp so với thị trường Bỉ là: "
                            "$\\dfrac{30{,}1\\% \\cdot 222\\,956}{6{,}6\\% \\cdot 222\\,956} = \\dfrac{30{,}1}{6{,}6} = \\dfrac{301}{66} \\approx 4{,}56$.",
                            0.25,
                        ),
                        st(
                            "Làm tròn kết quả đến hàng đơn vị, ta được $5$. "
                            "Vậy lượng cà phê thị trường Việt Nam cung cấp cho Tây Ban Nha nhiều gấp khoảng $5$ lần thị trường Bỉ.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Vì các viên bi có cùng kích thước và khối lượng nên các kết quả của phép thử là đồng khả năng.",
                        st(
                            "Không gian mẫu $\\Omega$ gồm các tập hợp $2$ số ghi trên hai viên bi chọn đồng thời: "
                            "$\\Omega = \\{\\{1;2\\},\\; \\{1;3\\},\\; \\{1;4\\},\\; \\{1;5\\},\\; \\{2;3\\},\\; \\{2;4\\},\\; \\{2;5\\},\\; \\{3;4\\},\\; \\{3;5\\},\\; \\{4;5\\}\\}$, "
                            "nên $n(\\Omega) = 10$.",
                            0.25,
                        ),
                        st(
                            "Các kết quả thuận lợi cho biến cố $A$ (gồm $1$ bi xanh và $1$ bi đỏ) là: "
                            "$\\{1;4\\},\\; \\{1;5\\},\\; \\{2;4\\},\\; \\{2;5\\},\\; \\{3;4\\},\\; \\{3;5\\}$, nên $n(A) = 6$. "
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{6}{10} = \\dfrac{3}{5} = 0{,}6$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc biểu đồ hình quạt tròn tìm thị trường lớn nhất, nhỏ nhất", "NB", 0.5, "THCS Phú La (2024–2025)"),
                ("I.1b", "Tính tỉ số lượng cà phê Việt Nam so với Bỉ và làm tròn", "NB", 0.5, "THCS Phú La (2024–2025)"),
                ("I.2", "Tính xác suất chọn đồng thời hai viên bi khác màu", "TH", 0.5, "PGD\\&ĐT Hai Bà Trưng (2024–2025)"),
            ],
            "note": "Câu I.1b: HS tính riêng lượng cà phê của Việt Nam ($67\\,109{,}756$ tấn) và Bỉ ($14\\,715{,}096$ tấn) rồi chia vẫn cho điểm tối đa; không làm tròn đến hàng đơn vị trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} - 1}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 1} + \\dfrac{1}{1 - \\sqrt{x}} + \\dfrac{2}{x - 1}$ "
                "với $x \\ge 0;\\; x \\neq 1$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} + 1}$."
                + BR
                + "3) Cho $P = A \\cdot B$. Tìm số nguyên dương $x$ để $P$ đạt giá trị nhỏ nhất."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x \\ge 0;\\; x \\neq 1$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{9} - 2}{\\sqrt{9} - 1} = \\dfrac{3 - 2}{3 - 1} = \\dfrac{1}{2}$. "
                            "Vậy khi $x = 9$ thì $A = \\dfrac{1}{2}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0;\\; x \\neq 1$, ta có: "
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 1} - \\dfrac{1}{\\sqrt{x} - 1} + \\dfrac{2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 1) - (\\sqrt{x} + 1) + 2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x - \\sqrt{x} - \\sqrt{x} - 1 + 2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x - 2\\sqrt{x} + 1}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} - 1)^2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} + 1}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Với $x \\ge 0;\\; x \\neq 1$, ta có: "
                            "$P = A \\cdot B = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} - 1} \\cdot \\dfrac{\\sqrt{x} - 1}{\\sqrt{x} + 1} "
                            "= \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 1} = \\dfrac{(\\sqrt{x} + 1) - 3}{\\sqrt{x} + 1} = 1 - \\dfrac{3}{\\sqrt{x} + 1}$.",
                            0.25,
                        ),
                        "Vì $x$ là số nguyên dương và $x \\neq 1$ nên $x \\ge 2$, suy ra $\\sqrt{x} \\ge \\sqrt{2}$, "
                        "do đó $\\sqrt{x} + 1 \\ge \\sqrt{2} + 1 > 0$.",
                        "Suy ra $\\dfrac{3}{\\sqrt{x} + 1} \\le \\dfrac{3}{\\sqrt{2} + 1} = 3(\\sqrt{2} - 1)$, "
                        "nên $P = 1 - \\dfrac{3}{\\sqrt{x} + 1} \\ge 1 - 3(\\sqrt{2} - 1) = 4 - 3\\sqrt{2}$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $x = 2$ (thỏa mãn $x$ nguyên dương và $x \\neq 1$). "
                            "Vậy $x = 2$ là giá trị cần tìm để $P$ đạt giá trị nhỏ nhất (bằng $4 - 3\\sqrt{2}$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "THCS Thái Thịnh (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Thái Thịnh (2024–2025)"),
                ("II.3", "Tìm $x$ nguyên dương ($x \\neq 1$) để $P = A \\cdot B$ nhỏ nhất", "VD", 0.5, "THCS Thái Thịnh (2024–2025)"),
            ],
            "note": "Câu II.3: HS chọn $x = 0$ (không nguyên dương) hoặc $x = 1$ (vi phạm ĐKXĐ) không cho 0,25đ kết luận.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một đội thanh niên tình nguyện dự định trồng $700$ cây xanh, số cây mỗi người trồng là như nhau. "
                "Nếu có thêm $3$ người tham gia thì số cây mỗi người trồng giảm đi $3$ cây (tổng số cây cần trồng không đổi). "
                "Hỏi đội thanh niên tình nguyện đó có bao nhiêu người?"
                + BR
                + "2) Để thành lập đội bóng rổ của trường, thầy thể dục đưa ra quy định tuyển chọn như sau: "
                "mỗi bạn dự tuyển sẽ được ném $15$ quả bóng vào rổ; mỗi quả bóng ném trúng vào rổ được cộng thêm $5$ điểm, "
                "mỗi quả bóng ném ra ngoài bị trừ $2$ điểm. Khi bắt đầu cuộc tuyển chọn, mỗi bạn dự tuyển được tặng $20$ điểm. "
                "Nếu bạn nào có số điểm từ $80$ điểm trở lên thì sẽ được chọn vào đội tuyển. "
                "Hỏi một bạn học sinh muốn được chọn vào đội tuyển thì phải ném ít nhất bao nhiêu quả bóng trúng vào rổ?"
                + BR
                + "3) Cho phương trình $2x^2 - 3x - 4 = 0$ có hai nghiệm là $x_1;\\; x_2$. "
                "Không giải phương trình, hãy tính giá trị của biểu thức "
                "$A = 2(x_1 - x_2)^2 - 4x_1\\left(x_1 - \\dfrac{3}{2}\\right)$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số người của đội thanh niên tình nguyện là $x$ (người; điều kiện: $x \\in \\mathbb{N}^*$).",
                            0.25,
                        ),
                        "Số cây mỗi người dự định trồng là $\\dfrac{700}{x}$ (cây). "
                        "Nếu có thêm $3$ người thì tổng số người là $x + 3$ (người) và số cây mỗi người trồng là $\\dfrac{700}{x + 3}$ (cây).",
                        st(
                            "Vì số cây mỗi người trồng giảm đi $3$ cây nên ta có phương trình: "
                            "$\\dfrac{700}{x} - \\dfrac{700}{x + 3} = 3$.",
                            0.25,
                        ),
                        "Quy đồng và khử mẫu (vì $x > 0$ nên $x(x + 3) \\neq 0$), ta được: "
                        "$700(x + 3) - 700x = 3x(x + 3)$",
                        st(
                            "$2\\,100 = 3x^2 + 9x$, suy ra $x^2 + 3x - 700 = 0$.",
                            0.25,
                        ),
                        "Ta có $\\Delta = 3^2 - 4 \\cdot 1 \\cdot (-700) = 9 + 2\\,800 = 2\\,809 > 0$, nên $\\sqrt{\\Delta} = 53$.",
                        st(
                            "Phương trình có hai nghiệm phân biệt: $x_1 = \\dfrac{-3 + 53}{2} = 25$ (thỏa mãn điều kiện) "
                            "và $x_2 = \\dfrac{-3 - 53}{2} = -28$ (loại). "
                            "Vậy đội thanh niên tình nguyện đó có $25$ người.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số quả bóng học sinh đó ném trúng vào rổ là $x$ (quả; điều kiện: $x \\in \\mathbb{N},\\; 0 \\le x \\le 15$).",
                            0.25,
                        ),
                        "Khi đó số quả bóng ném ra ngoài là $15 - x$ (quả).",
                        st(
                            "Tổng số điểm bạn học sinh đó đạt được là: $20 + 5x - 2(15 - x) = 7x - 10$ (điểm).",
                            0.25,
                        ),
                        st(
                            "Để được chọn vào đội tuyển, bạn học sinh cần có số điểm từ $80$ điểm trở lên nên ta có bất phương trình: "
                            "$7x - 10 \\ge 80$.",
                            0.25,
                        ),
                        "Giải bất phương trình: $7x \\ge 90$, suy ra $x \\ge \\dfrac{90}{7} \\approx 12{,}86$.",
                        st(
                            "Vì $x \\in \\mathbb{N}$ và $0 \\le x \\le 15$ nên giá trị nhỏ nhất của $x$ là $13$. "
                            "Vậy học sinh đó phải ném ít nhất $13$ quả bóng trúng vào rổ để được chọn vào đội tuyển.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $2x^2 - 3x - 4 = 0$ có $a = 2,\\; b = -3,\\; c = -4$. "
                        "Vì $a \\cdot c = 2 \\cdot (-4) = -8 < 0$ (hoặc $\\Delta = (-3)^2 - 4 \\cdot 2 \\cdot (-4) = 41 > 0$) nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có: $x_1 + x_2 = \\dfrac{3}{2}$ và $x_1 x_2 = -2$. "
                            "Mặt khác, vì $x_1$ là nghiệm của phương trình nên $2x_1^2 - 3x_1 - 4 = 0$, suy ra $2x_1^2 - 3x_1 = 4$.",
                            0.25,
                        ),
                        "Ta biến đổi biểu thức $A$:",
                        "$A = 2\\left[(x_1 + x_2)^2 - 4x_1 x_2\\right] - 2(2x_1^2 - 3x_1)$",
                        st(
                            "$= 2\\left[\\left(\\dfrac{3}{2}\\right)^2 - 4 \\cdot (-2)\\right] - 2 \\cdot 4 "
                            "= 2\\left(\\dfrac{9}{4} + 8\\right) - 8 = \\dfrac{41}{2} - 8 = \\dfrac{25}{2}$. "
                            "Vậy $A = \\dfrac{25}{2}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất trồng $700$ cây xanh", "TH", 1.0, "PGD\\&ĐT Long Biên (2024–2025)"),
                ("III.2", "Lập bất phương trình: bài toán tính điểm tuyển chọn bóng rổ", "TH", 1.0, "THCS Ba Đình (2025–2026)"),
                ("III.3", "Định lí Viète kết hợp hạ bậc theo nghiệm phương trình", "VD", 0.5, "THCS Mỹ Đình 1 (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS không kiểm tra $\\Delta > 0$ (hoặc $ac < 0$) nhắc nhở, không trừ nếu đề đã cho sẵn hai nghiệm nhưng nên ghi đầy đủ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một chiếc ly thủy tinh (như hình vẽ), phần phía trên có dạng hình nón có chiều cao $h = 8\\text{ cm}$, "
                "đường kính miệng ly $d = 12\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của thành ly không đáng kể; biết $1\\text{ ml} = 1\\text{ cm}^3$)}."
                + BR
                + "a) Hỏi chiếc ly trên đựng đầy được bao nhiêu xăng-ti-mét khối nước?"
                + BR
                + "b) Trong một sự kiện, người ta sử dụng rượu vang và dùng loại ly trên. Mỗi chai rượu vang có dung tích $750\\text{ ml}$. "
                "Hỏi một chai rượu vang rót được nhiều nhất bao nhiêu ly trên, biết rằng lượng rượu rót vào mỗi ly đều chiếm $80\\%$ dung tích ly?"
                + BR
                + "2) Cho đường tròn tâm $O$, đường kính $AB$. Lấy điểm $C$ thuộc đường tròn $(O)$ sao cho $CA < CB$ ($C \\neq A$) "
                "và điểm $D$ thuộc đoạn thẳng $OA$ ($D$ khác $O,\\; A$). Đường thẳng qua $C$ vuông góc với $CD$ cắt các tiếp tuyến của $(O)$ "
                "tại $A$ và $B$ lần lượt tại $E$ và $F$."
                + BR
                + "a) Chứng minh bốn điểm $A,\\; C,\\; D,\\; E$ cùng thuộc một đường tròn."
                + BR
                + "b) Chứng minh $\\widehat{FCB} = \\widehat{FDB}$ và tam giác $DEF$ là tam giác vuông."
                + BR
                + "c) Đường thẳng $AC$ cắt $DE$ tại $M$, đường thẳng $BC$ cắt $DF$ tại $N$. Lấy $P,\\; Q$ lần lượt là trung điểm của $DE,\\; DF$. "
                "Chứng minh ba đường thẳng $MN,\\; PQ,\\; CO$ đồng quy.\\vspace{-6pt}"
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.19",
                "caption": "Minh họa chiếc ly thủy tinh hình nón (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính miệng ly hình nón là: $R = \\dfrac{d}{2} = \\dfrac{12}{2} = 6\\text{ (cm)}$.",
                        st(
                            "Thể tích phần hình nón của chiếc ly là: "
                            "$V = \\dfrac{1}{3}\\pi R^2 h \\approx \\dfrac{1}{3} \\cdot 3{,}14 \\cdot 6^2 \\cdot 8 = 301{,}44\\text{ (cm}^3\\text{)}$. "
                            "Vậy chiếc ly đựng đầy được xấp xỉ $301{,}44\\text{ cm}^3$ nước.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Lượng rượu rót vào mỗi ly chiếm $80\\%$ dung tích ly nên bằng: "
                            "$80\\% \\cdot 301{,}44 = 241{,}152\\text{ (cm}^3\\text{)} = 241{,}152\\text{ (ml)}$.",
                            0.25,
                        ),
                        st(
                            "Ta có: $\\dfrac{750}{241{,}152} \\approx 3{,}11$. "
                            "Vậy một chai rượu vang $750\\text{ ml}$ rót được nhiều nhất $3$ ly trên.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $AE$ là tiếp tuyến của đường tròn $(O)$ tại $A$ nên $AE \\perp AB$ tại $A$, suy ra $\\widehat{EAD} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì đường thẳng $EF$ đi qua $C$ và vuông góc với $CD$ nên $EC \\perp CD$ tại $C$, suy ra $\\widehat{ECD} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle EAD$ vuông tại $A$ có $P$ là trung điểm cạnh huyền $ED$ nên $PA = PE = PD = \\dfrac{ED}{2}$. "
                            "Tương tự, $\\triangle ECD$ vuông tại $C$ có $P$ là trung điểm cạnh huyền $ED$ nên $PC = PE = PD = \\dfrac{ED}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $PA = PC = PD = PE$, nên bốn điểm $A,\\; C,\\; D,\\; E$ cùng thuộc đường tròn tâm $P$ đường kính $ED$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\widehat{FCB} = \\widehat{FDB}$ (0,75đ).}",
                        st(
                            "Vì $BF$ là tiếp tuyến của $(O)$ tại $B$ nên $BF \\perp AB$ tại $B$, suy ra $\\widehat{FBD} = 90^\\circ$. "
                            "Lại có $EF \\perp CD$ tại $C$ nên $\\widehat{FCD} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Hai tam giác vuông $\\triangle FBD$ và $\\triangle FCD$ chung cạnh huyền $FD$ (trung điểm $Q$), "
                            "nên $QB = QC = QD = QF = \\dfrac{FD}{2}$. Suy ra bốn điểm $B,\\; C,\\; D,\\; F$ cùng thuộc đường tròn tâm $Q$ đường kính $FD$.",
                            0.25,
                        ),
                        st(
                            "Trong đường tròn đường kính $FD$, hai góc $\\widehat{FCB}$ và $\\widehat{FDB}$ là hai góc nội tiếp cùng chắn cung $FB$, "
                            "suy ra $\\widehat{FCB} = \\widehat{FDB}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $\\triangle DEF$ là tam giác vuông (0,75đ).}",
                        st(
                            "Trong đường tròn đường kính $ED$ đi qua $A,\\; C,\\; D,\\; E$ (câu 2a), hai góc $\\widehat{EDA}$ và $\\widehat{ECA}$ cùng chắn cung $EA$ "
                            "nên $\\widehat{EDA} = \\widehat{ECA}$.",
                            0.25,
                        ),
                        st(
                            "Vì $C$ thuộc đường tròn $(O)$ đường kính $AB$ nên $\\widehat{ACB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Vì $C$ nằm giữa $E$ và $F$ nên $\\widehat{ECA} + \\widehat{ACB} + \\widehat{FCB} = 180^\\circ$, "
                            "suy ra $\\widehat{ECA} + \\widehat{FCB} = 180^\\circ - 90^\\circ = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\widehat{EDA} + \\widehat{FDB} = 90^\\circ$. "
                            "Lại có $D$ thuộc đoạn thẳng $AB$ nên $\\widehat{EDA} + \\widehat{EDF} + \\widehat{FDB} = 180^\\circ$, "
                            "suy ra $\\widehat{EDF} = 180^\\circ - 90^\\circ = 90^\\circ$. Vậy $\\triangle DEF$ vuông tại $D$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Theo câu 2a và 2b, $P$ là tâm đường tròn ngoại tiếp tứ giác $ACDE$ nên $PC = PD$; "
                        "$Q$ là tâm đường tròn ngoại tiếp tứ giác $BCDF$ nên $QC = QD$. Suy ra $PQ$ là đường trung trực của đoạn thẳng $CD$ (1).",
                        st(
                            "Xét tứ giác $CMDN$ có $\\widehat{MCN} = \\widehat{ACB} = 90^\\circ$ và $\\widehat{MDN} = \\widehat{EDF} = 90^\\circ$. "
                            "Gọi $I$ là trung điểm của $MN$, khi đó hai tam giác vuông $\\triangle MCN$ và $\\triangle MDN$ có chung cạnh huyền $MN$ "
                            "nên $IC = IM = IN = ID = \\dfrac{MN}{2}$. "
                            "Vì $IC = ID$ nên $I$ thuộc đường trung trực của $CD$; kết hợp với (1) suy ra $I \\in PQ$ (2).",
                            0.25,
                        ),
                        "Bốn điểm $C,\\; M,\\; D,\\; N$ cùng thuộc đường tròn đường kính $MN$ nên $\\widehat{MND} = \\widehat{MCD}$ (cùng chắn cung $MD$). "
                        "Trong đường tròn ngoại tiếp tứ giác $ACDE$, ta có $\\widehat{MCD} = \\widehat{ACD} = \\widehat{AED}$ (cùng chắn cung $AD$). "
                        "Trong $\\triangle EAD$ vuông tại $A$ có $\\widehat{AED} = 90^\\circ - \\widehat{EDA} = \\widehat{FDB}$ (vì $\\widehat{EDA} + \\widehat{FDB} = 90^\\circ$).",
                        st(
                            "Suy ra $\\widehat{MND} = \\widehat{FDB}$, mà hai góc này ở vị trí so le trong nên $MN /\\!/ AB$. "
                            "Gọi $I'$ là giao điểm của $CO$ và $MN$. Trong $\\triangle CAB$ có $MN /\\!/ AB$ ($M \\in AC,\\; N \\in BC$), "
                            "áp dụng hệ quả định lí Thalès cho $\\triangle CAO$ và $\\triangle CBO$ ta có $\\dfrac{MI'}{AO} = \\dfrac{CI'}{CO} = \\dfrac{NI'}{BO}$. "
                            "Vì $AO = BO = R$ nên $MI' = NI'$, suy ra $I'$ trùng với trung điểm $I$ của $MN$, tức là $I \\in CO$ (3). "
                            "Từ (2) và (3) suy ra ba đường thẳng $MN,\\; PQ,\\; CO$ cùng đi qua $I$ (đồng quy tại trung điểm $I$ của $MN$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính thể tích hình nón thực tế (ly thủy tinh)", "NB", 0.5, "Cụm THCS Quận Ba Đình (2024–2025)"),
                ("IV.1b", "Đổi đơn vị $\\text{cm}^3 \\to \\text{ml}$ và tìm số ly rót được ($80\\%$)", "TH", 0.5, "Cụm THCS Quận Ba Đình (2024–2025)"),
                ("IV.2a", "Chứng minh bốn điểm $A,\\; C,\\; D,\\; E$ cùng thuộc một đường tròn", "TH", 1.0, "PGD\\&ĐT Hoàn Kiếm (2024–2025)"),
                ("IV.2b", "Chứng minh $\\widehat{FCB} = \\widehat{FDB}$ và $\\triangle DEF$ vuông", "VD", 1.5, "PGD\\&ĐT Hoàn Kiếm (2024–2025)"),
                ("IV.2c", "Chứng minh $MN,\\; PQ,\\; CO$ đồng quy tại trung điểm $MN$", "VDC", 0.5, "PGD\\&ĐT Hoàn Kiếm (2024–2025)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý c HS chứng minh $I \\in CO$ bằng cách chỉ ra $\\widehat{ICA} = \\widehat{IMC} = \\widehat{CAB} = \\widehat{OCA}$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một công ty may mặc dự định tổ chức cho toàn thể cán bộ nhân viên đi nghỉ mát tại Sầm Sơn. "
                "Tổng số người tham gia là $1\\,100$ người. Công ty đã liên hệ với đơn vị vận tải để thuê $2$ loại xe: "
                "loại xe $25$ chỗ ngồi có giá thuê là $2{,}5$ triệu đồng/xe; loại xe $45$ chỗ ngồi có giá thuê là $4{,}2$ triệu đồng/xe "
                "\\textit{(cả hai loại xe đều không kể tài xế)}. "
                "Hỏi công ty cần thuê mỗi loại bao nhiêu xe để vừa đủ chỗ ngồi cho $1\\,100$ người (không dư ghế nào) và tổng chi phí thuê xe là nhỏ nhất?\\vspace{-8pt}"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi số xe loại $25$ chỗ ngồi và số xe loại $45$ chỗ ngồi công ty cần thuê lần lượt là $x$ (xe) và $y$ (xe), "
                        "với $x,\\; y \\in \\mathbb{N}$.",
                        "Vì số xe thuê phải vừa đủ chỗ ngồi cho $1\\,100$ người (không dư ghế nào) nên ta có phương trình: "
                        "$25x + 45y = 1\\,100$, rút gọn được $5x + 9y = 220$, suy ra $x = \\dfrac{220 - 9y}{5} = 44 - \\dfrac{9y}{5}$.",
                        st(
                            "Tổng chi phí thuê xe (tính theo triệu đồng) là: "
                            "$T = 2{,}5x + 4{,}2y = 2{,}5\\left(44 - \\dfrac{9y}{5}\\right) + 4{,}2y = 110 - 4{,}5y + 4{,}2y = 110 - 0{,}3y$.",
                            0.25,
                        ),
                        "Do $T = 110 - 0{,}3y$ nên tổng chi phí $T$ nhỏ nhất khi và chỉ khi $y$ đạt giá trị lớn nhất.",
                        "Vì $x = 44 - \\dfrac{9y}{5} \\in \\mathbb{N}$ nên ta cần đồng thời hai điều kiện: "
                        "$44 - \\dfrac{9y}{5} \\ge 0$ (suy ra $9y \\le 220$, suy ra $y \\le 24{,}44\\ldots$, mà $y \\in \\mathbb{N}$ nên $y \\le 24$) "
                        "và $9y \\;\\vdots\\; 5$ (vì $\\text{ƯCLN}(9; 5) = 1$ nên $y \\;\\vdots\\; 5$).",
                        st(
                            "Số tự nhiên $y$ lớn nhất không vượt quá $24$ và chia hết cho $5$ là $y = 20$. "
                            "Khi $y = 20$, ta được $x = 44 - \\dfrac{9 \\cdot 20}{5} = 8$ (thỏa mãn $x \\in \\mathbb{N}$) "
                            "và tổng chi phí thấp nhất là $T = 110 - 0{,}3 \\cdot 20 = 104$ (triệu đồng). "
                            "Vậy công ty cần thuê $8$ xe loại $25$ chỗ ngồi và $20$ xe loại $45$ chỗ ngồi để tổng chi phí thuê xe thấp nhất (đạt $104$ triệu đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu chi phí thuê xe theo phương trình nghiệm nguyên", "VDC", 0.5, "THCS Nguyễn Tri Phương (2025–2026)"),
            ],
            "note": "Lưu ý: HS lập luận theo đơn giá mỗi ghế (xe $45$ chỗ rẻ hơn: $\\dfrac{4{,}2}{45} < \\dfrac{2{,}5}{25} = 0{,}1$ triệu/ghế) để suy ra cần $y$ lớn nhất vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(19, DATA)
