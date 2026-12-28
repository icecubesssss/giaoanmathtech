#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 15 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_15.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-15/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Ly nước hình trụ (d = 6 cm, h = 15 cm) và 5 quả cầu (r = 1 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.56, line width=0.8pt]
  % --- Ly 1 (bên trái): đầy nước ---
  \fill[cyan!16] (-1.0,0) -- (-1.0,3.0) arc (180:360:1.0cm and 0.28cm) -- (1.0,0) arc (0:-180:1.0cm and 0.28cm);
  \fill[cyan!25] (0,3.0) ellipse (1.0cm and 0.28cm);
  \draw[dashed, line width=0.65pt] (1.0,0) arc (0:180:1.0cm and 0.28cm);
  \draw (-1.0,0) arc (180:360:1.0cm and 0.28cm);
  \draw (-1.0,0) -- (-1.0,3.0);
  \draw (1.0,0) -- (1.0,3.0);
  \draw (0,3.0) ellipse (1.0cm and 0.28cm);
  % Kích thước đường kính d = 6 cm
  \draw[<->, >=stealth, line width=0.6pt] (-1.0,3.52) -- (1.0,3.52)
    node[midway, above, font=\footnotesize] {$d = 6\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (-1.0,3.0) -- (-1.0,3.58);
  \draw[densely dotted, line width=0.5pt] (1.0,3.0) -- (1.0,3.58);
  % Kích thước chiều cao h = 15 cm
  \draw[<->, >=stealth, line width=0.6pt] (-1.45,0) -- (-1.45,3.0)
    node[midway, left, font=\footnotesize] {$h = 15\text{ cm}$};
  \draw[densely dotted, line width=0.5pt] (-1.0,0) -- (-1.52,0);
  \draw[densely dotted, line width=0.5pt] (-1.0,3.0) -- (-1.52,3.0);

  % Mũi tên chuyển trạng thái
  \draw[->, >=stealth, line width=0.9pt] (1.35,1.5) -- (2.15,1.5);

  % --- Ly 2 (bên phải): sau khi thả 5 quả cầu ngập nước ---
  \begin{scope}[xshift=3.5cm]
    \fill[cyan!16] (-1.0,0) -- (-1.0,3.0) arc (180:360:1.0cm and 0.28cm) -- (1.0,0) arc (0:-180:1.0cm and 0.28cm);
    \fill[cyan!25] (0,3.0) ellipse (1.0cm and 0.28cm);
    % 5 quả cầu chìm ở đáy ly
    \foreach \cx/\cy in {-0.45/0.36, 0.36/0.28, -0.52/1.00, 0.14/0.88, 0.60/0.72} {
      \fill[violet!45, draw=violet!75!black, line width=0.65pt] (\cx,\cy) circle (0.30cm);
    }
    \draw[dashed, line width=0.65pt] (1.0,0) arc (0:180:1.0cm and 0.28cm);
    \draw (-1.0,0) arc (180:360:1.0cm and 0.28cm);
    \draw (-1.0,0) -- (-1.0,3.0);
    \draw (1.0,0) -- (1.0,3.0);
    \draw (0,3.0) ellipse (1.0cm and 0.28cm);
    \node[below, font=\footnotesize] at (0,-0.36) {$5$ quả cầu ($r = 1\text{ cm}$)};
  \end{scope}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình minh họa Bài V: Cuộn mảnh tôn hình chữ nhật thành hình trụ cao x
# ---------------------------------------------------------------------------
HINH_V = r"""\begin{tikzpicture}[scale=0.52, line width=0.8pt]
  % Mảnh tôn hình chữ nhật
  \fill[yellow!30!orange!18] (0,0.3) rectangle (3.3,2.1);
  \draw (0,0.3) rectangle (3.3,2.1);
  \node[left, font=\footnotesize] at (-0.06,1.2) {$x$};
  % Mũi tên cuộn
  \draw[->, >=stealth, line width=0.9pt] (3.75,1.2) -- (4.75,1.2);
  % Hình trụ tạo thành
  \begin{scope}[xshift=6.05cm]
    \fill[yellow!30!orange!18] (-0.82,0.3) -- (-0.82,2.1) arc (180:360:0.82cm and 0.23cm) -- (0.82,0.3) arc (0:-180:0.82cm and 0.23cm);
    \fill[yellow!20!orange!10] (0,2.1) ellipse (0.82cm and 0.23cm);
    \draw[dashed, line width=0.65pt] (0.82,0.3) arc (0:180:0.82cm and 0.23cm);
    \draw (-0.82,0.3) arc (180:360:0.82cm and 0.23cm);
    \draw (-0.82,0.3) -- (-0.82,2.1);
    \draw (0.82,0.3) -- (0.82,2.1);
    \draw (0,2.1) ellipse (0.82cm and 0.23cm);
    \node[right, font=\footnotesize] at (0.88,1.2) {$x$};
  \end{scope}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# Đường tròn (O; R=2.5), AB nằm ngang, MN thẳng đứng, C trên tia đối MA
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

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def foot(p, a, b):
        ab = sub(b, a)
        t = dot(sub(p, a), ab) / dot(ab, ab)
        return add(a, mul(t, ab))

    def intersect(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    R = 2.4
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    M = (0.0, R)
    N = (0.0, -R)
    # C nằm trên tia đối của tia MA (M ở giữa A và C)
    t_c = 0.85
    C = add(M, mul(t_c, sub(M, A)))
    H = foot(M, B, C)
    E = intersect(M, B, O, H)

    # Đường tròn ngoại tiếp tam giác MHC có đường kính MC (vì góc MHC = 90 độ)
    I_mhc = ((M[0] + C[0]) / 2.0, (M[1] + C[1]) / 2.0)
    r_mhc = dist(M, C) / 2.0
    # K là điểm đối xứng của M qua đường nối tâm O - I_mhc
    proj = foot(M, O, I_mhc)
    K = (2.0 * proj[0] - M[0], 2.0 * proj[1] - M[1])

    # Kiểm chứng tự động 100% tính chất hình học
    assert abs(dist(K, O) - R) < 1e-9
    assert abs(dist(K, I_mhc) - r_mhc) < 1e-9
    assert abs(dist(M, E) * dist(M, B) - dist(E, B) * dist(M, C)) < 1e-9
    # Kiểm chứng C, K, E, N thẳng hàng và MK vuông góc CN
    u = sub(K, C)
    v = sub(E, C)
    w = sub(N, C)
    assert abs(u[0] * v[1] - u[1] * v[0]) < 1e-9
    assert abs(u[0] * w[1] - u[1] * w[0]) < 1e-9
    assert abs(dot(sub(M, K), sub(C, N))) < 1e-9

    pts = {
        "O": (O[0], O[1], "below left"),
        "A": (A[0], A[1], "left"),
        "B": (B[0], B[1], "right"),
        "M": (M[0], M[1], "above=2pt"),
        "N": (N[0], N[1], "below"),
        "C": (C[0], C[1], "above right"),
        "H": (H[0], H[1], "right"),
        "E": (E[0], E[1], "right=3pt"),
        "K": (K[0], K[1], "below left=2pt"),
    }
    segs = [
        ("A", "B"),
        ("M", "N"),
        ("A", "C"),
        ("M", "B"),
        ("B", "C"),
        ("M", "H"),
        ("O", "H"),
        ("C", "N"),
    ]
    dashed = [
        ("M", "K"),
        ("B", "N"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw[dashed, gray!75, line width=0.65pt] ({I_mhc[0]:.3f},{I_mhc[1]:.3f}) circle ({r_mhc:.3f});",
            "  " + vg(M, O, B, 0.17),
            "  " + vg(M, H, C, 0.16),
            "  " + vg(M, K, N, 0.15),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.88, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 15
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian từ nhà đến trường (phút)} & $[0; 10)$ & $[10; 20)$ & $[20; 30)$ \\\\ \\hline\n"
    "\\textbf{Tần số tương đối} & $30\\%$ & $?$ & $25\\%$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 15 (Chặng 3 — Thực chiến \\& chống mất điểm oan) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Sau khi điều tra về thời gian đi từ nhà đến trường (tính theo phút) của $40$ học sinh lớp 9A, "
                "ta có bảng tần số tương đối ghép nhóm sau:"
                + BANG_I1
                + "\n"
                "a) Tìm tần số tương đối ghép nhóm của nhóm $[10; 20)$."
                + BR
                + "b) Tính tần số ghép nhóm của nhóm $[10; 20)$."
                + BR
                + "2) Trong một hộp đựng $20$ tấm thẻ được đánh số thứ tự từ $1$ đến $20$ "
                "(các tấm thẻ có cùng kích thước và khối lượng, không có hai tấm thẻ nào ghi số trùng nhau). "
                "Bạn An rút ngẫu nhiên một tấm thẻ trong hộp. Tính xác suất của biến cố $B$: "
                "``An rút được tấm thẻ đánh số là số nguyên tố và nhỏ hơn $15$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Vì tổng các tần số tương đối của tất cả các nhóm bằng $100\\%$ nên tần số tương đối ghép nhóm của nhóm $[10; 20)$ là: "
                            "$100\\% - 30\\% - 25\\% = 45\\%$.",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Tần số ghép nhóm của nhóm $[10; 20)$ là: $40 \\cdot 45\\% = 40 \\cdot \\dfrac{45}{100} = 18$ (học sinh).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Không gian mẫu của phép thử là $\\Omega = \\{1;\\; 2;\\; 3;\\; \\dots;\\; 20\\}$, gồm $n(\\Omega) = 20$ kết quả có thể xảy ra (đồng khả năng).",
                            0.25,
                        ),
                        "Các số nguyên tố nhỏ hơn $15$ trong tập $\\Omega$ là: $2;\\; 3;\\; 5;\\; 7;\\; 11;\\; 13$ (lưu ý $1$ không phải là số nguyên tố). "
                        "Do đó có $n(B) = 6$ kết quả thuận lợi cho biến cố $B$.",
                        st(
                            "Xác suất của biến cố $B$ là: $P(B) = \\dfrac{n(B)}{n(\\Omega)} = \\dfrac{6}{20} = \\dfrac{3}{10} = 0{,}3$. "
                            "Vậy xác suất của biến cố $B$ bằng $\\dfrac{3}{10}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tìm tần số tương đối còn thiếu trong bảng ghép nhóm", "NB", 0.5, "Xã Ngọc Hồi (2025–2026)"),
                ("I.1b", "Tính tần số ghép nhóm từ cỡ mẫu $N = 40$ và tần số tương đối", "NB", 0.5, "Xã Ngọc Hồi (2025–2026)"),
                ("I.2", "Tính xác suất cổ điển (bẫy số $1$ không phải số nguyên tố)", "TH", 0.5, "THPT Sóc Sơn – Trung Giã (2025–2026)"),
            ],
            "note": "Câu I.2: HS nhầm số $1$ là số nguyên tố (tính $7/20$) trừ 0,25đ; viết kết quả dạng $3/10$ hay $0{,}3$ hay $30\\%$ đều cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho biểu thức "
                "$P = \\dfrac{2\\sqrt{x}}{\\sqrt{x} + 3} + \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 3} + \\dfrac{3 + 7\\sqrt{x}}{9 - x}$ "
                "với $x \\ge 0,\\; x \\neq 9$."
                + BR
                + "1) Tính giá trị của biểu thức $P$ khi $x = 25$."
                + BR
                + "2) Chứng minh $P = \\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3}$."
                + BR
                + "3) Tìm tất cả các giá trị của $x$ (thỏa mãn điều kiện xác định) để biểu thức $P$ nhận giá trị nguyên."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 25$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 9$) vào biểu thức $P$, ta được: "
                            "$P = \\dfrac{2\\sqrt{25}}{\\sqrt{25} + 3} + \\dfrac{\\sqrt{25} + 1}{\\sqrt{25} - 3} + \\dfrac{3 + 7\\sqrt{25}}{9 - 25} "
                            "= \\dfrac{10}{8} + \\dfrac{6}{2} + \\dfrac{38}{-16} = \\dfrac{5}{4} + 3 - \\dfrac{19}{8} = \\dfrac{15}{8}$. "
                            "Vậy khi $x = 25$ thì $P = \\dfrac{15}{8}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 9$, đổi dấu phân thức thứ ba, ta có: "
                            "$P = \\dfrac{2\\sqrt{x}}{\\sqrt{x} + 3} + \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 3} - \\dfrac{3 + 7\\sqrt{x}}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{2\\sqrt{x}(\\sqrt{x} - 3) + (\\sqrt{x} + 1)(\\sqrt{x} + 3) - (3 + 7\\sqrt{x})}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$"
                            + BR
                            + "$= \\dfrac{2x - 6\\sqrt{x} + x + 4\\sqrt{x} + 3 - 3 - 7\\sqrt{x}}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)} "
                            "= \\dfrac{3x - 9\\sqrt{x}}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{3\\sqrt{x}(\\sqrt{x} - 3)}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)} = \\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 9$, ta viết lại: "
                        "$P = \\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3} = \\dfrac{3(\\sqrt{x} + 3) - 9}{\\sqrt{x} + 3} = 3 - \\dfrac{9}{\\sqrt{x} + 3}$.",
                        st(
                            "Vì $\\sqrt{x} \\ge 0$ với mọi $x \\ge 0$ nên $\\sqrt{x} + 3 \\ge 3$, suy ra $0 < \\dfrac{9}{\\sqrt{x} + 3} \\le 3$. "
                            "Do đó $0 \\le 3 - \\dfrac{9}{\\sqrt{x} + 3} < 3$, tức là $0 \\le P < 3$.",
                            0.25,
                        ),
                        "Để $P$ nhận giá trị nguyên thì $P \\in \\{0;\\; 1;\\; 2\\}$. Xét từng trường hợp:",
                        "-- Với $P = 0$: $\\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3} = 0$, suy ra $\\sqrt{x} = 0$, suy ra $x = 0$ (thỏa mãn ĐKXĐ).",
                        "-- Với $P = 1$: $\\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3} = 1$, suy ra $3\\sqrt{x} = \\sqrt{x} + 3$, suy ra $2\\sqrt{x} = 3$, suy ra $\\sqrt{x} = \\dfrac{3}{2}$, suy ra $x = \\dfrac{9}{4}$ (thỏa mãn ĐKXĐ).",
                        "-- Với $P = 2$: $\\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3} = 2$, suy ra $3\\sqrt{x} = 2\\sqrt{x} + 6$, suy ra $\\sqrt{x} = 6$, suy ra $x = 36$ (thỏa mãn ĐKXĐ).",
                        st(
                            "Vậy tất cả các giá trị của $x$ cần tìm là $x \\in \\left\\{0;\\; \\dfrac{9}{4};\\; 36\\right\\}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức $P$ khi $x = 25$", "NB", 0.25, "PGD\\&ĐT Mê Linh L2 (2024–2025)"),
                ("II.2", "Chứng minh rút gọn $P = \\dfrac{3\\sqrt{x}}{\\sqrt{x} + 3}$ (đổi dấu mẫu)", "TH", 0.75, "PGD\\&ĐT Mê Linh L2 (2024–2025)"),
                ("II.3", "Tìm $x$ (không giới hạn nguyên) để $P \\in \\mathbb{Z}$ bằng chặn khoảng", "VD", 0.5, "PGD\\&ĐT Mê Linh L2 (2024–2025)"),
            ],
            "note": "Câu II.1: HS dùng kết quả rút gọn ở ý 2 thay $x = 25$ ra $15/8$ vẫn cho đủ 0,25đ. Câu II.3: Nếu HS chỉ xét $\\sqrt{x} + 3 \\in \\text{Ư}(9)$ mà bỏ sót nghiệm $x = 9/4$ thì chỉ cho tối đa 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Năm 2024, bác An góp $300$ triệu đồng cùng bác Bình góp vốn đầu tư. "
                "Sang năm 2025, bác Bình góp thêm $100$ triệu đồng (bác An không góp thêm và cả hai bác đều không rút vốn) "
                "nên tỉ số vốn góp của bác An so với vốn góp của bác Bình giảm đi $10\\%$ "
                "(tức là hiệu giữa tỉ số năm 2024 và tỉ số năm 2025 bằng $10\\%$). "
                "Hỏi vào năm 2024, bác Bình đã góp bao nhiêu triệu đồng?"
                + BR
                + "2) Trong dự án khởi nghiệp trên sàn thương mại điện tử, một nhóm học sinh triển khai bán hai sản phẩm trang trí góc học tập là chậu cây Sen đá mini và chậu cây Xương rồng mini. "
                "Tổng giá tiền niêm yết của một chậu Sen đá và một chậu Xương rồng là $150$ nghìn đồng. "
                "Nhân dịp khai trương gian hàng, nhóm chạy chương trình ``Flash Sale'': giảm giá $20\\%$ cho mỗi chậu Sen đá và $10\\%$ cho mỗi chậu Xương rồng so với giá niêm yết. "
                "Nhờ áp dụng mức chiết khấu này, khách hàng mua combo một chậu Sen đá và một chậu Xương rồng chỉ phải thanh toán $128$ nghìn đồng. "
                "Hỏi giá tiền niêm yết ban đầu của một chậu Sen đá và một chậu Xương rồng là bao nhiêu?"
                + BR
                + "3) Cho phương trình bậc hai $x^2 - ax - 4 = 0$ có hai nghiệm $x_1;\\; x_2$ thỏa mãn hệ thức $x_1 - 3x_1 x_2 + x_2 = 5$. "
                "Tính giá trị của biểu thức $T = x_1 x_2^2 - 4x_1$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số tiền bác Bình góp vốn vào năm 2024 là $x$ (triệu đồng; điều kiện: $x > 0$).",
                            0.25,
                        ),
                        "Tỉ số vốn góp của bác An so với bác Bình năm 2024 là: $\\dfrac{300}{x}$.",
                        "Sang năm 2025, số vốn góp của bác Bình là $x + 100$ (triệu đồng), nên tỉ số vốn góp của bác An so với bác Bình năm 2025 là: $\\dfrac{300}{x + 100}$.",
                        st(
                            "Vì tỉ số năm 2025 giảm đi $10\\% = \\dfrac{1}{10}$ so với năm 2024 nên ta có phương trình: "
                            "$\\dfrac{300}{x} - \\dfrac{300}{x + 100} = \\dfrac{1}{10}$.",
                            0.25,
                        ),
                        st(
                            "Quy đồng và khử mẫu (với $x > 0$), ta được: "
                            "$300 \\cdot 10(x + 100) - 300 \\cdot 10x = x(x + 100)$, "
                            "suy ra $x^2 + 100x - 300\\,000 = 0$.",
                            0.25,
                        ),
                        "Ta có $\\Delta' = 50^2 - 1 \\cdot (-300\\,000) = 302\\,500 > 0$, $\\sqrt{\\Delta'} = 550$. "
                        "Phương trình có hai nghiệm phân biệt: $x_1 = -50 + 550 = 500$ (thỏa mãn điều kiện) và $x_2 = -50 - 550 = -600$ (loại).",
                        st(
                            "Vậy vào năm 2024, bác Bình đã góp $500$ triệu đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi giá niêm yết ban đầu của một chậu Sen đá và một chậu Xương rồng lần lượt là $x$ (nghìn đồng) và $y$ (nghìn đồng), với $0 < x, y < 150$.",
                            0.25,
                        ),
                        "Vì tổng giá niêm yết của hai chậu cây là $150$ nghìn đồng nên ta có phương trình: $x + y = 150$ (1).",
                        st(
                            "Giá sau khi giảm $20\\%$ của một chậu Sen đá là $(100\\% - 20\\%)x = 0{,}8x$ (nghìn đồng); "
                            "giá sau khi giảm $10\\%$ của một chậu Xương rồng là $(100\\% - 10\\%)y = 0{,}9y$ (nghìn đồng). "
                            "Theo đề bài ta có phương trình: $0{,}8x + 0{,}9y = 128$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 150 \\\\ 0{,}8x + 0{,}9y = 128 \\end{cases}$.",
                            0.25,
                        ),
                        "Nhân hai vế của (1) với $0{,}9$ rồi trừ vế theo vế cho (2), ta được: "
                        "$0{,}1x = 135 - 128 = 7$, suy ra $x = 70$.",
                        st(
                            "Thay $x = 70$ vào (1) ta được $y = 150 - 70 = 80$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy giá niêm yết ban đầu của một chậu Sen đá là $70$ nghìn đồng và của một chậu Xương rồng là $80$ nghìn đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - ax - 4 = 0$ có $\\Delta = (-a)^2 - 4 \\cdot 1 \\cdot (-4) = a^2 + 16 > 0$ với mọi $a$, "
                        "nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$ với mọi giá trị của $a$.",
                        st(
                            "Theo định lí Viète, ta có $x_1 + x_2 = a$ và $x_1 x_2 = -4$. "
                            "Thay vào hệ thức $x_1 - 3x_1 x_2 + x_2 = 5$, ta được: $a - 3(-4) = 5$, suy ra $a + 12 = 5$, suy ra $a = -7$.",
                            0.25,
                        ),
                        st(
                            "Thay $x_1 x_2 = -4$ và $x_1 + x_2 = a = -7$ vào biểu thức $T$, ta được: "
                            "$T = x_1 x_2^2 - 4x_1 = (x_1 x_2) x_2 - 4x_1 = -4x_2 - 4x_1 = -4(x_1 + x_2) = -4 \\cdot (-7) = 28$. "
                            "Vậy $T = 28$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán tỉ số vốn góp (quy về bậc hai)", "TH", 1.0, "THCS Nguyễn Du (2024–2025)"),
                ("III.2", "Lập hệ phương trình: bài toán giảm giá combo Flash Sale", "TH", 1.0, "Phường Khương Đình (2025–2026)"),
                ("III.3", "Định lí Viète: tìm tham số $a$ và tính biểu thức không đối xứng", "VD", 0.5, "Phường Tây Tựu (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS hạ bậc $x_2^2 = ax_2 + 4$ để tính $T = a x_1 x_2 = 28$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một ly nước hình trụ có chiều cao $15\\text{ cm}$, đường kính đáy là $6\\text{ cm}$ đựng đầy nước tinh khiết và đặt trên mặt bàn bằng phẳng (như hình bên)."
                + BR
                + "a) Tính thể tích nước có trong ly."
                + BR
                + "b) Nếu ta thả $5$ quả cầu giống nhau (đặc, không thấm nước) có bán kính mỗi quả cầu $1\\text{ cm}$ vào ly nước sao cho các quả cầu ngập chìm hoàn toàn trong ly nước "
                "thì sau khi nước trong ly tràn ra, thể tích nước còn lại trong ly là bao nhiêu? "
                "\\textit{(Lấy $\\pi \\approx 3{,}14$, coi độ dày của thành ly và đáy ly không đáng kể; làm tròn kết quả đến hàng phần chục).}"
                + BR
                + "2) Cho đường tròn $(O)$ có hai đường kính $AB$ và $MN$ vuông góc với nhau. "
                "Trên tia đối của tia $MA$ lấy điểm $C$ khác điểm $M$. Kẻ $MH$ vuông góc với $BC$ ($H$ thuộc $BC$)."
                + BR
                + "a) Chứng minh bốn điểm $B,\\; O,\\; M,\\; H$ cùng thuộc một đường tròn."
                + BR
                + "b) Gọi $E$ là giao điểm của $MB$ và $OH$. Chứng minh $HO$ là tia phân giác của $\\widehat{MHB}$ và $ME \\cdot MB = EB \\cdot MC$."
                + BR
                + "c) Gọi $K$ là giao điểm thứ hai (khác $M$) của đường tròn $(O)$ với đường tròn ngoại tiếp $\\triangle MHC$. Chứng minh ba điểm $C,\\; K,\\; E$ thẳng hàng."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.38",
                "caption": "Minh họa ly nước hình trụ trước và sau khi thả $5$ quả cầu (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính đáy của ly nước hình trụ là: $R = \\dfrac{6}{2} = 3\\text{ (cm)}$.",
                        st(
                            "Thể tích nước có trong ly (bằng thể tích hình trụ) là: "
                            "$V_{\\text{ly}} = \\pi R^2 h = \\pi \\cdot 3^2 \\cdot 15 = 135\\pi \\approx 135 \\cdot 3{,}14 = 423{,}9\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích nước có trong ly xấp xỉ $423{,}9\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Thể tích của $5$ quả cầu (cũng chính là thể tích nước tràn ra ngoài) là: "
                            "$V_{\\text{cầu}} = 5 \\cdot \\dfrac{4}{3}\\pi r^3 = 5 \\cdot \\dfrac{4}{3}\\pi \\cdot 1^3 = \\dfrac{20}{3}\\pi\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Thể tích nước còn lại trong ly là: "
                            "$V_{\\text{còn lại}} = V_{\\text{ly}} - V_{\\text{cầu}} = 135\\pi - \\dfrac{20}{3}\\pi = \\dfrac{385}{3}\\pi \\approx \\dfrac{385}{3} \\cdot 3{,}14 \\approx 403{,}0\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích nước còn lại trong ly xấp xỉ $403{,}0\\text{ cm}^3$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì hai đường kính $AB$ và $MN$ vuông góc với nhau tại $O$ nên $\\widehat{MOB} = 90^\\circ$. "
                            "Vì $MH \\perp BC$ tại $H$ nên $\\widehat{MHB} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $I$ là trung điểm của đoạn thẳng $MB$. "
                            "Xét $\\triangle MOB$ vuông tại $O$ có $OI$ là đường trung tuyến ứng với cạnh huyền $MB$ nên $IO = IM = IB = \\dfrac{MB}{2}$. "
                            "Do đó điểm $O$ thuộc đường tròn tâm $I$ đường kính $MB$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle MHB$ vuông tại $H$ có $HI$ là đường trung tuyến ứng với cạnh huyền $MB$ nên $IH = IM = IB = \\dfrac{MB}{2}$. "
                            "Do đó điểm $H$ thuộc đường tròn tâm $I$ đường kính $MB$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $B,\\; O,\\; M,\\; H$ cùng thuộc đường tròn tâm $I$ đường kính $MB$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $HO$ là tia phân giác của $\\widehat{MHB}$ (0,75đ).}",
                        st(
                            "Xét đường tròn ngoại tiếp tứ giác $BOMH$ (theo câu 2a), ta có $OM = OB$ (cùng là bán kính của đường tròn $(O)$).",
                            0.25,
                        ),
                        st(
                            "Suy ra cung $OM$ bằng cung $OB$ trên đường tròn ngoại tiếp tứ giác $BOMH$, do đó $\\widehat{MHO} = \\widehat{BHO}$ (hai góc nội tiếp chắn hai cung bằng nhau).",
                            0.25,
                        ),
                        st(
                            "Vì tia $HO$ nằm giữa hai tia $HM$ và $HB$ nên $HO$ là tia phân giác của $\\widehat{MHB}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $ME \\cdot MB = EB \\cdot MC$ (0,75đ).}",
                        st(
                            "Xét $\\triangle MHB$ có $HE$ là đường phân giác trong của góc $\\widehat{MHB}$ (vì $E \\in HO$ và $E \\in MB$). "
                            "Theo tính chất đường phân giác trong tam giác, ta có: $\\dfrac{ME}{EB} = \\dfrac{MH}{HB}$ (1).",
                            0.25,
                        ),
                        st(
                            "Vì $AB$ là đường kính của $(O)$ và $M \\in (O)$ nên $\\widehat{AMB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Lại có $C$ nằm trên tia đối của tia $MA$ nên $\\widehat{BMC} = 180^\\circ - \\widehat{AMB} = 90^\\circ$ (hai góc kề bù). "
                            "Xét $\\triangle MHB$ và $\\triangle CMB$ có: $\\widehat{MHB} = \\widehat{CMB} = 90^\\circ$ và $\\widehat{MBC}$ chung, "
                            "suy ra $\\triangle MHB \\backsim \\triangle CMB$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Từ $\\triangle MHB \\backsim \\triangle CMB$ suy ra $\\dfrac{MH}{HB} = \\dfrac{MC}{MB}$ (2). "
                            "Từ (1) và (2) suy ra $\\dfrac{ME}{EB} = \\dfrac{MC}{MB}$, do đó $ME \\cdot MB = EB \\cdot MC$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Xét $\\triangle MHC$ vuông tại $H$ nên đường tròn ngoại tiếp $\\triangle MHC$ có đường kính là $MC$. "
                        "Vì $K$ thuộc đường tròn đường kính $MC$ ($K \\neq M,\\; C$) nên $\\widehat{MKC} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), suy ra $MK \\perp KC$.",
                        st(
                            "Mặt khác, vì $K$ thuộc đường tròn $(O)$ đường kính $MN$ ($K \\neq M,\\; N$) nên $\\widehat{MKN} = 90^\\circ$, suy ra $MK \\perp KN$. "
                            "Từ $MK \\perp KC$ và $MK \\perp KN$ suy ra ba điểm $C,\\; K,\\; N$ thẳng hàng.",
                            0.25,
                        ),
                        "Xét tứ giác $AMBN$ có hai đường chéo $AB$ và $MN$ vuông góc với nhau và cắt nhau tại trung điểm $O$ của mỗi đường, đồng thời $AB = MN$ (cùng là đường kính của $(O)$), "
                        "nên $AMBN$ là hình vuông. Suy ra $BN /\\!/ AM$ (tức là $BN /\\!/ MC$) và $BN = MB$.",
                        st(
                            "Gọi $E'$ là giao điểm của $CN$ và $MB$ ($E'$ nằm giữa $M$ và $B$). "
                            "Vì $BN /\\!/ MC$ nên theo hệ quả định lí Thalès, ta có $\\dfrac{ME'}{E'B} = \\dfrac{MC}{BN} = \\dfrac{MC}{MB}$ (vì $BN = MB$). "
                            "Kết hợp với $\\dfrac{ME}{EB} = \\dfrac{MC}{MB}$ (câu 2b), suy ra $\\dfrac{ME'}{E'B} = \\dfrac{ME}{EB}$. "
                            "Do $E$ và $E'$ cùng thuộc đoạn thẳng $MB$ nên $E' \\equiv E$, tức $E$ nằm trên đường thẳng $CN$. "
                            "Mà $C,\\; K,\\; N$ thẳng hàng nên ba điểm $C,\\; K,\\; E$ thẳng hàng (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích nước đầy ly hình trụ (bẫy đường kính $6\\text{ cm}$)", "NB", 0.5, "THCS Lý Sơn (2025–2026)"),
                ("IV.1b", "Thể tích nước còn lại sau khi thả $5$ quả cầu ngập nước", "TH", 0.5, "THCS Lý Sơn (2025–2026)"),
                ("IV.2a", "Chứng minh bốn điểm $B, O, M, H$ cùng thuộc đường tròn đường kính $MB$", "TH", 1.0, "PGD\\&ĐT Thanh Trì (2024–2025)"),
                ("IV.2b", "Chứng minh phân giác $\\widehat{MHB}$ và hệ thức $ME \\cdot MB = EB \\cdot MC$", "VD", 1.5, "PGD\\&ĐT Thanh Trì (2024–2025)"),
                ("IV.2c", "Chứng minh ba điểm $C, K, E$ thẳng hàng qua $C, K, N$ và Thalès", "VDC", 0.5, "PGD\\&ĐT Thanh Trì (2024–2025)"),
            ],
            "note": "Bài IV.1b: Làm tròn một lần ở bước cuối ra $403{,}0\\text{ cm}^3$ (HS ghi $403\\text{ cm}^3$ vẫn cho đủ điểm). Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một mảnh tôn hình chữ nhật có chu vi bằng $48\\text{ cm}$ và có một cạnh có độ dài là $x\\text{ cm}$. "
                "Người thợ hàn đã cuộn mảnh tôn và hàn hai mép cạnh có độ dài $x\\text{ cm}$ lại với nhau thành mặt xung quanh của một hình trụ tròn có đường cao bằng $x\\text{ cm}$. "
                "Hãy tìm độ dài $x\\text{ (cm)}$ để thể tích không gian bên trong hình trụ tròn là lớn nhất "
                "\\textit{(coi độ dày mảnh tôn và phần mối hàn giữa hai mép tôn không đáng kể)}."
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Nửa chu vi mảnh tôn hình chữ nhật là $\\dfrac{48}{2} = 24\\text{ (cm)}$. "
                        "Vì một cạnh của mảnh tôn có độ dài là $x\\text{ (cm)}$ nên cạnh còn lại có độ dài là $24 - x\\text{ (cm)}$, với điều kiện $0 < x < 24$.",
                        st(
                            "Khi cuộn mảnh tôn thành hình trụ có chiều cao $h = x\\text{ (cm)}$ thì chu vi đáy của hình trụ bằng $24 - x\\text{ (cm)}$. "
                            "Gọi $R\\text{ (cm)}$ là bán kính đáy của hình trụ, ta có $2\\pi R = 24 - x$, suy ra $R = \\dfrac{24 - x}{2\\pi}\\text{ (cm)}$. "
                            "Thể tích không gian bên trong hình trụ là: "
                            "$V = \\pi R^2 h = \\pi \\cdot \\left(\\dfrac{24 - x}{2\\pi}\\right)^2 \\cdot x = \\dfrac{1}{4\\pi} \\cdot x(24 - x)^2\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        "Xét biểu thức $A = x(24 - x)^2$ với $0 < x < 24$. Ta có: "
                        "$A - 2\\,048 = x(x^2 - 48x + 576) - 2\\,048 = x^3 - 48x^2 + 576x - 2\\,048 = (x - 8)^2(x - 32)$.",
                        "Vì $0 < x < 24$ nên $(x - 8)^2 \\ge 0$ và $x - 32 < 0$, suy ra $(x - 8)^2(x - 32) \\le 0$, hay $A \\le 2\\,048$. "
                        "Do đó $V = \\dfrac{A}{4\\pi} \\le \\dfrac{2\\,048}{4\\pi} = \\dfrac{512}{\\pi}\\text{ (cm}^3\\text{)}$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $x - 8 = 0$, tức là $x = 8$ (thỏa mãn điều kiện $0 < x < 24$). "
                            "Vậy độ dài cạnh $x = 8\\text{ cm}$ thì thể tích không gian bên trong hình trụ tròn là lớn nhất.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu thể tích hình trụ cuộn từ mảnh tôn hình chữ nhật ($x = 8\\text{ cm}$)", "VDC", 0.5, "PGD\\&ĐT Phúc Thọ (2024–2025)"),
            ],
            "note": "HS dùng bất đẳng thức AM-GM (Cauchy) cho $3$ số dương $2x,\\; 24 - x,\\; 24 - x$ (có chứng minh hoặc giải thích rõ) ra $x = 8\\text{ cm}$ vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(15, DATA)
