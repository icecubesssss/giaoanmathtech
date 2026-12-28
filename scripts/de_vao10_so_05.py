#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 05 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_05.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-05/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài I.2: Đĩa tròn chia 20 hình quạt bằng nhau (ghi số 1..20)
# ---------------------------------------------------------------------------
def _tao_hinh_i2() -> str:
    R = 2.05
    lines = [
        r"\begin{tikzpicture}[scale=0.56, line width=0.6pt]",
    ]
    for i in range(20):
        # Đánh số 1..20 theo chiều kim đồng hồ từ đỉnh trên
        a1 = 90 - i * 18
        a2 = 90 - (i + 1) * 18
        am = (a1 + a2) / 2.0
        fill_col = "cyan!16" if i % 2 == 0 else "red!16"
        lines.append(
            f"  \\fill[{fill_col}] (0,0) -- ({a1}:{R}) arc ({a1}:{a2}:{R}) -- cycle;"
        )
        lines.append(f"  \\draw (0,0) -- ({a1}:{R});")
        lines.append(
            f"  \\node[font=\\tiny] at ({am:.1f}:1.68) {{{i + 1}}};"
        )
    lines.extend(
        [
            f"  \\draw[line width=0.85pt] (0,0) circle ({R});",
            r"  \draw[->, >=stealth, line width=1.2pt, orange!85!black] (0,-0.32) -- (0,1.18);",
            r"  \fill[yellow!85!orange, draw=black, line width=0.55pt] (0,0) circle (0.14);",
            r"\end{tikzpicture}",
        ]
    )
    return "\n".join(lines)


