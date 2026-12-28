#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 09 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_09.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-09/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Mặt bàn hình tròn nới rộng bằng hình chữ nhật ở giữa
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.66, line width=0.85pt]
  % Hai nửa hình tròn bán kính r = 1.0 ở hai đầu và hình chữ nhật ở giữa rộng 1.85
  \fill[brown!12] (-0.92,1.0) arc (90:270:1.0) -- (0.92,-1.0) arc (-90:90:1.0) -- cycle;
  \fill[brown!24] (-0.92,-1.0) rectangle (0.92,1.0);
  % Viền ngoài
  \draw (-0.92,1.0) arc (90:270:1.0);
  \draw (0.92,-1.0) arc (-90:90:1.0);
  \draw (-0.92,1.0) -- (0.92,1.0);
  \draw (-0.92,-1.0) -- (0.92,-1.0);
  % Hai đường ghép (đường kính AB)
  \draw (-0.92,-1.0) -- (-0.92,1.0);
  \draw (0.92,-1.0) -- (0.92,1.0);
  % Nhãn A, B
  \fill (-0.92,1.0) circle (1.3pt) node[above] {$A$};
  \fill (-0.92,-1.0) circle (1.3pt) node[below] {$B$};
  % Kích thước AB = 1,2 m
  \draw[<->, >=stealth, line width=0.6pt] (-2.30,-1.0) -- (-2.30,1.0)
    node[midway, left, font=\footnotesize] {$1{,}2\text{ m}$};
  \draw[densely dotted, line width=0.5pt] (-0.92,1.0) -- (-2.36,1.0);
  \draw[densely dotted, line width=0.5pt] (-0.92,-1.0) -- (-2.36,-1.0);
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình minh họa Bài V: Hộp kĩ thuật 60 cm x 90 cm trong góc tường và tấm vách
# ---------------------------------------------------------------------------
HINH_V = r"""\begin{tikzpicture}[scale=0.62, line width=0.85pt]
  % Hai khu vực lưu trữ đồ (phần tô đậm)
  \fill[gray!28] (0,1.2) -- (0,2.55) -- (1.8,1.2) -- cycle;
  \fill[gray!28] (1.8,0) -- (3.4,0) -- (1.8,1.2) -- cycle;
  % Hộp kĩ thuật ở góc tường
  \fill[white] (0,0) rectangle (1.8,1.2);
  \draw[line width=0.9pt] (0,0) rectangle (1.8,1.2);
  \node[font=\footnotesize] at (0.9,0.6) {Hộp KT};
  % Hai bức tường vuông góc
  \draw[line width=1.2pt] (0,2.9) -- (0,0) -- (3.8,0);
  % Kí hiệu góc vuông ở góc tường
  \draw[line width=0.55pt] (0,0.22) -- (0.22,0.22) -- (0.22,0);
  % Tấm vách đi qua góc (1.8, 1.2) và tựa vào hai bức tường
  \draw[line width=1.05pt] (0,2.55) -- (3.4,0);
  \node[above right, font=\footnotesize] at (1.55,1.48) {Tấm vách};
  % Nhãn kích thước hộp KT
  \node[left, font=\scriptsize] at (0,0.6) {$60\text{ cm}$};
  \node[below, font=\scriptsize] at (0.9,0) {$90\text{ cm}$};
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python (E = -100°)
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

    R = 2.8
    O = (0.0, 0.0)
    A = (-R, 0.0)
    B = (R, 0.0)
    M = (R / 2.0, 0.0)
    C = (R / 2.0, R * math.sqrt(3.0) / 2.0)
    D = (R / 2.0, -R * math.sqrt(3.0) / 2.0)
    E = (R * math.cos(math.radians(-100)), R * math.sin(math.radians(-100)))
    H = foot(C, A, E)
    F = foot(A, C, E)
    I = intersect(M, F, D, E)

    # Tự kiểm chứng tất cả tính chất hình học trước khi sinh TikZ
    assert dist(E, A) > dist(E, D)
    K_ac = ((A[0] + C[0]) / 2.0, (A[1] + C[1]) / 2.0)
    r_ac = dist(A, C) / 2.0
    for P in (M, F, H):
        assert abs(dist(P, K_ac) - r_ac) < 1e-9
    assert abs(dist(M, C) * dist(M, D) - 3.0 * R * R / 4.0) < 1e-9
    assert abs(cross(sub(F, M), sub(H, C))) < 1e-9
    assert cross(sub(E, C), sub(M, C)) * cross(sub(E, C), sub(H, C)) < 0
    assert abs(dist(E, I) - dist(E, F)) < 1e-9

    pts = {
        "O": (O[0], O[1], "above left"),
        "A": (A[0], A[1], "left"),
        "B": (B[0], B[1], "right"),
        "M": (M[0], M[1], "below right"),
        "C": (C[0], C[1], "above right"),
        "D": (D[0], D[1], "below right"),
        "E": (E[0], E[1], "below"),
        "H": (H[0], H[1], "above"),
        "F": (F[0], F[1], "below right"),
        "I": (I[0], I[1], "below left"),
    }
    segs = [
        ("A", "B"),
        ("C", "D"),
        ("A", "E"),
        ("C", "E"),
        ("C", "H"),
        ("A", "F"),
        ("M", "I"),
        ("D", "I"),
    ]
    dashed = [
        ("A", "C"),
        ("O", "C"),
        ("B", "C"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(C, M, B, 0.16),
            "  " + vg(C, H, E, 0.16),
            "  " + vg(A, F, C, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.90, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 09
# ---------------------------------------------------------------------------
BANG_I1 = (
    "\\par\\begin{center}\\small\n"
    "\\begin{tabular}{|c|c|c|c|c|c|}\n\\hline\n"
    "\\textbf{Nhóm điểm (điểm)} & $[0; 2)$ & $[2; 4)$ & $[4; 6)$ & $[6; 8)$ & $[8; 10]$ \\\\ \\hline\n"
    "\\textbf{Tần số tương đối (\\%)} & $2$ & $10$ & $24$ & $?$ & $28$ \\\\ \\hline\n"
    "\\end{tabular}\\end{center}"
)

DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 09 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Điểm khảo sát môn Toán của toàn bộ học sinh khối 9 một trường THCS được thống kê trong bảng tần số tương đối ghép nhóm sau:"
                + BANG_I1
                + "\n"
                "a) Tìm tần số tương đối của nhóm $[6; 8)$."
                + BR
                + "b) Biết số học sinh trong nhóm $[2; 4)$ là $5$ em. Tính số học sinh khối 9 đạt điểm giỏi "
                "(điểm từ $8$ trở lên được tính là đạt điểm giỏi)."
                + BR
                + "2) Một túi đựng $4$ viên bi có cùng khối lượng và kích thước, được đánh số $1;\\; 2;\\; 3;\\; 4$. "
                "Lấy ngẫu nhiên lần lượt $2$ viên bi từ túi đó, viên bi lấy ra lần đầu không trả lại vào túi. "
                "Mô tả không gian mẫu của phép thử và tính xác suất để lấy được $2$ viên bi mà tổng hai số trên hai viên bi đó là số lẻ."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Vì tổng các tần số tương đối bằng $100\\%$ nên tần số tương đối của nhóm $[6; 8)$ là: "
                            "$100\\% - (2\\% + 10\\% + 24\\% + 28\\%) = 36\\%$. "
                            "Vậy tần số tương đối của nhóm $[6; 8)$ là $36\\%$.",
                            0.5,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Vì nhóm $[2; 4)$ có $5$ học sinh và chiếm $10\\%$ nên tổng số học sinh khối 9 tham gia khảo sát là: "
                            "$N = 5 : 10\\% = 50$ (học sinh).",
                            0.25,
                        ),
                        st(
                            "Số học sinh khối 9 đạt điểm giỏi (thuộc nhóm $[8; 10]$, chiếm $28\\%$) là: "
                            "$50 \\cdot 28\\% = 14$ (học sinh). Vậy có $14$ học sinh khối 9 đạt điểm giỏi.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Không gian mẫu của phép thử là tập hợp các cặp số có thứ tự $(a; b)$ với $a, b \\in \\{1; 2; 3; 4\\}$ và $a \\neq b$: "
                            "$\\Omega = \\{(1; 2),\\; (1; 3),\\; (1; 4),\\; (2; 1),\\; (2; 3),\\; (2; 4),\\; (3; 1),\\; (3; 2),\\; (3; 4),\\; (4; 1),\\; (4; 2),\\; (4; 3)\\}$. "
                            "Số phần tử của không gian mẫu là $n(\\Omega) = 12$ (các kết quả đồng khả năng).",
                            0.25,
                        ),
                        st(
                            "Gọi $A$ là biến cố: ``Tổng hai số trên hai viên bi lấy ra là số lẻ''. "
                            "Các kết quả thuận lợi cho biến cố $A$ là: "
                            "$(1; 2),\\; (1; 4),\\; (2; 1),\\; (2; 3),\\; (3; 2),\\; (3; 4),\\; (4; 1),\\; (4; 3)$, suy ra $n(A) = 8$. "
                            "Xác suất của biến cố $A$ là: $P(A) = \\dfrac{8}{12} = \\dfrac{2}{3}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Tìm tần số tương đối còn thiếu từ tổng $100\\%$", "NB", 0.5, "THCS Trưng Vương (2024–2025)"),
                ("I.1b", "Tìm cỡ mẫu từ nhóm $[2; 4)$ và tính số HS đạt điểm giỏi", "TH", 0.5, "THCS Trưng Vương (2024–2025)"),
                ("I.2", "Mô tả không gian mẫu rút lần lượt không hoàn lại \\& tính xác suất", "NB", 0.5, "THCS Tản Hồng L3 (2025–2026)"),
            ],
            "note": "Câu I.2: HS liệt kê không gian mẫu dạng tổ hợp không phân biệt thứ tự (6 kết quả, 4 thuận lợi) vẫn ra $P = 2/3$, nhưng cần trừ 0,25đ nếu mô tả sai phép thử \"lần lượt\".",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} - 3}{\\sqrt{x}}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} - \\dfrac{2}{\\sqrt{x} - 2} + \\dfrac{2\\sqrt{x} + 4}{x - 4}$ "
                "với $x > 0;\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = 25$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2}$."
                + BR
                + "3) Đặt $P = A \\cdot B$. Tìm tất cả các giá trị của $x$ để $\\sqrt{P} < \\dfrac{2}{3}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = 25$ (thỏa mãn điều kiện $x > 0;\\; x \\neq 4$) vào biểu thức $A$, ta được: "
                            "$A = \\dfrac{\\sqrt{25} - 3}{\\sqrt{25}} = \\dfrac{5 - 3}{5} = \\dfrac{2}{5}$. "
                            "Vậy khi $x = 25$ thì $A = \\dfrac{2}{5}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x > 0;\\; x \\neq 4$, ta có: "
                            "$B = \\dfrac{\\sqrt{x}(\\sqrt{x} - 2) - 2(\\sqrt{x} + 2) + 2\\sqrt{x} + 4}{(\\sqrt{x} + 2)(\\sqrt{x} - 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{x - 2\\sqrt{x} - 2\\sqrt{x} - 4 + 2\\sqrt{x} + 4}{(\\sqrt{x} + 2)(\\sqrt{x} - 2)} "
                            "= \\dfrac{x - 2\\sqrt{x}}{(\\sqrt{x} + 2)(\\sqrt{x} - 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 2)}{(\\sqrt{x} + 2)(\\sqrt{x} - 2)} "
                            "= \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Với $x > 0;\\; x \\neq 4$, ta có: "
                        "$P = A \\cdot B = \\dfrac{\\sqrt{x} - 3}{\\sqrt{x}} \\cdot \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} = \\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 2}$.",
                        st(
                            "Điều kiện để $\\sqrt{P}$ xác định là $P \\ge 0$. "
                            "Vì $\\sqrt{x} + 2 > 0$ với mọi $x > 0$ nên $P \\ge 0$ khi $\\sqrt{x} - 3 \\ge 0$, suy ra $\\sqrt{x} \\ge 3$, suy ra $x \\ge 9$ (thỏa mãn $x > 0;\\; x \\neq 4$).",
                            0.25,
                        ),
                        "Với $x \\ge 9$, ta có $\\sqrt{P} < \\dfrac{2}{3}$ khi $P < \\dfrac{4}{9}$, tức là $\\dfrac{\\sqrt{x} - 3}{\\sqrt{x} + 2} < \\dfrac{4}{9}$.",
                        "Vì $9(\\sqrt{x} + 2) > 0$ nên nhân hai vế với $9(\\sqrt{x} + 2)$ ta được: "
                        "$9(\\sqrt{x} - 3) < 4(\\sqrt{x} + 2)$, suy ra $9\\sqrt{x} - 27 < 4\\sqrt{x} + 8$, suy ra $5\\sqrt{x} < 35$, suy ra $\\sqrt{x} < 7$, suy ra $x < 49$.",
                        st(
                            "Kết hợp với điều kiện $x \\ge 9$, ta được $9 \\le x < 49$. "
                            "Vậy các giá trị của $x$ cần tìm là $9 \\le x < 49$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = 25$", "NB", 0.25, "PGD\\&ĐT Hoàn Kiếm (2024–2025)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$", "TH", 0.75, "PGD\\&ĐT Hoàn Kiếm (2024–2025)"),
                ("II.3", "Giải bất phương trình $\\sqrt{P} < \\dfrac{2}{3}$ (kèm ĐK $P \\ge 0$)", "VD", 0.5, "PGD\\&ĐT Hoàn Kiếm (2024–2025)"),
            ],
            "note": "Câu II.3: Nếu HS quên đặt điều kiện $P \\ge 0$ (ra $0 < x < 49,\\; x \\neq 4$) thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Lúc $9$ giờ một ca nô chạy xuôi dòng từ bến $A$ đến bến $B$. Khi đến bến $B$, ca nô nghỉ $30$ phút "
                "rồi chạy ngược dòng trở về đến bến $A$ lúc $11$ giờ $18$ phút cùng ngày. "
                "Tính vận tốc của ca nô khi nước yên lặng, biết khoảng cách giữa hai bến $A$ và $B$ là $16\\text{ km}$ "
                "và vận tốc dòng nước là $2\\text{ km/h}$ \\textit{(giả định vận tốc của ca nô khi nước yên lặng và vận tốc dòng nước không đổi)}."
                + BR
                + "2) Hai người thợ cùng quét sơn một tòa nhà trong $12$ ngày thì xong công việc. "
                "Tuy nhiên thực tế hai người làm cùng nhau trong $4$ ngày thì người thứ nhất được chuyển đi làm công việc khác, "
                "người thứ hai làm một mình trong $14$ ngày nữa mới xong công việc. "
                "Hỏi nếu làm riêng thì mỗi người hoàn thành công việc đó trong bao nhiêu ngày \\textit{(năng suất làm việc của mỗi người không đổi)}?"
                + BR
                + "3) Cho phương trình $x^2 - 8x + 6 = 0$. Gọi $x_1;\\; x_2$ là hai nghiệm của phương trình ($x_1 < x_2$). "
                "Không giải phương trình, hãy tính giá trị của biểu thức $B = 2x_1 - \\dfrac{12}{x_1}$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi vận tốc của ca nô khi nước yên lặng là $x$ (km/h; điều kiện: $x > 2$). "
                            "Khi đó vận tốc ca nô lúc xuôi dòng là $x + 2$ (km/h) và lúc ngược dòng là $x - 2$ (km/h).",
                            0.25,
                        ),
                        "Tổng thời gian từ lúc đi đến lúc trở về (kể cả nghỉ) là: "
                        "$11\\text{ giờ }18\\text{ phút} - 9\\text{ giờ} = 2\\text{ giờ }18\\text{ phút} = 2{,}3\\text{ giờ}$. "
                        "Đổi $30\\text{ phút} = 0{,}5\\text{ giờ}$. "
                        "Thời gian ca nô thực tế di chuyển là: $2{,}3 - 0{,}5 = 1{,}8 = \\dfrac{9}{5}$ (giờ).",
                        st(
                            "Thời gian ca nô đi xuôi dòng là $\\dfrac{16}{x + 2}$ (giờ) và đi ngược dòng là $\\dfrac{16}{x - 2}$ (giờ). "
                            "Theo đề bài ta có phương trình: $\\dfrac{16}{x + 2} + \\dfrac{16}{x - 2} = \\dfrac{9}{5}$.",
                            0.25,
                        ),
                        "Quy đồng và khử mẫu (với $x > 2$): $80(x - 2) + 80(x + 2) = 9(x^2 - 4)$",
                        st(
                            "$160x = 9x^2 - 36$, suy ra $9x^2 - 160x - 36 = 0$.",
                            0.25,
                        ),
                        "Tính $\\Delta' = (-80)^2 - 9 \\cdot (-36) = 6\\,400 + 324 = 6\\,724 = 82^2 > 0$. "
                        "Phương trình có hai nghiệm phân biệt: $x_1 = \\dfrac{80 + 82}{9} = 18$ (thỏa mãn $x > 2$) "
                        "và $x_2 = \\dfrac{80 - 82}{9} = -\\dfrac{2}{9}$ (loại).",
                        st(
                            "Vậy vận tốc của ca nô khi nước yên lặng là $18\\text{ km/h}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        st(
                            "Gọi thời gian người thứ nhất và người thứ hai làm riêng để hoàn thành công việc lần lượt là $x$ (ngày) và $y$ (ngày), với $x > 12,\\; y > 12$. "
                            "Trong $1$ ngày, người thứ nhất làm được $\\dfrac{1}{x}$ công việc, người thứ hai làm được $\\dfrac{1}{y}$ công việc.",
                            0.25,
                        ),
                        "Vì hai người cùng làm trong $12$ ngày thì xong công việc nên trong $1$ ngày cả hai làm được $\\dfrac{1}{12}$ công việc, ta có phương trình: "
                        "$\\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{1}{12}$ (1).",
                        st(
                            "Thực tế người thứ nhất làm $4$ ngày, người thứ hai làm $4 + 14 = 18$ ngày thì xong công việc, ta có phương trình: "
                            "$\\dfrac{4}{x} + \\dfrac{18}{y} = 1$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} \\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{1}{12} \\\\[4pt] \\dfrac{4}{x} + \\dfrac{18}{y} = 1 \\end{cases}$. "
                            "Nhân hai vế của (1) với $4$ rồi trừ vế theo vế với (2): $\\dfrac{14}{y} = 1 - \\dfrac{4}{12} = \\dfrac{2}{3}$, suy ra $y = 21$.",
                            0.25,
                        ),
                        st(
                            "Thay $y = 21$ vào (1) ta được $\\dfrac{1}{x} = \\dfrac{1}{12} - \\dfrac{1}{21} = \\dfrac{7 - 4}{84} = \\dfrac{1}{28}$, suy ra $x = 28$ "
                            "(cả $x = 28$ và $y = 21$ đều thỏa mãn điều kiện). "
                            "Vậy nếu làm riêng, người thứ nhất hoàn thành công việc trong $28$ ngày và người thứ hai hoàn thành công việc trong $21$ ngày.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        "Xét phương trình $x^2 - 8x + 6 = 0$ có $\\Delta' = (-4)^2 - 1 \\cdot 6 = 10 > 0$, nên phương trình luôn có hai nghiệm phân biệt $x_1;\\; x_2$ ($x_1 < x_2$). "
                        "Theo định lí Viète ta có: $x_1 + x_2 = 8$ và $x_1 x_2 = 6$ (do đó $x_1 \\neq 0$).",
                        st(
                            "Vì $x_1 x_2 = 6$ nên $12 = 2 x_1 x_2$, suy ra $\\dfrac{12}{x_1} = 2x_2$. "
                            "Do đó $B = 2x_1 - \\dfrac{12}{x_1} = 2x_1 - 2x_2 = 2(x_1 - x_2)$.",
                            0.25,
                        ),
                        "Ta có $(x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1 x_2 = 8^2 - 4 \\cdot 6 = 64 - 24 = 40$. "
                        "Vì $x_1 < x_2$ nên $x_1 - x_2 < 0$, suy ra $x_1 - x_2 = -\\sqrt{40} = -2\\sqrt{10}$.",
                        st(
                            "Vậy $B = 2 \\cdot (-2\\sqrt{10}) = -4\\sqrt{10}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: chuyển động ca nô xuôi/ngược dòng có nghỉ", "TH", 1.0, "THCS Giảng Võ (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán làm chung -- làm riêng", "TH", 1.0, "PGD\\&ĐT Đống Đa L1 (2024–2025)"),
                ("III.3", "Định lí Viète: biểu thức bất đối xứng với $x_1 < x_2$", "VD", 0.5, "THCS Đống Đa L9 (2025–2026)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: Quên xét dấu $x_1 - x_2 < 0$ (ra $+4\\sqrt{10}$) trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một chiếc bàn hình tròn được ghép bởi hai nửa hình tròn có đường kính $AB = 1{,}2\\text{ m}$ "
                "\\textit{(lấy $\\pi \\approx 3{,}14$ và kết quả làm tròn đến chữ số thập phân thứ hai)}."
                + BR
                + "a) Tính diện tích mặt bàn hình tròn ban đầu."
                + BR
                + "b) Người ta muốn nới rộng mặt bàn bằng cách ghép thêm vào giữa một mặt hình chữ nhật có một kích thước là $AB$ (như hình vẽ). "
                "Hỏi kích thước còn lại của hình chữ nhật phải là bao nhiêu mét để diện tích mặt bàn tăng gấp ba lần sau khi nới?"
                + BR
                + "2) Cho đường tròn $(O; R)$ có đường kính $AB$ vuông góc với dây $CD$ tại trung điểm $M$ của $OB$. "
                "Gọi $E$ là điểm thuộc cung nhỏ $AD$ ($E \\neq A;\\; E \\neq D$) sao cho $EA > ED$. "
                "Kẻ $CH \\perp AE$ tại $H$ và $AF \\perp CE$ tại $F$."
                + BR
                + "a) Chứng minh tứ giác $CMFH$ là tứ giác nội tiếp."
                + BR
                + "b) Chứng minh $MC \\cdot MD = \\dfrac{3R^2}{4}$ và $MF /\\!/ CH$."
                + BR
                + "c) Gọi $I$ là giao điểm của hai đường thẳng $MF$ và $DE$. Chứng minh tam giác $EIF$ cân."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.24",
                "caption": "Minh họa mặt bàn sau khi nới rộng (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        "\\textbf{a) (0,5đ)} Bán kính của mặt bàn hình tròn là: $R = \\dfrac{AB}{2} = \\dfrac{1{,}2}{2} = 0{,}6\\text{ (m)}$.",
                        st(
                            "Diện tích mặt bàn hình tròn ban đầu là: "
                            "$S_1 = \\pi R^2 \\approx 3{,}14 \\cdot 0{,}6^2 = 1{,}1304 \\approx 1{,}13\\text{ (m}^2\\text{)}$. "
                            "Vậy diện tích mặt bàn ban đầu xấp xỉ $1{,}13\\text{ m}^2$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Gọi kích thước còn lại của hình chữ nhật ghép thêm là $x$ (m; $x > 0$). "
                            "Diện tích phần hình chữ nhật ghép thêm là $S_{\\text{hcn}} = AB \\cdot x = 1{,}2x\\text{ (m}^2\\text{)}$. "
                            "Để diện tích mặt bàn sau khi nới gấp ba lần ban đầu thì $S_1 + S_{\\text{hcn}} = 3S_1$, suy ra $S_{\\text{hcn}} = 2S_1$.",
                            0.25,
                        ),
                        st(
                            "Ta có $1{,}2x = 2 \\cdot \\pi \\cdot 0{,}6^2 = 0{,}72\\pi$, suy ra "
                            "$x = 0{,}6\\pi \\approx 0{,}6 \\cdot 3{,}14 = 1{,}884 \\approx 1{,}88\\text{ (m)}$. "
                            "Vậy kích thước còn lại của hình chữ nhật xấp xỉ $1{,}88\\text{ m}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $AB \\perp CD$ tại $M$, $AF \\perp CE$ tại $F$ và $CH \\perp AE$ tại $H$ nên "
                            "$\\widehat{AMC} = 90^\\circ$, $\\widehat{AFC} = 90^\\circ$ và $\\widehat{AHC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $K$ là trung điểm của đoạn thẳng $AC$. "
                            "Xét $\\triangle AMC$ vuông tại $M$ có $MK$ là đường trung tuyến ứng với cạnh huyền $AC$ nên $KA = KC = KM = \\dfrac{AC}{2}$.",
                            0.25,
                        ),
                        st(
                            "Tương tự, $\\triangle AFC$ vuông tại $F$ và $\\triangle AHC$ vuông tại $H$ có chung cạnh huyền $AC$ nên "
                            "$KF = KH = \\dfrac{AC}{2}$. Suy ra $KA = KC = KM = KF = KH = \\dfrac{AC}{2}$.",
                            0.25,
                        ),
                        st(
                            "Do đó năm điểm $A,\\; C,\\; M,\\; F,\\; H$ cùng thuộc đường tròn tâm $K$ đường kính $AC$. "
                            "Suy ra bốn điểm $C,\\; M,\\; F,\\; H$ cùng thuộc một đường tròn. Vậy tứ giác $CMFH$ là tứ giác nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $MC \\cdot MD = \\dfrac{3R^2}{4}$ (0,75đ).}",
                        st(
                            "Xét $\\triangle OCD$ có $OC = OD = R$ nên $\\triangle OCD$ cân tại $O$. "
                            "Lại có $OM \\perp CD$ tại $M$ nên đường cao $OM$ đồng thời là đường trung tuyến, suy ra $MC = MD$.",
                            0.25,
                        ),
                        st(
                            "Vì $M$ là trung điểm của $OB$ nên $OM = \\dfrac{OB}{2} = \\dfrac{R}{2}$. "
                            "Xét $\\triangle OMC$ vuông tại $M$, theo định lí Pythagore ta có: "
                            "$MC^2 = OC^2 - OM^2 = R^2 - \\left(\\dfrac{R}{2}\\right)^2 = R^2 - \\dfrac{R^2}{4} = \\dfrac{3R^2}{4}$.",
                            0.25,
                        ),
                        st(
                            "Vì $MC = MD$ nên $MC \\cdot MD = MC^2 = \\dfrac{3R^2}{4}$ (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Chứng minh $MF /\\!/ CH$ (0,75đ).}",
                        st(
                            "Xét $\\triangle OMC$ vuông tại $M$ có $\\cos\\widehat{COM} = \\dfrac{OM}{OC} = \\dfrac{R/2}{R} = \\dfrac{1}{2}$, "
                            "suy ra $\\widehat{COM} = 60^\\circ$ (hay $\\widehat{COB} = 60^\\circ$). "
                            "Trong đường tròn $(O; R)$ có $\\widehat{CAB} = \\dfrac{1}{2}\\widehat{COB} = 30^\\circ$ (góc nội tiếp và góc ở tâm cùng chắn cung nhỏ $BC$).",
                            0.25,
                        ),
                        st(
                            "Vì $AB$ là đường kính của $(O; R)$ nên $\\widehat{ACB} = 90^\\circ$, suy ra $\\widehat{CBA} = 90^\\circ - \\widehat{CAB} = 60^\\circ$. "
                            "Trong $(O; R)$ có $\\widehat{CEA} = \\widehat{CBA} = 60^\\circ$ (hai góc nội tiếp cùng chắn cung nhỏ $AC$). "
                            "Xét $\\triangle CHE$ vuông tại $H$ có $\\widehat{HCE} = 90^\\circ - \\widehat{CEA} = 30^\\circ$, hay $\\widehat{HCF} = 30^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Theo câu 2a, năm điểm $A,\\; C,\\; M,\\; F,\\; H$ cùng thuộc đường tròn đường kính $AC$, nên "
                            "$\\widehat{CFM} = \\widehat{CAM}$ (hai góc nội tiếp cùng chắn cung $CM$), suy ra $\\widehat{CFM} = \\widehat{CAB} = 30^\\circ = \\widehat{HCF}$. "
                            "Mà hai góc $\\widehat{CFM}$ và $\\widehat{HCF}$ ở vị trí so le trong (cát tuyến $CF$), suy ra $MF /\\!/ CH$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Vì $\\triangle OCD$ cân tại $O$ có đường cao $OM$ đồng thời là đường phân giác nên $\\widehat{DOM} = \\widehat{COM} = 60^\\circ$, "
                        "suy ra $\\widehat{COD} = \\widehat{COM} + \\widehat{DOM} = 120^\\circ$. "
                        "Trong $(O; R)$, ta có $\\widehat{CED} = \\dfrac{1}{2}\\widehat{COD} = 60^\\circ$ (góc nội tiếp và góc ở tâm cùng chắn cung nhỏ $CD$).",
                        st(
                            "Vì $F$ thuộc đoạn thẳng $CE$ và $E$ nằm giữa $D$ và $I$ nên $\\widehat{IEF}$ và $\\widehat{CED}$ là hai góc kề bù, "
                            "suy ra $\\widehat{IEF} = 180^\\circ - \\widehat{CED} = 180^\\circ - 60^\\circ = 120^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Lại có $\\widehat{EFI} = \\widehat{CFM} = 30^\\circ$ (hai góc đối đỉnh). "
                            "Xét $\\triangle EIF$ có $\\widehat{EIF} = 180^\\circ - \\widehat{IEF} - \\widehat{EFI} = 180^\\circ - 120^\\circ - 30^\\circ = 30^\\circ$. "
                            "Do đó $\\widehat{EIF} = \\widehat{EFI} = 30^\\circ$, suy ra $\\triangle EIF$ cân tại $E$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính diện tích mặt bàn hình tròn ($d = 1{,}2\\text{ m}$)", "NB", 0.5, "THCS Xuân La (2024–2025)"),
                ("IV.1b", "Tìm kích thước hình chữ nhật ghép thêm để diện tích gấp ba", "TH", 0.5, "THCS Xuân La (2024–2025)"),
                ("IV.2a", "Chứng minh tứ giác $CMFH$ nội tiếp (đường tròn đường kính $AC$)", "TH", 1.0, "Trường Nguyễn Tất Thành L2 (2025–2026)"),
                ("IV.2b", "Chứng minh $MC \\cdot MD = \\dfrac{3R^2}{4}$ và $MF /\\!/ CH$", "VD", 1.5, "Trường Nguyễn Tất Thành L2 (2025–2026)"),
                ("IV.2c", "Chứng minh tam giác $EIF$ cân tại $E$ qua góc $30^\\circ$--$120^\\circ$", "VDC", 0.5, "Trường Nguyễn Tất Thành L2 (2025–2026)"),
            ],
            "note": "Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm. Ý 2b HS chứng minh $\\triangle MAC \\backsim \\triangle MDB$ suy ra $MC \\cdot MD = MA \\cdot MB = \\dfrac{3R}{2} \\cdot \\dfrac{R}{2} = \\dfrac{3R^2}{4}$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Hộp kĩ thuật của một ngôi nhà được đặt trong góc tường và chiếm phần diện tích của một hình chữ nhật "
                "có chiều rộng $60\\text{ cm}$ và chiều dài $90\\text{ cm}$. Để tận dụng không gian, chủ nhà dự định lắp đặt một tấm vách thẳng "
                "sát với hộp kĩ thuật và hai đầu vách chạm vào hai bức tường vuông góc (như hình vẽ) để tạo ra hai khu vực lưu trữ đồ (phần tô đậm). "
                "Tính chiều dài của tấm vách để hai khu vực lưu trữ đồ chiếm tổng diện tích nhỏ nhất."
            ),
            "figure": {
                "tikz": HINH_V,
                "width": "0.22",
                "caption": "Minh họa hộp kĩ thuật và tấm vách (Bài V)",
            },
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Đặt cạnh hộp kĩ thuật sát bức tường đứng dài $60\\text{ cm}$ và cạnh sát bức tường ngang dài $90\\text{ cm}$ (hai kích thước có vai trò như nhau). "
                        "Gọi độ dài hai cạnh góc vuông trên hai bức tường của hai tam giác vuông tô đậm lần lượt là $x$ (cm) (phía trên cạnh $60\\text{ cm}$) "
                        "và $y$ (cm) (bên phải cạnh $90\\text{ cm}$), với $x > 0;\\; y > 0$.",
                        st(
                            "Vì hai tam giác vuông tô đậm có các cạnh góc vuông tương ứng song song nên chúng đồng dạng (g.g), suy ra "
                            "$\\dfrac{x}{60} = \\dfrac{90}{y}$, do đó $xy = 60 \\cdot 90 = 5\\,400$.",
                            0.25,
                        ),
                        "Tổng diện tích hai khu vực lưu trữ đồ là: "
                        "$S = \\dfrac{1}{2} \\cdot 90x + \\dfrac{1}{2} \\cdot 60y = 45x + 30y$ ($\\text{cm}^2$).",
                        "Ta có $(\\sqrt{45x} - \\sqrt{30y})^2 \\ge 0$, suy ra $45x + 30y \\ge 2\\sqrt{45x \\cdot 30y} = 2\\sqrt{1\\,350xy} = 2\\sqrt{1\\,350 \\cdot 5\\,400} = 2 \\cdot 2\\,700 = 5\\,400\\text{ (cm}^2\\text{)}$.",
                        "Dấu ``$=$'' xảy ra khi $\\sqrt{45x} = \\sqrt{30y}$, tức $3x = 2y$, hay $y = \\dfrac{3}{2}x$. "
                        "Thay vào $xy = 5\\,400$ ta được $\\dfrac{3}{2}x^2 = 5\\,400$, suy ra $x^2 = 3\\,600$, suy ra $x = 60\\text{ (cm)}$ (vì $x > 0$), và $y = 90\\text{ (cm)}$.",
                        st(
                            "Khi đó hai cạnh góc vuông của tam giác vuông lớn tạo bởi tấm vách và hai bức tường là $60 + 60 = 120\\text{ (cm)}$ và $90 + 90 = 180\\text{ (cm)}$. "
                            "Theo định lí Pythagore, chiều dài tấm vách là: "
                            "$L = \\sqrt{120^2 + 180^2} = \\sqrt{46\\,800} = 60\\sqrt{13}\\text{ (cm)} \\approx 216{,}33\\text{ (cm)}$. "
                            "Vậy chiều dài tấm vách cần lắp là $60\\sqrt{13}\\text{ cm}$ (xấp xỉ $216{,}33\\text{ cm}$).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu hình học thực tế bằng đồng dạng \\& bất đẳng thức AM-GM", "VDC", 0.5, "THCS Bế Văn Đàn (2025–2026)"),
            ],
            "note": "HS đặt cạnh đứng là $90\\text{ cm}$, cạnh ngang là $60\\text{ cm}$ cho kết quả $S_{\\min} = 5\\,400\\text{ cm}^2$ và $L = 60\\sqrt{13}\\text{ cm}$ hoàn toàn tương tự. Nếu HS chỉ tìm được $S_{\\min}$ mà quên tính chiều dài tấm vách $L$ chỉ cho 0,25đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(9, DATA)
