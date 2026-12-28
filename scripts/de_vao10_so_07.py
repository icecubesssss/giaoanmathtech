#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 07 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_07.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-07/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Bồn nước hình trụ (R = 0,5 m, h = 2 m)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.66, line width=0.85pt]
  % Bồn nước hình trụ đứng: bán kính vẽ rx=1.10, ry=0.28, cao h=2.15
  \fill[cyan!10] (-1.10,0) -- (-1.10,2.15) arc (180:360:1.10cm and 0.28cm) -- (1.10,0) arc (0:-180:1.10cm and 0.28cm);
  \fill[cyan!18] (0,2.15) ellipse (1.10cm and 0.28cm);
  % Đáy dưới: nửa sau nét đứt, nửa trước nét liền
  \draw[dashed, line width=0.7pt] (1.10,0) arc (0:180:1.10cm and 0.28cm);
  \draw (-1.10,0) arc (180:360:1.10cm and 0.28cm);
  % Hai đường sinh
  \draw (-1.10,0) -- (-1.10,2.15);
  \draw (1.10,0) -- (1.10,2.15);
  % Đáy trên
  \draw (0,2.15) ellipse (1.10cm and 0.28cm);
  % Gân tăng cứng thân bồn inox
  \draw[cyan!55!black, line width=0.5pt] (-1.10,0.72) arc (180:360:1.10cm and 0.28cm);
  \draw[cyan!55!black, line width=0.5pt] (-1.10,1.44) arc (180:360:1.10cm and 0.28cm);
  % Bán kính đáy trên R = 0,5 m
  \draw[dashed, line width=0.65pt] (0,2.15) -- (1.10,2.15);
  \fill (0,2.15) circle (1.3pt);
  \draw[<->, >=stealth, line width=0.65pt] (0,2.62) -- (1.10,2.62)
    node[midway, above, font=\footnotesize] {$R = 0{,}5\text{ m}$};
  \draw[densely dotted, line width=0.5pt] (0,2.15) -- (0,2.69);
  \draw[densely dotted, line width=0.5pt] (1.10,2.15) -- (1.10,2.69);
  % Chiều cao h = 2 m
  \draw[<->, >=stealth, line width=0.65pt] (1.58,0) -- (1.58,2.15)
    node[midway, right, font=\footnotesize] {$h = 2\text{ m}$};
  \draw[densely dotted, line width=0.5pt] (1.10,0) -- (1.65,0);
  \draw[densely dotted, line width=0.5pt] (1.10,2.15) -- (1.65,2.15);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# ABC vuông tại A, đường cao AH (H ∈ BC); E ∈ AB, HF ⊥ HE (F ∈ AC);