HINH_I2 = _tao_hinh_i2()


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Cốc thủy tinh hình trụ trước & sau khi thả 6 viên bi
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.49, line width=0.72pt]
  \begin{scope}[xshift=0cm]
    \fill[cyan!18] (-1.05,0) -- (-1.05,1.65) arc (180:360:1.05cm and 0.28cm) -- (1.05,0) arc (0:-180:1.05cm and 0.28cm);
    \fill[cyan!28] (0,1.65) ellipse (1.05cm and 0.28cm);
    \draw[dashed, line width=0.65pt] (1.05,0) arc (0:180:1.05cm and 0.28cm);
    \draw (-1.05,0) arc (180:360:1.05cm and 0.28cm);
    \draw[cyan!55!black, dashed, line width=0.6pt] (1.05,1.65) arc (0:180:1.05cm and 0.28cm);
    \draw[cyan!55!black, line width=0.75pt] (-1.05,1.65) arc (180:360:1.05cm and 0.28cm);
    \draw (-1.05,0) -- (-1.05,2.95);
    \draw (1.05,0) -- (1.05,2.95);
    \draw (0,2.95) ellipse (1.05cm and 0.28cm);
    \draw[dashed, line width=0.65pt] (0,2.95) -- (1.05,2.95);
    \fill (0,2.95) circle (1.2pt);
    \draw[<->, >=stealth, line width=0.65pt] (0,3.45) -- (1.05,3.45)
      node[midway, above, font=\scriptsize] {$R = 3\text{ cm}$};
    \draw[densely dotted, line width=0.5pt] (0,2.95) -- (0,3.52);
    \draw[densely dotted, line width=0.5pt] (1.05,2.95) -- (1.05,3.52);
    \draw[<->, >=stealth, line width=0.65pt] (1.38,0) -- (1.38,1.65)
      node[midway, right, font=\scriptsize] {$5\text{ cm}$};
    \draw[densely dotted, line width=0.5pt] (1.05,0) -- (1.45,0);
    \draw[densely dotted, line width=0.5pt] (1.05,1.65) -- (1.45,1.65);
    \node[font=\footnotesize] at (0,-0.75) {Hình 1};
  \end{scope}
  \begin{scope}[xshift=4.2cm]
    \fill[cyan!18] (-1.05,0) -- (-1.05,2.10) arc (180:360:1.05cm and 0.28cm) -- (1.05,0) arc (0:-180:1.05cm and 0.28cm);
    \fill[cyan!28] (0,2.10) ellipse (1.05cm and 0.28cm);
    \foreach \bx/\by in {-0.58/0.24, 0.00/0.18, 0.58/0.24, -0.34/0.68, 0.34/0.68, 0.00/1.10} {
      \shade[ball color=blue!30!gray] (\bx,\by) circle (0.28cm);
    }
    \draw[dashed, line width=0.65pt] (1.05,0) arc (0:180:1.05cm and 0.28cm);
    \draw (-1.05,0) arc (180:360:1.05cm and 0.28cm);
    \draw[cyan!55!black, dashed, line width=0.6pt] (1.05,2.10) arc (0:180:1.05cm and 0.28cm);
    \draw[cyan!55!black, line width=0.75pt] (-1.05,2.10) arc (180:360:1.05cm and 0.28cm);
    \draw (-1.05,0) -- (-1.05,2.95);
    \draw (1.05,0) -- (1.05,2.95);
    \draw (0,2.95) ellipse (1.05cm and 0.28cm);
    \draw[<->, >=stealth, line width=0.65pt] (1.38,0) -- (1.38,2.10)
      node[midway, right, font=\scriptsize] {$?\text{ cm}$};
    \draw[densely dotted, line width=0.5pt] (1.05,0) -- (1.45,0);
    \draw[densely dotted, line width=0.5pt] (1.05,2.10) -- (1.45,2.10);
    \node[font=\footnotesize] at (0,-0.75) {Hình 2};
  \end{scope}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (A=125°, B=210°, C=330°)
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

    def angle(a, v, c):
        u, w = sub(a, v), sub(c, v)
        return math.degrees(math.acos(max(-1.0, min(1.0, dot(u, w) / (math.hypot(*u) * math.hypot(*w))))))

    R = 3.2
    pt = lambda deg: (R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg)))
    O = (0.0, 0.0)
    A = pt(112)
    B = pt(210)
    C = pt(330)
    D = foot(A, B, C)
    E = foot(B, A, C)
    H = intersect(A, D, B, E)
    K = mid(A, H)
    bk = sub(K, B)
    N = intersect(K, add(K, (-bk[1], bk[0])), A, C)
    M = (-B[0], -B[1])

    # Tự kiểm chứng 100% tính chất hình học trước khi sinh TikZ
    assert dist(A, B) < dist(A, C)
    assert abs(angle(E, C, B) - angle(K, N, B)) < 1e-9
    assert abs(dist(B, K) / dist(B, N) - dist(B, E) / dist(B, C)) < 1e-9
    assert abs(dist(A, B) * dist(M, N) - dist(A, K) * dist(M, B)) < 1e-9

    pts = {
        "O": (O[0], O[1], "above left=3pt"),
        "A": (A[0], A[1], "above"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "D": (D[0], D[1], "below"),
        "E": (E[0], E[1], "above right"),
        "H": (H[0], H[1], "above left=3pt"),
        "K": (K[0], K[1], "above right=2pt"),
        "N": (N[0], N[1], "right"),
        "M": (M[0], M[1], "above right"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "D"),
        ("B", "E"),
        ("B", "K"),
        ("K", "N"),
        ("B", "N"),
        ("B", "M"),
        ("M", "N"),
    ]
    dashed = [
        ("K", "E"),
        ("M", "C"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(A, D, C, 0.16),
            "  " + vg(B, E, C, 0.16),
            "  " + vg(B, K, N, 0.16),
            "  " + vg(B, C, M, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.90, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 05
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Điểm} & Dưới $5$ & Từ $5$ đến dưới $7$ & Từ $7$ đến dưới $8$ & Từ $8$ trở lên \\\\ \\hline\n"
    "\\textbf{Số học sinh} & $1$ & $6$ & $12$ & $21$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 05 (Chặng 1 — Chuẩn khuôn Sở) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Thống kê điểm kiểm tra giữa học kì 2 môn Toán của $40$ học sinh lớp 9A được cho trong bảng sau:"
                + BANG_I1
                + "\n"
                "a) Có bao nhiêu học sinh đạt từ điểm $5$ trở lên?"
                + BR
                + "b) Số học sinh đạt từ điểm $8$ trở lên chiếm bao nhiêu phần trăm so với tổng số học sinh của lớp?"
                + "\n\n"
                + "\\noindent\\begin{minipage}[c]{0.75\\linewidth}\n"
                + "2) Hình vẽ bên mô tả một chiếc đĩa tròn cân đối bằng bìa cứng được chia thành $20$ hình quạt có diện tích bằng nhau "
                + "và ghi các số $1;\\; 2;\\; 3;\\; \\ldots;\\; 20$. Chiếc kim được gắn cố định vào trục quay ở tâm của đĩa. "
                + "Xét phép thử ``Quay đĩa tròn một lần'' (giả sử khi dừng lại, chiếc kim luôn chỉ vào đúng một hình quạt, không chỉ vào vạch chia) "
                + "và biến cố $M$: ``Chiếc kim chỉ vào hình quạt ghi số chia cho $5$ dư $1$''. Tính xác suất của biến cố $M$."
                + "\n\\end{minipage}\\hfill\\begin{minipage}[c]{0.23\\linewidth}\\centering\n"
                + HINH_I2
                + "\n\\end{minipage}"
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Số học sinh đạt từ điểm $5$ trở lên là: $6 + 12 + 21 = 39$ (học sinh) "
                            "(hoặc $40 - 1 = 39$ học sinh).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số học sinh đạt từ điểm $8$ trở lên là $21$ học sinh.",
                            0.25,
                        ),
                        st(
                            "Tỉ lệ phần trăm số học sinh đạt từ điểm $8$ trở lên so với tổng số học sinh của lớp là: "
                            "$\\dfrac{21}{40} \\cdot 100\\% = 52{,}5\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Không gian mẫu của phép thử gồm $20$ kết quả đồng khả năng: $\\Omega = \\{1;\\; 2;\\; 3;\\; \\ldots;\\; 20\\}$, nên $n(\\Omega) = 20$.",
                        st(
                            "Các kết quả thuận lợi cho biến cố $M$ (số chia cho $5$ dư $1$) là: $1;\\; 6;\\; 11;\\; 16$, nên $n(M) = 4$.",
                            0.25,
                        ),
                        st(
                            "Xác suất của biến cố $M$ là: $P(M) = \\dfrac{n(M)}{n(\\Omega)} = \\dfrac{4}{20} = \\dfrac{1}{5}$. "
                            "Vậy xác suất của biến cố $M$ là $\\dfrac{1}{5}$ (hay $0{,}2$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc bảng tần số ghép nhóm dạng lời, đếm số HS từ điểm $5$", "NB", 0.5, "Cụm CM Số 14 (2025–2026)"),
                ("I.1b", "Tính tần số tương đối (\\%) nhóm từ điểm $8$ trở lên", "NB", 0.5, "Cụm CM Số 14 (2025–2026)"),
                ("I.2", "Tính xác suất vòng quay $20$ phần (số chia $5$ dư $1$)", "NB", 0.5, "UBND Xã Ngọc Hồi (2025–2026)"),
            ],
            "note": "Câu I.2: HS thường bỏ sót số $1$ khi liệt kê các số chia $5$ dư $1$; nếu chỉ liệt kê $6;\\; 11;\\; 16$ thì không cho điểm kết luận.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x}}{2\\sqrt{x} + 2}$ và "
                "$B = \\dfrac{x}{x - 4} + \\dfrac{1}{\\sqrt{x} + 2} - \\dfrac{2}{2 - \\sqrt{x}}$ "
                "với $x \\ge 0,\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 9$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2}$."
                + BR
                + "3) Xét biểu thức $M = A \\cdot B$. Tìm tất cả các giá trị nguyên của $x$ để $M$ đạt giá trị nguyên."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 9$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{9}}{2\\sqrt{9} + 2} = \\dfrac{3}{2 \\cdot 3 + 2} = \\dfrac{3}{8}$. "
                            "Vậy khi $x = 9$ thì $A = \\dfrac{3}{8}$.",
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
                            "$B = \\dfrac{x}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} + \\dfrac{1}{\\sqrt{x} + 2} + \\dfrac{2}{\\sqrt{x} - 2}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{x + (\\sqrt{x} - 2) + 2(\\sqrt{x} + 2)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{x + 3\\sqrt{x} + 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} + 1)(\\sqrt{x} + 2)}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 4$, ta có: "
                        "$M = A \\cdot B = \\dfrac{\\sqrt{x}}{2(\\sqrt{x} + 1)} \\cdot \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 2} = \\dfrac{\\sqrt{x}}{2(\\sqrt{x} - 2)}$.",
                        st(
                            "Suy ra $2M = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 2} = 1 + \\dfrac{2}{\\sqrt{x} - 2}$, "
                            "do đó $\\dfrac{2}{\\sqrt{x} - 2} = 2M - 1$. "
                            "Để $M \\in \\mathbb{Z}$ thì $2M - 1$ là số nguyên lẻ (khác $0$), suy ra $\\sqrt{x} - 2 = \\dfrac{2}{2M - 1} \\in \\mathbb{Q}$, "
                            "suy ra $\\sqrt{x} \\in \\mathbb{Q}$. Vì $x \\in \\mathbb{Z}$ và $x \\ge 0$ nên $\\sqrt{x} \\in \\mathbb{N}$.",
                            0.25,
                        ),
                        "Khi đó $\\sqrt{x} - 2 \\in \\mathbb{Z}$ và $\\dfrac{2}{\\sqrt{x} - 2} = 2M - 1$ là ước nguyên lẻ của $2$, "
                        "nên $\\dfrac{2}{\\sqrt{x} - 2} \\in \\{-1;\\; 1\\}$, suy ra $\\sqrt{x} - 2 \\in \\{-2;\\; 2\\}$.",
                        "-- Với $\\sqrt{x} - 2 = -2$, suy ra $\\sqrt{x} = 0$, suy ra $x = 0$ (thỏa mãn ĐKXĐ; khi đó $M = 0 \\in \\mathbb{Z}$).",
                        "-- Với $\\sqrt{x} - 2 = 2$, suy ra $\\sqrt{x} = 4$, suy ra $x = 16$ (thỏa mãn ĐKXĐ; khi đó $M = 1 \\in \\mathbb{Z}$).",
                        st(
                            "Vậy các giá trị nguyên của $x$ cần tìm là $x \\in \\{0;\\; 16\\}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 9$", "NB", 0.25, "THCS Trưng Vương (2025–2026)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Trưng Vương (2025–2026)"),
                ("II.3", "Tìm $x \\in \\mathbb{Z}$ để $M = A \\cdot B$ nguyên", "VD", 0.5, "THCS Trưng Vương (2025–2026)"),
            ],
            "note": "Câu II.3: Nếu HS chỉ xét $\\sqrt{x} - 2 \\in \\text{Ư}(2)$ mà không thử lại $M \\in \\mathbb{Z}$ (nhận nhầm $x = 1$ và $x = 9$ khi $M = -\\frac{1}{2}, \\frac{3}{2}$) thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một đội xe theo kế hoạch phải chở $140$ tấn hàng trong một số ngày quy định. "
                "Do mỗi ngày đội đó chở vượt mức $5$ tấn nên đội đã hoàn thành sớm hơn thời gian quy định $1$ ngày "
                "và còn chở thêm được $10$ tấn hàng. Hỏi theo kế hoạch đội xe phải chở số hàng đó trong bao nhiêu ngày "
                "\\textit{(biết khối lượng hàng chở mỗi ngày theo kế hoạch là như nhau và thực tế mỗi ngày cũng chở một lượng hàng không đổi)}?"
                + BR
                + "2) Giả sử giá tiền điện sinh hoạt hằng tháng được tính theo bậc thang như sau: "
                "Bậc 1 (từ $1\\text{ kWh}$ đến $100\\text{ kWh}$): $1\\,600$ đồng/$\\text{kWh}$; "
                "Bậc 2 (từ $101\\text{ kWh}$ đến $200\\text{ kWh}$): $2\\,000$ đồng/$\\text{kWh}$; "
                "Bậc 3 (từ $201\\text{ kWh}$ trở lên): $4\\,000$ đồng/$\\text{kWh}$ "
                "\\textit{(ví dụ: nếu dùng $255\\text{ kWh}$ thì $100\\text{ kWh}$ tính giá bậc 1, $100\\text{ kWh}$ tính giá bậc 2 và $55\\text{ kWh}$ tính giá bậc 3)}. "
                "Tháng 3 năm 2025, tổng số tiền điện nhà bạn A và nhà bạn B phải trả là $840\\,000$ đồng. "
                "So với tháng 3 thì tháng 4 tiền điện nhà bạn A tăng $40\\%$, nhà bạn B tăng $30\\%$, "
                "do đó tổng số tiền điện của cả hai nhà trong tháng 4 là $1\\,140\\,000$ đồng. "
                "Hỏi tháng 3 nhà bạn A phải trả bao nhiêu tiền và dùng hết bao nhiêu $\\text{kWh}$ điện "
                "\\textit{(biết số tiền điện trên không tính thuế giá trị gia tăng)}?"
                + BR
                + "3) Cho phương trình $x^2 - (m + 1)x - 1 = 0$ (với $m$ là tham số) có một nghiệm $x = 1 - \\sqrt{2}$. "
                "Tính bình phương của hiệu hai nghiệm của phương trình trên."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số ngày đội xe phải chở hàng theo kế hoạch là $x$ (ngày; điều kiện: $x > 1$).",
                            0.25,
                        ),
                        "Theo kế hoạch, mỗi ngày đội xe phải chở $\\dfrac{140}{x}$ (tấn hàng).",
                        st(
                            "Thực tế, đội xe chở tổng cộng $140 + 10 = 150$ (tấn hàng) trong $x - 1$ (ngày), "
                            "nên mỗi ngày đội xe chở được $\\dfrac{150}{x - 1}$ (tấn hàng).",
                            0.25,
                        ),
                        st(
                            "Vì thực tế mỗi ngày đội xe chở vượt mức $5$ tấn so với kế hoạch nên ta có phương trình: "
                            "$\\dfrac{150}{x - 1} - \\dfrac{140}{x} = 5$.",
                            0.25,
                        ),
                        "Chia cả hai vế cho $5$ và quy đồng khử mẫu (với $x > 1$): "
                        "$\\dfrac{30}{x - 1} - \\dfrac{28}{x} = 1$, suy ra $30x - 28(x - 1) = x(x - 1)$",
                        "$x^2 - 3x - 28 = 0$, suy ra $(x - 7)(x + 4) = 0$.",
                        st(
                            "Suy ra $x = 7$ (thỏa mãn điều kiện) hoặc $x = -4$ (loại). "
                            "Vậy theo kế hoạch, đội xe phải chở số hàng đó trong $7$ ngày.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số tiền điện tháng 3 của nhà bạn A và nhà bạn B lần lượt là $x$ (đồng) và $y$ (đồng), "
                            "với $0 < x, y < 840\\,000$.",
                            0.25,
                        ),
                        "Tổng tiền điện tháng 3 của hai nhà là $840\\,000$ đồng nên: $x + y = 840\\,000$ (1).",
                        st(
                            "Tháng 4 tiền điện nhà A là $(100\\% + 40\\%)x = 1{,}4x$ (đồng), nhà B là $(100\\% + 30\\%)y = 1{,}3y$ (đồng). "
                            "Ta có phương trình: $1{,}4x + 1{,}3y = 1\\,140\\,000$ (2). "
                            "Từ (1) và (2) có hệ: $\\begin{cases} x + y = 840\\,000 \\\\ 1{,}4x + 1{,}3y = 1\\,140\\,000 \\end{cases}$.",
                            0.25,
                        ),
                        st(
                            "Nhân hai vế của (1) với $1{,}3$ rồi trừ vế theo vế với (2): "
                            "$0{,}1x = 1\\,140\\,000 - 1\\,092\\,000 = 48\\,000$, suy ra $x = 480\\,000$ (thỏa mãn); "
                            "suy ra $y = 840\\,000 - 480\\,000 = 360\\,000$ (thỏa mãn). "
                            "Vậy tháng 3 nhà bạn A phải trả $480\\,000$ đồng.",
                            0.25,
                        ),
                        "Tính số $\\text{kWh}$ điện tháng 3 nhà bạn A đã dùng: "
                        "tiền điện bậc 1 ($100\\text{ kWh}$) là $100 \\cdot 1\\,600 = 160\\,000$ (đồng); "
                        "tiền điện bậc 2 ($100\\text{ kWh}$) là $100 \\cdot 2\\,000 = 200\\,000$ (đồng). "
                        "Tổng tiền hai bậc đầu là $360\\,000 < 480\\,000$ (đồng) nên nhà bạn A dùng quá $200\\text{ kWh}$.",
                        st(
                            "Số tiền điện ở bậc 3 là $480\\,000 - 360\\,000 = 120\\,000$ (đồng), tương ứng "
                            "$120\\,000 : 4\\,000 = 30\\text{ (kWh)}$. "
                            "Vậy tháng 3 nhà bạn A dùng hết $100 + 100 + 30 = 230\\text{ kWh}$ điện.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - (m + 1)x - 1 = 0$ có $a = 1$, $b = -(m + 1)$, $c = -1$. "
                        "Ta có $\\Delta = (m + 1)^2 - 4 \\cdot 1 \\cdot (-1) = (m + 1)^2 + 4 > 0$ với mọi $m$, "
                        "nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$.",
                        st(
                            "Theo định lí Viète, ta có $x_1 x_2 = \\dfrac{c}{a} = -1$. "
                            "Đặt $x_1 = 1 - \\sqrt{2}$, khi đó nghiệm còn lại là "
                            "$x_2 = \\dfrac{-1}{1 - \\sqrt{2}} = \\dfrac{-(1 + \\sqrt{2})}{(1 - \\sqrt{2})(1 + \\sqrt{2})} = \\dfrac{-(1 + \\sqrt{2})}{1 - 2} = 1 + \\sqrt{2}$.",
                            0.25,
                        ),
                        st(
                            "Bình phương của hiệu hai nghiệm là: "
                            "$(x_1 - x_2)^2 = \\big[(1 - \\sqrt{2}) - (1 + \\sqrt{2})\\big]^2 = (-2\\sqrt{2})^2 = 8$. "
                            "Vậy bình phương của hiệu hai nghiệm của phương trình bằng $8$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán năng suất chở hàng", "TH", 1.0, "THCS Nhân Chính (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán tiền điện bậc thang", "TH", 1.0, "THPT Sóc Sơn (2024–2025)"),
                ("III.3", "Định lí Viète: biết $x_1 = 1 - \\sqrt{2}$, tính $(x_1 - x_2)^2$", "VD", 0.5, "THCS Ngọc Thụy (2025–2026)"),
            ],
            "note": "Câu III.3: HS thay $x = 1 - \\sqrt{2}$ vào phương trình tìm $m = 1$, rồi dùng $(x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1 x_2 = 2^2 - 4(-1) = 8$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "\\noindent\\begin{minipage}[c]{0.64\\linewidth}\n"
                "1) Bác Minh đặt trên mặt bàn nằm ngang một chiếc cốc thủy tinh dạng hình trụ đang chứa nước, "
                "có bán kính đáy $R = 3\\text{ cm}$, lượng nước ban đầu trong cốc cao $5\\text{ cm}$ (Hình 1). "
                "Sau đó, bác Minh thả vào trong cốc $6$ viên bi sắt cùng loại (không thấm nước) có dạng hình cầu với bán kính $r = 1\\text{ cm}$ "
                "thì các viên bi chìm hoàn toàn trong nước, mực nước trong cốc dâng lên và không tràn ra ngoài (Hình 2) "
                "\\textit{(lấy $\\pi \\approx 3{,}14$ và coi độ dày của thành cốc, đáy cốc không đáng kể)}."
                "\n\\end{minipage}\\hfill\\begin{minipage}[c]{0.34\\linewidth}\\centering\n"
                + HINH_IV1
                + "\n\\end{minipage}"
                + BR
                + "a) Tính thể tích của lượng nước ban đầu có trong chiếc cốc."
                + BR
                + "b) Hỏi chiều cao của lượng nước trong cốc sau khi thả $6$ viên bi vào là bao nhiêu centimét "
                "\\textit{(làm tròn kết quả đến hàng phần trăm của centimét)}?"
                + BR
                + "2) Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. "
                "Các đường cao $AD$ và $BE$ của tam giác $ABC$ cắt nhau tại $H$. "
                "Gọi $K$ là trung điểm của $AH$. Đường thẳng vuông góc với $BK$ tại $K$ cắt $AC$ tại $N$."
                + BR
                + "a) Chứng minh tứ giác $CDHE$ là tứ giác nội tiếp."
                + BR
                + "b) Chứng minh $\\widehat{ECB} = \\widehat{KNB}$, từ đó suy ra $\\dfrac{BK}{BN} = \\dfrac{BE}{BC}$."
                + BR
                + "c) Vẽ đường kính $BM$ của đường tròn $(O)$. Chứng minh rằng $AB \\cdot MN = AK \\cdot MB$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Thể tích của lượng nước ban đầu trong chiếc cốc hình trụ là: "
                            "$V_{\\text{nước}} = \\pi R^2 h \\approx 3{,}14 \\cdot 3^2 \\cdot 5 = 141{,}3\\text{ (cm}^3\\text{)}$. "
                            "Vậy thể tích lượng nước ban đầu trong cốc xấp xỉ $141{,}3\\text{ cm}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Thể tích của $6$ viên bi sắt hình cầu là: "
                            "$V_{\\text{bi}} = 6 \\cdot \\dfrac{4}{3}\\pi r^3 = 8\\pi \\cdot 1^3 = 8\\pi\\text{ (cm}^3\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Vì $6$ viên bi chìm hoàn toàn và nước không tràn ra ngoài nên chiều cao mực nước dâng thêm là: "
                            "$\\Delta h = \\dfrac{V_{\\text{bi}}}{\\pi R^2} = \\dfrac{8\\pi}{\\pi \\cdot 3^2} = \\dfrac{8}{9}\\text{ (cm)}$. "
                            "Chiều cao của lượng nước trong cốc sau khi thả $6$ viên bi là: "
                            "$h' = h + \\Delta h = 5 + \\dfrac{8}{9} = \\dfrac{53}{9} \\approx 5{,}89\\text{ (cm)}$. "
                            "Vậy chiều cao mực nước sau khi thả bi xấp xỉ $5{,}89\\text{ cm}$.",
                            0.25,
                        ),
                    ],
                )
                + BR
                + "\\begin{center}\\adjustbox{max width=0.60\\linewidth}{"
                + HINH_IV2
                + "}\\end{center}",
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $AD,\\; BE$ là các đường cao của $\\triangle ABC$ nên $AD \\perp BC$ tại $D$ và $BE \\perp AC$ tại $E$, "
                            "suy ra $\\widehat{HDC} = 90^\\circ$ và $\\widehat{HEC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $I$ là trung điểm của đoạn thẳng $HC$. Xét $\\triangle HDC$ vuông tại $D$ có $DI$ là đường trung tuyến ứng với cạnh huyền $HC$, "
                            "nên $IH = IC = ID = \\dfrac{HC}{2}$. Do đó điểm $D$ thuộc đường tròn tâm $I$ đường kính $HC$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, xét $\\triangle HEC$ vuông tại $E$ có $EI$ là đường trung tuyến ứng với cạnh huyền $HC$, "
                            "nên $IH = IC = IE = \\dfrac{HC}{2}$. Do đó điểm $E$ thuộc đường tròn tâm $I$ đường kính $HC$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $C,\\; D,\\; H,\\; E$ cùng thuộc đường tròn tâm $I$ đường kính $HC$. "
                            "Vậy tứ giác $CDHE$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\widehat{ECB} = \\widehat{KNB}$ (1,0đ).}",
                        st(
                            "Ta có $KN \\perp BK$ tại $K$ nên $\\widehat{BKN} = 90^\\circ$; "
                            "lại có $BE \\perp AC$ tại $E$ và $N \\in AC$ nên $\\widehat{BEN} = 90^\\circ$. "
                            "Gọi $J$ là trung điểm của $BN$. Trong hai tam giác vuông $\\triangle BKN$ (vuông tại $K$) và $\\triangle BEN$ (vuông tại $E$), "
                            "ta có $JB = JN = JK = JE = \\dfrac{BN}{2}$, nên bốn điểm $B,\\; K,\\; E,\\; N$ cùng thuộc đường tròn tâm $J$ đường kính $BN$.",
                            0.25,
                        ),
                        st(
                            "Do đó tứ giác $BKEN$ nội tiếp, suy ra $\\widehat{KNB} = \\widehat{KEB}$ (hai góc nội tiếp cùng chắn cung $BK$).",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AEH$ vuông tại $E$ có $K$ là trung điểm của cạnh huyền $AH$, suy ra $KE = KH = KA = \\dfrac{AH}{2}$. "
                            "Do đó $\\triangle KEH$ cân tại $K$, suy ra $\\widehat{KEH} = \\widehat{KHE}$. "
                            "Vì $\\triangle ABC$ nhọn nên $H$ nằm giữa $B$ và $E$, suy ra $\\widehat{KEB} = \\widehat{KEH} = \\widehat{KHE} = \\widehat{AHE}$.",
                            0.25,
                        ),
                        st(
                            "Mặt khác, tứ giác $CDHE$ nội tiếp (câu 2a) nên $\\widehat{DHE} + \\widehat{DCE} = 180^\\circ$, "
                            "mà $\\widehat{DHE} + \\widehat{AHE} = 180^\\circ$ (hai góc kề bù), suy ra $\\widehat{AHE} = \\widehat{DCE} = \\widehat{ECB}$. "
                            "Từ đó suy ra $\\widehat{ECB} = \\widehat{KNB}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Suy ra $\\dfrac{BK}{BN} = \\dfrac{BE}{BC}$ (0,5đ).}",
                        st(
                            "Xét $\\triangle BKN$ và $\\triangle BEC$ có: $\\widehat{BKN} = \\widehat{BEC} = 90^\\circ$ và $\\widehat{KNB} = \\widehat{ECB}$ (chứng minh trên). "
                            "Suy ra $\\triangle BKN \\backsim \\triangle BEC$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Suy ra $\\dfrac{BK}{BE} = \\dfrac{BN}{BC}$ (tỉ số các cạnh tương ứng), do đó $\\dfrac{BK}{BN} = \\dfrac{BE}{BC}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì $BM$ là đường kính của $(O)$ nên $\\widehat{BCM} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                        "Xét $\\triangle ABE$ và $\\triangle MBC$ có: $\\widehat{AEB} = \\widehat{MCB} = 90^\\circ$ và "
                        "$\\widehat{BAE} = \\widehat{BMC}$ (hai góc nội tiếp cùng chắn cung $BC$ của $(O)$).",
                        st(
                            "Suy ra $\\triangle ABE \\backsim \\triangle MBC$ (g.g), do đó $\\dfrac{AB}{MB} = \\dfrac{BE}{BC}$ (1) "
                            "và $\\widehat{ABE} = \\widehat{MBC}$ (hai góc tương ứng). "
                            "Kết hợp (1) với câu 2b ($\\dfrac{BK}{BN} = \\dfrac{BE}{BC}$), ta được $\\dfrac{AB}{MB} = \\dfrac{BK}{BN}$ (hay $\\dfrac{AB}{BK} = \\dfrac{MB}{BN}$).",
                            0.25,
                        ),
                        "Mặt khác, từ $\\triangle BKN \\backsim \\triangle BEC$ (câu 2b) suy ra $\\widehat{KBN} = \\widehat{EBC}$. "
                        "Do tia $BE$ nằm giữa hai tia $BK,\\; BN$ và tia $BN$ nằm giữa hai tia $BE,\\; BC$ nên "
                        "$\\widehat{KBE} = \\widehat{KBN} - \\widehat{EBN} = \\widehat{EBC} - \\widehat{EBN} = \\widehat{NBC}$. "
                        "Từ $\\widehat{ABE} = \\widehat{MBC}$ và $\\widehat{KBE} = \\widehat{NBC}$, suy ra "
                        "$\\widehat{ABK} = \\widehat{ABE} - \\widehat{KBE} = \\widehat{MBC} - \\widehat{NBC} = \\widehat{MBN}$.",
                        st(
                            "Xét $\\triangle ABK$ và $\\triangle MBN$ có $\\dfrac{AB}{MB} = \\dfrac{BK}{BN}$ và $\\widehat{ABK} = \\widehat{MBN}$ (chứng minh trên), "
                            "suy ra $\\triangle ABK \\backsim \\triangle MBN$ (c.g.c). "
                            "Suy ra $\\dfrac{AB}{MB} = \\dfrac{AK}{MN}$ (tỉ số các cạnh tương ứng), do đó $AB \\cdot MN = AK \\cdot MB$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính thể tích nước ban đầu trong cốc hình trụ", "NB", 0.5, "THCS Ngô Gia Tự (2025–2026)"),
                ("IV.1b", "Tính chiều cao mực nước sau khi thả $6$ viên bi hình cầu", "TH", 0.5, "THCS Ngô Gia Tự (2025–2026)"),
                ("IV.2a", "Chứng minh tứ giác $CDHE$ nội tiếp (đường kính $HC$)", "TH", 1.0, "Phường Giảng Võ (2025–2026)"),
                ("IV.2b", "Chứng minh $\\widehat{ECB} = \\widehat{KNB}$ và hệ thức tỉ lệ", "VD", 1.5, "Phường Giảng Võ (2025–2026)"),
                ("IV.2c", "Chứng minh $AB \\cdot MN = AK \\cdot MB$ qua đồng dạng c.g.c", "VDC", 0.5, "Phường Giảng Võ (2025–2026)"),
            ],
            "note": (
                "Bài IV.1b: HS thay $\\pi \\approx 3{,}14$ tính $V_{\\text{bi}} \\approx 25{,}12\\text{ cm}^3$, "
                "$V_{\\text{tổng}} \\approx 166{,}42\\text{ cm}^3$ rồi chia $28{,}26$ ra $5{,}89\\text{ cm}$ vẫn cho điểm tối đa."
                + BR
                + "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm."
            ),
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Ông An nhập cà phê giá $50$ triệu đồng/tấn. Ban đầu, ông định bán cho công ty B giá $80$ triệu đồng/tấn với số lượng $20$ tấn. "
                "Hai bên thỏa thuận: cứ mỗi lần ông An giảm giá bán $1$ triệu đồng/tấn thì công ty B sẽ mua thêm $2$ tấn. Biết rằng: "
                "công ty B bán lẻ ra thị trường giá $100$ triệu đồng/tấn cà phê; chi phí vận hành cố định (nhân công, thuê kho, vận chuyển, \\ldots) "
                "của công ty B là $1$ tỷ đồng cho một hợp đồng; và công ty B chỉ ký hợp đồng nếu lợi nhuận của họ đạt ít nhất $408$ triệu đồng. "
                "Ông An nên bán cà phê cho công ty B với giá bao nhiêu để lợi nhuận của ông đạt lớn nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi $x$ (triệu đồng/tấn) là mức giảm giá bán của ông An ($0 \\le x < 30$, để ông An có lãi). "
                        "Khi đó giá bán cà phê là $80 - x$ (triệu đồng/tấn) và số lượng cà phê công ty B mua là $20 + 2x$ (tấn).",
                        "Đổi $1\\text{ tỷ đồng} = 1\\,000\\text{ triệu đồng}$. "
                        "Lợi nhuận của công ty B (tính theo triệu đồng) là: "
                        "$L_B(x) = \\big[100 - (80 - x)\\big](20 + 2x) - 1\\,000 = (20 + x)(20 + 2x) - 1\\,000 = 2x^2 + 60x - 600$.",
                        st(
                            "Để công ty B ký hợp đồng thì $L_B(x) \\ge 408$, suy ra $2x^2 + 60x - 600 \\ge 408$, "
                            "suy ra $x^2 + 30x - 504 \\ge 0$, hay $(x - 12)(x + 42) \\ge 0$. "
                            "Vì $x \\ge 0$ nên $x + 42 > 0$, suy ra $x - 12 \\ge 0$, tức $x \\ge 12$. "
                            "Kết hợp điều kiện, ta có $12 \\le x < 30$.",
                            0.25,
                        ),
                        "Lợi nhuận của ông An (tính theo triệu đồng) là: "
                        "$L_A(x) = \\big[(80 - x) - 50\\big](20 + 2x) = (30 - x)(20 + 2x) = -2x^2 + 40x + 600 = 800 - 2(x - 10)^2$.",
                        "Vì $x \\ge 12$ nên $x - 10 \\ge 2 > 0$, suy ra $(x - 10)^2 \\ge 4$, suy ra $-2(x - 10)^2 \\le -8$, "
                        "do đó $L_A(x) \\le 800 - 8 = 792$ (triệu đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $x - 10 = 2$, tức $x = 12$ (thỏa mãn điều kiện $12 \\le x < 30$; khi đó bán $44$ tấn, công ty B lãi đúng $408$ triệu đồng). "
                            "Vậy ông An nên bán cà phê cho công ty B với giá $80 - 12 = 68$ triệu đồng/tấn để đạt lợi nhuận lớn nhất ($792$ triệu đồng).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu lợi nhuận hàm bậc hai có ràng buộc đối tác ($x \\ge 12$)", "VDC", 0.5, "THCS Nghĩa Tân (2025–2026)"),
            ],
            "note": "Lưu ý: Cực đại tự do của $L_A(x)$ nằm tại $x = 10$ (không thỏa mãn điều kiện $x \\ge 12$ của công ty B); HS bỏ qua ràng buộc và kết luận giá $70$ triệu đồng/tấn chỉ cho tối đa 0,25đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(5, DATA)
