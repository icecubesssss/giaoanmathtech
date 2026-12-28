#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 11 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_11.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-11/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Khối đèn nghệ thuật hình cầu (R = 30 cm)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.82, line width=0.85pt]
  % Dây treo và đui đèn phía trên
  \draw[line width=0.9pt] (0,2.35) -- (0,1.62);
  \fill[gray!65] (-0.22,1.52) rectangle (0.22,1.68);
  \draw[line width=0.65pt] (-0.22,1.52) rectangle (0.22,1.68);
  % Khối cầu thủy tinh phát sáng nhẹ
  \shade[ball color=yellow!35!orange!20, opacity=0.72] (0,0) circle (1.55cm);
  \draw[line width=0.9pt] (0,0) circle (1.55cm);
  % Đường tròn xích đạo: nửa sau nét đứt, nửa trước nét liền
  \draw[dashed, line width=0.65pt] (1.55,0) arc (0:180:1.55cm and 0.42cm);
  \draw[line width=0.7pt] (-1.55,0) arc (180:360:1.55cm and 0.42cm);
  % Tâm O và bán kính R = 30 cm
  \fill (0,0) circle (1.5pt);
  \node[left=1pt, font=\footnotesize] at (0,0) {$O$};
  \draw[<->, >=stealth, line width=0.7pt] (0,0) -- (1.19,1.00);
  \node[font=\footnotesize] at (0.05,0.82) {$R = 30\text{ cm}$};
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (A=120°, B=208°, C=332°)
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

    R = 3.1
    pt = lambda deg: (R * math.cos(math.radians(deg)), R * math.sin(math.radians(deg)))
    O = (0.0, 0.0)
    A = pt(120)
    B = pt(208)
    C = pt(332)
    D = foot(A, B, C)
    F = foot(C, A, B)
    H = intersect(A, D, C, F)
    I = mid(B, H)
    E = mid(A, C)
    N = (-B[0], -B[1])
    K = foot(B, A, C)
    M = foot(B, H, N)
    r_I = math.hypot(*sub(B, I))

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert math.hypot(*sub(A, B)) < math.hypot(*sub(A, C))
    assert abs(math.hypot(*sub(M, O)) - R) < 1e-9
    assert abs(math.hypot(*sub(M, I)) - r_I) < 1e-9
    assert abs(dot(sub(F, E), sub(F, I))) < 1e-9
    assert abs(dot(sub(B, M), sub(M, E))) < 1e-9

    pts = {
        "O": (O[0], O[1], "below right"),
        "A": (A[0], A[1], "above left"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "D": (D[0], D[1], "below"),
        "F": (F[0], F[1], "above left"),
        "H": (H[0], H[1], "below right"),
        "I": (I[0], I[1], "below"),
        "E": (E[0], E[1], "above right"),
        "K": (K[0], K[1], "above right"),
        "M": (M[0], M[1], "left"),
        "N": (N[0], N[1], "above right"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "D"),
        ("C", "F"),
        ("B", "K"),
        ("F", "E"),
        ("F", "I"),
        ("B", "M"),
        ("M", "N"),
    ]
    dashed = [
        ("B", "N"),
        ("A", "N"),
        ("C", "N"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            f"  \\draw[line width=0.7pt, blue!65!black] (I) circle ({r_I:.3f});",
            "  " + vg(A, D, C, 0.16),
            "  " + vg(C, F, A, 0.16),
            "  " + vg(B, K, A, 0.16),
            "  " + vg(I, F, E, 0.15),
            "  " + vg(B, M, E, 0.15),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.90, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 11
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian (giờ/ngày)} & $[0; 1)$ & $[1; 2)$ & $[2; 3)$ & $[3; 4)$ \\\\ \\hline\n"
    "\\textbf{Tần số (số học sinh)} & $10$ & $15$ & $8$ & $7$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

BANG_I1_DA = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian (giờ/ngày)} & $[0; 1)$ & $[1; 2)$ & $[2; 3)$ & $[3; 4)$ \\\\ \\hline\n"
    "\\textbf{Tần số tương đối} & $25\\%$ & $37{,}5\\%$ & $20\\%$ & $17{,}5\\%$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 11 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Sau khi điều tra thời gian tự học mỗi ngày (đơn vị: giờ/ngày) của $40$ học sinh lớp 9A, "
                "giáo viên chủ nhiệm lớp đã thu được bảng tần số ghép nhóm như sau:"
                + BANG_I1
                + "\n"
                "Hãy lập bảng tần số tương đối ghép nhóm của mẫu số liệu trên."
                + BR
                + "2) Một hộp có chứa hai viên bi vàng lần lượt ghi các số $1;\\; 2$ và ba viên bi tím lần lượt ghi các số $3;\\; 4;\\; 5$ "
                "(các viên bi có cùng kích thước và khối lượng). Lấy ngẫu nhiên đồng thời hai viên bi trong hộp. "
                "Xét biến cố $B$: ``Hai viên bi được lấy ra cùng màu''."
                + BR
                + "a) Xác định không gian mẫu của phép thử và liệt kê các kết quả thuận lợi cho biến cố $B$."
                + BR
                + "b) Tính xác suất của biến cố $B$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "Cỡ mẫu của mẫu số liệu là: $N = 10 + 15 + 8 + 7 = 40$ (học sinh).",
                        st(
                            "Tần số tương đối của các nhóm lần lượt là: "
                            "$f_1 = \\dfrac{10}{40} \\cdot 100\\% = 25\\%$; "
                            "$f_2 = \\dfrac{15}{40} \\cdot 100\\% = 37{,}5\\%$; "
                            "$f_3 = \\dfrac{8}{40} \\cdot 100\\% = 20\\%$; "
                            "$f_4 = \\dfrac{7}{40} \\cdot 100\\% = 17{,}5\\%$.",
                            0.5,
                        ),
                        st(
                            "Bảng tần số tương đối ghép nhóm của mẫu số liệu là:" + BANG_I1_DA,
                            0.5,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    0.25,
                    [
                        "Kí hiệu cặp hai viên bi lấy ra không phân biệt thứ tự là $\\{a; b\\}$ với $a, b \\in \\{1; 2; 3; 4; 5\\}$ và $a < b$. "
                        "Không gian mẫu của phép thử là: "
                        "$\\Omega = \\big\\{\\{1; 2\\},\\; \\{1; 3\\},\\; \\{1; 4\\},\\; \\{1; 5\\},\\; \\{2; 3\\},\\; \\{2; 4\\},\\; \\{2; 5\\},\\; \\{3; 4\\},\\; \\{3; 5\\},\\; \\{4; 5\\}\\big\\}$, "
                        "gồm $10$ kết quả đồng khả năng.",
                        st(
                            "Các kết quả thuận lợi cho biến cố $B$ (hai viên bi cùng màu vàng hoặc cùng màu tím) là: "
                            "$\\{1; 2\\},\\; \\{3; 4\\},\\; \\{3; 5\\},\\; \\{4; 5\\}$ (gồm $4$ kết quả).",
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
                            "Xác suất của biến cố $B$ là: $P(B) = \\dfrac{4}{10} = \\dfrac{2}{5} = 0{,}4$. "
                            "Vậy $P(B) = \\dfrac{2}{5}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1", "Lập bảng tần số tương đối ghép nhóm ($N = 40$)", "NB", 1.0, "THCS Quang Trung (2024–2025)"),
                ("I.2a", "Liệt kê không gian mẫu và kết quả thuận lợi của biến cố", "NB", 0.25, "THCS Phan Chu Trinh (2024–2025)"),
                ("I.2b", "Tính xác suất biến cố lấy đồng thời 2 viên bi cùng màu", "TH", 0.25, "THCS Phan Chu Trinh (2024–2025)"),
            ],
            "note": "Câu I.1: Tính đúng mỗi tần số tương đối cho 0,125đ, kẻ bảng đúng và đủ đơn vị cho 0,5đ. Câu I.2a: HS viết cặp $(a; b)$ với $a < b$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{5}{\\sqrt{x} + 3}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 3} + \\dfrac{9\\sqrt{x} + 9}{x - 9}$ "
                "với $x \\ge 0,\\; x \\neq 9$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 16$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 3}{\\sqrt{x} - 3}$."
                + BR
                + "3) Tìm tất cả các giá trị nguyên của $x$ để biểu thức $P = A \\cdot B$ nhận giá trị nguyên dương."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 16$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 9$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{5}{\\sqrt{16} + 3} = \\dfrac{5}{4 + 3} = \\dfrac{5}{7}$. "
                            "Vậy khi $x = 16$ thì $A = \\dfrac{5}{7}$.",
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
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 3} + \\dfrac{9\\sqrt{x} + 9}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 3) + 9\\sqrt{x} + 9}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)} "
                            "= \\dfrac{x + 6\\sqrt{x} + 9}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} + 3)^2}{(\\sqrt{x} - 3)(\\sqrt{x} + 3)} "
                            "= \\dfrac{\\sqrt{x} + 3}{\\sqrt{x} - 3}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 9$, ta có: "
                        "$P = A \\cdot B = \\dfrac{5}{\\sqrt{x} + 3} \\cdot \\dfrac{\\sqrt{x} + 3}{\\sqrt{x} - 3} = \\dfrac{5}{\\sqrt{x} - 3}$.",
                        st(
                            "Để $P$ nhận giá trị nguyên dương thì trước hết $P > 0$, suy ra $\\sqrt{x} - 3 > 0$, tức $\\sqrt{x} > 3$ (hay $x > 9$). "
                            "Vì $x \\in \\mathbb{Z}$ nên $\\sqrt{x}$ là số nguyên hoặc số vô tỉ; nếu $\\sqrt{x}$ là số vô tỉ thì $P = \\dfrac{5}{\\sqrt{x} - 3}$ là số vô tỉ (không thỏa mãn). "
                            "Do đó $\\sqrt{x} \\in \\mathbb{Z}$ và $\\sqrt{x} - 3$ là ước nguyên dương của $5$, tức $\\sqrt{x} - 3 \\in \\{1;\\; 5\\}$.",
                            0.25,
                        ),
                        "-- Với $\\sqrt{x} - 3 = 1$, suy ra $\\sqrt{x} = 4$, suy ra $x = 16$ (thỏa mãn $x \\in \\mathbb{Z},\\; x \\ge 0,\\; x \\neq 9$; khi đó $P = 5$).",
                        "-- Với $\\sqrt{x} - 3 = 5$, suy ra $\\sqrt{x} = 8$, suy ra $x = 64$ (thỏa mãn $x \\in \\mathbb{Z},\\; x \\ge 0,\\; x \\neq 9$; khi đó $P = 1$).",
                        st(
                            "Vậy các giá trị nguyên của $x$ cần tìm là $x \\in \\{16;\\; 64\\}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 16$", "NB", 0.25, "THCS Ngô Gia Tự (2025–2026)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THCS Ngô Gia Tự (2025–2026)"),
                ("II.3", "Tìm $x$ nguyên để $P = A \\cdot B$ nhận giá trị nguyên dương", "VD", 0.5, "THCS Ngô Gia Tự (2025–2026)"),
            ],
            "note": "Câu II.3: HS không loại ước âm $\\{-1; -5\\}$ (tức nhận thêm $x = 4$) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một công nhân phải may $120$ chiếc khẩu trang vải trong một thời gian quy định. "
                "Khi thực hiện, nhờ cải tiến kĩ thuật nên mỗi giờ người đó may thêm được $3$ chiếc khẩu trang "
                "và hoàn thành kế hoạch sớm hơn $2$ giờ (biết năng suất may trong mỗi giờ là không đổi). "
                "Tính số khẩu trang công nhân đó phải may trong $1$ giờ theo quy định."
                + BR
                + "2) Bác Lan có $800$ triệu đồng để đầu tư vào hai khoản: trái phiếu và gửi tiết kiệm ngân hàng với kì hạn $12$ tháng. "
                "Lãi suất của trái phiếu và gửi tiết kiệm ngân hàng lần lượt là $7\\%$/năm và $10\\%$/năm. "
                "Tính số tiền mà bác Lan đầu tư vào mỗi khoản để mỗi năm nhận được tiền lãi là $65$ triệu đồng từ hai khoản đầu tư đó."
                + BR
                + "3) Cho phương trình $x^2 - 3x + m = 0$ có một nghiệm là $x_1 = \\dfrac{3 - \\sqrt{13}}{2}$. "
                "Tính bình phương hiệu các nghiệm của phương trình đó."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số khẩu trang công nhân đó phải may trong $1$ giờ theo quy định là $x$ (chiếc; điều kiện: $x \\in \\mathbb{N}^*$).",
                            0.25,
                        ),
                        "Thời gian hoàn thành $120$ chiếc khẩu trang theo quy định là: $\\dfrac{120}{x}$ (giờ).",
                        st(
                            "Thực tế mỗi giờ người đó may được $x + 3$ (chiếc), nên thời gian thực tế hoàn thành là: $\\dfrac{120}{x + 3}$ (giờ).",
                            0.25,
                        ),
                        st(
                            "Vì người đó hoàn thành kế hoạch sớm hơn $2$ giờ nên ta có phương trình: "
                            "$\\dfrac{120}{x} - \\dfrac{120}{x + 3} = 2$.",
                            0.25,
                        ),
                        "Quy đồng và khử mẫu (với $x > 0$): $120(x + 3) - 120x = 2x(x + 3)$",
                        "$360 = 2x^2 + 6x$, suy ra $x^2 + 3x - 180 = 0$.",
                        "Ta có $\\Delta = 3^2 - 4 \\cdot 1 \\cdot (-180) = 9 + 720 = 729 > 0$, $\\sqrt{\\Delta} = 27$.",
                        st(
                            "Phương trình có hai nghiệm: $x_1 = \\dfrac{-3 + 27}{2} = 12$ (thỏa mãn điều kiện) và $x_2 = \\dfrac{-3 - 27}{2} = -15$ (loại). "
                            "Vậy theo quy định, mỗi giờ công nhân đó phải may $12$ chiếc khẩu trang.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số tiền bác Lan đầu tư vào trái phiếu và gửi tiết kiệm ngân hàng lần lượt là "
                            "$x$ (triệu đồng) và $y$ (triệu đồng), với $0 < x, y < 800$.",
                            0.25,
                        ),
                        "Vì tổng số tiền đầu tư vào hai khoản là $800$ triệu đồng nên ta có phương trình: $x + y = 800$ (1).",
                        st(
                            "Tiền lãi hằng năm từ trái phiếu là $7\\%x = 0{,}07x$ (triệu đồng), từ gửi tiết kiệm là $10\\%y = 0{,}1y$ (triệu đồng). "
                            "Vì tổng tiền lãi mỗi năm là $65$ triệu đồng nên ta có phương trình: $0{,}07x + 0{,}1y = 65$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 800 \\\\ 0{,}07x + 0{,}1y = 65 \\end{cases}$.",
                            0.25,
                        ),
                        "Nhân hai vế của (1) với $0{,}07$ rồi trừ vế theo vế với (2): "
                        "$0{,}03y = 65 - 56 = 9$, suy ra $y = 300$.",
                        st(
                            "Thay vào (1) ta được $x = 800 - 300 = 500$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy bác Lan đầu tư $500$ triệu đồng vào trái phiếu và $300$ triệu đồng vào gửi tiết kiệm ngân hàng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Thay nghiệm $x_1 = \\dfrac{3 - \\sqrt{13}}{2}$ vào phương trình $x^2 - 3x + m = 0$, ta được: "
                        "$\\left(\\dfrac{3 - \\sqrt{13}}{2}\\right)^2 - 3 \\cdot \\dfrac{3 - \\sqrt{13}}{2} + m = 0$.",
                        st(
                            "$\\dfrac{22 - 6\\sqrt{13}}{4} - \\dfrac{18 - 6\\sqrt{13}}{4} + m = 0$, suy ra $1 + m = 0$, suy ra $m = -1$. "
                            "Khi đó $\\Delta = (-3)^2 - 4 \\cdot 1 \\cdot (-1) = 13 > 0$, nên phương trình có hai nghiệm phân biệt $x_1,\\; x_2$.",
                            0.25,
                        ),
                        st(
                            "Theo định lí Viète, ta có $x_1 + x_2 = 3$ và $x_1 x_2 = m = -1$. "
                            "Bình phương hiệu các nghiệm của phương trình là: "
                            "$(x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1 x_2 = 3^2 - 4 \\cdot (-1) = 9 + 4 = 13$. "
                            "Vậy bình phương hiệu các nghiệm của phương trình là $13$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình phân thức: bài toán năng suất may khẩu trang", "TH", 1.0, "PGD\\&ĐT Hoài Đức (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán đầu tư trái phiếu \\& tiết kiệm", "TH", 1.0, "PGD\\&ĐT Thường Tín (2024–2025)"),
                ("III.3", "Định lí Viète: biết một nghiệm, tính $(x_1 - x_2)^2$", "VD", 0.5, "PGD\\&ĐT Sóc Sơn (2024–2025)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS dùng $x_2 = 3 - x_1 = \\dfrac{3 + \\sqrt{13}}{2}$ rồi tính $(x_1 - x_2)^2 = (-\\sqrt{13})^2 = 13$ (có chỉ rõ $m = x_1 x_2 = -1$ nên $\\Delta > 0$) vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Để trang trí cho một khuôn viên, người ta dự định lắp đặt $8$ khối đèn nghệ thuật có dạng hình cầu bằng thủy tinh chịu lực. "
                "Biết mỗi hình cầu có bán kính $R = 30\\text{ cm}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi phần móc treo và độ dày lớp sơn không đáng kể; biết $1\\text{ m}^2 = 10\\,000\\text{ cm}^2$)}."
                + BR
                + "a) Tính diện tích bề mặt của mỗi khối đèn hình cầu."
                + BR
                + "b) Để tăng hiệu ứng thẩm mỹ vào ban đêm, người ta cần phun một lớp sơn phản quang chuyên dụng lên bề mặt của cả $8$ khối đèn đó. "
                "Biết chi phí để sơn là $250$ nghìn đồng cho mỗi mét vuông. Tính tổng chi phí để hoàn thiện việc sơn cho cả $8$ khối đèn trên."
                + BR
                + "2) Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. "
                "Các đường cao $AD$ ($D \\in BC$) và $CF$ ($F \\in AB$) cắt nhau tại $H$."
                + BR
                + "a) Chứng minh tứ giác $BFHD$ nội tiếp. Xác định tâm $I$ của đường tròn đó."
                + BR
                + "b) Gọi $E$ là trung điểm của $AC$. Chứng minh $\\widehat{FBH} = \\widehat{FCA}$ và $FE$ là tiếp tuyến của đường tròn $(I)$."
                + BR
                + "c) Đường tròn $(I)$ cắt đường tròn $(O)$ tại điểm thứ hai là $M$ ($M$ khác $B$). Chứng minh $BM \\perp ME$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.28",
                "caption": "Minh họa khối đèn hình cầu (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Diện tích bề mặt của mỗi khối đèn hình cầu là: "
                            "$S = 4\\pi R^2 \\approx 4 \\cdot 3{,}14 \\cdot 30^2 = 11\\,304\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích bề mặt mỗi khối đèn xấp xỉ $11\\,304\\text{ cm}^2$ (hay $1{,}1304\\text{ m}^2$).",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Đổi $11\\,304\\text{ cm}^2 = 1{,}1304\\text{ m}^2$. "
                            "Tổng diện tích bề mặt của cả $8$ khối đèn là: $S_{\\text{tổng}} = 8 \\cdot 1{,}1304 = 9{,}0432\\text{ (m}^2\\text{)}$.",
                            0.25,
                        ),
                        st(
                            "Tổng chi phí để sơn hoàn thiện cả $8$ khối đèn là: "
                            "$9{,}0432 \\cdot 250 = 2\\,260{,}8$ (nghìn đồng) $= 2\\,260\\,800$ (đồng). "
                            "Vậy tổng chi phí xấp xỉ $2\\,260\\,800$ đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $AD,\\; CF$ là các đường cao của $\\triangle ABC$ nên $AD \\perp BC$ tại $D$ và $CF \\perp AB$ tại $F$, "
                            "suy ra $\\widehat{BDH} = 90^\\circ$ và $\\widehat{BFH} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $I$ là trung điểm của đoạn thẳng $BH$. "
                            "Xét $\\triangle BFH$ vuông tại $F$ có $FI$ là đường trung tuyến ứng với cạnh huyền $BH$ nên $IF = IB = IH = \\dfrac{BH}{2}$. "
                            "Do đó điểm $F$ thuộc đường tròn tâm $I$ đường kính $BH$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle BDH$ vuông tại $D$ có $DI$ là đường trung tuyến ứng với cạnh huyền $BH$ nên $ID = IB = IH = \\dfrac{BH}{2}$. "
                            "Do đó điểm $D$ thuộc đường tròn tâm $I$ đường kính $BH$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $B,\\; F,\\; H,\\; D$ cùng thuộc đường tròn tâm $I$ đường kính $BH$. "
                            "Vậy tứ giác $BFHD$ nội tiếp đường tròn tâm $I$ là trung điểm của $BH$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\widehat{FBH} = \\widehat{FCA}$ (0,75đ).}",
                        st(
                            "Xét $\\triangle ABC$ có hai đường cao $AD$ và $CF$ cắt nhau tại $H$, nên $H$ là trực tâm của $\\triangle ABC$. "
                            "Gọi $K$ là giao điểm của $BH$ và $AC$, suy ra $BK \\perp AC$ tại $K$, tức $\\widehat{AKB} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle ABK$ vuông tại $K$ có $\\widehat{ABK} = 90^\\circ - \\widehat{BAC}$ (hai góc nhọn phụ nhau), "
                            "hay $\\widehat{FBH} = 90^\\circ - \\widehat{BAC}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AFC$ vuông tại $F$ có $\\widehat{FCA} = 90^\\circ - \\widehat{BAC}$ (hai góc nhọn phụ nhau). "
                            "Từ đó suy ra $\\widehat{FBH} = \\widehat{FCA}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $FE$ là tiếp tuyến của đường tròn $(I)$ (0,75đ).}",
                        st(
                            "Xét $\\triangle BIF$ có $IB = IF = \\dfrac{BH}{2}$ nên $\\triangle BIF$ cân tại $I$, suy ra $\\widehat{IFB} = \\widehat{IBF} = \\widehat{FBH}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AFC$ vuông tại $F$ có $E$ là trung điểm của cạnh huyền $AC$ nên $EF = EA = EC = \\dfrac{AC}{2}$. "
                            "Suy ra $\\triangle EFC$ cân tại $E$, do đó $\\widehat{EFC} = \\widehat{ECF} = \\widehat{FCA}$. "
                            "Kết hợp với $\\widehat{FBH} = \\widehat{FCA}$ (ý trên), suy ra $\\widehat{IFB} = \\widehat{EFC}$.",
                            0.25,
                        ),
                        st(
                            "Ta có $\\widehat{IFB} + \\widehat{IFC} = \\widehat{BFC} = 90^\\circ$ (vì $I$ nằm trong góc $\\widehat{BFC}$). "
                            "Lại vì $E$ và $B$ nằm khác phía đối với đường thẳng $CF$ nên tia $FC$ nằm giữa hai tia $FI$ và $FE$, "
                            "suy ra $\\widehat{IFE} = \\widehat{IFC} + \\widehat{EFC} = \\widehat{IFC} + \\widehat{IFB} = 90^\\circ$. "
                            "Do đó $FE \\perp IF$ tại $F$. Mà $F \\in (I)$ nên $FE$ là tiếp tuyến của đường tròn $(I)$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Kẻ đường kính $BN$ của đường tròn $(O)$. "
                        "Vì $BN$ là đường kính của $(O)$ nên $\\widehat{BAN} = 90^\\circ$ và $\\widehat{BCN} = 90^\\circ$ (các góc nội tiếp chắn nửa đường tròn), "
                        "suy ra $AN \\perp AB$ và $CN \\perp BC$.",
                        st(
                            "Mà $CH \\perp AB$ (vì $CF \\perp AB$) và $AH \\perp BC$ (vì $AD \\perp BC$), suy ra $AN /\\!/ CH$ và $CN /\\!/ AH$. "
                            "Do đó tứ giác $AHCN$ là hình bình hành. "
                            "Vì $E$ là trung điểm của đường chéo $AC$ nên $E$ cũng là trung điểm của đường chéo $HN$, suy ra ba điểm $H,\\; E,\\; N$ thẳng hàng (1).",
                            0.25,
                        ),
                        "Mặt khác, vì $M \\in (I)$ đường kính $BH$ nên $\\widehat{BMH} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn), suy ra $BM \\perp MH$. "
                        "Tương tự, vì $M \\in (O)$ đường kính $BN$ nên $\\widehat{BMN} = 90^\\circ$, suy ra $BM \\perp MN$.",
                        st(
                            "Từ $BM \\perp MH$ và $BM \\perp MN$, suy ra ba điểm $M,\\; H,\\; N$ thẳng hàng (2). "
                            "Từ (1) và (2) (với $H \\neq N$), suy ra bốn điểm $M,\\; H,\\; E,\\; N$ thẳng hàng. "
                            "Do đó đường thẳng $ME$ trùng với đường thẳng $MN$. Mà $BM \\perp MN$ nên $BM \\perp ME$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính diện tích bề mặt khối đèn hình cầu ($R = 30\\text{ cm}$)", "NB", 0.5, "THCS Nghĩa Tân (2025–2026)"),
                ("IV.1b", "Đổi đơn vị $\\text{cm}^2 \\to \\text{m}^2$ và tính chi phí sơn $8$ khối cầu", "TH", 0.5, "THCS Nghĩa Tân (2025–2026)"),
                ("IV.2a", "Chứng minh tứ giác $BFHD$ nội tiếp \\& xác định tâm $I$", "TH", 1.0, "THCS Xuân La (2024–2025)"),
                ("IV.2b", "Chứng minh $\\widehat{FBH} = \\widehat{FCA}$ và $FE$ là tiếp tuyến của $(I)$", "VD", 1.5, "THCS Xuân La (2024–2025)"),
                ("IV.2c", "Chứng minh $BM \\perp ME$ qua đường kính phụ $BN$ \\& hình bình hành", "VDC", 0.5, "THCS Xuân La (2024–2025)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý 2a nếu HS không nêu rõ tâm $I$ là trung điểm của $BH$ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một miếng bìa hình vuông có cạnh $6\\text{ dm}$. "
                "Ở mỗi góc của hình vuông, người ta cắt đi một hình vuông nhỏ có cạnh bằng $x$ (dm) "
                "rồi gấp phần bìa còn lại thành một chiếc hộp dạng hình hộp chữ nhật không có nắp "
                "(coi độ dày của tấm bìa không đáng kể). "
                "Tìm độ dài $x$ để chiếc hộp tạo thành có thể tích lớn nhất."
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Điều kiện: $0 < x < 3$ (vì độ dài cạnh đáy của chiếc hộp là $6 - 2x > 0$).",
                        "Khi gấp miếng bìa, chiếc hộp hình hộp chữ nhật không nắp có chiều cao là $x$ (dm) và đáy là hình vuông cạnh $6 - 2x$ (dm).",
                        st(
                            "Thể tích của chiếc hộp là: $V = x(6 - 2x)^2 = 4x^3 - 24x^2 + 36x\\text{ (dm}^3\\text{)}$.",
                            0.25,
                        ),
                        "Xét hiệu: $V - 16 = 4x^3 - 24x^2 + 36x - 16 = 4(x^3 - 6x^2 + 9x - 4)$.",
                        "Phân tích thành nhân tử: $x^3 - 6x^2 + 9x - 4 = (x - 1)(x^2 - 5x + 4) = (x - 1)^2(x - 4)$.",
                        "Suy ra $V - 16 = 4(x - 1)^2(x - 4)$. "
                        "Với $0 < x < 3$, ta có $(x - 1)^2 \\ge 0$ và $x - 4 < 0$, nên $4(x - 1)^2(x - 4) \\le 0$, hay $V \\le 16\\text{ (dm}^3\\text{)}$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $x - 1 = 0$, tức $x = 1$ (thỏa mãn điều kiện $0 < x < 3$). "
                            "Vậy để chiếc hộp có thể tích lớn nhất (bằng $16\\text{ dm}^3$) thì độ dài cạnh hình vuông nhỏ cần cắt là $x = 1\\text{ dm}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu thể tích hộp không nắp $V = x(6 - 2x)^2$ trên $(0; 3)$", "VDC", 0.5, "THCS Tiến Thịnh (2025–2026)"),
            ],
            "note": "Lưu ý: HS chứng minh $V = \\dfrac{1}{4} \\cdot 4x(6 - 2x)(6 - 2x) \\le \\dfrac{1}{4}\\left(\\dfrac{4x + (6 - 2x) + (6 - 2x)}{3}\\right)^3 = 16$ (có chứng minh hoặc dẫn bất đẳng thức Cauchy cho 3 số dương) và chỉ đúng dấu bằng $x = 1$ vẫn cho điểm tối đa.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(11, DATA)
