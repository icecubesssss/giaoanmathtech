#!/usr/bin/env python3
"""Đề thi thử vào lớp 10 môn Toán — Số 14 (Chuẩn Sở GD&ĐT Hà Nội, GDPT 2018).

Chạy: .venv/bin/python scripts/de_vao10_so_14.py
Xuất 2 file JSON vào inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-14/.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_20_de_vao10_common import BR, hinh_draw, st, vg, xuat_de, y


# ---------------------------------------------------------------------------
# Biểu đồ cột Bài I.1: Mức độ thường xuyên tự tập thể dục (N = 1200 HS)
# ---------------------------------------------------------------------------
BIEU_DO_I1 = (
    "\\par\\begin{center}\\adjustbox{max width=0.78\\linewidth}{"
    r"""\begin{tikzpicture}[x=1cm, y=0.0023cm, line width=0.75pt]
  \draw[gray!35, line width=0.45pt] (0,0) -- (11.2,0);
  \draw[gray!35, line width=0.45pt] (0,200) -- (11.2,200);
  \draw[gray!35, line width=0.45pt] (0,400) -- (11.2,400);
  \draw[gray!35, line width=0.45pt] (0,600) -- (11.2,600);
  \draw[gray!35, line width=0.45pt] (0,800) -- (11.2,800);
  \node[left, font=\scriptsize] at (0,0) {0};
  \node[left, font=\scriptsize] at (0,200) {200};
  \node[left, font=\scriptsize] at (0,400) {400};
  \node[left, font=\scriptsize] at (0,600) {600};
  \node[left, font=\scriptsize] at (0,800) {800};
  \draw[->, >=stealth] (0,0) -- (11.5,0);
  \draw[->, >=stealth] (0,0) -- (0,900) node[above, font=\scriptsize\bfseries] {Số học sinh};
  \filldraw[fill=cyan!55!blue!65, draw=blue!70!black] (0.55,0) rectangle (1.65,10);
  \node[above, font=\scriptsize\bfseries] at (1.1,10) {10};
  \node[below, align=center, font=\scriptsize] at (1.1,0) {Ít hơn 2\\lần/tháng};
  \filldraw[fill=cyan!55!blue!65, draw=blue!70!black] (2.75,0) rectangle (3.85,150);
  \node[above, font=\scriptsize\bfseries] at (3.3,150) {150};
  \node[below, align=center, font=\scriptsize] at (3.3,0) {2--3\\lần/tháng};
  \filldraw[fill=cyan!55!blue!65, draw=blue!70!black] (4.95,0) rectangle (6.05,755);
  \node[above, font=\scriptsize\bfseries] at (5.5,755) {755};
  \node[below, align=center, font=\scriptsize] at (5.5,0) {1--2\\lần/tuần};
  \filldraw[fill=cyan!55!blue!65, draw=blue!70!black] (7.15,0) rectangle (8.25,223);
  \node[above, font=\scriptsize\bfseries] at (7.7,223) {223};
  \node[below, align=center, font=\scriptsize] at (7.7,0) {3--5\\lần/tuần};
  \filldraw[fill=cyan!55!blue!65, draw=blue!70!black] (9.35,0) rectangle (10.45,62);
  \node[above, font=\scriptsize\bfseries] at (9.9,62) {62};
  \node[below, align=center, font=\scriptsize] at (9.9,0) {Nhiều hơn 6\\lần/tuần};
  \node[below, font=\scriptsize\bfseries] at (5.5,-300) {Mức độ thường xuyên tự tập thể dục};
