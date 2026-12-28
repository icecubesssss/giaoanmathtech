#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 02 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_02.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-02/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ cột Bài I.1: Số sản phẩm bán ra trong 30 ngày
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\vspace{-6pt}\\begin{center}\n"
    "\\begin{tikzpicture}[xscale=0.88, yscale=0.11, line width=0.7pt]\n"
    "  \\foreach \\y in {2,4,6,8,10,12} {\n"
    "    \\draw[gray!35, densely dashed, line width=0.4pt] (0,\\y) -- (5.8,\\y);\n"
    "    \\draw (0,\\y) -- (-0.10,\\y) node[left, font=\\scriptsize] {$\\y$};\n"
    "  }\n"
    "  \\node[left, font=\\scriptsize] at (-0.10,0) {$0$};\n"
    "  \\foreach \\x/\\v in {1/0, 2/5, 3/11, 4/6, 5/8} {\n"
    "    \\ifnum\\v>0\n"
    "      \\fill[blue!26, draw=blue!70!black, line width=0.6pt] (\\x-0.28,0) rectangle (\\x+0.28,\\v);\n"
    "    \\fi\n"
    "    \\node[above, font=\\scriptsize\\bfseries] at (\\x,\\v) {$\\v$};\n"
    "    \\node[below, font=\\scriptsize] at (\\x,-0.3) {$\\x$};\n"
    "  }\n"
    "  \\draw[->, >=stealth] (0,0) -- (6.0,0) node[right, font=\\scriptsize] {Số sản phẩm};\n"
    "  \\draw[->, >=stealth] (0,0) -- (0,13.8) node[above, font=\\scriptsize] {Số ngày};\n"
    "\\end{tikzpicture}\n"
    "\\end{center}\\vspace{-10pt}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Viên bi sắt hình cầu (d = 6 cm) & cốc hình trụ (R = 5 cm, h = 10 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.56, line width=0.75pt]
  \shade[ball color=cyan!60!blue] (-2.05,1.35) circle (0.66cm);
  \draw[blue!65!black, line width=0.6pt] (-2.05,1.35) circle (0.66cm);
  \draw[dashed, white!85!black, line width=0.5pt] (-2.71,1.35) -- (-1.39,1.35);
  \draw[<->, >=stealth, line width=0.55pt] (-2.71,2.30) -- (-1.39,2.30)
    node[midway, above, font=\footnotesize] {$d = 6\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (-2.71,1.35) -- (-2.71,2.36);
  \draw[densely dotted, line width=0.45pt] (-1.39,1.35) -- (-1.39,2.36);
  \fill[cyan!18] (0.20,0) -- (0.20,2.00) arc (180:360:1.08cm and 0.26cm) -- (2.36,0) arc (0:-180:1.08cm and 0.26cm);
  \fill[cyan!30] (1.28,2.00) ellipse (1.08cm and 0.26cm);
  \draw[dashed, blue!70!black, line width=0.6pt] (2.36,0) arc (0:180:1.08cm and 0.26cm);
  \draw[blue!70!black] (0.20,0) arc (180:360:1.08cm and 0.26cm);
  \draw[blue!70!black] (0.20,0) -- (0.20,2.00);
  \draw[blue!70!black] (2.36,0) -- (2.36,2.00);
  \draw[blue!70!black] (1.28,2.00) ellipse (1.08cm and 0.26cm);
  \fill (1.28,2.00) circle (1.2pt);
  \draw[dashed, line width=0.55pt] (1.28,2.00) -- (2.36,2.00);
  \draw[<->, >=stealth, line width=0.55pt] (1.28,2.48) -- (2.36,2.48)
    node[midway, above, font=\footnotesize] {$R = 5\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (1.28,2.00) -- (1.28,2.54);
  \draw[densely dotted, line width=0.45pt] (2.36,2.00) -- (2.36,2.54);
  \draw[<->, >=stealth, line width=0.55pt] (2.78,0) -- (2.78,2.00)
    node[midway, right, font=\footnotesize] {$h = 10\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (2.36,0) -- (2.84,0);
  \draw[densely dotted, line width=0.45pt] (2.36,2.00) -- (2.84,2.00);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (P=180°, Q=0°, A=60°, B=-60°, M=138°)
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    R = 3.0
    O = (0.0, 0.0)
    P = (-R, 0.0)
    Q = (R, 0.0)
    D = (R / 2.0, 0.0)
    A = (R / 2.0, R * math.sqrt(3.0) / 2.0)
    B = (R / 2.0, -R * math.sqrt(3.0) / 2.0)
    M = (R * math.cos(math.radians(138.0)), R * math.sin(math.radians(138.0)))

    # Giao điểm I của MQ và dây AB (x = R/2)
    t_I = (R / 2.0 - Q[0]) / (M[0] - Q[0])
    I = (R / 2.0, Q[1] + t_I * (M[1] - Q[1]))

    # Điểm C trên dây MB sao cho CM = AM
    AM = math.hypot(A[0] - M[0], A[1] - M[1])
    MB = math.hypot(B[0] - M[0], B[1] - M[1])
    C = (M[0] + (B[0] - M[0]) * (AM / MB), M[1] + (B[1] - M[1]) * (AM / MB))

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    K = ((P[0] + I[0]) / 2.0, (P[1] + I[1]) / 2.0)
    rad_pi = math.hypot(P[0] - K[0], P[1] - K[1])
    assert abs(math.hypot(D[0] - K[0], D[1] - K[1]) - rad_pi) < 1e-9
    assert abs(math.hypot(M[0] - K[0], M[1] - K[1]) - rad_pi) < 1e-9
    QI = math.hypot(Q[0] - I[0], Q[1] - I[1])
    QM = math.hypot(Q[0] - M[0], Q[1] - M[1])
    QB = math.hypot(Q[0] - B[0], Q[1] - B[1])
    assert abs(QI * QM - QB * QB) < 1e-9
    MP = math.hypot(M[0] - P[0], M[1] - P[1])
    CB = math.hypot(C[0] - B[0], C[1] - B[1])
    assert abs(MP - CB) < 1e-9
    assert abs(math.hypot(A[0] - C[0], A[1] - C[1]) - AM) < 1e-9

    pts = {
        "O": (O[0], O[1], "below=4pt"),
        "P": (P[0], P[1], "left"),
        "Q": (Q[0], Q[1], "right"),
        "D": (D[0], D[1], "below right"),
        "A": (A[0], A[1], "above right"),
        "B": (B[0], B[1], "below right"),
        "M": (M[0], M[1], "above left"),
        "I": (I[0], I[1], "above right"),
        "C": (C[0], C[1], "below left"),
    }
    segs = [
        ("P", "Q"),
        ("A", "B"),
        ("M", "Q"),
        ("M", "P"),
        ("M", "A"),
        ("M", "B"),
        ("P", "A"),
        ("P", "B"),
        ("Q", "B"),
        ("Q", "A"),
    ]
    dashed = [
        ("O", "A"),
        ("O", "B"),
        ("A", "C"),
        ("P", "I"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(A, D, Q, 0.16),
            "  " + vg(P, M, Q, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.92, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 02
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 02 (Chặng 1 — Chuẩn khuôn Sở) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "\\textit{(1,5 điểm)} "
                "1) Số sản phẩm bán ra trong $30$ ngày của một cửa hàng được thống kê ở biểu đồ sau:"
                + BIEU_DO_I1
                + "\n"
                "a) Có bao nhiêu ngày bán được $2$ sản phẩm?\\\\\n"
                "b) Chủ cửa hàng nhận định: ``Trong $30$ ngày, có hơn $50\\%$ số ngày bán được nhiều hơn $3$ sản phẩm''. "
                "Nhận định này đúng hay sai? Vì sao?"
                + BR
                + "2) Một hộp có $25$ tấm thẻ cùng loại (có cùng kích thước và khối lượng), mỗi thẻ ghi một trong các số "
                "$1;\\; 2;\\; 3;\\; \\ldots;\\; 25$; hai thẻ khác nhau ghi các số khác nhau. Rút ngẫu nhiên một tấm thẻ trong hộp. "
                "Tính xác suất của biến cố $A$: ``Số xuất hiện trên tấm thẻ rút ra là số chia cho $5$ dư $1$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Từ biểu đồ cột, số ngày cửa hàng bán được $2$ sản phẩm là $5$ ngày.",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số ngày bán được nhiều hơn $3$ sản phẩm (gồm các ngày bán được $4$ sản phẩm và $5$ sản phẩm) là: "
                            "$6 + 8 = 14$ (ngày).",
                            0.25,
                        ),
                        st(
                            "Tỉ lệ phần trăm số ngày bán được nhiều hơn $3$ sản phẩm trong $30$ ngày là: "
                            "$\\dfrac{14}{30} \\cdot 100\\% \\approx 46{,}67\\% < 50\\%$. "
                            "Vậy nhận định của chủ cửa hàng là sai.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Vì các tấm thẻ cùng loại nên có $25$ kết quả có thể, đồng khả năng khi rút ngẫu nhiên một tấm thẻ.",
                        st(
                            "Các kết quả thuận lợi cho biến cố $A$ (các số từ $1$ đến $25$ chia cho $5$ dư $1$) là: "
                            "$1;\\; 6;\\; 11;\\; 16;\\; 21$. Do đó có $5$ kết quả thuận lợi cho biến cố $A$.",
                            0.25,
                        ),
                        st(
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{5}{25} = \\dfrac{1}{5} = 0{,}2$. "
                            "Vậy xác suất của biến cố $A$ là $\\dfrac{1}{5}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc tần số trực tiếp từ biểu đồ cột", "NB", 0.5, "THCS Tây Mỗ (2025–2026)"),
                ("I.1b", "Tính tỉ lệ phần trăm và kiểm chứng nhận định ($> 3$ sản phẩm)", "TH", 0.5, "THCS Tây Mỗ (2025–2026)"),
                ("I.2", "Tính xác suất rút thẻ ghi số chia $5$ dư $1$", "NB", 0.5, "Liên trường THCS Hà Nội (2026–2027)"),
            ],
            "note": "Câu I.1b: HS so sánh trực tiếp $14 < 15 = 50\\% \\cdot 30$ để kết luận sai vẫn cho điểm tối đa. Câu I.2: Quên số $1$ trong tập kết quả thuận lợi trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} + 1}$ và "
                "$B = \\dfrac{\\sqrt{x} + 3}{\\sqrt{x} - 2} - \\dfrac{\\sqrt{x} + 2}{x - 4}$ "
                "với $x \\ge 0,\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$.\\\\[2pt]\n"
                "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2}$.\\\\[2pt]\n"
                "3) Tìm tất cả các giá trị của $x$ thỏa mãn $\\dfrac{B}{A} \\le \\dfrac{x - \\sqrt{x} + 2}{\\sqrt{x} - 2}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{9} + 2}{\\sqrt{9} + 1} = \\dfrac{3 + 2}{3 + 1} = \\dfrac{5}{4}$. "
                            "Vậy khi $x = 9$ thì $A = \\dfrac{5}{4}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 4$, ta có: "
                            "$B = \\dfrac{\\sqrt{x} + 3}{\\sqrt{x} - 2} - \\dfrac{\\sqrt{x} + 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x} + 3}{\\sqrt{x} - 2} - \\dfrac{1}{\\sqrt{x} - 2}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x} + 3 - 1}{\\sqrt{x} - 2} = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 4$, ta có $\\sqrt{x} + 2 > 0$ và $\\sqrt{x} + 1 > 0$ nên $A > 0$. Khi đó: "
                        "$\\dfrac{B}{A} = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2} : \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} + 1} = \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2}$.",
                        st(
                            "Để $\\dfrac{B}{A} \\le \\dfrac{x - \\sqrt{x} + 2}{\\sqrt{x} - 2}$ thì "
                            "$\\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2} - \\dfrac{x - \\sqrt{x} + 2}{\\sqrt{x} - 2} \\le 0$, suy ra "
                            "$\\dfrac{-x + 2\\sqrt{x} - 1}{\\sqrt{x} - 2} \\le 0$, hay $\\dfrac{-(\\sqrt{x} - 1)^2}{\\sqrt{x} - 2} \\le 0$, "
                            "tức $\\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x} - 2} \\ge 0$.",
                            0.25,
                        ),
                        "Vì $(\\sqrt{x} - 1)^2 \\ge 0$ với mọi $x \\ge 0$ nên xét hai trường hợp:",
                        "-- Trường hợp 1: $(\\sqrt{x} - 1)^2 = 0$, suy ra $\\sqrt{x} = 1$, suy ra $x = 1$ (thỏa mãn ĐKXĐ).",
                        "-- Trường hợp 2: $(\\sqrt{x} - 1)^2 > 0$ (tức $x \\neq 1$), khi đó cần $\\sqrt{x} - 2 > 0$, "
                        "suy ra $\\sqrt{x} > 2$, suy ra $x > 4$ (thỏa mãn ĐKXĐ).",
                        st(
                            "Kết hợp cả hai trường hợp, các giá trị của $x$ cần tìm là $x = 1$ hoặc $x > 4$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "THCS Nguyễn Tri Phương (2025–2026)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Nguyễn Tri Phương (2025–2026)"),
                ("II.3", "Giải bất phương trình chứa căn (lưu ý dấu bằng $x = 1$)", "VD", 0.5, "THCS Nguyễn Tri Phương (2025–2026)"),
            ],
            "note": "Câu II.2: HS quy đồng mẫu chung $(\\sqrt{x}-2)(\\sqrt{x}+2)$ rồi rút gọn vẫn cho điểm tối đa. Câu II.3: Quên nghiệm $x = 1$ trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)} "
                "1) Để chuẩn bị tập dữ liệu huấn luyện cho một mô hình Trí tuệ Nhân tạo (AI), một kỹ sư dữ liệu được giao nhiệm vụ gán nhãn cho $750$ hình ảnh trong một khoảng thời gian dự kiến. "
                "Tuy nhiên, khi bắt tay vào việc, người kỹ sư này đã viết thêm một đoạn mã tự động hóa để tối ưu thao tác. "
                "Nhờ đó, mỗi giờ người này gán nhãn được nhiều hơn dự kiến $100$ hình ảnh. "
                "Kết quả là, không những hoàn thành công việc sớm hơn kế hoạch $45$ phút, người kỹ sư còn gán nhãn vượt chỉ tiêu thêm $150$ hình ảnh để làm phong phú tập dữ liệu. "
                "Hỏi theo kế hoạch ban đầu, mỗi giờ người kỹ sư đó phải gán nhãn bao nhiêu hình ảnh?\\\\[3pt]\n"
                "2) Phòng Văn hóa -- Xã hội phường Hà Đông phát động phong trào ``Học sinh quyên góp sách giáo khoa'' nhằm giúp đỡ các bạn học sinh có hoàn cảnh khó khăn. "
                "Hưởng ứng phong trào trên, tất cả học sinh của trường THCS A và trường THCS B đều tham gia quyên góp, tổng số học sinh của cả hai trường là $1\\,322$ học sinh. "
                "Mỗi học sinh của trường THCS A quyên góp $6$ quyển sách, mỗi học sinh của trường THCS B quyên góp $5$ quyển sách. "
                "Tổng số sách quyên góp của trường THCS A nhiều hơn tổng số sách quyên góp của trường THCS B là $331$ quyển. "
                "Hỏi mỗi trường đã quyên góp được bao nhiêu quyển sách giáo khoa?\\\\[3pt]\n"
                "3) Cho phương trình bậc hai $x^2 + mx - 3 = 0$ có hai nghiệm phân biệt $x_1;\\; x_2$ là các số nguyên. "
                "Tính tổng bình phương hai nghiệm của phương trình trên."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số hình ảnh mỗi giờ người kỹ sư dự định gán nhãn theo kế hoạch ban đầu là $x$ (hình ảnh/giờ; điều kiện: $x \\in \\mathbb{N}^*$). "
                            "Thời gian dự kiến hoàn thành công việc là: $\\dfrac{750}{x}$ (giờ).",
                            0.25,
                        ),
                        st(
                            "Thực tế, tổng số hình ảnh người kỹ sư đã gán nhãn là $750 + 150 = 900$ (hình ảnh) với năng suất $x + 100$ (hình ảnh/giờ). "
                            "Thời gian thực tế hoàn thành công việc là: $\\dfrac{900}{x + 100}$ (giờ).",
                            0.25,
                        ),
                        st(
                            "Đổi $45\\text{ phút} = \\dfrac{45}{60}\\text{ giờ} = \\dfrac{3}{4}\\text{ giờ}$. "
                            "Vì thực tế hoàn thành sớm hơn kế hoạch $45$ phút nên ta có phương trình: "
                            "$\\dfrac{750}{x} - \\dfrac{900}{x + 100} = \\dfrac{3}{4}$.",
                            0.25,
                        ),
                        "Quy đồng và khử mẫu (với $x > 0$): "
                        "$4 \\cdot 750(x + 100) - 4 \\cdot 900x = 3x(x + 100)$",
                        "$3\\,000x + 300\\,000 - 3\\,600x = 3x^2 + 300x$",
                        "$3x^2 + 900x - 300\\,000 = 0$, chia cả hai vế cho $3$ ta được: $x^2 + 300x - 100\\,000 = 0$.",
                        "Tính $\\Delta' = 150^2 - 1 \\cdot (-100\\,000) = 22\\,500 + 100\\,000 = 122\\,500 > 0$, suy ra $\\sqrt{\\Delta'} = 350$.",
                        st(
                            "Phương trình có hai nghiệm phân biệt: $x_1 = -150 + 350 = 200$ (thỏa mãn điều kiện) và $x_2 = -150 - 350 = -500$ (loại). "
                            "Vậy theo kế hoạch ban đầu, mỗi giờ người kỹ sư đó phải gán nhãn $200$ hình ảnh.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số học sinh của trường THCS A và trường THCS B lần lượt là $x$ và $y$ (học sinh; điều kiện: $x, y \\in \\mathbb{N}^*$, $x, y < 1\\,322$).",
                            0.25,
                        ),
                        "Vì tổng số học sinh của cả hai trường là $1\\,322$ học sinh nên ta có phương trình: $x + y = 1\\,322$ (1).",
                        st(
                            "Số sách quyên góp của trường THCS A là $6x$ (quyển), của trường THCS B là $5y$ (quyển). "
                            "Vì trường THCS A quyên góp nhiều hơn trường THCS B là $331$ quyển nên ta có phương trình: $6x - 5y = 331$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 1\\,322 \\\\ 6x - 5y = 331 \\end{cases}$. "
                            "Nhân hai vế của (1) với $5$ được $5x + 5y = 6\\,610$, cộng vế theo vế với (2) ta được $11x = 6\\,941$, suy ra $x = 631$.",
                            0.25,
                        ),
                        st(
                            "Thay $x = 631$ vào (1) ta được $y = 1\\,322 - 631 = 691$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Số sách giáo khoa trường THCS A đã quyên góp là $6 \\cdot 631 = 3\\,786$ (quyển); "
                            "trường THCS B đã quyên góp là $5 \\cdot 691 = 3\\,455$ (quyển). "
                            "Vậy trường THCS A quyên góp được $3\\,786$ quyển sách và trường THCS B quyên góp được $3\\,455$ quyển sách.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 + mx - 3 = 0$ có $\\Delta = m^2 - 4 \\cdot 1 \\cdot (-3) = m^2 + 12 > 0$ với mọi $m$, "
                        "nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có $x_1 + x_2 = -m$ và $x_1 x_2 = -3$. "
                            "Vì $x_1,\\; x_2$ là các số nguyên và $x_1 x_2 = -3$ nên cặp số $(x_1;\\; x_2)$ chỉ có thể là "
                            "$(1;\\; -3)$, $(-3;\\; 1)$, $(-1;\\; 3)$ hoặc $(3;\\; -1)$.",
                            0.25,
                        ),
                        st(
                            "Trong mọi trường hợp (với $m = 2$ hoặc $m = -2$), ta đều có tổng bình phương hai nghiệm là: "
                            "$x_1^2 + x_2^2 = 1^2 + (-3)^2 = (-1)^2 + 3^2 = 1 + 9 = 10$. "
                            "Vậy tổng bình phương hai nghiệm của phương trình đã cho bằng $10$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất (tăng năng suất \\& vượt chỉ tiêu)", "TH", 1.0, "Phường Khương Đình (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán quyên góp sách hai trường", "TH", 1.0, "THCS Lê Lợi (2025–2026)"),
                ("III.3", "Định lí Viète kết hợp nghiệm nguyên tìm $x_1^2 + x_2^2$", "VD", 0.5, "THCS Đống Đa (2024–2025)"),
            ],
            "note": "Câu III.1: Thiếu điều kiện hoặc quên đổi $45\\text{ phút} = \\tfrac{3}{4}\\text{ giờ}$ trừ 0,25đ. Câu III.2: Dừng ở số học sinh ($631$ và $691$) mà không tính số quyển sách trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)} "
                "1) Một viên bi bằng sắt, đặc ruột, hình cầu có đường kính $6\\text{ cm}$. Người ta sơn màu xanh toàn bộ bề mặt của viên bi đó. "
                "Một cái cốc hình trụ đựng đầy nước có chiều cao $10\\text{ cm}$ và bán kính đáy là $5\\text{ cm}$. "
                "Người ta thả viên bi vào trong cốc để nước tràn ra ngoài và nước vẫn đầy đến miệng cốc, sau đó bỏ viên bi ra "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của thành cốc, đáy cốc và lượng nước hao hụt khi bỏ viên bi ra khỏi cốc không đáng kể)}."
                + BR
                + "a) Tính diện tích bề mặt cần sơn của viên bi theo $\\text{cm}^2$.\\\\\n"
                "b) Hỏi thể tích nước còn lại trong cốc là bao nhiêu $\\text{cm}^3$?\\\\[2pt]\n"
                "2) Cho đường tròn $(O; R)$ đường kính $PQ$. Gọi $D$ là trung điểm của đoạn $OQ$, từ $D$ kẻ dây $AB$ của đường tròn $(O; R)$ vuông góc với đường kính $PQ$. "
                "Lấy điểm $M$ bất kì trên cung nhỏ $AP$ ($M$ khác $A$ và $P$), dây $MQ$ cắt dây $AB$ tại $I$.\\\\\n"
                "a) Chứng minh bốn điểm $D,\\; I,\\; M,\\; P$ cùng nằm trên một đường tròn.\\\\\n"
                "b) Chứng minh $QI \\cdot QM = QB^2$ và tính số đo góc $\\widehat{APB}$.\\\\\n"
                "c) Gọi $C$ là điểm nằm trên dây $MB$ sao cho $AM = CM$. Xác định vị trí của điểm $M$ trên cung nhỏ $AP$ để tổng $S = MP + MA$ có giá trị lớn nhất.\\vspace{-6pt}"
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.21",
                "caption": "",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính của viên bi hình cầu là: $r = \\dfrac{6}{2} = 3\\text{ (cm)}$.",
                        st(
                            "Diện tích bề mặt cần sơn của viên bi là: "
                            "$S = 4\\pi r^2 \\approx 4 \\cdot 3{,}14 \\cdot 3^2 = 113{,}04\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích bề mặt cần sơn của viên bi xấp xỉ $113{,}04\\text{ cm}^2$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Vì đường kính viên bi là $6\\text{ cm} < 10\\text{ cm}$ và bán kính $3\\text{ cm} < 5\\text{ cm}$ nên viên bi chìm hoàn toàn trong nước. "
                            "Thể tích của viên bi hình cầu (bằng thể tích lượng nước tràn ra ngoài) là: "
                            "$V_{\\text{bi}} = \\dfrac{4}{3}\\pi r^3 \\approx \\dfrac{4}{3} \\cdot 3{,}14 \\cdot 3^3 = 113{,}04\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Thể tích nước ban đầu trong cốc hình trụ là: "
                            "$V_{\\text{cốc}} = \\pi R^2 h \\approx 3{,}14 \\cdot 5^2 \\cdot 10 = 785\\text{ (cm}^3\\text{)}$. "
                            "Thể tích nước còn lại trong cốc sau khi bỏ viên bi ra là: "
                            "$V_{\\text{còn lại}} = V_{\\text{cốc}} - V_{\\text{bi}} \\approx 785 - 113{,}04 = 671{,}96\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích nước còn lại trong cốc xấp xỉ $671{,}96\\text{ cm}^3$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Xét đường tròn $(O; R)$ có $PQ$ là đường kính và điểm $M$ nằm trên đường tròn ($M \\neq P,\\; Q$) nên $\\widehat{PMQ} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), "
                            "suy ra $\\widehat{PMI} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì dây $AB \\perp PQ$ tại $D$ nên $\\widehat{PDI} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle PMI$ vuông tại $M$ có trung tuyến ứng với cạnh huyền $PI$ bằng $\\dfrac{PI}{2}$, nên điểm $M$ thuộc đường tròn đường kính $PI$. "
                            "Tương tự, $\\triangle PDI$ vuông tại $D$ có trung tuyến ứng với cạnh huyền $PI$ bằng $\\dfrac{PI}{2}$, nên điểm $D$ thuộc đường tròn đường kính $PI$.",
                            0.25,
                        ),
                        st(
                            "Vậy bốn điểm $D,\\; I,\\; M,\\; P$ cùng nằm trên một đường tròn (đường tròn đường kính $PI$).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $QI \\cdot QM = QB^2$ (0,75đ).}",
                        st(
                            "Vì đường kính $PQ$ vuông góc với dây $AB$ tại $D$ nên $D$ là trung điểm của $AB$ (quan hệ giữa đường kính và dây), "
                            "do đó $PQ$ là đường trung trực của đoạn thẳng $AB$. Suy ra $QA = QB$.",
                            0.25,
                        ),
                        st(
                            "Trong đường tròn $(O; R)$, hai dây bằng nhau $QA = QB$ căng hai cung nhỏ bằng nhau, nên số đo cung nhỏ $QA$ bằng số đo cung nhỏ $QB$. "
                            "Suy ra $\\widehat{QBA} = \\widehat{QMB}$ (hai góc nội tiếp chắn hai cung bằng nhau), hay $\\widehat{QBI} = \\widehat{QMB}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle QIB$ và $\\triangle QBM$ có: $\\widehat{BQI}$ chung và $\\widehat{QBI} = \\widehat{QMB}$ (chứng minh trên). "
                            "Suy ra $\\triangle QIB \\backsim \\triangle QBM$ (g.g), suy ra $\\dfrac{QI}{QB} = \\dfrac{QB}{QM}$ (tỉ số các cạnh tương ứng), "
                            "do đó $QI \\cdot QM = QB^2$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Tính số đo góc $\\widehat{APB}$ (0,75đ).}",
                        st(
                            "Vì $AB \\perp OQ$ tại trung điểm $D$ của $OQ$ nên $AB$ là đường trung trực của đoạn thẳng $OQ$. "
                            "Suy ra $OA = AQ$ và $OB = BQ$.",
                            0.25,
                        ),
                        st(
                            "Mà $OA = OB = OQ = R$ nên $OA = AQ = OQ = R$ và $OB = BQ = OQ = R$, do đó $\\triangle OAQ$ và $\\triangle OBQ$ là các tam giác đều. "
                            "Suy ra $\\widehat{AOQ} = 60^\\circ$ và $\\widehat{BOQ} = 60^\\circ$, nên $\\widehat{AOB} = \\widehat{AOQ} + \\widehat{BOQ} = 120^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét đường tròn $(O; R)$ có góc nội tiếp $\\widehat{APB}$ và góc ở tâm $\\widehat{AOB}$ cùng chắn cung nhỏ $AB$, "
                            "nên $\\widehat{APB} = \\dfrac{1}{2}\\widehat{AOB} = \\dfrac{1}{2} \\cdot 120^\\circ = 60^\\circ$. Vậy $\\widehat{APB} = 60^\\circ$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì $PQ$ là đường trung trực của $AB$ nên $PA = PB$; lại có $\\widehat{APB} = 60^\\circ$ (câu 2b) nên $\\triangle APB$ là tam giác đều, suy ra $AP = AB$ và $\\widehat{PAB} = 60^\\circ$.",
                        st(
                            "Xét đường tròn $(O; R)$ có $\\widehat{AMB}$ và $\\widehat{APB}$ là hai góc nội tiếp cùng chắn cung nhỏ $AB$ nên $\\widehat{AMB} = \\widehat{APB} = 60^\\circ$. "
                            "Xét $\\triangle AMC$ có $AM = CM$ (giả thiết) và $\\widehat{AMC} = 60^\\circ$ nên $\\triangle AMC$ là tam giác đều, suy ra $AM = AC$ và $\\widehat{MAC} = 60^\\circ$.",
                            0.25,
                        ),
                        "Vì điểm $M$ thuộc cung nhỏ $AP$ và điểm $C$ thuộc đoạn $MB$ nên cả hai tia $AP,\\; AC$ đều nằm giữa hai tia $AM$ và $AB$. "
                        "Do đó $\\widehat{MAP} = \\widehat{MAB} - \\widehat{PAB} = \\widehat{MAB} - 60^\\circ$ và $\\widehat{CAB} = \\widehat{MAB} - \\widehat{MAC} = \\widehat{MAB} - 60^\\circ$, "
                        "suy ra $\\widehat{MAP} = \\widehat{CAB}$. "
                        "Xét $\\triangle AMP$ và $\\triangle ACB$ có: $AM = AC$, $\\widehat{MAP} = \\widehat{CAB}$, $AP = AB$, nên $\\triangle AMP = \\triangle ACB$ (c.g.c), suy ra $MP = CB$.",
                        st(
                            "Khi đó $S = MP + MA = CB + CM = MB$ (vì $C$ thuộc đoạn $MB$). "
                            "Trong đường tròn $(O; R)$, dây $MB \\le 2R$. Dấu ``$=$'' xảy ra khi $MB$ là đường kính của $(O; R)$, "
                            "tức $M$ đối xứng với $B$ qua tâm $O$ (khi đó $\\widehat{MOP} = \\widehat{BOQ} = 60^\\circ = \\dfrac{1}{2}\\widehat{AOP}$, nên $M$ là điểm chính giữa cung nhỏ $AP$). "
                            "Vậy $S = MP + MA$ đạt giá trị lớn nhất bằng $2R$ khi $M$ là điểm chính giữa cung nhỏ $AP$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính diện tích mặt cầu viên bi sắt ($d = 6\\text{ cm}$)", "NB", 0.5, "THCS Chương Dương (2024–2025)"),
                ("IV.1b", "Tính thể tích nước còn lại trong cốc trụ sau khi bỏ bi ra", "TH", 0.5, "THCS Chương Dương (2024–2025)"),
                ("IV.2a", "Chứng minh bốn điểm $D,\\; I,\\; M,\\; P$ cùng thuộc đường tròn", "TH", 1.0, "THCS Lý Sơn (2025–2026)"),
                ("IV.2b", "Chứng minh $QI \\cdot QM = QB^2$ và tính $\\widehat{APB} = 60^\\circ$", "VD", 1.5, "THCS Lý Sơn (2025–2026)"),
                ("IV.2c", "Cực trị hình học $S = MP + MA$ qua tam giác đều phụ", "VDC", 0.5, "THCS Lý Sơn (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý 2b dùng trực tiếp hệ thức lượng mà không chứng minh tam giác đồng dạng chỉ cho tối đa 0,25đ cho ý đó.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Câu lạc bộ Nghệ thuật lên kế hoạch trang trí phông nền sân khấu bằng các dải đèn LED thông minh. "
                "Để đảm bảo tính đối xứng hoàn hảo cho không gian, các dải đèn bắt buộc phải được lắp đặt thành từng cặp (mỗi bên cánh gà một dải). "
                "Chi phí trang trí được dự toán như sau:\\\\\n"
                "-- Chi phí thiết kế hệ thống cố định là $120$ nghìn đồng.\\\\\n"
                "-- Chi phí vật tư đèn LED phụ thuộc vào tổng số lượng dải đèn được sử dụng, biết giá của một dải đèn (đơn vị: nghìn đồng) bằng đúng tổng số lượng dải đèn.\\\\\n"
                "-- Đồng thời, do câu lạc bộ mua hàng trực tiếp tại xưởng nên được nhận một phiếu giảm giá đặc biệt. "
                "Số tiền được giảm trừ (đơn vị: nghìn đồng) bằng đúng $18$ lần tổng số lượng dải đèn đã mua.\\\\\n"
                "Hỏi câu lạc bộ cần sử dụng tổng cộng bao nhiêu dải đèn LED để tổng chi phí trang trí sân khấu đạt giá trị nhỏ nhất? Tính mức chi phí nhỏ nhất đó.\\vspace{-8pt}"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi tổng số dải đèn LED cần sử dụng là $x$ (dải đèn). "
                        "Vì các dải đèn bắt buộc phải được lắp đặt thành từng cặp nên $x$ là số nguyên dương chẵn ($x = 2k$ với $k \\in \\mathbb{N}^*$).",
                        "Chi phí vật tư cho $x$ dải đèn LED là $x \\cdot x = x^2$ (nghìn đồng); số tiền được giảm trừ là $18x$ (nghìn đồng).",
                        st(
                            "Tổng chi phí trang trí sân khấu (tính theo nghìn đồng) là: "
                            "$T = 120 + x^2 - 18x = (x^2 - 18x + 81) + 39 = (x - 9)^2 + 39$.",
                            0.25,
                        ),
                        "Vì $x$ là số nguyên dương chẵn nên $x - 9$ là số nguyên lẻ, do đó $|x - 9| \\ge 1$, suy ra $(x - 9)^2 \\ge 1$. "
                        "Suy ra $T = (x - 9)^2 + 39 \\ge 1 + 39 = 40$ (nghìn đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $(x - 9)^2 = 1$, suy ra $x - 9 = 1$ hoặc $x - 9 = -1$, tức $x = 10$ hoặc $x = 8$ "
                            "(cả hai giá trị đều là số nguyên dương chẵn, thỏa mãn điều kiện). "
                            "Vậy câu lạc bộ cần sử dụng tổng cộng $8$ hoặc $10$ dải đèn LED để tổng chi phí trang trí sân khấu đạt giá trị nhỏ nhất, "
                            "và mức chi phí nhỏ nhất đó là $40$ nghìn đồng ($40\\,000$ đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu chi phí hàm bậc hai trên tập số nguyên dương chẵn", "VDC", 0.5, "THCS Yên Hòa (2025–2026)"),
            ],
            "note": "Lưu ý: Cực tiểu trên $\\mathbb{R}$ tại $x = 9$ (số lẻ, không thỏa mãn lắp theo cặp). HS kết luận $x = 9$ và $39$ nghìn đồng chỉ cho tối đa 0,25đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(2, DATA)
