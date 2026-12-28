#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 13 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_13.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-13/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Hộp hình trụ chứa vừa khít 3 quả bóng tennis (d = 6,2 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.33, line width=0.8pt]
  % Bán kính vẽ r = 0.95, 3 quả bóng xếp dọc từ y=0 đến y=5.70
  % Nền hộp trụ trong suốt nhẹ
  \fill[cyan!6] (-0.95,0) -- (-0.95,5.70) arc (180:360:0.95cm and 0.24cm)
    -- (0.95,0) arc (0:-180:0.95cm and 0.24cm);
  % 3 quả bóng tennis (tâm tại y = 0.95, 2.85, 4.75)
  \foreach \yc in {0.95, 2.85, 4.75}{
    \shade[ball color=lime!75!yellow] (0,\yc) circle (0.93cm);
    \draw[line width=0.55pt, green!45!black] (0,\yc) circle (0.93cm);
    \draw[white, line width=0.55pt] (-0.66,\yc+0.64) to[bend right=32] (-0.66,\yc-0.64);
    \draw[white, line width=0.55pt] (0.66,\yc+0.64) to[bend left=32] (0.66,\yc-0.64);
  }
  % Đáy dưới hộp trụ
  \draw[dashed, line width=0.65pt] (0.95,0) arc (0:180:0.95cm and 0.24cm);
  \draw (-0.95,0) arc (180:360:0.95cm and 0.24cm);
  % Hai đường sinh
  \draw (-0.95,0) -- (-0.95,5.70);
  \draw (0.95,0) -- (0.95,5.70);
  % Đáy trên hộp trụ
  \draw (0,5.70) ellipse (0.95cm and 0.24cm);
  % Kích thước đường kính d = 6,2 cm
  \draw[<->, >=stealth, line width=0.6pt] (-0.95,6.28) -- (0.95,6.28)
    node[midway, above, font=\scriptsize] {$d = 6{,}2\text{ cm}$};
  \draw[densely dotted, line width=0.45pt] (-0.95,5.70) -- (-0.95,6.36);
  \draw[densely dotted, line width=0.45pt] (0.95,5.70) -- (0.95,6.36);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