\end{tikzpicture}"""
    "}\\end{center}"
)


# ---------------------------------------------------------------------------
# Hình minh họa Bài IV.1: Logo hình quạt tròn OAB (OB = 60 cm, góc AOB = 60°)
# ---------------------------------------------------------------------------
HINH_IV1 = r"""\begin{tikzpicture}[scale=0.58, line width=0.85pt]
  % Hình quạt tròn tâm O, bán kính vẽ 2.8, góc từ 60° đến 120°
  \coordinate (O) at (0,0);
  \coordinate (A) at (120:2.8);
  \coordinate (B) at (60:2.8);
  % Tô nền logo hình quạt
  \fill[teal!16] (O) -- (B) arc (60:120:2.8) -- cycle;
  % Đường viền đèn LED (cung AB và hai bán kính OA, OB)
  \draw[line width=1.0pt, teal!65!black] (O) -- (B) arc (60:120:2.8) -- cycle;
  % Cung góc ở tâm 60°
  \draw[line width=0.65pt] (60:0.65) arc (60:120:0.65);
  \node[font=\footnotesize] at (90:0.95) {$60^\circ$};
  % Nhãn đỉnh và kích thước bán kính OB = 60 cm
  \fill (O) circle (1.4pt); \node[below, font=\footnotesize] at (O) {$O$};
  \fill (A) circle (1.4pt); \node[above left, font=\footnotesize] at (A) {$A$};
  \fill (B) circle (1.4pt); \node[above right, font=\footnotesize] at (B) {$B$};
  \node[right, font=\footnotesize] at (60:1.45) {$60\text{ cm}$};
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Hình đáp án Bài IV.2: Tọa độ chính xác bằng Python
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

    def foot(p, a, b):
        ab = sub(b, a)
        t = dot(sub(p, a), ab) / dot(ab, ab)
        return add(a, mul(t, ab))

    R = 3.0
    O = (0.0, 0.0)
    B = (-R, 0.0)
    C = (R, 0.0)
    A = (-1.1, 4.2)  # tam giác ABC nhọn, AB < AC
    E = foot(C, A, B)
    D = foot(B, A, C)
    H = intersect(B, D, C, E)
    I = foot(A, B, C)
    I2 = add(I, sub(D, E))
    M = intersect(I, I2, A, B)
    N = intersect(I, I2, C, H)

    # Tự kiểm chứng hình học trước khi sinh TikZ
    assert dist(A, B) < dist(A, C)
    assert abs(dist(E, O) - R) < 1e-9 and abs(dist(D, O) - R) < 1e-9
    assert abs(dist(A, B) * dist(B, E) - dist(B, I) * dist(B, C)) < 1e-9
    assert abs(dist(A, B) * dist(B, E) + dist(A, C) * dist(C, D) - dist(B, C) ** 2) < 1e-9
    assert abs(dist(I, N) - dist(I, M)) < 1e-9
    assert abs(dist(I, E) - dist(I, M)) < 1e-9

    pts = {
        "O": (O[0], O[1], "below"),
        "A": (A[0], A[1], "above"),
        "B": (B[0], B[1], "left"),
        "C": (C[0], C[1], "right"),
        "E": (E[0], E[1], "above left"),
        "D": (D[0], D[1], "above right"),
        "H": (H[0], H[1], "left=4pt"),
        "I": (I[0], I[1], "below right"),
        "M": (M[0], M[1], "below left"),
        "N": (N[0], N[1], "above"),
    }
    segs = [
        ("A", "M"),  # gồm AB kéo dài tới M
        ("B", "C"),
        ("C", "A"),
        ("B", "D"),
        ("C", "E"),
        ("A", "I"),
        ("D", "E"),
        ("M", "N"),
    ]
    dashed = [
        ("E", "I"),
    ]
    extra = "\n".join(
        [
            f"  \\draw[line width=0.8pt] (O) circle ({R:.3f});",
            "  " + vg(A, E, C, 0.16),
            "  " + vg(A, D, B, 0.16),
            "  " + vg(A, I, C, 0.16),
        ]
    )
    return hinh_draw(pts, segs, extra=extra, scale=0.86, dashed=dashed)


HINH_IV2 = _tao_hinh_iv2()


