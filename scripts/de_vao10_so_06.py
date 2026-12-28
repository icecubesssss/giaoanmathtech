#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 06 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_06.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-06/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ cột Bài I.1: Số đôi giày thể thao bán ra trong 4 tháng đầu năm 2025
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\begin{center}\\vspace{-4pt}\n"
    "\\begin{tikzpicture}[scale=0.72, line width=0.75pt]\n"
    "  \\draw[->, >=stealth] (0,0) -- (8.6,0) node[right, font=\\footnotesize] {Tháng};\n"
    "  \\draw[->, >=stealth] (0,0) -- (0,2.75) node[above, font=\\footnotesize] {Số đôi giày};\n"
    "  \\foreach \\val/\\yy in {0/0, 10/0.72, 20/1.44, 30/2.16} {\n"
    "    \\draw[gray!30, line width=0.4pt] (0,\\yy) -- (8.0,\\yy);\n"
    "    \\draw (-0.08,\\yy) -- (0.08,\\yy);\n"
    "    \\node[left, font=\\footnotesize] at (-0.1,\\yy) {$\\val$};\n"
    "  }\n"
    "  \\foreach \\x/\\h/\\lbl/\\num in {1.2/2.16/Tháng 1/30, 3.1/1.944/Tháng 2/27, 5.0/1.728/Tháng 3/24, 6.9/2.088/Tháng 4/29} {\n"
    "    \\filldraw[fill=blue!18, draw=blue!65!black, line width=0.7pt] (\\x-0.46,0) rectangle (\\x+0.46,\\h);\n"
    "    \\node[above, font=\\footnotesize\\bfseries] at (\\x,\\h) {$\\num$};\n"
    "    \\node[below, font=\\footnotesize] at (\\x,-0.06) {\\lbl};\n"
    "  }\n"
    "\\end{tikzpicture}\n"
    "\\vspace{-4pt}\\end{center}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Que kem ốc quế hình nón (d = 5 cm, h = 10 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.68, line width=0.85pt]
  % Que kem ốc quế hình nón úp ngược: đỉnh S ở (0,0), đáy trên tâm O ở (0,2.65), rx=1.10, ry=0.28
  % Nền vỏ ốc quế
  \fill[orange!18] (-1.10,2.65) -- (0,0) -- (1.10,2.65) arc (0:-180:1.10cm and 0.28cm);
  \fill[orange!26] (0,2.65) ellipse (1.10cm and 0.28cm);
  % Hai đường sinh
  \draw (-1.10,2.65) -- (0,0) -- (1.10,2.65);
  % Đáy trên
  \draw (0,2.65) ellipse (1.10cm and 0.28cm);
  % Đường kính đáy và chiều cao trục
  \draw[dashed, line width=0.65pt] (-1.10,2.65) -- (1.10,2.65);
  \draw[dashed, line width=0.65pt] (0,0) -- (0,2.65);
  \fill (0,2.65) circle (1.3pt);
  \fill (0,0) circle (1.2pt);
  % Kí hiệu góc vuông tại tâm đáy
  \draw[line width=0.55pt] (0,2.47) -- (0.18,2.47) -- (0.18,2.65);
  % Kích thước đường kính d = 5 cm
  \draw[<->, >=stealth, line width=0.65pt] (-1.10,3.18) -- (1.10,3.18)
    node[midway, above, font=\footnotesize] {$d = 5\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (-1.10,2.65) -- (-1.10,3.26);
  \draw[densely dotted, line width=0.5pt] (1.10,2.65) -- (1.10,3.26);
  % Kích thước chiều cao h = 10 cm
  \draw[<->, >=stealth, line width=0.65pt] (1.55,0) -- (1.55,2.65)
    node[midway, right, font=\footnotesize] {$h = 10\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (0,0) -- (1.62,0);
  \draw[densely dotted, line width=0.5pt] (1.10,2.65) -- (1.62,2.65);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (M = 128°)
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def mid(a, b):
        return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)

    R = 2.65
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    C = (0.0, R)
    D = (0.0, -R)

    theta = math.radians(128.0)
    M = (R * math.cos(theta), R * math.sin(theta))

    # E = MD ∩ AB (y = 0)
    t_e = -D[1] / (M[1] - D[1])
    E = (D[0] + t_e * (M[0] - D[0]), 0.0)

    # F = MB ∩ CD (x = 0)
    t_f = -B[0] / (M[0] - B[0])
    F = (0.0, B[1] + t_f * (M[1] - B[1]))

    # Đường tròn (E; EC) cắt tia CA tại H và tia CB tại K (H, K khác C)
    t = -E[0]
    assert 0.0 < t < R
    H = (-(R + t), -t)
    K = (R - t, t)
    EC = math.hypot(*sub(C, E))

    # P, Q là chân đường vuông góc từ E xuống CA, CB (cũng là trung điểm CH, CK)
    P = mid(C, H)
    Q = mid(C, K)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    DE = math.hypot(*sub(E, D))
    DM = math.hypot(*sub(M, D))
    DA2 = (A[0] - D[0]) ** 2 + (A[1] - D[1]) ** 2
    assert abs(DE * DM - 2 * R * R) < 1e-9
    assert abs(DA2 - 2 * R * R) < 1e-9
    assert abs(math.hypot(*sub(H, E)) - EC) < 1e-9
    assert abs(math.hypot(*sub(K, E)) - EC) < 1e-9
    CH = math.hypot(*sub(H, C))
    CK = math.hypot(*sub(K, C))
    assert abs((CH + CK) - 2 * R * math.sqrt(2)) < 1e-9

    pts = {
        "O": (O[0], O[1], "below right"),
        "A": (A[0], A[1], "left"),
        "B": (B[0], B[1], "right"),
        "C": (C[0], C[1], "above"),
        "D": (D[0], D[1], "below"),
        "M": (M[0], M[1], "above left"),
        "E": (E[0], E[1], "below left"),
        "F": (F[0], F[1], "below left"),
        "H": (H[0], H[1], "below left"),
        "K": (K[0], K[1], "above right"),
        "P": (P[0], P[1], "left"),
        "Q": (Q[0], Q[1], "below"),
    }
    segs = [
        ("A", "B"),
        ("C", "D"),
        ("M", "D"),
        ("M", "B"),
        ("M", "C"),
        ("C", "H"),
        ("C", "B"),
    ]
    dashed = [
        ("D", "A"),
        ("D", "B"),
        ("M", "A"),
        ("E", "C"),
        ("E", "P"),
        ("E", "Q"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw[dashed, gray!75, line width=0.65pt] (E) circle ({EC:.3f});",
            "  " + vg(C, O, B, 0.16),
            "  " + vg(C, M, D, 0.15),
            "  " + vg(E, P, C, 0.14),
            "  " + vg(E, Q, C, 0.14),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.82, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 06
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 06 (Chặng 1 — Chuẩn khuôn Sở) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Biểu đồ cột dưới đây biểu diễn số đôi giày thể thao được bán ra trong $4$ tháng đầu năm 2025 của cửa hàng A:"
                + BIEU_DO_I1
                + "\n"
                "a) Tháng 1 cửa hàng bán được bao nhiêu đôi giày? Tính tổng số đôi giày bán được của cửa hàng đó trong $4$ tháng đầu năm 2025."
                + BR
                + "b) Tính tỉ lệ phần trăm số đôi giày bán được trong tháng 3 so với tổng số đôi giày bán được trong $4$ tháng \\textit{(làm tròn kết quả đến hàng đơn vị)}."
                + BR
                + "2) Một đĩa tròn bằng bìa cứng được chia làm $12$ hình quạt bằng nhau và ghi các số $1;\\; 2;\\; 3;\\; \\dots;\\; 12$; "
                "chiếc kim được gắn cố định vào trục quay ở tâm của đĩa. Xét phép thử ngẫu nhiên ``Quay đĩa tròn một lần'' "
                "(khả năng kim chỉ vào mỗi hình quạt là như nhau) và biến cố $M$: ``Chiếc kim chỉ vào hình quạt ghi số không nhỏ hơn $9$''. "
                "Tính xác suất của biến cố $M$."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Từ biểu đồ cột, số đôi giày cửa hàng A bán được trong tháng 1 là $30$ đôi giày.",
                            0.25,
                        ),
                        st(
                            "Tổng số đôi giày cửa hàng A bán được trong $4$ tháng đầu năm 2025 là: "
                            "$30 + 27 + 24 + 29 = 110$ (đôi giày).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số đôi giày bán được trong tháng 3 là $24$ đôi giày. "
                            "Tỉ lệ phần trăm số đôi giày bán được trong tháng 3 so với tổng số đôi giày bán được trong $4$ tháng là: "
                            "$\\dfrac{24}{110} \\cdot 100\\% = \\dfrac{240}{11}\\% \\approx 21{,}82\\%$.",
                            0.25,
                        ),
                        st(
                            "Làm tròn đến hàng đơn vị, ta được tỉ lệ phần trăm là $22\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Vì đĩa tròn được chia thành $12$ hình quạt bằng nhau và quay ngẫu nhiên một lần nên có $12$ kết quả đồng khả năng là các số từ $1$ đến $12$. "
                            "Các kết quả thuận lợi cho biến cố $M$ (``Chiếc kim chỉ vào hình quạt ghi số không nhỏ hơn $9$'') là: $9;\\; 10;\\; 11;\\; 12$, gồm $4$ kết quả thuận lợi.",
                            0.25,
                        ),
                        st(
                            "Xác suất của biến cố $M$ là: $P(M) = \\dfrac{4}{12} = \\dfrac{1}{3}$. "
                            "Vậy $P(M) = \\dfrac{1}{3}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc số liệu biểu đồ cột và tính tổng $4$ tháng", "NB", 0.5, "Phường Tây Tựu (2025–2026)"),
                ("I.1b", "Tính tỉ lệ phần trăm và làm tròn đến hàng đơn vị", "NB", 0.5, "Phường Tây Tựu (2025–2026)"),
                ("I.2", "Tính xác suất biến cố cổ điển (quay đĩa tròn $12$ phần)", "TH", 0.5, "THCS Ninh Hiệp (2024–2025)"),
            ],
            "note": "Câu I.1b: Không làm tròn hoặc làm tròn sai trừ 0,25đ. Câu I.2: Không rút gọn $\\frac{4}{12}$ trừ tối đa 0,25đ (nếu nhắc lưu ý chuẩn).",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} - 5}{\\sqrt{x} - 2}$ và "
                "$B = \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} + 2} - \\dfrac{2}{\\sqrt{x} - 2} - \\dfrac{\\sqrt{x} - 10}{x - 4}$ "
                "với $x \\ge 0;\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2}$."
                + BR
                + "3) Tìm tất cả các giá trị của $x$ để biểu thức $Q = A \\cdot B$ nhận giá trị là số nguyên âm."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x \\ge 0;\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{9} - 5}{\\sqrt{9} - 2} = \\dfrac{3 - 5}{3 - 2} = -2$. "
                            "Vậy khi $x = 9$ thì $A = -2$.",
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
                            "$B = \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} + 2} - \\dfrac{2}{\\sqrt{x} - 2} - \\dfrac{\\sqrt{x} - 10}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} + 1)(\\sqrt{x} - 2) - 2(\\sqrt{x} + 2) - (\\sqrt{x} - 10)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{x - \\sqrt{x} - 2 - 2\\sqrt{x} - 4 - \\sqrt{x} + 10}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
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
                        "Với $x \\ge 0;\\; x \\neq 4$, ta có: "
                        "$Q = A \\cdot B = \\dfrac{\\sqrt{x} - 5}{\\sqrt{x} - 2} \\cdot \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2} = \\dfrac{\\sqrt{x} - 5}{\\sqrt{x} + 2} = 1 - \\dfrac{7}{\\sqrt{x} + 2}$.",
                        st(
                            "Vì $x \\ge 0$ nên $\\sqrt{x} \\ge 0$, suy ra $\\sqrt{x} + 2 \\ge 2 > 0$, suy ra $0 < \\dfrac{7}{\\sqrt{x} + 2} \\le \\dfrac{7}{2}$. "
                            "Suy ra $-\\dfrac{7}{2} \\le -\\dfrac{7}{\\sqrt{x} + 2} < 0$, do đó $-\\dfrac{5}{2} \\le Q < 1$.",
                            0.25,
                        ),
                        "Vì $Q$ nhận giá trị là số nguyên âm nên $Q \\in \\{-2;\\; -1\\}$.",
                        "-- Với $Q = -2$: $\\dfrac{\\sqrt{x} - 5}{\\sqrt{x} + 2} = -2$, suy ra $\\sqrt{x} - 5 = -2\\sqrt{x} - 4$, suy ra $3\\sqrt{x} = 1$, suy ra $\\sqrt{x} = \\dfrac{1}{3}$, suy ra $x = \\dfrac{1}{9}$ (thỏa mãn ĐKXĐ).",
                        "-- Với $Q = -1$: $\\dfrac{\\sqrt{x} - 5}{\\sqrt{x} + 2} = -1$, suy ra $\\sqrt{x} - 5 = -\\sqrt{x} - 2$, suy ra $2\\sqrt{x} = 3$, suy ra $\\sqrt{x} = \\dfrac{3}{2}$, suy ra $x = \\dfrac{9}{4}$ (thỏa mãn ĐKXĐ).",
                        st(
                            "Vậy các giá trị của $x$ cần tìm là $x \\in \\left\\{\\dfrac{1}{9};\\; \\dfrac{9}{4}\\right\\}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "THCS Sài Đồng (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Sài Đồng (2024–2025)"),
                ("II.3", "Chặn khoảng giá trị tìm $x$ để $Q = A \\cdot B$ nguyên âm", "VD", 0.5, "THCS Sài Đồng (2024–2025)"),
            ],
            "note": "Câu II.3: Yêu cầu tìm $x \\in \\mathbb{R}$ (chặn khoảng $-\\frac{5}{2} \\le Q < 1$); HS giải sai thành ước nguyên của $7$ (nhầm $x \\in \\mathbb{Z}$) không cho điểm phần giải sau.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Cô Tâm đi cửa hàng điện máy mua một chiếc ti vi đúng dịp cửa hàng đang có chương trình khuyến mãi giảm giá $10\\%$. "
                "Vì có thẻ khách hàng VIP nên cô được giảm thêm $5\\%$ nữa trên giá đã giảm. "
                "Do đó cô chỉ phải trả số tiền là $17\\,100\\,000$ đồng. "
                "Hỏi giá ban đầu của chiếc ti vi khi chưa khuyến mãi là bao nhiêu tiền?"
                + BR
                + "2) Một người dự định đi từ thành phố A đến thành phố B với vận tốc và thời gian dự định (chuyển động đều). "
                "Nếu người đó đi từ A với vận tốc lớn hơn vận tốc dự định $5\\text{ km/h}$ thì sẽ đến B sớm hơn dự định $30$ phút. "
                "Nếu người đó đi từ A với vận tốc nhỏ hơn vận tốc dự định $4\\text{ km/h}$ thì sẽ đến B muộn hơn dự định $30$ phút. "
                "Tính vận tốc và thời gian dự định của người đó."
                + BR
                + "3) Cho phương trình $4x^2 - 2x - 1 = 0$ có hai nghiệm phân biệt $x_1;\\; x_2$. "
                "Không giải phương trình, hãy tính giá trị của biểu thức "
                "$A = (x_1 - x_2)^2 - x_1\\left(x_1 - \\dfrac{1}{2}\\right)$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi giá ban đầu của chiếc ti vi khi chưa khuyến mãi là $x$ (đồng; điều kiện: $x > 0$).",
                            0.25,
                        ),
                        "Giá chiếc ti vi sau khi giảm $10\\%$ là: $(100\\% - 10\\%)x = 0{,}9x$ (đồng).",
                        st(
                            "Giá chiếc ti vi sau khi giảm thêm $5\\%$ trên giá đã giảm là: "
                            "$(100\\% - 5\\%) \\cdot 0{,}9x = 0{,}95 \\cdot 0{,}9x = 0{,}855x$ (đồng).",
                            0.25,
                        ),
                        st(
                            "Vì cô Tâm phải trả $17\\,100\\,000$ đồng nên ta có phương trình: "
                            "$0{,}855x = 17\\,100\\,000$.",
                            0.25,
                        ),
                        st(
                            "Giải phương trình ta được $x = \\dfrac{17\\,100\\,000}{0{,}855} = 20\\,000\\,000$ (thỏa mãn điều kiện). "
                            "Vậy giá ban đầu của chiếc ti vi khi chưa khuyến mãi là $20\\,000\\,000$ đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Đổi $30\\text{ phút} = 0{,}5\\text{ giờ}$. "
                            "Gọi vận tốc dự định và thời gian dự định của người đó lần lượt là $v$ (km/h) và $t$ (giờ), với $v > 4$ và $t > 0{,}5$. "
                            "Quãng đường AB dài $vt$ (km).",
                            0.25,
                        ),
                        "Nếu đi với vận tốc $v + 5$ (km/h) thì thời gian đi là $t - 0{,}5$ (giờ), nên ta có phương trình: "
                        "$(v + 5)(t - 0{,}5) = vt$, rút gọn được $-0{,}5v + 5t = 2{,}5$, hay $-v + 10t = 5$ (1).",
                        st(
                            "Nếu đi với vận tốc $v - 4$ (km/h) thì thời gian đi là $t + 0{,}5$ (giờ), nên ta có phương trình: "
                            "$(v - 4)(t + 0{,}5) = vt$, rút gọn được $0{,}5v - 4t = 2$, hay $v - 8t = 4$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} -v + 10t = 5 \\\\ v - 8t = 4 \\end{cases}$.",
                            0.25,
                        ),
                        "Cộng vế theo vế hai phương trình của hệ, ta được $2t = 9$, suy ra $t = 4{,}5$ (thỏa mãn $t > 0{,}5$).",
                        st(
                            "Thay $t = 4{,}5$ vào (2), ta được $v = 8 \\cdot 4{,}5 + 4 = 40$ (thỏa mãn $v > 4$). "
                            "Vậy vận tốc dự định của người đó là $40\\text{ km/h}$ và thời gian dự định là $4{,}5\\text{ giờ}$ (tức $4$ giờ $30$ phút).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $4x^2 - 2x - 1 = 0$ có $a = 4,\\; b = -2,\\; c = -1$. "
                        "Ta có $\\Delta' = (-1)^2 - 4 \\cdot (-1) = 5 > 0$ (hoặc $a \\cdot c = -4 < 0$) nên phương trình có hai nghiệm phân biệt $x_1;\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có: $x_1 + x_2 = \\dfrac{1}{2}$ và $x_1 x_2 = -\\dfrac{1}{4}$.",
                            0.25,
                        ),
                        "Từ $x_1 + x_2 = \\dfrac{1}{2}$ suy ra $x_1 - \\dfrac{1}{2} = -x_2$, do đó $-x_1\\left(x_1 - \\dfrac{1}{2}\\right) = x_1 x_2$.",
                        st(
                            "Khi đó: $A = (x_1 - x_2)^2 + x_1 x_2 = (x_1 + x_2)^2 - 4x_1 x_2 + x_1 x_2 = (x_1 + x_2)^2 - 3x_1 x_2$ "
                            "$= \\left(\\dfrac{1}{2}\\right)^2 - 3\\left(-\\dfrac{1}{4}\\right) = \\dfrac{1}{4} + \\dfrac{3}{4} = 1$. "
                            "Vậy $A = 1$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán giảm giá kép ($10\\%$ rồi $5\\%$)", "TH", 1.0, "THCS Ngọc Lâm (2024–2025)"),
                ("III.2", "Lập hệ phương trình: bài toán chuyển động tăng/giảm vận tốc", "TH", 1.0, "THCS Thọ Lộc L2 (2025–2026)"),
                ("III.3", "Định lí Viète: tính biểu thức không đối xứng", "VD", 0.5, "PGD\\&ĐT Thạch Thất (2024–2025)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS thay $4x_1^2 - 2x_1 = 1$ để suy ra $x_1(x_1 - \\frac{1}{2}) = \\frac{1}{4}$ rồi tính $A = \\frac{5}{4} - \\frac{1}{4} = 1$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một que kem ốc quế có dạng hình nón với đường kính đáy là $5\\text{ cm}$ và chiều cao là $10\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của vỏ ốc quế không đáng kể; biết $1\\text{ lít} = 1\\,000\\text{ cm}^3$)}."
                + BR
                + "a) Tính thể tích của que kem ốc quế đó \\textit{(làm tròn kết quả đến chữ số thập phân thứ nhất)}."
                + BR
                + "b) Biết lượng kem trong mỗi que kem ốc quế với kích thước như trên chiếm $90\\%$ thể tích của cả que kem. "
                "Hỏi với một hộp kem có thể tích $1\\text{ lít}$, khi đổ vào vỏ ốc quế thì làm được nhiều nhất bao nhiêu que kem như trên?"
                + BR
                + "2) Cho đường tròn $(O; R)$ có đường kính $AB$ vuông góc với đường kính $CD$. "
                "Lấy điểm $M$ thuộc cung nhỏ $AC$ ($M$ khác $A$ và $C$). "
                "Đoạn thẳng $MB$ cắt $CD$ tại $F$, đoạn thẳng $MD$ cắt $AB$ tại $E$."
                + BR
                + "a) Chứng minh tứ giác $OEMC$ là tứ giác nội tiếp."
                + BR
                + "b) Chứng minh $DE \\cdot DM = DA^2 = 2R^2$ và $\\widehat{DEB} = \\widehat{DBM}$."
                + BR
                + "c) Đường tròn tâm $E$ bán kính $EC$ cắt hai tia $CA$ và $CB$ lần lượt tại $H$ và $K$ ($H \\neq C,\\; K \\neq C$). "
                "Chứng minh rằng khi điểm $M$ thay đổi trên cung nhỏ $AC$ thì tổng $CH + CK$ có giá trị không đổi."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.23",
                "caption": "Minh họa que kem ốc quế hình nón (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính đáy của que kem ốc quế hình nón là: $r = \\dfrac{d}{2} = \\dfrac{5}{2} = 2{,}5\\text{ (cm)}$.",
                        st(
                            "Thể tích của que kem ốc quế đó là: "
                            "$V = \\dfrac{1}{3}\\pi r^2 h \\approx \\dfrac{1}{3} \\cdot 3{,}14 \\cdot 2{,}5^2 \\cdot 10 = \\dfrac{196{,}25}{3} \\approx 65{,}4\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích của que kem ốc quế xấp xỉ $65{,}4\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Lượng kem trong mỗi que kem ốc quế là: "
                            "$V_{\\text{kem}} = 90\\% \\cdot V \\approx 0{,}9 \\cdot \\dfrac{196{,}25}{3} = 58{,}875\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Đổi $1\\text{ lít} = 1\\,000\\text{ cm}^3$. "
                            "Ta có $\\dfrac{1\\,000}{58{,}875} \\approx 16{,}99$. "
                            "Vậy với một hộp kem $1\\text{ lít}$ thì làm được nhiều nhất $16$ que kem như trên.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $CD$ là đường kính của đường tròn $(O; R)$ và $M \\in (O; R)$ ($M \\neq C,\\; M \\neq D$) "
                            "nên $\\widehat{CMD} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), suy ra $\\widehat{EMC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì $AB \\perp CD$ tại $O$ và $E \\in AB$ nên $\\widehat{EOC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $I$ là trung điểm của đoạn thẳng $EC$. Xét $\\triangle EOC$ vuông tại $O$ có trung tuyến $OI$ ứng với cạnh huyền $EC$ nên $IO = IE = IC = \\dfrac{EC}{2}$. "
                            "Tương tự, $\\triangle EMC$ vuông tại $M$ có trung tuyến $MI$ ứng với cạnh huyền $EC$ nên $IM = IE = IC = \\dfrac{EC}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $IO = IE = IM = IC = \\dfrac{EC}{2}$, do đó bốn điểm $O,\\; E,\\; M,\\; C$ cùng thuộc đường tròn tâm $I$ đường kính $EC$. "
                            "Vậy tứ giác $OEMC$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $DE \\cdot DM = DA^2 = 2R^2$ (0,75đ).}",
                        st(
                            "Vì $AB \\perp CD$ tại $O$ và $OA = OD = R$ nên $\\triangle OAD$ vuông cân tại $O$, suy ra $\\widehat{DAE} = \\widehat{DAO} = 45^\\circ$ "
                            "và $\\widehat{AOD} = 90^\\circ$ (nên số đo cung nhỏ $AD$ bằng $90^\\circ$).",
                            0.25,
                        ),
                        st(
                            "Xét đường tròn $(O; R)$ có $\\widehat{DMA}$ là góc nội tiếp chắn cung nhỏ $AD$, nên $\\widehat{DMA} = \\dfrac{1}{2}\\,\\text{sđ}\\overset{\\frown}{AD} = 45^\\circ$. "
                            "Suy ra $\\widehat{DAE} = \\widehat{DMA} = 45^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle DAE$ và $\\triangle DMA$ có $\\widehat{ADM}$ chung và $\\widehat{DAE} = \\widehat{DMA}$ (chứng minh trên), "
                            "suy ra $\\triangle DAE \\backsim \\triangle DMA$ (g.g), suy ra $\\dfrac{DE}{DA} = \\dfrac{DA}{DM}$, do đó $DE \\cdot DM = DA^2$. "
                            "Áp dụng định lí Pythagore cho $\\triangle OAD$ vuông tại $O$: $DA^2 = OA^2 + OD^2 = R^2 + R^2 = 2R^2$. "
                            "Vậy $DE \\cdot DM = DA^2 = 2R^2$.",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $\\widehat{DEB} = \\widehat{DBM}$ (0,75đ).}",
                        st(
                            "Xét $\\triangle OBD$ vuông tại $O$ có $OB = OD = R$, theo định lí Pythagore: $DB^2 = OB^2 + OD^2 = R^2 + R^2 = 2R^2$.",
                            0.25,
                        ),
                        st(
                            "Kết hợp với ý 1, ta có $DE \\cdot DM = 2R^2 = DB^2$, suy ra $\\dfrac{DE}{DB} = \\dfrac{DB}{DM}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle DEB$ và $\\triangle DBM$ có $\\widehat{BDM}$ chung và $\\dfrac{DE}{DB} = \\dfrac{DB}{DM}$ (chứng minh trên), "
                            "suy ra $\\triangle DEB \\backsim \\triangle DBM$ (c.g.c), suy ra $\\widehat{DEB} = \\widehat{DBM}$ (hai góc tương ứng).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Kẻ $EP \\perp CA$ tại $P$ và $EQ \\perp CB$ tại $Q$. "
                        "Xét $\\triangle ECH$ cân tại $E$ (vì $EC = EH$ là bán kính đường tròn $(E; EC)$) có đường cao $EP$ đồng thời là đường trung tuyến nên $P$ là trung điểm của $CH$, suy ra $CH = 2CP$. "
                        "Tương tự, $\\triangle ECK$ cân tại $E$ có đường cao $EQ$ đồng thời là đường trung tuyến nên $Q$ là trung điểm của $CK$, suy ra $CK = 2CQ$. "
                        "Do đó $CH + CK = 2(CP + CQ)$.",
                        st(
                            "Vì $AB$ là đường kính của $(O; R)$ nên $\\widehat{ACB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Xét tứ giác $CPEQ$ có $\\widehat{PCQ} = \\widehat{CPE} = \\widehat{CQE} = 90^\\circ$ nên $CPEQ$ là hình chữ nhật, suy ra $CP = EQ$.",
                            0.25,
                        ),
                        "Mặt khác, vì $AB \\perp CD$ tại $O$ và $OC = OB = R$ nên $\\triangle OBC$ vuông cân tại $O$, suy ra $\\widehat{CBO} = 45^\\circ$ và $CB = \\sqrt{OC^2 + OB^2} = R\\sqrt{2}$. "
                        "Xét $\\triangle EQB$ vuông tại $Q$ có $\\widehat{EBQ} = \\widehat{CBO} = 45^\\circ$ nên $\\triangle EQB$ vuông cân tại $Q$, suy ra $EQ = QB$.",
                        st(
                            "Vì $E$ nằm trên đoạn $OA$ (khác $O,\\; A$) nên $E$ nằm trong góc nhọn $\\widehat{ACB}$ phía gần $A$, do đó hình chiếu $Q$ của $E$ lên $CB$ nằm giữa $C$ và $B$, suy ra $CQ + QB = CB$. "
                            "Từ đó: $CH + CK = 2(CP + CQ) = 2(EQ + CQ) = 2(QB + CQ) = 2CB = 2R\\sqrt{2}$ (không đổi khi $M$ thay đổi trên cung nhỏ $AC$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích hình nón thực tế (que kem ốc quế)", "NB", 0.5, "THCS Thị trấn Sóc Sơn L4 (2024–2025)"),
                ("IV.1b", "Đổi đơn vị $\\text{lít} \\to \\text{cm}^3$ và tính số que kem tối đa", "TH", 0.5, "THCS Thị trấn Sóc Sơn L4 (2024–2025)"),
                ("IV.2a", "Chứng minh tứ giác $OEMC$ nội tiếp (đường kính $EC$)", "TH", 1.0, "THCS Nguyễn Du (2025–2026)"),
                ("IV.2b", "Chứng minh $DE \\cdot DM = DA^2 = 2R^2$ và $\\widehat{DEB} = \\widehat{DBM}$", "VD", 1.5, "THCS Nguyễn Du (2025–2026)"),
                ("IV.2c", "Chứng minh $CH + CK = 2R\\sqrt{2}$ không đổi", "VDC", 0.5, "THCS Nguyễn Du (2025–2026)"),
            ],
            "note": "Câu IV.1b: HS dùng kết quả đã làm tròn $V \\approx 65{,}4\\text{ cm}^3$ cho $V_{\\text{kem}} \\approx 58{,}86\\text{ cm}^3$ và $\\frac{1000}{58{,}86} \\approx 16{,}99$, kết luận $16$ que kem vẫn cho điểm tối đa. Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Trong đợt ủng hộ đồng bào bị bão lụt, sạt lở đất, khối 6 của một trường gồm $5$ lớp 6A, 6B, 6C, 6D, 6E "
                "ủng hộ được số tiền như sau: số tiền của lớp 6A gấp $1{,}8$ lần số tiền của lớp 6B; "
                "số tiền của lớp 6B gấp $1{,}25$ lần số tiền của lớp 6C; "
                "số tiền của lớp 6C gấp $1{,}1$ lần số tiền của lớp 6D; "
                "số tiền của lớp 6E bằng nghịch đảo số tiền của lớp 6D (tính theo đơn vị triệu đồng). "
                "Tính số tiền nhỏ nhất mà khối 6 ủng hộ được, biết số tiền của lớp 6D ủng hộ không nhỏ hơn $2$ triệu đồng."
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi số tiền lớp 6D ủng hộ là $x$ (triệu đồng; điều kiện: $x \\ge 2$).",
                        "Khi đó số tiền ủng hộ của các lớp còn lại (tính theo đơn vị triệu đồng) lần lượt là: "
                        "lớp 6C là $1{,}1x$; lớp 6B là $1{,}25 \\cdot 1{,}1x = 1{,}375x$; "
                        "lớp 6A là $1{,}8 \\cdot 1{,}375x = 2{,}475x$; và lớp 6E là $\\dfrac{1}{x}$.",
                        st(
                            "Tổng số tiền khối 6 ủng hộ được (tính theo đơn vị triệu đồng) là: "
                            "$S = 2{,}475x + 1{,}375x + 1{,}1x + x + \\dfrac{1}{x} = 5{,}95x + \\dfrac{1}{x}$.",
                            0.25,
                        ),
                        "Ta tách $S = \\left(\\dfrac{1}{4}x + \\dfrac{1}{x}\\right) + 5{,}7x$. "
                        "Với $x \\ge 2 > 0$, ta có $\\dfrac{1}{4}x + \\dfrac{1}{x} - 1 = \\dfrac{x^2 - 4x + 4}{4x} = \\dfrac{(x - 2)^2}{4x} \\ge 0$, "
                        "suy ra $\\dfrac{1}{4}x + \\dfrac{1}{x} \\ge 1$.",
                        "Lại có $5{,}7x \\ge 5{,}7 \\cdot 2 = 11{,}4$ (vì $x \\ge 2$). "
                        "Cộng vế theo vế hai bất đẳng thức trên, ta được $S \\ge 1 + 11{,}4 = 12{,}4$ (triệu đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $x - 2 = 0$ và $x = 2$, tức $x = 2$ (thỏa mãn điều kiện $x \\ge 2$). "
                            "Vậy số tiền ít nhất mà khối 6 ủng hộ được là $12{,}4$ triệu đồng (tức $12\\,400\\,000$ đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tìm GTNN biểu thức $5{,}95x + \\dfrac{1}{x}$ với $x \\ge 2$ (kỹ thuật điểm rơi)", "VDC", 0.5, "THCS Thành Công (2025–2026)"),
            ],
            "note": "HS có thể chứng minh trực tiếp $S - 12{,}4 = \\frac{(x - 2)(5{,}95x - 0{,}5)}{x} \\ge 0$ với mọi $x \\ge 2$, hoặc dùng bất đẳng thức Cô-si cho $\\frac{1}{4}x + \\frac{1}{x} \\ge 1$ đều cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(6, DATA)