# Đường tròn (O; R) có hai đường kính AB, MN vuông góc; C trên tia đối tia MA
# ---------------------------------------------------------------------------
def _tao_hinh_iv2() -> str:
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    def cross(a, b):
        return a[0] * b[1] - a[1] * b[0]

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

    R = 2.5
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    M = (0.0, R)
    N = (0.0, -R)
    # C trên tia đối của tia MA: M + t*(M - A) với t = 1.05 cho hình cân đối và thoáng điểm K
    C = add(M, mul(1.05, sub(M, A)))
    H = foot(M, B, C)
    E = intersect(M, B, O, H)
    I_mc = mid(M, C)
    R_mc = dist(I_mc, M)
    # K là giao điểm thứ hai của (O) và đường tròn đường kính MC (đối xứng M qua OI_mc)
    proj = foot(M, O, I_mc)
    K = sub(mul(2.0, proj), M)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert abs(dot(sub(B, M), sub(C, M))) < 1e-9  # góc BMC = 90°
    assert abs(dot(sub(M, H), sub(B, C))) < 1e-9  # MH vuông góc BC
    assert abs(dist(K, O) - R) < 1e-9  # K thuộc (O)
    assert abs(dist(K, I_mc) - R_mc) < 1e-9  # K thuộc đường tròn ngoại tiếp tam giác MHC
    assert abs(dist(M, E) * dist(M, B) - dist(E, B) * dist(M, C)) < 1e-9  # ME.MB = EB.MC
    assert abs(cross(sub(K, C), sub(E, C))) < 1e-9  # C, K, E thẳng hàng
    assert abs(cross(sub(N, C), sub(E, C))) < 1e-9  # C, K, E, N thẳng hàng

    pts = {
        "O": (O[0], O[1], "below left"),
        "A": (A[0], A[1], "left"),
        "B": (B[0], B[1], "right"),
        "M": (M[0], M[1], "above=2pt"),
        "N": (N[0], N[1], "below"),
        "C": (C[0], C[1], "above right"),
        "H": (H[0], H[1], "right"),
        "E": (E[0], E[1], "left=3pt"),
        "K": (K[0], K[1], "below right=1pt, xshift=3pt"),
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
            f"  \\draw[dashed, line width=0.6pt, gray!75] ({I_mc[0]:.3f},{I_mc[1]:.3f}) circle ({R_mc:.3f});",
            "  " + vg(M, O, B, 0.16),
            "  " + vg(M, H, B, 0.16),
            "  " + vg(B, M, C, 0.16),
            "  " + vg(M, K, N, 0.15),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.85, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Hình minh họa Bài V: Góc hồ nuôi cá có cọc A cách bờ ngang 5 m, bờ dọc 12 m
# ---------------------------------------------------------------------------
HINH_V = r"""\begin{tikzpicture}[scale=0.45, line width=0.85pt]
  % Góc hồ vuông tại O(0,0); bờ ngang Ox, bờ dọc Oy
  % Điểm cọc A(2.7, 1.15); đường lưới qua A cắt Ox tại B(5.4, 0), Oy tại C(0, 2.3)
  \fill[teal!14] (0,0) -- (5.4,0) -- (0,2.3) -- cycle;
  % Hai bờ hồ
  \draw[->, >=stealth, line width=1.05pt] (0,0) -- (6.2,0) node[below left, font=\scriptsize] {Bờ ngang};
  \draw[->, >=stealth, line width=1.05pt] (0,0) -- (0,2.85) node[left, font=\scriptsize, align=right] {Bờ\\dọc};
  % Đoạn lưới
  \draw[line width=0.95pt] (0,2.3) -- (5.4,0);
  % Kí hiệu góc vuông tại O
  \draw[line width=0.55pt] (0.26,0) -- (0.26,0.26) -- (0,0.26);
  % Khoảng cách từ A đến hai bờ
  \draw[dashed, line width=0.65pt] (2.7,1.15) -- (2.7,0) node[midway, right, font=\scriptsize] {$5\text{ m}$};
  \draw[dashed, line width=0.65pt] (2.7,1.15) -- (0,1.15) node[midway, below, font=\scriptsize] {$12\text{ m}$};
  % Điểm A và nhãn
  \fill (2.7,1.15) circle (1.8pt) node[above right, font=\scriptsize] {$A$};
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 13
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Số lần truy cập Internet (lần/tuần)} & $[10; 20)$ & $[20; 30)$ & $[30; 40)$ & $[40; 50)$ & $[50; 60)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $10$ & $9$ & $9$ & $7$ & $5$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 13 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Thống kê số lần truy cập Internet của tất cả học sinh lớp 9A trong một tuần, kết quả được tổng hợp trong bảng tần số ghép nhóm sau:"
                + BANG_I1
                + "\n"
                "a) Lớp 9A có bao nhiêu học sinh?"
                + BR
                + "b) Tính tần số tương đối (\\%) của nhóm $[10; 20)$."
                + BR
                + "2) Một hộp chứa một số quả bóng màu cam và một số quả bóng màu trắng, biết số quả bóng màu trắng ít hơn số quả bóng màu cam là $10$ quả. "
                "Các quả bóng có cùng kích thước và khối lượng. Lấy ra ngẫu nhiên một quả bóng từ hộp. "
                "Biết xác suất của biến cố ``Lấy được quả bóng màu trắng'' là $\\dfrac{2}{5}$. "
                "Hỏi trong hộp có bao nhiêu quả bóng màu trắng?"
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Tổng số học sinh của lớp 9A là: $N = 10 + 9 + 9 + 7 + 5 = 40$ (học sinh). "
                            "Vậy lớp 9A có $40$ học sinh.",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Tần số của nhóm $[10; 20)$ là $m_1 = 10$.",
                            0.25,
                        ),
                        st(
                            "Tần số tương đối của nhóm $[10; 20)$ là: "
                            "$f_1 = \\dfrac{10}{40} \\cdot 100\\% = 25\\%$. "
                            "Vậy tần số tương đối của nhóm $[10; 20)$ là $25\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Gọi số quả bóng màu trắng trong hộp là $x$ (quả; điều kiện: $x \\in \\mathbb{N}^*$). "
                        "Khi đó số quả bóng màu cam là $x + 10$ (quả) và tổng số quả bóng trong hộp là $x + (x + 10) = 2x + 10$ (quả).",
                        st(
                            "Vì các quả bóng có cùng kích thước và khối lượng nên các kết quả có thể là đồng khả năng. "
                            "Xác suất của biến cố ``Lấy được quả bóng màu trắng'' là $\\dfrac{x}{2x + 10}$. "
                            "Theo đề bài ta có phương trình: $\\dfrac{x}{2x + 10} = \\dfrac{2}{5}$.",
                            0.25,
                        ),
                        "Suy ra $5x = 2(2x + 10)$, suy ra $5x = 4x + 20$, suy ra $x = 20$ (thỏa mãn điều kiện $x \\in \\mathbb{N}^*$).",
                        st(
                            "Vậy trong hộp có $20$ quả bóng màu trắng.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tính cỡ mẫu (tổng số học sinh) từ bảng tần số ghép nhóm", "NB", 0.5, "Liên trường THCS Hà Nội (2025–2026)"),
                ("I.1b", "Tính tần số tương đối của nhóm $[10; 20)$", "NB", 0.5, "Liên trường THCS Hà Nội (2025–2026)"),
                ("I.2", "Bài toán ngược xác suất cổ điển: tìm số bóng trắng", "TH", 0.5, "THCS Lê Lợi (2025–2026)"),
            ],
            "note": "Câu I.2: HS đặt số bóng cam là $x$ ($x > 10$, $x \\in \\mathbb{N}^*$) rồi tìm ra số bóng trắng bằng $20$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{7}{\\sqrt{x} + 8}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 3} + \\dfrac{2\\sqrt{x} - 24}{x - 9}$ "
                "với $x \\ge 0,\\; x \\neq 9$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 25$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 8}{\\sqrt{x} + 3}$."
                + BR
                + "3) Xét biểu thức $P = A \\cdot B$. Tìm giá trị lớn nhất của biểu thức $P$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 25$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 9$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{7}{\\sqrt{25} + 8} = \\dfrac{7}{5 + 8} = \\dfrac{7}{13}$. "
                            "Vậy khi $x = 25$ thì $A = \\dfrac{7}{13}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 9$, ta có: "
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 3} + \\dfrac{2\\sqrt{x} - 24}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} + 3) + 2\\sqrt{x} - 24}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)} "
                            "= \\dfrac{x + 5\\sqrt{x} - 24}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} - 3)(\\sqrt{x} + 8)}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)} "
                            "= \\dfrac{\\sqrt{x} + 8}{\\sqrt{x} + 3}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 9$, ta có: "
                        "$P = A \\cdot B = \\dfrac{7}{\\sqrt{x} + 8} \\cdot \\dfrac{\\sqrt{x} + 8}{\\sqrt{x} + 3} = \\dfrac{7}{\\sqrt{x} + 3}$.",
                        st(
                            "Vì $x \\ge 0$ nên $\\sqrt{x} \\ge 0$, suy ra $\\sqrt{x} + 3 \\ge 3 > 0$. "
                            "Do đó $P = \\dfrac{7}{\\sqrt{x} + 3} \\le \\dfrac{7}{3}$.",
                            0.25,
                        ),
                        st(
                            "Dấu ``$=$'' xảy ra khi $\\sqrt{x} = 0$, tức $x = 0$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 9$). "
                            "Vậy giá trị lớn nhất của biểu thức $P$ là $\\dfrac{7}{3}$, đạt được khi $x = 0$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 25$", "NB", 0.25, "PGD\\&ĐT Đống Đa (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "PGD\\&ĐT Đống Đa (2024–2025)"),
                ("II.3", "Tìm giá trị lớn nhất của biểu thức $P = A \\cdot B$", "VD", 0.5, "PGD\\&ĐT Đống Đa (2024–2025)"),
            ],
            "note": "Câu II.3: HS không chỉ ra dấu bằng xảy ra khi $x = 0$ (và đối chiếu ĐKXĐ) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một xí nghiệp theo kế hoạch phải sản xuất $75$ sản phẩm trong một số ngày dự kiến (số sản phẩm làm trong mỗi ngày theo kế hoạch là như nhau). "
                "Nhưng khi thực hiện, do cải tiến kĩ thuật nên mỗi ngày xí nghiệp làm vượt mức $5$ sản phẩm; "
                "vì vậy không những họ đã làm được $80$ sản phẩm mà còn hoàn thành trước kế hoạch $1$ ngày. "
                "Hỏi theo kế hoạch, mỗi ngày xí nghiệp sản xuất bao nhiêu sản phẩm?"
                + BR
                + "2) Một cửa hàng văn phòng phẩm bán vở với giá $10\\,000$ đồng/quyển. "
                "Nếu khách hàng mua từ quyển thứ $11$ trở đi thì mỗi quyển từ quyển thứ $11$ trở đi được giảm giá $20\\%$ so với giá ban đầu. "
                "Bạn Nam có $320\\,000$ đồng. Hỏi bạn Nam có thể mua tối đa bao nhiêu quyển vở?"
                + BR
                + "3) Cho phương trình $x^2 - (2m - 1)x - m = 0$ có hai nghiệm $x_1;\\; x_2$ thỏa mãn "
                "$\\dfrac{1}{x_1} + \\dfrac{1}{x_2} = x_1 x_2$. "
                "Tính giá trị của biểu thức $A = \\dfrac{x_2}{x_1} + \\dfrac{x_1}{x_2}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số sản phẩm mỗi ngày xí nghiệp sản xuất theo kế hoạch là $x$ (sản phẩm; điều kiện: $x \\in \\mathbb{N}^*$). "
                            "Thời gian dự kiến để sản xuất $75$ sản phẩm là $\\dfrac{75}{x}$ (ngày).",
                            0.25,
                        ),
                        st(
                            "Thực tế mỗi ngày xí nghiệp sản xuất được $x + 5$ (sản phẩm). "
                            "Thời gian thực tế để sản xuất $80$ sản phẩm là $\\dfrac{80}{x + 5}$ (ngày).",
                            0.25,
                        ),
                        st(
                            "Vì xí nghiệp hoàn thành trước kế hoạch $1$ ngày nên ta có phương trình: "
                            "$\\dfrac{75}{x} - \\dfrac{80}{x + 5} = 1$.",
                            0.25,
                        ),
                        "Quy đồng và khử mẫu (với $x > 0$): $75(x + 5) - 80x = x(x + 5)$, suy ra $75x + 375 - 80x = x^2 + 5x$, "
                        "suy ra $x^2 + 10x - 375 = 0$.",
                        "Tính $\\Delta' = 5^2 - 1 \\cdot (-375) = 25 + 375 = 400 > 0$, suy ra $\\sqrt{\\Delta'} = 20$. "
                        "Phương trình có hai nghiệm: $x_1 = -5 + 20 = 15$ (thỏa mãn điều kiện) và $x_2 = -5 - 20 = -25$ (loại).",
                        st(
                            "Vậy theo kế hoạch, mỗi ngày xí nghiệp sản xuất $15$ sản phẩm.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        "Số tiền mua $10$ quyển vở đầu tiên là: $10 \\cdot 10\\,000 = 100\\,000$ (đồng). "
                        "Vì $100\\,000 < 320\\,000$ nên bạn Nam có thể mua nhiều hơn $10$ quyển vở.",
                        st(
                            "Gọi số quyển vở bạn Nam mua là $x$ (quyển; điều kiện: $x \\in \\mathbb{N}^*,\\; x > 10$).",
                            0.25,
                        ),
                        st(
                            "Giá tiền mỗi quyển vở từ quyển thứ $11$ trở đi sau khi giảm $20\\%$ là: "
                            "$10\\,000 \\cdot (100\\% - 20\\%) = 8\\,000$ (đồng/quyển). "
                            "Số tiền mua $x - 10$ quyển vở từ quyển thứ $11$ trở đi là $8\\,000(x - 10)$ (đồng).",
                            0.25,
                        ),
                        st(
                            "Vì bạn Nam chỉ có $320\\,000$ đồng nên ta có bất phương trình: "
                            "$100\\,000 + 8\\,000(x - 10) \\le 320\\,000$.",
                            0.25,
                        ),
                        "Suy ra $8\\,000(x - 10) \\le 220\\,000$, suy ra $x - 10 \\le 27{,}5$, suy ra $x \\le 37{,}5$.",
                        st(
                            "Vì $x \\in \\mathbb{N}^*$ nên giá trị lớn nhất của $x$ là $37$. "
                            "Vậy bạn Nam có thể mua tối đa $37$ quyển vở.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - (2m - 1)x - m = 0$ có $\\Delta = (2m - 1)^2 - 4 \\cdot 1 \\cdot (-m) = 4m^2 - 4m + 1 + 4m = 4m^2 + 1 > 0$ với mọi $m \\in \\mathbb{R}$. "
                        "Do đó phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$ với mọi $m$.",
                        "Theo định lí Viète, ta có $x_1 + x_2 = 2m - 1$ và $x_1 x_2 = -m$. "
                        "Để $\\dfrac{1}{x_1}$ và $\\dfrac{1}{x_2}$ có nghĩa thì $x_1 \\neq 0$ và $x_2 \\neq 0$, suy ra $x_1 x_2 \\neq 0$, suy ra $m \\neq 0$.",
                        st(
                            "Từ giả thiết $\\dfrac{1}{x_1} + \\dfrac{1}{x_2} = x_1 x_2$, quy đồng vế trái ta được $\\dfrac{x_1 + x_2}{x_1 x_2} = x_1 x_2$, "
                            "suy ra $\\dfrac{2m - 1}{-m} = -m$, suy ra $2m - 1 = m^2$, suy ra $m^2 - 2m + 1 = 0$, suy ra $(m - 1)^2 = 0$, suy ra $m = 1$ (thỏa mãn $m \\neq 0$).",
                            0.25,
                        ),
                        st(
                            "Với $m = 1$, ta có $x_1 + x_2 = 1$ và $x_1 x_2 = -1$. "
                            "Khi đó $A = \\dfrac{x_2}{x_1} + \\dfrac{x_1}{x_2} = \\dfrac{x_1^2 + x_2^2}{x_1 x_2} = \\dfrac{(x_1 + x_2)^2 - 2x_1 x_2}{x_1 x_2} = \\dfrac{1^2 - 2 \\cdot (-1)}{-1} = \\dfrac{3}{-1} = -3$. "
                            "Vậy $A = -3$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất có thay đổi tổng sản phẩm", "TH", 1.0, "THCS Phương Trung (2024–2025)"),
                ("III.2", "Lập bất phương trình bậc nhất: mua vở giảm giá theo bậc", "TH", 1.0, "THCS Mai Dịch (2025–2026)"),
                ("III.3", "Định lí Viète: tìm $m$ từ điều kiện nghiệm rồi tính biểu thức đối xứng", "VD", 0.5, "THCS Thượng Thanh (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: Thiếu kiểm tra $\\Delta > 0$ hoặc điều kiện $m \\neq 0$ trừ 0,25đ (hoặc nhắc khi tổng kết).",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một hộp đựng bóng tennis có dạng hình trụ. Biết rằng hộp chứa vừa khít ba quả bóng tennis (dạng hình cầu) được xếp theo chiều dọc; "
                "các quả bóng tennis có kích thước như nhau và đường kính là $6{,}2\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của vỏ hộp không đáng kể và kết quả làm tròn đến chữ số thập phân thứ nhất)}."
                + BR
                + "a) Tính thể tích phần không gian bên trong hộp đựng bóng tennis."
                + BR
                + "b) Tính thể tích phần không gian còn trống bên trong hộp đựng bóng tennis."
                + BR
                + "2) Cho đường tròn $(O)$ có hai đường kính $AB$ và $MN$ vuông góc với nhau. "
                "Trên tia đối của tia $MA$ lấy điểm $C$ khác điểm $M$. Kẻ $MH$ vuông góc với $BC$ ($H \\in BC$)."
                + BR
                + "a) Chứng minh bốn điểm $B,\\; O,\\; M,\\; H$ cùng thuộc một đường tròn."
                + BR
                + "b) Đoạn thẳng $MB$ cắt $OH$ tại $E$. Chứng minh $HO$ là tia phân giác của $\\widehat{MHB}$ và $ME \\cdot MB = EB \\cdot MC$."
                + BR
                + "c) Gọi giao điểm của đường tròn $(O)$ với đường tròn ngoại tiếp $\\triangle MHC$ là $K$ ($K$ khác $M$). "
                "Chứng minh ba điểm $C,\\; K,\\; E$ thẳng hàng."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.105",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Vì hộp hình trụ chứa vừa khít ba quả bóng hình cầu xếp theo chiều dọc nên bán kính đáy của hộp bằng bán kính mỗi quả bóng: "
                        "$R = \\dfrac{6{,}2}{2} = 3{,}1\\text{ (cm)}$, và chiều cao của hộp là $h = 3 \\cdot 6{,}2 = 18{,}6\\text{ (cm)}$.",
                        st(
                            "Thể tích phần không gian bên trong hộp đựng bóng tennis là: "
                            "$V_{\\text{hộp}} = \\pi R^2 h = \\pi \\cdot 3{,}1^2 \\cdot 18{,}6 = 178{,}746\\pi \\approx 178{,}746 \\cdot 3{,}14 = 561{,}26244 \\approx 561{,}3\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích phần không gian bên trong hộp xấp xỉ $561{,}3\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Tổng thể tích của ba quả bóng tennis là: "
                            "$V_{\\text{bóng}} = 3 \\cdot \\dfrac{4}{3}\\pi R^3 = 4\\pi R^3 = 4\\pi \\cdot 3{,}1^3 = 119{,}164\\pi\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Thể tích phần không gian còn trống bên trong hộp đựng bóng tennis là: "
                            "$V_{\\text{trống}} = V_{\\text{hộp}} - V_{\\text{bóng}} = 178{,}746\\pi - 119{,}164\\pi = 59{,}582\\pi \\approx 59{,}582 \\cdot 3{,}14 = 187{,}08748 \\approx 187{,}1\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích phần không gian còn trống bên trong hộp xấp xỉ $187{,}1\\text{ cm}^3$.",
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
                            "Xét $\\triangle MOB$ vuông tại $O$, gọi $I$ là trung điểm của cạnh huyền $MB$ thì $IM = IB = IO = \\dfrac{MB}{2}$, "
                            "suy ra điểm $O$ thuộc đường tròn đường kính $MB$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle MHB$ vuông tại $H$ có $I$ là trung điểm của cạnh huyền $MB$ nên $IM = IB = IH = \\dfrac{MB}{2}$, "
                            "suy ra điểm $H$ thuộc đường tròn đường kính $MB$.",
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
                            "Xét $\\triangle OMB$ có $OM = OB$ (cùng bằng bán kính của $(O)$) và $\\widehat{MOB} = 90^\\circ$, "
                            "suy ra $\\triangle OMB$ vuông cân tại $O$, nên $\\widehat{OMB} = \\widehat{OBM} = 45^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Vì tứ giác $BOMH$ nội tiếp đường tròn đường kính $MB$ (câu 2a) nên: "
                            "$\\widehat{MHO} = \\widehat{MBO} = 45^\\circ$ (hai góc nội tiếp cùng chắn cung $MO$) và "
                            "$\\widehat{BHO} = \\widehat{BMO} = 45^\\circ$ (hai góc nội tiếp cùng chắn cung $BO$).",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\widehat{MHO} = \\widehat{BHO} = 45^\\circ$. Mà tia $HO$ nằm giữa hai tia $HM$ và $HB$ (do $E$ thuộc đoạn $MB$ và $O, H$ nằm ở hai phía của $MB$), "
                            "nên $HO$ là tia phân giác của $\\widehat{MHB}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $ME \\cdot MB = EB \\cdot MC$ (0,75đ).}",
                        st(
                            "Xét $\\triangle MHB$ có $HE$ là tia phân giác trong của $\\widehat{MHB}$ (vì $E \\in OH$ và $E \\in MB$). "
                            "Theo tính chất đường phân giác của tam giác, ta có: $\\dfrac{ME}{EB} = \\dfrac{HM}{HB}$ (1).",
                            0.25,
                        ),
                        st(
                            "Vì $AB$ là đường kính của $(O)$ nên $\\widehat{AMB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Vì $C$ thuộc tia đối của tia $MA$ nên $\\widehat{BMC} = 180^\\circ - \\widehat{AMB} = 90^\\circ$. "
                            "Xét $\\triangle MHB$ và $\\triangle CMB$ có: $\\widehat{MHB} = \\widehat{CMB} = 90^\\circ$ và $\\widehat{MBC}$ chung, "
                            "suy ra $\\triangle MHB \\backsim \\triangle CMB$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\dfrac{HM}{MC} = \\dfrac{HB}{MB}$ (tỉ số các cạnh tương ứng), hay $\\dfrac{HM}{HB} = \\dfrac{MC}{MB}$ (2). "
                            "Từ (1) và (2) suy ra $\\dfrac{ME}{EB} = \\dfrac{MC}{MB}$, do đó $ME \\cdot MB = EB \\cdot MC$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        st(
                            "Xét $\\triangle MHC$ vuông tại $H$ nên đường tròn ngoại tiếp $\\triangle MHC$ có đường kính là $MC$. "
                            "Vì $K$ thuộc đường tròn đường kính $MC$ ($K \\neq M$) nên $\\widehat{MKC} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Mặt khác, $K$ thuộc đường tròn $(O)$ đường kính $MN$ ($K \\neq M$) nên $\\widehat{MKN} = 90^\\circ$. "
                            "Suy ra $KC$ và $KN$ cùng vuông góc với $MK$ tại $K$, do đó ba điểm $C,\\; K,\\; N$ thẳng hàng (3).",
                            0.25,
                        ),
                        "Vì $AB \\perp MN$ tại trung điểm $O$ của $MN$ nên $BO$ là đường trung trực của $MN$, suy ra $BN = BM$. "
                        "Lại có $\\widehat{MBN} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn đường kính $MN$), nên $BN \\perp MB$. "
                        "Mà $MC \\perp MB$ (do $\\widehat{BMC} = 90^\\circ$), suy ra $BN /\\!/ MC$.",
                        st(
                            "Gọi $E'$ là giao điểm của $CN$ và $MB$ (vì $C$ thuộc tia đối tia $MA$ nên $C$ và $N$ nằm khác phía đối với đường thẳng $MB$, suy ra $E'$ thuộc đoạn thẳng $MB$). "
                            "Vì $BN /\\!/ MC$ nên theo định lí Thales (hoặc $\\triangle E'MC \\backsim \\triangle E'BN$), ta có $\\dfrac{E'M}{E'B} = \\dfrac{MC}{BN} = \\dfrac{MC}{MB}$ (do $BN = MB$). "
                            "Kết hợp với $\\dfrac{EM}{EB} = \\dfrac{MC}{MB}$ (theo câu 2b), suy ra $\\dfrac{E'M}{E'B} = \\dfrac{EM}{EB}$. "
                            "Vì $E$ và $E'$ cùng thuộc đoạn thẳng $MB$ nên $E \\equiv E'$, suy ra ba điểm $C,\\; E,\\; N$ thẳng hàng. "
                            "Kết hợp với (3), suy ra ba điểm $C,\\; K,\\; E$ thẳng hàng (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích hình trụ ngoại tiếp 3 quả bóng tennis", "NB", 0.5, "Phường Giảng Võ (2025–2026)"),
                ("IV.1b", "Thể tích phần không gian còn trống ($V_{\\text{trụ}} - 3V_{\\text{cầu}}$)", "TH", 0.5, "Phường Giảng Võ (2025–2026)"),
                ("IV.2a", "Chứng minh bốn điểm $B,\\; O,\\; M,\\; H$ cùng thuộc một đường tròn", "TH", 1.0, "Phường Hà Đông L2 (2026–2027)"),
                ("IV.2b", "Chứng minh $HO$ là phân giác $\\widehat{MHB}$ và $ME \\cdot MB = EB \\cdot MC$", "VD", 1.5, "Phường Hà Đông L2 (2026–2027)"),
                ("IV.2c", "Chứng minh ba điểm $C,\\; K,\\; E$ thẳng hàng (qua $N$ và Thales)", "VDC", 0.5, "Phường Hà Đông L2 (2026–2027)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Câu IV.1b: HS dùng kết quả làm tròn ở câu a để trừ $3V_{\\text{cầu}}$ vẫn ra $187{,}1\\text{ cm}^3$, cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Người ta giăng lưới để nuôi riêng một loại cá trên một góc hồ có hai bờ vuông góc với nhau. "
                "Biết rằng lưới được giăng theo một đường thẳng từ một vị trí trên bờ ngang đến một vị trí trên bờ dọc và phải đi qua một cái cọc đã cắm sẵn ở vị trí $A$. "
                "Hỏi diện tích nhỏ nhất có thể giăng khu nuôi cá riêng là bao nhiêu, biết rằng khoảng cách từ cọc $A$ đến bờ ngang là $5\\text{ m}$ và khoảng cách từ cọc $A$ đến bờ dọc là $12\\text{ m}$ (như hình vẽ)."
            ),
            "figure": {
                "tikz": HINH_V,
                "width": "0.23",
            },
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi $O$ là đỉnh góc vuông của góc hồ; đường thẳng giăng lưới qua $A$ cắt bờ ngang tại $B$ và bờ dọc tại $C$. "
                        "Kẻ $AH$ vuông góc với bờ ngang ($H \\in OB$) và $AK$ vuông góc với bờ dọc ($K \\in OC$). "
                        "Theo đề bài ta có $AH = 5\\text{ m}$, $AK = 12\\text{ m}$; tứ giác $OHAK$ có ba góc vuông nên là hình chữ nhật, suy ra $OH = AK = 12\\text{ m}$ và $OK = AH = 5\\text{ m}$.",
                        st(
                            "Đặt $HB = a$ ($\\text{m}$, $a > 0$) và $KC = b$ ($\\text{m}$, $b > 0$). "
                            "Vì $AK /\\!/ OB$ (cùng vuông góc với $OC$) nên $\\widehat{CAK} = \\widehat{ABH}$ (đồng vị). "
                            "Xét $\\triangle CKA$ và $\\triangle AHB$ có $\\widehat{CKA} = \\widehat{AHB} = 90^\\circ$ và $\\widehat{CAK} = \\widehat{ABH}$, "
                            "suy ra $\\triangle CKA \\backsim \\triangle AHB$ (g.g), suy ra $\\dfrac{CK}{AH} = \\dfrac{AK}{HB}$, hay $\\dfrac{b}{5} = \\dfrac{12}{a}$, suy ra $ab = 60$.",
                            0.25,
                        ),
                        "Diện tích khu nuôi cá là diện tích $\\triangle OBC$ vuông tại $O$: "
                        "$S = \\dfrac{1}{2} OB \\cdot OC = \\dfrac{1}{2}(a + 12)(b + 5) = \\dfrac{1}{2}(ab + 5a + 12b + 60) = \\dfrac{1}{2}(60 + 5a + 12b + 60) = 60 + \\dfrac{1}{2}(5a + 12b)$.",
                        "Với mọi $a > 0,\\; b > 0$, ta luôn có $(\\sqrt{5a} - \\sqrt{12b})^2 \\ge 0$, suy ra $5a + 12b \\ge 2\\sqrt{5a \\cdot 12b} = 2\\sqrt{60ab} = 2\\sqrt{60 \\cdot 60} = 120$. "
                        "Do đó $S \\ge 60 + \\dfrac{1}{2} \\cdot 120 = 120\\text{ (m}^2\\text{)}$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $\\sqrt{5a} = \\sqrt{12b}$ (tức $5a = 12b$) và $ab = 60$. "
                            "Thay $a = \\dfrac{12}{5}b$ vào $ab = 60$ được $\\dfrac{12}{5}b^2 = 60$, suy ra $b^2 = 25$, suy ra $b = 5$ (vì $b > 0$) và $a = 12$ (thỏa mãn điều kiện; khi đó $OB = 24\\text{ m},\\; OC = 10\\text{ m}$). "
                            "Vậy diện tích nhỏ nhất có thể giăng khu nuôi cá riêng là $120\\text{ m}^2$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu diện tích tam giác vuông qua điểm cố định (đồng dạng \\& BĐT)", "VDC", 0.5, "THCS Thọ Lộc (2025–2026)"),
            ],
            "note": "HS đặt $OB = x > 12,\\; OC = y > 5$, lập $\\dfrac{12}{x} + \\dfrac{5}{y} = 1$ rồi đánh giá $xy \\ge 240$ vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(13, DATA)
