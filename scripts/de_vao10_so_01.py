#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 01 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_01.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-01/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Thùng lều hình trụ (d = 2 m, h = 2,5 m)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.82, line width=0.85pt]
  % Thùng lều hình trụ đứng: bán kính vẽ rx=1.25, ry=0.34, cao h=2.65
  % Nền gỗ nhạt
  \fill[brown!14] (-1.25,0) -- (-1.25,2.65) arc (180:360:1.25cm and 0.34cm) -- (1.25,0) arc (0:-180:1.25cm and 0.34cm);
  \fill[brown!22] (0,2.65) ellipse (1.25cm and 0.34cm);
  % Đáy dưới: nửa sau nét đứt, nửa trước nét liền
  \draw[dashed, line width=0.7pt] (1.25,0) arc (0:180:1.25cm and 0.34cm);
  \draw (-1.25,0) arc (180:360:1.25cm and 0.34cm);
  % Hai đường sinh
  \draw (-1.25,0) -- (-1.25,2.65);
  \draw (1.25,0) -- (1.25,2.65);
  % Đáy trên
  \draw (0,2.65) ellipse (1.25cm and 0.34cm);
  % Đai gỗ trang trí nhẹ
  \draw[brown!65!black, line width=0.55pt] (-1.25,0.75) arc (180:360:1.25cm and 0.34cm);
  \draw[brown!65!black, line width=0.55pt] (-1.25,1.90) arc (180:360:1.25cm and 0.34cm);
  % Đường kính đáy trên
  \draw[dashed, line width=0.65pt] (-1.25,2.65) -- (1.25,2.65);
  \fill (0,2.65) circle (1.3pt);
  % Kích thước đường kính d = 2 m
  \draw[<->, >=stealth, line width=0.65pt] (-1.25,3.20) -- (1.25,3.20)
    node[midway, above, font=\footnotesize] {$d = 2\text{ m}$};
  \draw[densely dotted, line width=0.5pt] (-1.25,2.65) -- (-1.25,3.27);
  \draw[densely dotted, line width=0.5pt] (1.25,2.65) -- (1.25,3.27);
  % Kích thước chiều cao h = 2,5 m
  \draw[<->, >=stealth, line width=0.65pt] (1.73,0) -- (1.73,2.65)
    node[midway, right, font=\footnotesize] {$h = 2{,}5\text{ m}$};
  \draw[densely dotted, line width=0.5pt] (1.25,0) -- (1.80,0);
  \draw[densely dotted, line width=0.5pt] (1.25,2.65) -- (1.80,2.65);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (A=128°, B=210°, C=330°)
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
    A = pt(128)
    B = pt(210)
    C = pt(330)
    K = (-A[0], -A[1])
    D = foot(A, B, C)
    E = foot(B, A, C)
    F = foot(C, A, B)
    H = intersect(A, D, B, E)
    M = mid(B, C)
    N = intersect(A, K, C, F)
    I = mid(E, F)
    S = intersect(A, M, E, F)
    P = intersect(A, I, B, C)

    # Tự kiểm chứng tính chất hình học trước khi sinh TikZ
    assert math.hypot(*sub(A, B)) < math.hypot(*sub(A, C))
    assert abs(math.hypot(*sub(A, H)) - math.hypot(*sub(A, N)) * math.hypot(*sub(B, H)) / math.hypot(*sub(C, N))) < 1e-9
    assert abs(dot(sub(P, S), sub(C, B))) < 1e-9

    pts = {
        "O": (O[0], O[1], "right"),
        "A": (A[0], A[1], "above left"),
        "B": (B[0], B[1], "below left"),
        "C": (C[0], C[1], "below right"),
        "D": (D[0], D[1], "below"),
        "E": (E[0], E[1], "above right"),
        "F": (F[0], F[1], "left"),
        "H": (H[0], H[1], "below right"),
        "M": (M[0], M[1], "below"),
        "K": (K[0], K[1], "below right"),
        "N": (N[0], N[1], "above right"),
        "I": (I[0], I[1], "above left"),
        "S": (S[0], S[1], "left"),
        "P": (P[0], P[1], "below"),
    }
    segs = [
        ("A", "B"),
        ("B", "C"),
        ("C", "A"),
        ("A", "D"),
        ("B", "E"),
        ("C", "F"),
        ("E", "F"),
        ("A", "K"),
        ("A", "M"),
        ("A", "P"),
        ("S", "P"),
    ]
    dashed = [
        ("C", "K"),
        ("M", "I"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(A, D, C, 0.16),
            "  " + vg(B, E, C, 0.16),
            "  " + vg(C, F, B, 0.16),
            "  " + vg(A, C, K, 0.16),
            "  " + vg(S, P, M, 0.16),
            "  " + vg(M, I, S, 0.14),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.92, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 01
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Thời gian tự học (giờ/tuần)} & $[0; 5)$ & $[5; 10)$ & $[10; 15)$ & $[15; 20)$ & $[20; 25)$ & $[25; 30)$ \\\\ \\hline\n"
    "\\textbf{Số học sinh (tần số)} & $4$ & $10$ & $12$ & $7$ & $5$ & $2$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 01 (Chặng 1 — Chuẩn khuôn Sở) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Khảo sát thời gian tự học tại nhà (tính theo giờ/tuần) "
                "của các học sinh lớp 9B, kết quả được tổng hợp trong bảng tần số ghép nhóm sau:"
                + BANG_I1
                + "\n"
                "a) Xác định tổng số học sinh lớp 9B tham gia khảo sát."
                + BR
                + "b) Tính tần số tương đối (\\%) của nhóm học sinh có thời gian tự học ít hơn $15$ giờ/tuần."
                + BR
                + "2) Mỗi bạn Minh và Hùng có một túi đựng bi (các viên bi có cùng kích thước và khối lượng). "
                "Túi của Minh có $30$ viên bi đỏ và $10$ viên bi xanh. Túi của Hùng có $50$ viên bi đỏ và $20$ viên bi xanh. "
                "Mỗi bạn lấy ngẫu nhiên một viên bi từ túi của mình. Bạn nào có nhiều khả năng lấy được viên bi đỏ hơn?"
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Tổng số học sinh lớp 9B tham gia khảo sát là: $N = 4 + 10 + 12 + 7 + 5 + 2 = 40$ (học sinh).",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số học sinh có thời gian tự học ít hơn $15$ giờ/tuần (gồm các nhóm $[0; 5)$, $[5; 10)$, $[10; 15)$) là: "
                            "$4 + 10 + 12 = 26$ (học sinh).",
                            0.25,
                        ),
                        st(
                            "Tần số tương đối của nhóm học sinh có thời gian tự học ít hơn $15$ giờ/tuần là: "
                            "$\\dfrac{26}{40} \\cdot 100\\% = 65\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        "Gọi $A$ là biến cố: ``Bạn Minh lấy được viên bi đỏ'' và $B$ là biến cố: ``Bạn Hùng lấy được viên bi đỏ''.",
                        st(
                            "Tổng số viên bi trong túi của Minh là $30 + 10 = 40$ (viên). "
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{30}{40} = \\dfrac{3}{4} = \\dfrac{21}{28}$.",
                            0.25,
                        ),
                        st(
                            "Tổng số viên bi trong túi của Hùng là $50 + 20 = 70$ (viên). "
                            "Xác suất của biến cố $B$ là: $P(B) = \\dfrac{50}{70} = \\dfrac{5}{7} = \\dfrac{20}{28}$. "
                            "Vì $\\dfrac{21}{28} > \\dfrac{20}{28}$ nên $P(A) > P(B)$. "
                            "Vậy bạn Minh có nhiều khả năng lấy được viên bi đỏ hơn bạn Hùng.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tính cỡ mẫu từ bảng tần số ghép nhóm", "NB", 0.5, "PGD\\&ĐT Ba Đình (2024–2025)"),
                ("I.1b", "Tính tần số tương đối nhóm gộp ($< 15$ giờ/tuần)", "NB", 0.5, "PGD\\&ĐT Ba Đình (2024–2025)"),
                ("I.2", "Tính và so sánh xác suất hai biến cố cổ điển", "TH", 0.5, "Phường Hà Đông L2 (2026–2027)"),
            ],
            "note": "Câu I.2: HS tính đúng mỗi xác suất được 0,25đ (hoặc so sánh bằng số thập phân $0{,}75 > 0{,}714$) vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{x}{\\sqrt{x} + 1}$ và "
                "$B = \\dfrac{3}{\\sqrt{x} + 1} + \\dfrac{x - \\sqrt{x} + 4}{x - 1}$ "
                "với $x \\ge 0,\\; x \\neq 1$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 16$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 1}$."
                + BR
                + "3) Xét biểu thức $K = A \\cdot B$. Tìm tất cả các giá trị của $x$ thỏa mãn $K \\le 4$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 16$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 1$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{16}{\\sqrt{16} + 1} = \\dfrac{16}{4 + 1} = \\dfrac{16}{5}$. "
                            "Vậy khi $x = 16$ thì $A = \\dfrac{16}{5}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 1$, ta có: "
                            "$B = \\dfrac{3}{\\sqrt{x} + 1} + \\dfrac{x - \\sqrt{x} + 4}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{3(\\sqrt{x} - 1) + x - \\sqrt{x} + 4}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{x + 2\\sqrt{x} + 1}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{(\\sqrt{x} + 1)^2}{(\\sqrt{x} - 1)(\\sqrt{x} + 1)} "
                            "= \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 1}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x \\ge 0,\\; x \\neq 1$, ta có: "
                        "$K = A \\cdot B = \\dfrac{x}{\\sqrt{x} + 1} \\cdot \\dfrac{\\sqrt{x} + 1}{\\sqrt{x} - 1} = \\dfrac{x}{\\sqrt{x} - 1}$.",
                        st(
                            "Để $K \\le 4$ thì $\\dfrac{x}{\\sqrt{x} - 1} - 4 \\le 0$, suy ra "
                            "$\\dfrac{x - 4\\sqrt{x} + 4}{\\sqrt{x} - 1} \\le 0$, hay $\\dfrac{(\\sqrt{x} - 2)^2}{\\sqrt{x} - 1} \\le 0$.",
                            0.25,
                        ),
                        "Vì $(\\sqrt{x} - 2)^2 \\ge 0$ với mọi $x \\ge 0$ nên xét hai trường hợp:",
                        "-- Trường hợp 1: $(\\sqrt{x} - 2)^2 = 0$, suy ra $\\sqrt{x} = 2$, suy ra $x = 4$ (thỏa mãn ĐKXĐ).",
                        "-- Trường hợp 2: $(\\sqrt{x} - 2)^2 > 0$ (tức $x \\neq 4$), khi đó cần $\\sqrt{x} - 1 < 0$, "
                        "suy ra $\\sqrt{x} < 1$, suy ra $0 \\le x < 1$ (thỏa mãn ĐKXĐ).",
                        st(
                            "Kết hợp cả hai trường hợp, các giá trị của $x$ cần tìm là $0 \\le x < 1$ hoặc $x = 4$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 16$", "NB", 0.25, "THPT Ngô Quyền L2 (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "THPT Ngô Quyền L2 (2024–2025)"),
                ("II.3", "Giải bất phương trình $K \\le 4$ (lưu ý dấu bằng $x = 4$)", "VD", 0.5, "THPT Ngô Quyền L2 (2024–2025)"),
            ],
            "note": "Câu II.3: Nếu HS quên trường hợp dấu bằng tại $x = 4$ thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Bác Lan mua $16$ chiếc bánh pizza cùng loại tại một cửa hàng. Nhân viên thông báo chương trình khuyến mãi như sau: "
                "$5$ chiếc đầu tiên tính theo giá niêm yết; từ chiếc thứ $6$ đến chiếc thứ $10$, mỗi chiếc được giảm $30\\,000$ đồng so với giá niêm yết; "
                "từ chiếc thứ $11$ trở đi, mỗi chiếc tiếp tục được giảm $20\\%$ trên giá đã giảm ở mức trước đó. "
                "Tổng số tiền bác Lan phải trả là $3\\,110\\,000$ đồng. Tính giá niêm yết của mỗi chiếc bánh pizza."
                + BR
                + "2) Bác An mua hai loại mặt hàng và phải trả tổng cộng $1\\,650\\,000$ đồng, trong đó đã tính $150\\,000$ đồng tiền thuế giá trị gia tăng (VAT). "
                "Biết rằng thuế VAT của mặt hàng thứ nhất là $12\\%$ và thuế VAT của mặt hàng thứ hai là $9\\%$. "
                "Hỏi nếu không kể thuế VAT thì bác An phải trả bao nhiêu tiền cho mỗi loại mặt hàng?"
                + BR
                + "3) Cho phương trình $x^2 - 2x + m = 0$ có hai nghiệm phân biệt $x_1;\\; x_2$, trong đó có một nghiệm $x_1 = 1 - \\sqrt{3}$. "
                "Không giải phương trình, hãy tính giá trị biểu thức "
                "$A = \\dfrac{1}{x_1} + \\dfrac{1}{x_2} + \\dfrac{2026}{x_1 + x_2 - 3}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi giá niêm yết của mỗi chiếc bánh pizza là $x$ (đồng; điều kiện: $x > 30\\,000$).",
                            0.25,
                        ),
                        "Số tiền mua $5$ chiếc đầu tiên là: $5x$ (đồng).",
                        "Số tiền mua $5$ chiếc tiếp theo (từ chiếc thứ $6$ đến chiếc thứ $10$) là: $5(x - 30\\,000)$ (đồng).",
                        st(
                            "Giá mỗi chiếc từ chiếc thứ $11$ trở đi là: $(100\\% - 20\\%)(x - 30\\,000) = 0{,}8(x - 30\\,000)$ (đồng). "
                            "Số tiền mua $6$ chiếc còn lại (từ chiếc thứ $11$ đến chiếc thứ $16$) là: $6 \\cdot 0{,}8(x - 30\\,000) = 4{,}8(x - 30\\,000)$ (đồng).",
                            0.25,
                        ),
                        st(
                            "Vì tổng số tiền bác Lan phải trả là $3\\,110\\,000$ đồng nên ta có phương trình: "
                            "$5x + 5(x - 30\\,000) + 4{,}8(x - 30\\,000) = 3\\,110\\,000$.",
                            0.25,
                        ),
                        "$5x + 9{,}8(x - 30\\,000) = 3\\,110\\,000$",
                        "$14{,}8x - 294\\,000 = 3\\,110\\,000$",
                        "$14{,}8x = 3\\,404\\,000$",
                        st(
                            "$x = 230\\,000$ (thỏa mãn điều kiện). "
                            "Vậy giá niêm yết của mỗi chiếc bánh pizza là $230\\,000$ đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi số tiền bác An phải trả (khi chưa tính thuế VAT) cho mặt hàng thứ nhất và mặt hàng thứ hai lần lượt là "
                            "$x$ (đồng) và $y$ (đồng), với $0 < x, y < 1\\,500\\,000$.",
                            0.25,
                        ),
                        "Tổng số tiền hai mặt hàng khi chưa tính thuế VAT là: $1\\,650\\,000 - 150\\,000 = 1\\,500\\,000$ (đồng), "
                        "nên ta có phương trình: $x + y = 1\\,500\\,000$ (1).",
                        st(
                            "Tổng số tiền thuế VAT của hai mặt hàng là $150\\,000$ đồng, nên ta có phương trình: "
                            "$12\\%x + 9\\%y = 150\\,000$, hay $0{,}12x + 0{,}09y = 150\\,000$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} x + y = 1\\,500\\,000 \\\\ 0{,}12x + 0{,}09y = 150\\,000 \\end{cases}$.",
                            0.25,
                        ),
                        "Nhân hai vế của (1) với $0{,}09$ rồi trừ vế theo vế với (2): "
                        "$0{,}03x = 150\\,000 - 135\\,000 = 15\\,000$, suy ra $x = 500\\,000$.",
                        st(
                            "Thay vào (1) ta được $y = 1\\,500\\,000 - 500\\,000 = 1\\,000\\,000$ (cả hai giá trị đều thỏa mãn điều kiện). "
                            "Vậy nếu không kể thuế VAT, bác An phải trả $500\\,000$ đồng cho mặt hàng thứ nhất và $1\\,000\\,000$ đồng cho mặt hàng thứ hai.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Theo định lí Viète, với hai nghiệm phân biệt $x_1;\\; x_2$ của phương trình $x^2 - 2x + m = 0$, ta có: "
                        "$x_1 + x_2 = 2$ và $x_1 x_2 = m$.",
                        st(
                            "Vì $x_1 = 1 - \\sqrt{3}$ nên $x_2 = 2 - x_1 = 2 - (1 - \\sqrt{3}) = 1 + \\sqrt{3}$ (rõ ràng $x_1 \\neq x_2$). "
                            "Suy ra $x_1 x_2 = (1 - \\sqrt{3})(1 + \\sqrt{3}) = 1 - 3 = -2$ (với $m = -2$ thì $\\Delta' = 1 - (-2) = 3 > 0$, thỏa mãn).",
                            0.25,
                        ),
                        st(
                            "Thay $x_1 + x_2 = 2$ và $x_1 x_2 = -2$ vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{x_1 + x_2}{x_1 x_2} + \\dfrac{2026}{x_1 + x_2 - 3} = \\dfrac{2}{-2} + \\dfrac{2026}{2 - 3} = -1 - 2026 = -2027$. "
                            "Vậy $A = -2027$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán giảm giá theo bậc \\& giảm kép", "TH", 1.0, "THCS Tô Hoàng (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán thuế VAT hai mặt hàng", "TH", 1.0, "PGD\\&ĐT Thanh Trì (2024–2025)"),
                ("III.3", "Định lí Viète: biết một nghiệm, tính biểu thức đối xứng", "VD", 0.5, "THPT Sóc Sơn – Trung Giã (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS thay $x_1 = 1 - \\sqrt{3}$ vào PT tìm $m = -2$ rồi dùng Viète vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Ở Phan Thiết và một số vùng làm nước mắm truyền thống, người dân sử dụng thùng lều bằng gỗ bời lời để ủ chượp nước mắm nhằm giữ hương vị nguyên bản. "
                "Mỗi thùng có dạng hình trụ với chiều cao $h = 2{,}5\\text{ m}$ và đường kính đáy $d = 2\\text{ m}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$, coi độ dày của thành thùng và đáy thùng không đáng kể; biết $1\\text{ m}^3 = 1\\,000\\text{ lít}$)}."
                + BR
                + "a) Tính thể tích của thùng lều trên."
                + BR
                + "b) Giả sử thùng chứa đầy nước mắm nguyên chất và giá bán niêm yết là $300\\,000$ đồng/lít. "
                "Do vụ đánh bắt được mùa nên giá bán cho lái buôn được giảm $5\\%$ so với giá niêm yết. "
                "Tính số tiền thu được khi bán hết một thùng nước mắm theo giá đã giảm."
                + BR
                + "2) Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O; R)$ ($AB < AC$). "
                "Các đường cao $AD,\\; BE,\\; CF$ cắt nhau tại $H$. Gọi $M$ là trung điểm của $BC$."
                + BR
                + "a) Chứng minh tứ giác $BCEF$ là tứ giác nội tiếp."
                + BR
                + "b) Kẻ đường kính $AK$ của đường tròn $(O; R)$ cắt $CF$ tại $N$. "
                "Chứng minh $\\triangle AEF \\backsim \\triangle ABC$ và $AH = \\dfrac{AN \\cdot BH}{CN}$."
                + BR
                + "c) Gọi $I$ là trung điểm của $EF$. Đường thẳng $AM$ cắt $EF$ tại $S$, đường thẳng $AI$ cắt $BC$ tại $P$. "
                "Chứng minh $SP \\perp BC$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.30",
                "caption": "Minh họa thùng lều hình trụ (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính đáy của thùng lều là: $R = \\dfrac{d}{2} = \\dfrac{2}{2} = 1\\text{ (m)}$.",
                        st(
                            "Thể tích của thùng lều hình trụ là: $V = \\pi R^2 h \\approx 3{,}14 \\cdot 1^2 \\cdot 2{,}5 = 7{,}85\\text{ (m}^3\\text{)}$. "
                            "Vậy thể tích của thùng lều xấp xỉ $7{,}85\\text{ m}^3$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Đổi $7{,}85\\text{ m}^3 = 7\\,850\\text{ lít}$. "
                            "Giá bán mỗi lít nước mắm sau khi giảm $5\\%$ là: $300\\,000 \\cdot (1 - 5\\%) = 285\\,000$ (đồng/lít).",
                            0.25,
                        ),
                        st(
                            "Số tiền thu được khi bán hết một thùng nước mắm là: "
                            "$7\\,850 \\cdot 285\\,000 = 2\\,237\\,250\\,000$ (đồng). "
                            "Vậy số tiền thu được xấp xỉ $2\\,237\\,250\\,000$ đồng.",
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
                            "Xét $\\triangle BEC$ vuông tại $E$ có $M$ là trung điểm của cạnh huyền $BC$ nên $MB = MC = ME = \\dfrac{BC}{2}$. "
                            "Do đó điểm $E$ thuộc đường tròn đường kính $BC$ tâm $M$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle BFC$ vuông tại $F$ có $M$ là trung điểm của cạnh huyền $BC$ nên $MB = MC = MF = \\dfrac{BC}{2}$. "
                            "Do đó điểm $F$ thuộc đường tròn đường kính $BC$ tâm $M$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $B,\\; C,\\; E,\\; F$ cùng thuộc đường tròn tâm $M$ đường kính $BC$. "
                            "Vậy tứ giác $BCEF$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $\\triangle AEF \\backsim \\triangle ABC$ (0,75đ).}",
                        st(
                            "Vì tứ giác $BCEF$ nội tiếp (theo câu 2a) nên $\\widehat{FEC} + \\widehat{ABC} = 180^\\circ$ (tổng hai góc đối của tứ giác nội tiếp).",
                            0.25,
                        ),
                        st(
                            "Mà $\\widehat{AEF} + \\widehat{FEC} = 180^\\circ$ (hai góc kề bù), suy ra $\\widehat{AEF} = \\widehat{ABC}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AEF$ và $\\triangle ABC$ có: $\\widehat{BAC}$ chung và $\\widehat{AEF} = \\widehat{ABC}$ (chứng minh trên). "
                            "Suy ra $\\triangle AEF \\backsim \\triangle ABC$ (g.g).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $AH = \\dfrac{AN \\cdot BH}{CN}$ (0,75đ).}",
                        st(
                            "Vì $AK$ là đường kính của $(O; R)$ nên $\\widehat{ACK} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                            "Xét $\\triangle ACK$ vuông tại $C$ có $\\widehat{CAK} = 90^\\circ - \\widehat{AKC}$. "
                            "Lại có $\\widehat{AKC} = \\widehat{ABC}$ (hai góc nội tiếp cùng chắn cung $AC$ của $(O; R)$), "
                            "nên $\\widehat{CAN} = \\widehat{CAK} = 90^\\circ - \\widehat{ABC}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle ABD$ vuông tại $D$ có $\\widehat{BAH} = \\widehat{BAD} = 90^\\circ - \\widehat{ABC}$, "
                            "suy ra $\\widehat{BAH} = \\widehat{CAN}$. "
                            "Mặt khác, xét $\\triangle ABE$ vuông tại $E$ và $\\triangle ACF$ vuông tại $F$, ta có "
                            "$\\widehat{ABH} = \\widehat{ABE} = 90^\\circ - \\widehat{BAC}$ và $\\widehat{ACN} = \\widehat{ACF} = 90^\\circ - \\widehat{BAC}$, "
                            "suy ra $\\widehat{ABH} = \\widehat{ACN}$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle AHB$ và $\\triangle ANC$ có $\\widehat{BAH} = \\widehat{CAN}$ và $\\widehat{ABH} = \\widehat{ACN}$ (chứng minh trên), "
                            "suy ra $\\triangle AHB \\backsim \\triangle ANC$ (g.g). "
                            "Suy ra $\\dfrac{AH}{AN} = \\dfrac{BH}{CN}$ (tỉ số các cạnh tương ứng), do đó $AH = \\dfrac{AN \\cdot BH}{CN}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì $\\triangle AEF \\backsim \\triangle ABC$ (câu 2b) và $I,\\; M$ lần lượt là trung điểm của $EF,\\; BC$ nên "
                        "$\\dfrac{AE}{AB} = \\dfrac{EF}{BC} = \\dfrac{2EI}{2BM} = \\dfrac{EI}{BM}$, lại có $\\widehat{AEI} = \\widehat{ABM}$ (vì $\\widehat{AEF} = \\widehat{ABC}$). "
                        "Suy ra $\\triangle AEI \\backsim \\triangle ABM$ (c.g.c), suy ra $\\widehat{EAI} = \\widehat{BAM}$ và $\\dfrac{AI}{AM} = \\dfrac{AE}{AB}$ (1).",
                        st(
                            "Từ $\\widehat{EAI} = \\widehat{BAM}$ (hay $\\widehat{CAP} = \\widehat{BAM}$), suy ra "
                            "$\\widehat{EAS} = \\widehat{BAC} - \\widehat{BAM} = \\widehat{BAC} - \\widehat{CAP} = \\widehat{BAP}$. "
                            "Xét $\\triangle AES$ và $\\triangle ABP$ có $\\widehat{EAS} = \\widehat{BAP}$ và $\\widehat{AES} = \\widehat{ABP}$ (do $\\widehat{AEF} = \\widehat{ABC}$), "
                            "nên $\\triangle AES \\backsim \\triangle ABP$ (g.g), suy ra $\\dfrac{AS}{AP} = \\dfrac{AE}{AB}$ (2).",
                            0.25,
                        ),
                        "Từ (1) và (2) suy ra $\\dfrac{AS}{AP} = \\dfrac{AI}{AM}$ (hay $\\dfrac{AS}{AI} = \\dfrac{AP}{AM}$). "
                        "Lại có $\\widehat{SAI} = \\widehat{PAM}$ (góc chung), nên $\\triangle ASI \\backsim \\triangle APM$ (c.g.c) và $\\triangle ASP \\backsim \\triangle AIM$ (c.g.c). "
                        "Suy ra $\\widehat{APM} = \\widehat{ASI}$ và $\\widehat{APS} = \\widehat{AMI}$.",
                        st(
                            "Mặt khác, theo câu 2a, $ME = MF = \\dfrac{BC}{2}$ nên $\\triangle MEF$ cân tại $M$, có trung tuyến $MI$ đồng thời là đường cao, "
                            "suy ra $MI \\perp EF$ tại $I$, tức $\\widehat{SIM} = 90^\\circ$. "
                            "Vì $\\widehat{ASI}$ là góc ngoài tại đỉnh $S$ của $\\triangle ISM$ nên $\\widehat{ASI} = \\widehat{SIM} + \\widehat{SMI} = 90^\\circ + \\widehat{AMI}$. "
                            "Do đó $\\widehat{SPM} = \\widehat{APM} - \\widehat{APS} = \\widehat{ASI} - \\widehat{AMI} = 90^\\circ$. "
                            "Vì $P,\\; M \\in BC$ nên $SP \\perp BC$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Thể tích hình trụ thực tế (thùng lều nước mắm)", "NB", 0.5, "PGD\\&ĐT Hai Bà Trưng (2024–2025)"),
                ("IV.1b", "Đổi đơn vị $\\text{m}^3 \\to \\text{lít}$ và tính tiền sau giảm giá", "TH", 0.5, "PGD\\&ĐT Hai Bà Trưng (2024–2025)"),
                ("IV.2a", "Chứng minh tứ giác $BCEF$ nội tiếp (đường kính $BC$)", "TH", 1.0, "THCS Kim Giang (2025–2026)"),
                ("IV.2b", "Chứng minh $\\triangle AEF \\backsim \\triangle ABC$ và hệ thức tỉ lệ", "VD", 1.5, "THCS Kim Giang (2025–2026)"),
                ("IV.2c", "Chứng minh $SP \\perp BC$ qua đồng dạng \\& đường trung tuyến", "VDC", 0.5, "THCS Kim Giang (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý c HS chứng minh tứ giác $SIPM$ nội tiếp suy ra $\\widehat{SPM} = \\widehat{SIM} = 90^\\circ$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một cửa hàng bán giày thể thao đang bán mỗi đôi giày với giá $1\\,500\\,000$ đồng và bán được $100$ đôi mỗi tháng. "
                "Qua khảo sát thị trường, chủ cửa hàng nhận thấy cứ mỗi lần giảm giá bán $10\\,000$ đồng trên mỗi đôi thì số lượng giày bán ra tăng thêm $5$ đôi mỗi tháng. "
                "Tuy nhiên, do hạn chế nguồn hàng, số lượng giày bán ra mỗi tháng không vượt quá $140$ đôi. "
                "Biết rằng chi phí nhập mỗi đôi giày là $1\\,100\\,000$ đồng và các chi phí cố định khác không đổi. "
                "Hỏi cửa hàng nên bán mỗi đôi giày với giá bao nhiêu tiền để đạt lợi nhuận lớn nhất?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi $x$ là số lần giảm giá $10\\,000$ đồng trên mỗi đôi giày ($x \\ge 0$). "
                        "Khi đó giá bán mỗi đôi giày là $1\\,500 - 10x$ (nghìn đồng) và số đôi giày bán ra mỗi tháng là $100 + 5x$ (đôi).",
                        "Do số lượng giày bán ra không vượt quá $140$ đôi mỗi tháng nên $100 + 5x \\le 140$, suy ra $5x \\le 40$, suy ra $0 \\le x \\le 8$.",
                        st(
                            "Lợi nhuận trên mỗi đôi giày là: $(1\\,500 - 10x) - 1\\,100 = 400 - 10x$ (nghìn đồng). "
                            "Tổng lợi nhuận thu được mỗi tháng (chưa trừ chi phí cố định không đổi, tính theo nghìn đồng) là: "
                            "$L(x) = (400 - 10x)(100 + 5x) = -50x^2 + 1\\,000x + 40\\,000 = 45\\,000 - 50(10 - x)^2$.",
                            0.25,
                        ),
                        "Vì $0 \\le x \\le 8$ nên $10 - x \\ge 10 - 8 = 2 > 0$, suy ra $(10 - x)^2 \\ge 4$, "
                        "suy ra $-50(10 - x)^2 \\le -200$.",
                        "Do đó $L(x) \\le 45\\,000 - 200 = 44\\,800$ (nghìn đồng) $= 44\\,800\\,000$ (đồng).",
                        st(
                            "Dấu ``$=$'' xảy ra khi $10 - x = 2$, tức $x = 8$ (thỏa mãn điều kiện $0 \\le x \\le 8$; khi đó bán đúng $140$ đôi). "
                            "Vậy cửa hàng nên bán mỗi đôi giày với giá $1\\,500\\,000 - 8 \\cdot 10\\,000 = 1\\,420\\,000$ đồng để đạt lợi nhuận lớn nhất.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu lợi nhuận hàm bậc hai trên miền bị chặn ($0 \\le x \\le 8$)", "VDC", 0.5, "THCS Thạch Thất (2025–2026)"),
            ],
            "note": "Lưu ý: Cực đại tự do nằm tại $x = 10$ (ngoài miền $0 \\le x \\le 8$); HS không xét điều kiện chặn $140$ đôi và kết luận giá $1\\,400\\,000$ đồng chỉ cho tối đa 0,25đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(1, DATA)