# ---------------------------------------------------------------------------
# Dữ liệu Đề thi thử vào lớp 10 — Số 14
# ---------------------------------------------------------------------------
DATA = {
    "gioi_thieu": (
        "Đề thi thử vào lớp 10 số 14 (Chặng 2 — Phủ rộng biến thể) được tuyển chọn từ 9 đề thi thử/KSCL "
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
                "1) Sau khi khảo sát mức độ thường xuyên tự tập thể dục của học sinh tại một trường THCS, "
                "người ta thu được biểu đồ cột dưới đây:"
                + BIEU_DO_I1
                + "\n"
                "a) Tính tổng số học sinh tham gia khảo sát và xác định mức độ thường xuyên tự tập thể dục có số học sinh nhiều nhất."
                + BR
                + "b) Số học sinh tập thể dục ít nhất $1$ lần/tuần chiếm bao nhiêu phần trăm so với tổng số học sinh tham gia khảo sát? "
                "\\textit{(Kết quả làm tròn đến hàng phần trăm)}"
                + BR
                + "2) Một túi đựng $4$ viên bi có cùng khối lượng và kích thước như nhau, được đánh số $1;\\; 2;\\; 3;\\; 4$. "
                "Bạn Lan lấy ngẫu nhiên đồng thời $2$ viên bi từ trong túi. "
                "Tính xác suất của biến cố $A$: ``Tích của hai số ghi trên hai viên bi không nhỏ hơn $8$''."
            ),
            "dap_an": [
                y(
                    "1a)",
                    0.5,
                    [
                        st(
                            "Tổng số học sinh tham gia khảo sát là: $N = 10 + 150 + 755 + 223 + 62 = 1\\,200$ (học sinh).",
                            0.25,
                        ),
                        st(
                            "Mức độ thường xuyên tự tập thể dục có số học sinh nhiều nhất là mức ``$1$--$2$ lần/tuần'' (với $755$ học sinh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "1b)",
                    0.5,
                    [
                        st(
                            "Số học sinh tập thể dục ít nhất $1$ lần/tuần (gồm ba nhóm: $1$--$2$ lần/tuần, $3$--$5$ lần/tuần và nhiều hơn $6$ lần/tuần) là: "
                            "$755 + 223 + 62 = 1\\,040$ (học sinh).",
                            0.25,
                        ),
                        st(
                            "Tỉ lệ phần trăm số học sinh tập thể dục ít nhất $1$ lần/tuần so với tổng số học sinh tham gia khảo sát là: "
                            "$\\dfrac{1\\,040}{1\\,200} \\cdot 100\\% = \\dfrac{260}{3}\\% \\approx 86{,}67\\%$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.5,
                    [
                        st(
                            "Vì lấy ngẫu nhiên đồng thời $2$ viên bi có cùng khối lượng và kích thước từ $4$ viên bi đánh số $1;\\; 2;\\; 3;\\; 4$ nên không gian mẫu là: "
                            "$\\Omega = \\{\\{1; 2\\};\\; \\{1; 3\\};\\; \\{1; 4\\};\\; \\{2; 3\\};\\; \\{2; 4\\};\\; \\{3; 4\\}\\}$, "
                            "gồm $6$ kết quả có thể và đồng khả năng.",
                            0.25,
                        ),
                        "Xét tích hai số của từng cặp: $1 \\cdot 2 = 2$; $1 \\cdot 3 = 3$; $1 \\cdot 4 = 4$; $2 \\cdot 3 = 6$; $2 \\cdot 4 = 8$; $3 \\cdot 4 = 12$.",
                        st(
                            "Các kết quả thuận lợi cho biến cố $A$ (tích không nhỏ hơn $8$, tức $\\ge 8$) là $\\{2; 4\\}$ và $\\{3; 4\\}$ (gồm $2$ kết quả). "
                            "Vậy xác suất của biến cố $A$ là: $P(A) = \\dfrac{2}{6} = \\dfrac{1}{3}$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("I.1a", "Đọc biểu đồ cột: tính cỡ mẫu $N$ và xác định nhóm nhiều nhất", "NB", 0.5, "PGD\\&ĐT Ba Đình (2024–2025)"),
                ("I.1b", "Tính tỉ lệ phần trăm nhóm gộp ($\\ge 1$ lần/tuần)", "NB", 0.5, "PGD\\&ĐT Ba Đình (2024–2025)"),
                ("I.2", "Xác suất lấy đồng thời 2 viên bi có tích không nhỏ hơn $8$", "TH", 0.5, "THCS Tây Mỗ (2025–2026)"),
            ],
            "note": "Câu I.1b: HS quên cộng một trong ba cột cuối không cho điểm bước tính tỉ lệ. Câu I.2: Nếu HS liệt kê cặp có thứ tự ($12$ kết quả, $4$ kết quả thuận lợi) vẫn ra $\\dfrac{1}{3}$ và cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI II (1,5 điểm)
        # ===================================================================
        {
            "label": "Bài II.",
            "level": 2,
            "statement": (
                "\\textit{(1,5 điểm)} Cho hai biểu thức "
                "$A = \\dfrac{\\sqrt{x} + 5}{\\sqrt{x} - 2}$ và "
                "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} - \\dfrac{3}{2 - \\sqrt{x}} + \\dfrac{3\\sqrt{x} - 2}{x - 4}$ "
                "với $x \\ge 0,\\; x \\neq 4$."
                + BR
                + "1) Tính giá trị của biểu thức $A$ khi $x = \\dfrac{1}{4}$."
                + BR
                + "2) Chứng minh $B = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2}$."
                + BR
                + "3) Cho $P = A : B$. So sánh $P$ và $\\sqrt{P}$ với $x \\ge 0,\\; x \\neq 4$."
            ),
            "dap_an": [
                y(
                    "1)",
                    0.25,
                    [
                        st(
                            "Thay $x = \\dfrac{1}{4}$ (thỏa mãn điều kiện $x \\ge 0,\\; x \\neq 4$) vào biểu thức $A$, ta được $\\sqrt{x} = \\dfrac{1}{2}$ và "
                            "$A = \\dfrac{\\dfrac{1}{2} + 5}{\\dfrac{1}{2} - 2} = \\dfrac{\\dfrac{11}{2}}{-\\dfrac{3}{2}} = -\\dfrac{11}{3}$. "
                            "Vậy khi $x = \\dfrac{1}{4}$ thì $A = -\\dfrac{11}{3}$.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    0.75,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 4$, ta đổi dấu phân thức thứ hai: "
                            "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} + 2} + \\dfrac{3}{\\sqrt{x} - 2} + \\dfrac{3\\sqrt{x} - 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{\\sqrt{x}(\\sqrt{x} - 2) + 3(\\sqrt{x} + 2) + 3\\sqrt{x} - 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{x - 2\\sqrt{x} + 3\\sqrt{x} + 6 + 3\\sqrt{x} - 2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)}$",
                            0.25,
                        ),
                        st(
                            "$= \\dfrac{x + 4\\sqrt{x} + 4}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} "
                            "= \\dfrac{(\\sqrt{x} + 2)^2}{(\\sqrt{x} - 2)(\\sqrt{x} + 2)} = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2}$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Với $x \\ge 0,\\; x \\neq 4$, ta có $B = \\dfrac{\\sqrt{x} + 2}{\\sqrt{x} - 2} \\neq 0$ (vì $\\sqrt{x} + 2 > 0$), do đó: "
                            "$P = A : B = \\dfrac{\\sqrt{x} + 5}{\\sqrt{x} - 2} \\cdot \\dfrac{\\sqrt{x} - 2}{\\sqrt{x} + 2} = \\dfrac{\\sqrt{x} + 5}{\\sqrt{x} + 2} = 1 + \\dfrac{3}{\\sqrt{x} + 2}$.",
                            0.25,
                        ),
                        "Với mọi $x \\ge 0,\\; x \\neq 4$, ta có $\\sqrt{x} \\ge 0$, suy ra $\\sqrt{x} + 2 \\ge 2 > 0$, nên $\\dfrac{3}{\\sqrt{x} + 2} > 0$, "
                        "do đó $P = 1 + \\dfrac{3}{\\sqrt{x} + 2} > 1 > 0$ (nên $\\sqrt{P}$ xác định và $\\sqrt{P} > 1$).",
                        st(
                            "Xét hiệu $P - \\sqrt{P} = \\sqrt{P}(\\sqrt{P} - 1)$. Vì $\\sqrt{P} > 1 > 0$ và $\\sqrt{P} - 1 > 0$ nên $P - \\sqrt{P} > 0$, "
                            "suy ra $P > \\sqrt{P}$. Vậy $P > \\sqrt{P}$ với mọi $x \\ge 0,\\; x \\neq 4$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("II.1", "Tính giá trị biểu thức căn thức tại $x = \\dfrac{1}{4}$", "NB", 0.25, "THCS Phúc Diễn (2025–2026)"),
                ("II.2", "Chứng minh rút gọn biểu thức $B$ (có đổi dấu $2 - \\sqrt{x}$)", "TH", 0.75, "THCS Phúc Diễn (2025–2026)"),
                ("II.3", "So sánh $P$ và $\\sqrt{P}$ bằng đánh giá $P > 1$", "VD", 0.5, "THCS Phúc Diễn (2025–2026)"),
            ],
            "note": "Câu II.3: HS không chỉ ra $P > 0$ để $\\sqrt{P}$ xác định (hoặc không chứng minh $P > 1$) thì trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI III (2,5 điểm)
        # ===================================================================
        {
            "label": "Bài III.",
            "level": 2,
            "statement": (
                "\\textit{(2,5 điểm)}\n\n"
                "1) Một công ty trích một khoản tiền cố định để thưởng Tết cho nhân viên. Ban đầu có $25$ nhân viên đủ điều kiện nhận thưởng. "
                "Trước ngày tổng kết, có $5$ nhân viên nghỉ việc nên số người nhận thưởng giảm, trong khi tổng quỹ thưởng không thay đổi. "
                "Vì vậy, mỗi nhân viên còn lại được nhận thêm $1\\,500\\,000$ đồng so với dự kiến ban đầu. "
                "Tính số tiền thưởng ban đầu dự kiến cho mỗi nhân viên \\textit{(biết số tiền thưởng của mỗi nhân viên là như nhau)}."
                + BR
                + "2) Hai công nhân làm chung một công việc thì sau $5$ giờ $50$ phút sẽ hoàn thành xong công việc. "
                "Sau khi làm chung $5$ giờ thì người thứ nhất đi làm việc khác trong khi người thứ hai vẫn tiếp tục làm trong $2$ giờ nữa mới hoàn thành xong công việc. "
                "Hỏi nếu làm riêng thì mỗi người phải mất bao nhiêu thời gian để hoàn thành xong công việc? "
                "\\textit{(Giả thiết năng suất làm việc của mỗi người không đổi)}"
                + BR
                + "3) Cho phương trình $x^2 - 5x + 2 = 0$. Không giải phương trình, gọi $x_1;\\; x_2$ là hai nghiệm của phương trình. "
                "Hãy tính giá trị của biểu thức $M = x_1^2 + x_2^2$."
            ),
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "Gọi số tiền thưởng ban đầu dự kiến cho mỗi nhân viên là $x$ (đồng; điều kiện: $x > 0$).",
                            0.25,
                        ),
                        "Tổng số tiền quỹ thưởng theo dự kiến ban đầu là: $25x$ (đồng).",
                        st(
                            "Số nhân viên thực tế còn lại là: $25 - 5 = 20$ (nhân viên). "
                            "Thực tế mỗi nhân viên nhận được $x + 1\\,500\\,000$ (đồng), nên tổng quỹ thưởng là $20(x + 1\\,500\\,000)$ (đồng).",
                            0.25,
                        ),
                        st(
                            "Vì tổng quỹ thưởng không thay đổi nên ta có phương trình: "
                            "$25x = 20(x + 1\\,500\\,000)$.",
                            0.25,
                        ),
                        "$25x = 20x + 30\\,000\\,000$",
                        "$5x = 30\\,000\\,000$",
                        st(
                            "$x = 6\\,000\\,000$ (thỏa mãn điều kiện). "
                            "Vậy số tiền thưởng ban đầu dự kiến cho mỗi nhân viên là $6\\,000\\,000$ đồng.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2)",
                    1.0,
                    [
                        "Đổi $5\\text{ giờ } 50\\text{ phút} = 5 + \\dfrac{50}{60} = \\dfrac{35}{6}$ (giờ).",
                        st(
                            "Gọi thời gian làm riêng để hoàn thành công việc của người thứ nhất và người thứ hai lần lượt là $x$ (giờ) và $y$ (giờ), "
                            "với $x > \\dfrac{35}{6},\\; y > \\dfrac{35}{6}$.",
                            0.25,
                        ),
                        "Trong $1$ giờ, người thứ nhất làm được $\\dfrac{1}{x}$ công việc, người thứ hai làm được $\\dfrac{1}{y}$ công việc, "
                        "và cả hai người làm chung được $\\dfrac{6}{35}$ công việc, nên ta có phương trình: $\\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{6}{35}$ (1).",
                        st(
                            "Khi làm chung $5$ giờ rồi người thứ hai làm thêm $2$ giờ thì người thứ nhất làm trong $5$ giờ, người thứ hai làm trong $5 + 2 = 7$ giờ "
                            "và hoàn thành xong công việc, nên ta có phương trình: $\\dfrac{5}{x} + \\dfrac{7}{y} = 1$ (2).",
                            0.25,
                        ),
                        st(
                            "Từ (1) và (2) ta có hệ phương trình: "
                            "$\\begin{cases} \\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{6}{35} \\\\ \\dfrac{5}{x} + \\dfrac{7}{y} = 1 \\end{cases}$. "
                            "Nhân hai vế của (1) với $5$ được $\\dfrac{5}{x} + \\dfrac{5}{y} = \\dfrac{30}{35} = \\dfrac{6}{7}$. "
                            "Trừ vế theo vế với (2) ta được $\\dfrac{2}{y} = 1 - \\dfrac{6}{7} = \\dfrac{1}{7}$, suy ra $y = 14$.",
                            0.25,
                        ),
                        st(
                            "Thay $y = 14$ vào (1) ta được $\\dfrac{1}{x} = \\dfrac{6}{35} - \\dfrac{1}{14} = \\dfrac{12 - 5}{70} = \\dfrac{1}{10}$, suy ra $x = 10$ "
                            "(cả hai giá trị $x = 10$ và $y = 14$ đều thỏa mãn điều kiện). "
                            "Vậy nếu làm riêng, người thứ nhất làm xong công việc trong $10$ giờ và người thứ hai làm xong trong $14$ giờ.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "3)",
                    0.5,
                    [
                        st(
                            "Xét phương trình $x^2 - 5x + 2 = 0$ (có $a = 1,\\; b = -5,\\; c = 2$). "
                            "Ta có $\\Delta = (-5)^2 - 4 \\cdot 1 \\cdot 2 = 25 - 8 = 17 > 0$, nên phương trình có hai nghiệm phân biệt $x_1;\\; x_2$. "
                            "Theo định lí Viète, ta có: $x_1 + x_2 = 5$ và $x_1 x_2 = 2$.",
                            0.25,
                        ),
                        st(
                            "Ta có: $M = x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = 5^2 - 2 \\cdot 2 = 25 - 4 = 21$. "
                            "Vậy $M = 21$.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("III.1", "Lập phương trình: bài toán chia quỹ thưởng cố định", "TH", 1.0, "THCS Nghĩa Tân (2025–2026)"),
                ("III.2", "Lập hệ phương trình: bài toán làm chung -- làm riêng", "TH", 1.0, "THCS Giảng Võ (2025–2026)"),
                ("III.3", "Định lí Viète: kiểm $\\Delta > 0$ và tính $x_1^2 + x_2^2$", "VD", 0.5, "THCS Cát Quế B (2024–2025)"),
            ],
            "note": "Câu III.1–III.2: Thiếu điều kiện hoặc đơn vị của ẩn trừ 0,25đ. Câu III.3: HS không kiểm $\\Delta > 0$ trước khi dùng Viète trừ 0,25đ.",
        },
        # ===================================================================
        # BÀI IV (4,0 điểm)
        # ===================================================================
        {
            "label": "Bài IV.",
            "level": 3,
            "statement": (
                "\\textit{(4,0 điểm)}\n\n"
                "1) Một logo có dạng hình quạt tròn với bán kính $OB = 60\\text{ cm}$ và góc ở tâm $\\widehat{AOB} = 60^\\circ$ (hình bên). "
                "\\textit{(Lấy $\\pi \\approx 3{,}14$, coi phần dây thừa và hao hụt khi gắn đèn không đáng kể)}."
                + BR
                + "a) Hãy tính diện tích của logo đó."
                + BR
                + "b) Người ta muốn gắn một dây đèn LED xung quanh toàn bộ đường viền của logo để trang trí nhân dịp đón năm mới. "
                "Biết giá tiền để mua $1$ mét dây đèn LED là $350\\,000$ đồng, hỏi số tiền mua dây đèn là bao nhiêu nghìn đồng?"
                + BR
                + "2) Cho tam giác $ABC$ nhọn ($AB < AC$). Đường tròn $(O)$ đường kính $BC$ cắt các cạnh $AB,\\; AC$ lần lượt tại $E$ và $D$ "
                "($E \\neq B,\\; D \\neq C$); $BD$ cắt $CE$ tại $H$, $AH$ cắt $BC$ tại $I$ ($I \\in BC$)."
                + BR
                + "a) Chứng minh tứ giác $AEHD$ nội tiếp."
                + BR
                + "b) Chứng minh $AB \\cdot BE = BI \\cdot BC$, từ đó suy ra $AB \\cdot BE + AC \\cdot CD = BC^2$."
                + BR
                + "c) Từ $I$ kẻ đường thẳng song song với $DE$, cắt đường thẳng $AB$ tại $M$ và cắt $CH$ tại $N$. Chứng minh $IN = IM$."
            ),
            "figure": {
                "tikz": HINH_IV1,
                "width": "0.18",
                "caption": "Minh họa logo hình quạt tròn (Bài IV.1)",
            },
            "hinh_da": HINH_IV2,
            "dap_an": [
                y(
                    "1)",
                    1.0,
                    [
                        st(
                            "\\textbf{a) (0,5đ)} Diện tích của logo hình quạt tròn (bán kính $R = 60\\text{ cm}$, góc ở tâm $n = 60^\\circ$) là: "
                            "$S = \\dfrac{\\pi R^2 n}{360} \\approx \\dfrac{3{,}14 \\cdot 60^2 \\cdot 60}{360} = 1\\,884\\text{ (cm}^2\\text{)}$. "
                            "Vậy diện tích của logo xấp xỉ $1\\,884\\text{ cm}^2$.",
                            0.5,
                        ),
                        st(
                            "\\textbf{b) (0,5đ)} Độ dài cung tròn $AB$ là: "
                            "$l = \\dfrac{\\pi R n}{180} \\approx \\dfrac{3{,}14 \\cdot 60 \\cdot 60}{180} = 62{,}8\\text{ (cm)}$. "
                            "Độ dài toàn bộ đường viền của logo (gồm cung $AB$ và hai bán kính $OA,\\; OB$) là: "
                            "$C = l + 2R \\approx 62{,}8 + 2 \\cdot 60 = 182{,}8\\text{ (cm)} = 1{,}828\\text{ (m)}$.",
                            0.25,
                        ),
                        st(
                            "Số tiền mua dây đèn LED (giá $350$ nghìn đồng/mét) là: "
                            "$1{,}828 \\cdot 350 = 639{,}8$ (nghìn đồng). "
                            "Vậy số tiền mua dây đèn LED xấp xỉ $639{,}8$ nghìn đồng (tức $639\\,800$ đồng).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2a)",
                    1.0,
                    [
                        st(
                            "Vì $E,\\; D$ thuộc đường tròn $(O)$ đường kính $BC$ nên $\\widehat{BEC} = 90^\\circ$ và $\\widehat{BDC} = 90^\\circ$ "
                            "(góc nội tiếp chắn nửa đường tròn).",
                            0.25,
                        ),
                        st(
                            "Suy ra $CE \\perp AB$ tại $E$ và $BD \\perp AC$ tại $D$, do đó $\\widehat{AEH} = 90^\\circ$ và $\\widehat{ADH} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Gọi $K$ là trung điểm của đoạn thẳng $AH$. Xét $\\triangle AEH$ vuông tại $E$ có trung tuyến $EK$ ứng với cạnh huyền $AH$ "
                            "nên $KA = KH = KE = \\dfrac{AH}{2}$. Tương tự, $\\triangle ADH$ vuông tại $D$ có $KA = KH = KD = \\dfrac{AH}{2}$.",
                            0.25,
                        ),
                        st(
                            "Suy ra bốn điểm $A,\\; E,\\; H,\\; D$ cùng thuộc đường tròn tâm $K$ đường kính $AH$. "
                            "Vậy tứ giác $AEHD$ nội tiếp.",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2b)",
                    1.5,
                    [
                        "\\textit{Ý 1: Chứng minh $AB \\cdot BE = BI \\cdot BC$ (0,75đ).}",
                        st(
                            "Xét $\\triangle ABC$ có hai đường cao $BD$ và $CE$ cắt nhau tại $H$, nên $H$ là trực tâm của $\\triangle ABC$. "
                            "Suy ra $AH \\perp BC$ tại $I$, tức $\\widehat{AIB} = \\widehat{AIC} = 90^\\circ$.",
                            0.25,
                        ),
                        st(
                            "Xét $\\triangle BIA$ và $\\triangle BEC$ có: $\\widehat{BIA} = \\widehat{BEC} = 90^\\circ$ và $\\widehat{ABC}$ chung. "
                            "Suy ra $\\triangle BIA \\backsim \\triangle BEC$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Từ $\\triangle BIA \\backsim \\triangle BEC$ suy ra $\\dfrac{BI}{BE} = \\dfrac{BA}{BC}$ (tỉ số các cạnh tương ứng), "
                            "do đó $AB \\cdot BE = BI \\cdot BC$ (1) (điều phải chứng minh).",
                            0.25,
                        ),
                        "\\textit{Ý 2: Suy ra $AB \\cdot BE + AC \\cdot CD = BC^2$ (0,75đ).}",
                        st(
                            "Tương tự, xét $\\triangle CIA$ và $\\triangle CDB$ có: $\\widehat{CIA} = \\widehat{CDB} = 90^\\circ$ và $\\widehat{ACB}$ chung. "
                            "Suy ra $\\triangle CIA \\backsim \\triangle CDB$ (g.g).",
                            0.25,
                        ),
                        st(
                            "Từ $\\triangle CIA \\backsim \\triangle CDB$ suy ra $\\dfrac{CI}{CD} = \\dfrac{CA}{CB}$, do đó $AC \\cdot CD = CI \\cdot BC$ (2).",
                            0.25,
                        ),
                        st(
                            "Cộng (1) và (2) vế theo vế, ta được: $AB \\cdot BE + AC \\cdot CD = BI \\cdot BC + CI \\cdot BC = (BI + CI) \\cdot BC$. "
                            "Vì $\\triangle ABC$ nhọn nên điểm $I$ nằm giữa $B$ và $C$, suy ra $BI + CI = BC$. "
                            "Vậy $AB \\cdot BE + AC \\cdot CD = BC^2$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
                y(
                    "2c)",
                    0.5,
                    [
                        "Xét tứ giác $BEHI$ có $\\widehat{BEH} = 90^\\circ$ và $\\widehat{BIH} = 90^\\circ$, nên hai tam giác vuông $\\triangle BEH$ và $\\triangle BIH$ "
                        "cùng nội tiếp đường tròn đường kính $BH$, suy ra tứ giác $BEHI$ nội tiếp. "
                        "Do đó $\\widehat{IEB} = \\widehat{IHB}$ (hai góc nội tiếp cùng chắn cung $IB$).",
                        st(
                            "Xét hai tam giác vuông $\\triangle BIH$ (vuông tại $I$) và $\\triangle BDC$ (vuông tại $D$), ta có $\\widehat{IHB} = 90^\\circ - \\widehat{CBD}$ "
                            "và $\\widehat{ACB} = 90^\\circ - \\widehat{CBD}$, suy ra $\\widehat{IHB} = \\widehat{ACB}$, nên $\\widehat{IEB} = \\widehat{ACB}$. "
                            "Mặt khác, tứ giác $BCDE$ nội tiếp đường tròn $(O)$ nên $\\widehat{BED} + \\widehat{ACB} = 180^\\circ$; mà $\\widehat{BED} + \\widehat{AED} = 180^\\circ$ (kề bù), "
                            "suy ra $\\widehat{AED} = \\widehat{ACB}$. Lại vì $MN /\\!/ DE$ nên $\\widehat{EMI} = \\widehat{AED}$ (hai góc đồng vị).",
                            0.25,
                        ),
                        "Từ các đẳng thức trên suy ra $\\widehat{IEM} = \\widehat{IEB} = \\widehat{EMI}$, nên $\\triangle IEM$ cân tại $I$, suy ra $IE = IM$.",
                        st(
                            "Xét $\\triangle EMN$ vuông tại $E$ (vì $CE \\perp AB$ tại $E$), ta có $\\widehat{IEM} + \\widehat{IEN} = 90^\\circ$ và $\\widehat{EMI} + \\widehat{ENI} = 90^\\circ$. "
                            "Vì $\\widehat{IEM} = \\widehat{EMI}$ nên $\\widehat{IEN} = \\widehat{ENI}$, suy ra $\\triangle IEN$ cân tại $I$, do đó $IE = IN$. "
                            "Từ $IE = IM$ và $IE = IN$, suy ra $IN = IM$ (điều phải chứng minh).",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("IV.1a", "Tính diện tích logo hình quạt tròn ($R = 60\\text{ cm},\\; 60^\\circ$)", "NB", 0.5, "THCS Dịch Vọng Hậu (2025–2026)"),
                ("IV.1b", "Tính chu vi đường viền quạt ($l + 2R$), đổi m và tính tiền LED", "TH", 0.5, "THCS Dịch Vọng Hậu (2025–2026)"),
                ("IV.2a", "Chứng minh tứ giác $AEHD$ nội tiếp (đường kính $AH$)", "TH", 1.0, "PGD\\&ĐT Sơn Tây (2024–2025)"),
                ("IV.2b", "Chứng minh $AB \\cdot BE = BI \\cdot BC$ và $AB \\cdot BE + AC \\cdot CD = BC^2$", "VD", 1.5, "PGD\\&ĐT Sơn Tây (2024–2025)"),
                ("IV.2c", "Chứng minh $IN = IM$ bằng tam giác vuông và tam giác cân", "VDC", 0.5, "PGD\\&ĐT Sơn Tây (2024–2025)"),
            ],
            "note": "Bài IV.1b: HS quên cộng $2R = 120\\text{ cm}$ ở đường viền không cho điểm bước sau. Bài IV.2: Vẽ sai hình hoặc không vẽ hình không chấm điểm; câu 2a dùng tổng hai góc đối bằng $180^\\circ$ vẫn cho điểm tối đa.",
        },
        # ===================================================================
        # BÀI V (0,5 điểm)
        # ===================================================================
        {
            "label": "Bài V.",
            "level": 4,
            "statement": (
                "\\textit{(0,5 điểm)} Một vòng dây không giãn có độ dài là $426\\text{ cm}$. "
                "Người ta nắn vòng dây đó thành hình chữ nhật để xếp khít các mảnh ghép hình vuông cạnh $1\\text{ cm}$ vào trong lòng "
                "\\textit{(các mảnh ghép không cắt rời, không chồng lên nhau và bỏ qua độ dày của dây)}. "
                "Hỏi khi đó xếp được nhiều nhất bao nhiêu mảnh ghép hình vuông?"
            ),
            "dap_an": [
                y(
                    "",
                    None,
                    [
                        "Gọi chiều dài và chiều rộng của hình chữ nhật (tính theo cm) lần lượt là $a$ và $b$ ($a,\\; b > 0$). "
                        "Vì chu vi của hình chữ nhật bằng độ dài vòng dây $426\\text{ cm}$ nên $2(a + b) = 426$, suy ra $a + b = 213$.",
                        st(
                            "Để xếp khít các mảnh ghép hình vuông cạnh $1\\text{ cm}$ vào trong lòng hình chữ nhật thì hai kích thước $a,\\; b$ phải là các số nguyên dương ($a,\\; b \\in \\mathbb{N}^*$), "
                            "và số mảnh ghép hình vuông xếp được là $S = a \\cdot b$.",
                            0.25,
                        ),
                        "Vì $a,\\; b \\in \\mathbb{N}^*$ và tổng $a + b = 213$ là số lẻ nên $a \\neq b$, suy ra $|a - b| \\ge 1$, do đó $(a - b)^2 \\ge 1$.",
                        "Ta có: $4ab = (a + b)^2 - (a - b)^2 = 213^2 - (a - b)^2 \\le 45\\,369 - 1 = 45\\,368$, "
                        "suy ra $S = ab \\le \\dfrac{45\\,368}{4} = 11\\,342$.",
                        st(
                            "Dấu ``$=$'' xảy ra khi $|a - b| = 1$ và $a + b = 213$, tức là $(a;\\; b) = (107;\\; 106)$ hoặc $(106;\\; 107)$ (thỏa mãn $a,\\; b \\in \\mathbb{N}^*$). "
                            "Vậy xếp được nhiều nhất $11\\,342$ mảnh ghép hình vuông.",
                            0.25,
                        ),
                    ],
                ),
            ],
            "mt": [
                ("V", "Tối ưu tích hai số nguyên dương có tổng lẻ cố định ($a + b = 213$)", "VDC", 0.5, "THCS Hà Đông (2025–2026)"),
            ],
            "note": "Lưu ý: HS không xét điều kiện nguyên dương $a, b \\in \\mathbb{N}^*$ và lấy $a = b = 106{,}5$ (ra $11\\,342{,}25$) thì chỉ cho tối đa 0,25đ.",
        },
    ],
}


if __name__ == "__main__":
    xuat_de(14, DATA)