# M ∈ AH, MN // AC (N ∈ HC); G = EM ∩ BC, K = EM ∩ NF.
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

    def intersect(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    # Đặt H = (0,0), B = (-3.6, 0), C = (6.4, 0), A = (0, 4.8) (tỉ lệ tam giác 6-8-10)
    H = (0.0, 0.0)
    B = (-3.6, 0.0)
    C = (6.4, 0.0)
    A = (0.0, 4.8)

    # E trên đoạn AB
    E = add(A, mul(0.42, sub(B, A)))
    # HF ⊥ HE tại H, cắt AC tại F
    he = sub(E, H)
    hf_dir = (he[1], -he[0])
    F = intersect(H, add(H, hf_dir), A, C)
    # Tâm I của đường tròn đường kính EF
    I = ((E[0] + F[0]) / 2.0, (E[1] + F[1]) / 2.0)
    r_I = dist(I, A)
    # M trên đoạn AH, MN // AC cắt HC tại N
    M = (0.0, 2.2)
    N = intersect(M, add(M, sub(C, A)), H, C)
    # G = EM ∩ BC, K = EM ∩ NF
    G = intersect(E, M, B, C)
    K = intersect(E, M, N, F)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert abs(dot(sub(B, A), sub(C, A))) < 1e-9
    assert abs(dot(sub(E, H), sub(F, H))) < 1e-9
    assert abs(dist(I, E) - r_I) < 1e-9 and abs(dist(I, F) - r_I) < 1e-9 and abs(dist(I, H) - r_I) < 1e-9
    assert abs(dist(A, M) / dist(C, N) - dist(A, E) / dist(C, F)) < 1e-9
    assert abs(dot(sub(E, M), sub(N, F))) < 1e-9
    assert 0 < N[0] < G[0] < C[0]

    pts = {
        "A": (A[0], A[1], "above"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "H": (H[0], H[1], "below"),
        "E": (E[0], E[1], "above left"),
        "F": (F[0], F[1], "above right"),
        "I": (I[0], I[1], "above"),
        "M": (M[0], M[1], "below left"),
        "N": (N[0], N[1], "below"),
        "G": (G[0], G[1], "below"),
        "K": (K[0], K[1], "below right"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "H"),
        ("H", "E"),
        ("H", "F"),
        ("M", "N"),
        ("E", "G"),
        ("N", "F"),
    ]
    dashed = [
        ("E", "F"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.7pt, blue!65!black, densely dashed] (I) circle ({r_I:.3f});",
            "  " + vg(B, A, C, 0.22),
            "  " + vg(A, H, C, 0.20),
            "  " + vg(E, H, F, 0.18),
            "  " + vg(E, K, F, 0.18),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.80, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 07
# ---------------------------------------------------------------------------
BANG_I1_DE = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Cấp độ} & I & II và III & IV và V & VI và VII & VIII & \\textbf{Tổng} \\\\ \\hline\n"
    "\\textbf{Tần số ($n$)} & $4$ & $5$ & $5$ & $5$ & $1$ & $N = 20$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_I1_DA_TS = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Độ lớn (thang Richter)} & $[1; 3)$ & $[3; 4)$ & $[4; 5)$ & $[5; 6)$ & $[6; 7)$ & \\textbf{Tổng} \\\\ \\hline\n"
    "\\textbf{Tần số ($n$)} & $4$ & $5$ & $5$ & $5$ & $1$ & $N = 20$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_I1_DA_TSTD = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Độ lớn (thang Richter)} & $[1; 3)$ & $[3; 4)$ & $[4; 5)$ & $[5; 6)$ & $[6; 7)$ & \\textbf{Tổng} \\\\ \\hline\n"
    "\\textbf{Tần số tương đối (\\%)} & $20\\%$ & $25\\%$ & $25\\%$ & $25\\%$ & $5\\%$ & $100\\%$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 07 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Thống kê cấp độ động đất của các trận động đất xảy ra tại một vùng, người ta thu được kết quả như trong bảng tần số sau:"
                + BANG_I1_DE
                + "\n"
                "Biết rằng theo thang \\textit{Richter} thì trận động đất cấp I có độ lớn từ $1$ đến dưới $3$; "
                "cấp II và cấp III có độ lớn từ $3$ đến dưới $4$; cấp IV và cấp V có độ lớn từ $4$ đến dưới $5$; "
                "cấp VI và cấp VII có độ lớn từ $5$ đến dưới $6$; cấp VIII có độ lớn từ $6$ đến dưới $7$. "
                "Lập bảng tần số ghép nhóm và bảng tần số tương đối ghép nhóm cho độ lớn các trận động đất xảy ra ở vùng này theo thang \\textit{Richter}."
                + BR
                + "2) Một hộp có chứa ba viên bi đỏ lần lượt ghi các số $1;\\; 2;\\; 3$ và hai viên bi xanh lần lượt ghi các số $4;\\; 5$ "
                "(các viên bi có cùng kích thước và khối lượng). Lấy ngẫu nhiên đồng thời hai viên bi trong hộp. "
                "Xét biến cố $A$: ``Hai viên bi được lấy ra khác màu''."
                + BR
                + "a) Xác định không gian mẫu của phép thử và liệt kê các kết quả thuận lợi cho biến cố $A$."
                + BR
                + "b) Tính xác suất của biến cố $A$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Chuyển đổi các cấp độ sang các nhóm độ lớn theo thang \\textit{Richter}: "
                            "$[1; 3),\\; [3; 4),\\; [4; 5),\\; [5; 6),\\; [6; 7)$ với cỡ mẫu $N = 20$. "
                            "Ta có bảng tần số ghép nhóm:"
                            + BANG_I1_DA_TS,
                            0.5,
                        ),
                        st(
                            "Tính tần số tương đối của từng nhóm: "
                            "$\\dfrac{4}{20} \\cdot 100\\% = 20\\%$; "
                            "$\\dfrac{5}{20} \\cdot 100\\% = 25\\%$; "
                            "$\\dfrac{1}{20} \\cdot 100\\% = 5\\%$. "
                            "Ta có bảng tần số tương đối ghép nhóm:"
                            + BANG_I1_DA_TSTD,
                            0.5,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    0.25,
                    [
                        "Kí hiệu cặp hai viên bi được lấy ra đồng thời (không phân biệt thứ tự) là $\\{a; b\\}$ với $a, b \\in \\{1; 2; 3; 4; 5\\}$ và $a < b$.",
                        st(
                            "Không gian mẫu của phép thử là: "
                            "$\\Omega = \\{\\{1;2\\},\\; \\{1;3\\},\\; \\{1;4\\},\\; \\{1;5\\},\\; \\{2;3\\},\\; \\{2;4\\},\\; \\{2;5\\},\\; \\{3;4\\},\\; \\{3;5\\},\\; \\{4;5\\}\\}$, "
                            "có $n(\\Omega) = 10$ kết quả. "
                            "Các kết quả thuận lợi cho biến cố $A$ (một bi đỏ thuộc $\\{1;2;3\\}$ và một bi xanh thuộc $\\{4;5\\}$) là: "
                            "$\\{1;4\\},\\; \\{1;5\\},\\; \\{2;4\\},\\; \\{2;5\\},\\; \\{3;4\\},\\; \\{3;5\\}$, có $n(A) = 6$ kết quả.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    0.25,
                    [
                        st(
                            "Vì các viên bi có cùng kích thước và khối lượng nên các kết quả của phép thử là đồng khả năng. "
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{n(A)}{n(\\Omega)} = \\dfrac{6}{10} = \\dfrac{3}{5} = 0{,}6$. "
                            "Vậy $P(A) = \\dfrac{3}{5}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1", "Lập bảng tần số ghép nhóm \\& bảng tần số tương đối ghép nhóm", "NB", 1.0, "PGD\\&ĐT Tây Hồ (2024–2025)"),
                ("I.2a", "Xác định không gian mẫu \\& kết quả thuận lợi (lấy đồng thời)", "NB", 0.25, "THCS Phan Chu Trinh (2024–2025)"),
                ("I.2b", "Tính xác suất biến cố cổ điển", "TH", 0.25, "THCS Phan Chu Trinh (2024–2025)"),
            ],
            "note": "Câu I.1: HS có thể gộp thành 1 bảng gồm 3 hàng (Nhóm độ lớn, Tần số, Tần số tương đối) vẫn cho điểm tối đa nếu đủ và đúng số liệu.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} - 3}$ và "
                "$B = \\dfrac{1}{\\sqrt{x} - 2} + \\dfrac{x + \\sqrt{x} - 2}{x - 4}$ "
                "với $x \\ge 0;\\; x \\neq 4;\\; x \\neq 9$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 16$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2}$."
                + BR
                + "3) Xét biểu thức $P = A \\cdot B$. Tìm tất cả các giá trị của $x$ để $P \\ge 0$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 16$ (thỏa mãn điều kiện $x \\ge 0;\\; x \\neq 4;\\; x \\neq 9$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{16} - 2}{\\sqrt{16} - 3} = \\dfrac{4 - 2}{4 - 3} = 2$. "
                            "Vậy khi $x = 16$ thì $A = 2$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0;\\; x \\neq 4;\\; x \\neq 9$, ta có: "
                            "$B = \\dfrac{1}{\\sqrt{x} - 2} + \\dfrac{x + \\sqrt{x} - 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x} + 2 + x + \\sqrt{x} - 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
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
                        st(
                            "Với $x \\ge 0;\\; x \\neq 4;\\; x \\neq 9$, ta có: "
                            "$P = A \\cdot B = \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} - 3} \\cdot \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2} = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 3}$.",
                            0.25,
                        ),
                        "Để $P \\ge 0$ thì $\\dfrac{\\sqrt{x}}{\\sqrt{x} - 3} \\ge 0$. Vì $\\sqrt{x} \\ge 0$ với mọi $x \\ge 0$ nên xét hai trường hợp:",
                        "-- Trường hợp 1: $\\sqrt{x} = 0$, suy ra $x = 0$ (thỏa mãn ĐKXĐ).",
                        "-- Trường hợp 2: $\\sqrt{x} > 0$ (tức $x > 0$), khi đó cần $\\sqrt{x} - 3 > 0$, suy ra $\\sqrt{x} > 3$, suy ra $x > 9$ (thỏa mãn ĐKXĐ).",
                        st(
                            "Kết hợp cả hai trường hợp, tất cả các giá trị của $x$ cần tìm là $x = 0$ hoặc $x > 9$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 16$", "NB", 0.25, "PGD\\&ĐT Long Biên (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "PGD\\&ĐT Long Biên (2024–2025)"),
                ("II.3", "Giải bất phương trình $P \\ge 0$ (chú ý dấu bằng $x = 0$)", "VD", 0.5, "PGD\\&ĐT Long Biên (2024–2025)"),
            ],
            "note": "Câu II.3: HS quên trường hợp dấu bằng tại $x = 0$ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Để chuẩn bị quà tặng cho các bạn nhỏ ở Bản Én – Thanh Hóa, bạn Minh Anh dự định tự tay làm $70$ chiếc kẹp tóc trong một khoảng thời gian nhất định. "
                "Nhưng thực tế, để có đủ quà cho tất cả các bạn nhỏ, Minh Anh phải làm tổng cộng $84$ chiếc. "
                "Mặc dù mỗi giờ bạn ấy đã cố gắng làm thêm $1$ chiếc so với dự định, song thời gian hoàn thành toàn bộ số kẹp tóc vẫn chậm hơn so với kế hoạch ban đầu là $35$ phút. "
                "Hỏi theo dự định, mỗi giờ Minh Anh làm được bao nhiêu chiếc kẹp tóc? Biết rằng năng suất làm tối đa của bạn ấy không vượt quá $10$ chiếc mỗi giờ."
                + BR
                + "2) Bác Mai dự định mua một chiếc điều hòa và một chiếc quạt với tổng số tiền theo giá niêm yết là $12\\,100$ nghìn đồng. "
                "Nhân dịp tuần lễ khai trương cửa hàng nên điều hòa được giảm giá $10\\%$ và quạt được giảm giá $15\\%$. "
                "Vì vậy bác Mai đã mua thêm một chiếc quạt cùng loại nữa. Tổng số tiền bác Mai trả cho cửa hàng là $12\\,170$ nghìn đồng. "
                "Tính giá niêm yết của một chiếc điều hòa và một chiếc quạt."
                + BR
                + "3) Cho phương trình $x^2 - mx + 2 = 0$ có hai nghiệm dương phân biệt $x_1;\\; x_2$ thỏa mãn "
                "$\\dfrac{x_1^2}{x_2} - 6x_1 + x_2 = 0$. Tính giá trị của biểu thức $P = x_1^3 + x_2^3$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số chiếc kẹp tóc Minh Anh dự định làm mỗi giờ là $x$ (chiếc; điều kiện: $x \\in \\mathbb{N}^*,\\; x + 1 \\le 10$, hay $1 \\le x \\le 9$).",
                            0.25,
                        ),
                        "Thời gian làm xong $70$ chiếc kẹp tóc theo dự định là: $\\dfrac{70}{x}$ (giờ).",
                        "Thực tế mỗi giờ Minh Anh làm được $x + 1$ (chiếc), nên thời gian làm xong $84$ chiếc là: $\\dfrac{84}{x + 1}$ (giờ).",
                        st(
                            "Đổi $35\\text{ phút} = \\dfrac{35}{60}\\text{ giờ} = \\dfrac{7}{12}\\text{ giờ}$. "
                            "Vì thời gian thực tế chậm hơn kế hoạch $35$ phút nên ta có phương trình: "
                            "$\\dfrac{84}{x + 1} - \\dfrac{70}{x} = \\dfrac{7}{12}$.",
                            0.25,
                        ),
                        st(
                            "Chia cả hai vế của phương trình cho $7$, ta được: $\\dfrac{12}{x + 1} - \\dfrac{10}{x} = \\dfrac{1}{12}$. "
                            "Quy đồng và khử mẫu (do $x > 0$): $12(12x - 10x - 10) = x(x + 1)$, suy ra $24x - 120 = x^2 + x$, "
                            "suy ra $x^2 - 23x + 120 = 0$.",
                            0.25,
                        ),
                        "Ta có $\\Delta = (-23)^2 - 4 \\cdot 1 \\cdot 120 = 529 - 480 = 49 > 0$, $\\sqrt{\\Delta} = 7$. "
                        "Phương trình có hai nghiệm phân biệt: $x_1 = \\dfrac{23 + 7}{2} = 15$ (loại vì không thỏa mãn $x \\le 9$) và "
                        "$x_2 = \\dfrac{23 - 7}{2} = 8$ (thỏa mãn điều kiện).",
                        st(
                            "Vậy theo dự định, mỗi giờ Minh Anh làm được $8$ chiếc kẹp tóc.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi giá niêm yết của một chiếc điều hòa và một chiếc quạt lần lượt là $x$ (nghìn đồng) và $y$ (nghìn đồng), với $0 < x, y < 12\\,100$.",
                            0.25,
                        ),
                        "Vì tổng giá niêm yết của một chiếc điều hòa và một chiếc quạt là $12\\,100$ nghìn đồng nên ta có phương trình: $x + y = 12\\,100$ (1).",
                        st(
                            "Giá một chiếc điều hòa sau khi giảm $10\\%$ là $(100\\% - 10\\%)x = 0{,}9x$ (nghìn đồng). "
                            "Giá một chiếc quạt sau khi giảm $15\\%$ là $(100\\% - 15\\%)y = 0{,}85y$ (nghìn đồng). "
                            "Bác Mai mua $1$ chiếc điều hòa và $2$ chiếc quạt hết $12\\,170$ nghìn đồng nên ta có phương trình: "
                            "$0{,}9x + 2 \\cdot 0{,}85y = 12\\,170$, hay $0{,}9x + 1{,}7y = 12\\,170$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 12\\,100 \\\\ 0{,}9x + 1{,}7y = 12\\,170 \\end{cases}$.",
                            0.25,
                        ),
                        "Nhân hai vế của (1) với $0{,}9$ được $0{,}9x + 0{,}9y = 10\\,890$. Trừ vế theo vế với (2): "
                        "$0{,}8y = 12\\,170 - 10\\,890 = 1\\,280$, suy ra $y = 1\\,600$.",
                        st(
                            "Thay vào (1) ta được $x = 12\\,100 - 1\\,600 = 10\\,500$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy giá niêm yết của một chiếc điều hòa là $10\\,500$ nghìn đồng ($10\\,500\\,000$ đồng) và của một chiếc quạt là $1\\,600$ nghìn đồng ($1\\,600\\,000$ đồng).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Để phương trình $x^2 - mx + 2 = 0$ có hai nghiệm dương phân biệt $x_1;\\; x_2$ thì "
                        "$\\Delta = (-m)^2 - 4 \\cdot 1 \\cdot 2 = m^2 - 8 > 0$, tổng $x_1 + x_2 = m > 0$ và tích $x_1 x_2 = 2 > 0$ (luôn đúng). "
                        "Suy ra điều kiện là $m > 2\\sqrt{2}$.",
                        st(
                            "Vì $x_2 > 0$, nhân hai vế của đẳng thức $\\dfrac{x_1^2}{x_2} - 6x_1 + x_2 = 0$ với $x_2$ ta được: "
                            "$x_1^2 - 6x_1 x_2 + x_2^2 = 0$, hay $(x_1 + x_2)^2 - 8x_1 x_2 = 0$. "
                            "Thay $x_1 + x_2 = m$ và $x_1 x_2 = 2$ (theo định lí Viète) vào ta được: "
                            "$m^2 - 8 \\cdot 2 = 0$, suy ra $m^2 = 16$, suy ra $m = 4$ hoặc $m = -4$. "
                            "Đối chiếu điều kiện $m > 2\\sqrt{2}$ (vì $4^2 = 16 > 8$ và $4 > 0$), ta nhận $m = 4$ và loại $m = -4$.",
                            0.25,
                        ),
                        st(
                            "Với $m = 4$, ta có $x_1 + x_2 = 4$ và $x_1 x_2 = 2$. "
                            "Do đó $P = x_1^3 + x_2^3 = (x_1 + x_2)^3 - 3x_1 x_2(x_1 + x_2) = 4^3 - 3 \\cdot 2 \\cdot 4 = 64 - 24 = 40$. "
                            "Vậy $P = 40$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất làm kẹp tóc", "TH", 1.0, "THCS Dịch Vọng (2025–2026)"),
                ("III.2", "Lập hệ phương trình: giảm giá điều hòa \\& mua thêm quạt", "TH", 1.0, "THCS Ba Đình (2025–2026)"),
                ("III.3", "Định lí Viète: tìm $m$ với hai nghiệm dương rồi tính $x_1^3 + x_2^3$", "VD", 0.5, "THCS Hà Đông (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: Không kiểm tra điều kiện hai nghiệm dương phân biệt ($\\Delta > 0,\\; S > 0,\\; P > 0$) để loại $m = -4$ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một bồn nước hình trụ có chiều cao là $h = 2\\text{ m}$ và bán kính đáy là $R = 0{,}5\\text{ m}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của thành bồn và đáy bồn không đáng kể; biết $1\\text{ m}^3 = 1\\,000\\text{ lít}$)}."
                + BR
                + "a) Tính thể tích của bồn nước trên."
                + BR
                + "b) Khi bồn chứa đầy nước, lượng nước trong bồn đủ dùng cho $5$ người trong một hộ gia đình trong $2$ ngày. "
                "Hỏi trung bình mỗi ngày, mỗi người dùng bao nhiêu lít nước?"
                + BR
                + "2) Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$ ($H \\in BC$). "
                "Lấy điểm $E$ bất kì thuộc đoạn thẳng $AB$ ($E$ khác $A,\\; B$), qua $H$ kẻ đường thẳng vuông góc với $HE$ cắt cạnh $AC$ tại $F$."
                + BR
                + "a) Chứng minh $4$ điểm $A,\\; E,\\; F,\\; H$ cùng nằm trên một đường tròn."
                + BR
                + "b) Trên đoạn thẳng $AH$ lấy điểm $M$ tùy ý ($M$ khác $A,\\; H$), qua $M$ kẻ đường thẳng song song với $AC$ cắt cạnh $HC$ tại điểm $N$ ($N \\in BC$). "
                "Chứng minh $\\widehat{AEH} = \\widehat{HFC}$ và $\\triangle AME \\backsim \\triangle CNF$."
                + BR
                + "c) Chứng minh $EM \\perp NF$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.24",
                "caption": "Minh họa bồn nước hình trụ (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Thể tích của bồn nước hình trụ là: "
                            "$V = \\pi R^2 h \\approx 3{,}14 \\cdot 0{,}5^2 \\cdot 2 = 3{,}14 \\cdot 0{,}5 = 1{,}57\\text{ (m}^3\\text{)}$. "
                            "Vậy thể tích của bồn nước xấp xỉ $1{,}57\\text{ m}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Đổi $1{,}57\\text{ m}^3 = 1\\,570\\text{ lít}$.",
                            0.25,
                        ),
                        st(
                            "Trung bình mỗi ngày, mỗi người dùng lượng nước là: "
                            "$1\\,570 : (5 \\cdot 2) = 157\\text{ (lít)}$. "
                            "Vậy trung bình mỗi ngày mỗi người dùng xấp xỉ $157$ lít nước.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Gọi $I$ là trung điểm của đoạn thẳng $EF$. "
                            "Vì $\\triangle ABC$ vuông tại $A$ ($E \\in AB,\\; F \\in AC$) nên $\\widehat{EAF} = 90^\\circ$, "
                            "suy ra $\\triangle AEF$ vuông tại $A$.",
                            0.25,
                        ),
                        st(
                            "Trong $\\triangle AEF$ vuông tại $A$ có trung tuyến $AI$ ứng với cạnh huyền $EF$, "
                            "nên $IA = IE = IF = \\dfrac{EF}{2}$. Do đó $A,\\; E,\\; F$ thuộc đường tròn tâm $I$ đường kính $EF$.",
                            0.25,
                        ),
                        st(
                            "Vì $HF \\perp HE$ tại $H$ nên $\\widehat{EHF} = 90^\\circ$, suy ra $\\triangle HEF$ vuông tại $H$. "
                            "Trong $\\triangle HEF$ vuông tại $H$ có trung tuyến $HI$ ứng với cạnh huyền $EF$, "
                            "nên $IH = IE = IF = \\dfrac{EF}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra $IA = IE = IF = IH = \\dfrac{EF}{2}$, nên $4$ điểm $A,\\; E,\\; F,\\; H$ cùng nằm trên đường tròn tâm $I$ đường kính $EF$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\widehat{AEH} = \\widehat{HFC}$ (0,75đ).}",
                        st(
                            "Vì $4$ điểm $A,\\; E,\\; H,\\; F$ cùng nằm trên một đường tròn (theo câu 2a) nên tứ giác $AEHF$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\widehat{AEH} + \\widehat{AFH} = 180^\\circ$ (tổng hai góc đối của tứ giác nội tiếp).",
                            0.25,
                        ),
                        st(
                            "Mặt khác, $\\widehat{HFC} + \\widehat{AFH} = 180^\\circ$ (hai góc kề bù, do $F$ thuộc cạnh $AC$). "
                            "Suy ra $\\widehat{AEH} = \\widehat{HFC}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $\\triangle AME \\backsim \\triangle CNF$ (0,75đ).}",
                        st(
                            "Xét $\\triangle ABH$ vuông tại $H$ và $\\triangle ABC$ vuông tại $A$, ta có "
                            "$\\widehat{BAH} = 90^\\circ - \\widehat{ABC}$ và $\\widehat{ACB} = 90^\\circ - \\widehat{ABC}$, "
                            "suy ra $\\widehat{EAH} = \\widehat{FCH}$ (hay $\\widehat{EAM} = \\widehat{FCN}$). "
                            "Xét $\\triangle AEH$ và $\\triangle CFH$ có $\\widehat{EAH} = \\widehat{FCH}$ và $\\widehat{AEH} = \\widehat{CFH}$ (theo Ý 1), "
                            "suy ra $\\triangle AEH \\backsim \\triangle CFH$ (g.g), suy ra $\\dfrac{AE}{CF} = \\dfrac{AH}{CH}$ (1).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AHC$ có $MN /\\!/ AC$ ($M \\in AH,\\; N \\in HC$). Theo định lí Thalès, ta có "
                            "$\\dfrac{AM}{AH} = \\dfrac{CN}{CH}$, suy ra $\\dfrac{AM}{CN} = \\dfrac{AH}{CH}$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) suy ra $\\dfrac{AM}{CN} = \\dfrac{AE}{CF}$ (hay $\\dfrac{AM}{AE} = \\dfrac{CN}{CF}$). "
                            "Xét $\\triangle AME$ và $\\triangle CNF$ có $\\dfrac{AM}{CN} = \\dfrac{AE}{CF}$ và $\\widehat{EAM} = \\widehat{FCN}$ (chứng minh trên), "
                            "suy ra $\\triangle AME \\backsim \\triangle CNF$ (c.g.c) (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Gọi $G$ là giao điểm của đường thẳng $EM$ với đường thẳng $BC$ và $K$ là giao điểm của đường thẳng $EM$ với đường thẳng $NF$ "
                        "(xét vị trí $G$ nằm trên đoạn $NC$ như hình vẽ; các vị trí khác lập luận tương tự).",
                        st(
                            "Vì $\\triangle AME \\backsim \\triangle CNF$ (theo câu 2b) nên $\\widehat{AME} = \\widehat{CNF}$ (hai góc tương ứng). "
                            "Mặt khác, $\\widehat{AME} = \\widehat{HMG}$ (hai góc đối đỉnh), suy ra $\\widehat{HMG} = \\widehat{CNF}$ (tức $\\widehat{HMG} = \\widehat{KNG}$).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle MHG$ vuông tại $H$ (vì $AH \\perp BC$), ta có $\\widehat{HMG} + \\widehat{HGM} = 90^\\circ$. "
                            "Suy ra $\\widehat{KNG} + \\widehat{KGN} = 90^\\circ$. "
                            "Xét $\\triangle KNG$ có $\\widehat{NKG} = 180^\\circ - (\\widehat{KNG} + \\widehat{KGN}) = 180^\\circ - 90^\\circ = 90^\\circ$. "
                            "Vậy $EM \\perp NF$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích bồn nước hình trụ thực tế", "NB", 0.5, "PGD\\&ĐT Mê Linh (2024–2025)"),
                ("IV.1b", "Đổi $\\text{m}^3 \\to \\text{lít}$ và tính lượng nước trung bình", "TH", 0.5, "PGD\\&ĐT Mê Linh (2024–2025)"),
                ("IV.2a", "Chứng minh $4$ điểm $A, E, F, H$ cùng thuộc đường tròn đường kính $EF$", "TH", 1.0, "THCS Thượng Thanh (2025–2026)"),
                ("IV.2b", "Chứng minh $\\widehat{AEH} = \\widehat{HFC}$ và $\\triangle AME \\backsim \\triangle CNF$", "VD", 1.5, "THCS Thượng Thanh (2025–2026)"),
                ("IV.2c", "Chứng minh $EM \\perp NF$ từ cặp tam giác đồng dạng", "VDC", 0.5, "THCS Thượng Thanh (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý c: nếu $EM$ cắt $BC$ ngoài đoạn $NC$ (hoặc $EM /\\!/ BC$ kéo theo $NF \\perp BC$) thì chứng minh tương tự vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Ban phụ huynh một trường THCS dự định chụp ảnh kỷ yếu cho học sinh khối $9$. "
                "Một nhóm thợ chụp ảnh báo mức thu $800$ nghìn đồng/học sinh thì có $40$ học sinh đăng ký. "
                "Nhóm khảo sát thấy: cứ mỗi lần giảm $20$ nghìn đồng/học sinh thì số học sinh đăng ký tăng thêm $4$ học sinh. "
                "Hỏi nhóm chụp ảnh nên đưa ra mức thu mỗi học sinh là bao nhiêu để tổng số tiền thu được lớn nhất và tính số tiền lớn nhất đó "
                "\\textit{(biết trường có $3$ lớp $9$, mỗi lớp có khoảng $35$ đến $40$ học sinh)}."
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi $x$ là số lần giảm mức thu $20$ nghìn đồng trên mỗi học sinh ($x \\ge 0$). "
                        "Khi đó mức thu mỗi học sinh là $800 - 20x$ (nghìn đồng) và số học sinh đăng ký là $40 + 4x$ (học sinh).",
                        st(
                            "Tổng số tiền nhóm chụp ảnh thu được (tính theo nghìn đồng) là: "
                            "$T(x) = (800 - 20x)(40 + 4x) = 32\\,000 + 2\\,400x - 80x^2 = 50\\,000 - 80(x - 15)^2$.",
                            0.25,
                        ),
                        "Vì $(x - 15)^2 \\ge 0$ với mọi $x$ nên $-80(x - 15)^2 \\le 0$, suy ra $T(x) \\le 50\\,000$ (nghìn đồng).",
                        "Dấu ``$=$'' xảy ra khi $x - 15 = 0$, tức $x = 15$ (thỏa mãn $x \\ge 0$). "
                        "Khi đó số học sinh đăng ký là $40 + 4 \\cdot 15 = 100$ (học sinh), phù hợp thực tế vì tổng số học sinh $3$ lớp $9$ của trường nằm trong khoảng từ $3 \\cdot 35 = 105$ đến $3 \\cdot 40 = 120$ học sinh ($100 \\le 105$).",
                        st(
                            "Mức thu mỗi học sinh lúc này là $800 - 20 \\cdot 15 = 500$ (nghìn đồng). "
                            "Vậy nhóm chụp ảnh nên đưa ra mức thu $500$ nghìn đồng/học sinh ($500\\,000$ đồng/học sinh) để tổng số tiền thu được lớn nhất là $50\\,000$ nghìn đồng ($50\\,000\\,000$ đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu doanh thu hàm bậc hai (kỷ yếu khối 9) bằng hằng đẳng thức", "VDC", 0.5, "THCS Phúc Diễn (2025–2026)"),
            ],
            "note": "HS cần đối chiếu số học sinh đăng ký ($100$ em) không vượt quá tổng sĩ số $3$ lớp $9$ (từ $105$ đến $120$ em) và nêu rõ dấu bằng tại $x = 15$.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(7, DATA)
