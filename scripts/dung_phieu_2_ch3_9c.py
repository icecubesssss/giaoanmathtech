#!/usr/bin/env python3
"""Dựng Phiếu 2 — Chương III Đại số 9C (Bài 9 phần 1: Biến đổi đơn giản
biểu thức chứa căn và giải phương trình chứa căn) theo thuyet-minh.json và luật 30/11.

Chạy: .venv/bin/python scripts/dung_phieu_2_ch3_9c.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import sympy as sp

OUT_PATH = Path(
    "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba/"
    "phieu-2-bien-doi-don-gian-va-phuong-trinh-chua-can.json"
)


def kiem_toan_sympy() -> None:
    """Kiểm chứng toàn bộ đáp án bằng SymPy trước khi xuất JSON."""
    s = sp.sqrt
    x = sp.Symbol("x", real=True)
    a = sp.Symbol("a", nonnegative=True)

    # Mở màn
    assert sp.simplify(s((1 - s(2)) ** 2) - (s(2) - 1)) == 0
    assert sp.simplify(s(9 * 16) - 12) == 0
    assert sp.simplify(s(sp.Rational(25, 4)) - sp.Rational(5, 2)) == 0

    # NB trên lớp
    assert sp.simplify(s(500) - 10 * s(5)) == 0
    assert sp.simplify(5 * s(2) - s(50)) == 0
    assert sp.simplify(4 * s(3) - s(48)) == 0
    assert sp.simplify(s(9 * a) - s(16 * a) + s(64 * a) - 7 * s(a)) == 0
    assert sp.simplify(s(3) + s(12) - s(27) - 0) == 0
    assert sp.simplify(s(12) - s(27) + s(75) - 4 * s(3)) == 0
    assert sp.simplify(9 * s(sp.Rational(2, 9)) - 3 * s(2) - 0) == 0
    assert sp.simplify(s(20) - s(5) - s(5)) == 0
    assert sp.simplify(2 * s(8) - 3 * s(18) + 4 * s(50) - 15 * s(2)) == 0
    assert sp.simplify(2 * s(20) + 5 * s(45) - 3 * s(5) - 16 * s(5)) == 0
    assert sp.simplify(s(20) + sp.Rational(1, 3) * s(45) - sp.Rational(3, 4) * s(80) - 0) == 0
    assert sp.simplify(2 * s(48) + 4 * s(27) + s(75) + 2 * s(3) - 27 * s(3)) == 0
    assert sp.simplify(3 * s(sp.Rational(1, 3)) - s(3)) == 0
    # So sánh
    assert 2 * s(3) < 3 * s(2)
    assert 7 * s(sp.Rational(3, 7)) < s(2) * s(11)
    assert 2 / s(5) < 6 / s(10)

    # Ví dụ 1 (TH)
    assert sp.simplify(4 / (s(3) - 1) - 2 * (s(3) + 1)) == 0
    assert sp.simplify(2 / (s(5) + s(3)) - (s(5) - s(3))) == 0
    # Ví dụ 2 (TH): sqrt(4x^2 - 28x + 49) = 7
    sol_vd2 = sp.solve(sp.Eq(sp.Abs(2 * x - 7), 7), x)
    assert set(sol_vd2) == {0, 7}
    # Ví dụ 3 (VD): sqrt((2 - sqrt(3))/(2 + sqrt(3)))
    assert sp.simplify(s((2 - s(3)) / (2 + s(3))) - (2 - s(3))) == 0

    # TH trên lớp
    assert sp.simplify(2 / (s(3) + 1) + s((1 - s(3)) ** 2) - (2 * s(3) - 2)) == 0
    assert sp.simplify((s(10) - s(20)) / (s(4) - s(8)) - s(10) / 2) == 0
    assert sp.simplify(s(80) - s(20) + s(90) / s(2) - 5 * s(5)) == 0
    assert sp.simplify(3 / (s(10) + s(7)) - s(10) - (-s(7))) == 0

    # TH phương trình trên lớp
    # TH4: sqrt(4x-8) + sqrt(x-2) = 9 (x >= 2)
    sol_th4 = [v for v in sp.solve(sp.Eq(s(4 * x - 8) + s(x - 2), 9), x) if v >= 2]
    assert sol_th4 == [11]
    # TH6: sqrt(4x+4) - 2*sqrt(9x+9) = sqrt(x+1) - 15 (x >= -1)
    sol_th6 = [v for v in sp.solve(sp.Eq(s(4 * x + 4) - 2 * s(9 * x + 9), s(x + 1) - 15), x) if v >= -1]
    assert sol_th6 == [8]
    # TH5: 2*sqrt(x^2 - 6x + 9) - 1 = 5
    sol_th5 = sp.solve(sp.Eq(2 * sp.Abs(x - 3) - 1, 5), x)
    assert set(sol_th5) == {0, 6}
    # TH7: sqrt(x^2 - 6x + 9) = 2x - 1
    sol_th7 = [v for v in sp.solve(sp.Eq(sp.Abs(x - 3), 2 * x - 1), x) if 2 * v - 1 >= 0]
    assert sol_th7 == [sp.Rational(4, 3)]

    # VD trên lớp
    # VD1: 4/(3 - sqrt(7)) - 6*sqrt(2)/sqrt(4 - sqrt(7))
    assert sp.simplify(sp.sqrtdenest(4 / (3 - s(7)) - 6 * s(2) / s(4 - s(7))) - 4) == 0
    # VD2: x - 5*sqrt(x) + 4 = 0 (x >= 0)
    sol_vd2_p = [v for v in sp.solve(sp.Eq(x - 5 * s(x) + 4, 0), x) if v >= 0]
    assert set(sol_vd2_p) == {1, 16}

    # NB BTVN
    assert sp.simplify(s(108) - 6 * s(3)) == 0
    assert sp.simplify(3 * s(5) - s(45)) == 0
    assert sp.simplify(s(20) - s(5) - s(5)) == 0
    assert sp.simplify(2 * s(3) - s(27) - (-s(3))) == 0
    assert sp.simplify(s(75) + s(48) - s(300) - (-s(3))) == 0
    assert sp.simplify(2 * s(48) - 3 * s(75) + s(27) - (-4 * s(3))) == 0
    assert sp.simplify(2 * s(27) + 5 * s(12) - 3 * s(48) - 4 * s(3)) == 0
    assert sp.simplify(s(20) - 2 * s(45) - 3 * s(80) + s(125) - (-11 * s(5))) == 0
    assert sp.simplify(s(32) - 3 * s(8) + 2 * s(50) - 8 * s(2)) == 0
    assert sp.simplify(2 * s(3) - s(12) + 5 * s(48) - 7 * s(75) - (-15 * s(3))) == 0
    assert sp.simplify(3 * s(5) - s(20) + 4 * s(45) - 3 * s(80) - s(5)) == 0
    assert sp.simplify(3 * s(2) - 4 * s(18) + 2 * s(32) - s(50) - (-6 * s(2))) == 0
    assert sp.simplify(s(24) - 4 * s(6) - (-2 * s(6))) == 0
    assert sp.simplify(2 * s(27) - 2 * s(12) + 4 - 2 * s(3) - 4) == 0
    assert sp.simplify(-7 * s(sp.Rational(1, 7)) - (-s(7))) == 0
    assert sp.simplify(6 * s(sp.Rational(11, 6)) - s(66) - 0) == 0
    assert sp.simplify(s(sp.Rational(4, 25)) - sp.Rational(2, 5)) == 0

    # TH BTVN
    assert sp.simplify(s(32) - 3 * s(8) + 6 * s(sp.Rational(1, 2)) + 2 * s(50) - 11 * s(2)) == 0
    assert sp.simplify((8 * s(3) - 2 * s(75) + s(27)) * s(3) - 3) == 0
    assert sp.simplify(14 / (3 + s(2)) + s((1 - 2 * s(2)) ** 2) - 5) == 0
    assert sp.simplify(1 / (s(2) - 1) - s(8) + s((2 - s(2)) ** 2) - 3 - (-2 * s(2))) == 0
    # TH11: sqrt(9x - 18) - 6*sqrt(x - 2) = -12 (x >= 2)
    sol_th11 = [v for v in sp.solve(sp.Eq(s(9 * x - 18) - 6 * s(x - 2), -12), x) if v >= 2]
    assert sol_th11 == [18]
    # TH12: sqrt(x^2 + 4x + 4) = 3
    sol_th12 = sp.solve(sp.Eq(sp.Abs(x + 2), 3), x)
    assert set(sol_th12) == {1, -5}
    # TH13: sqrt(x - 1) + (3/2)*sqrt(4x - 4) - sqrt((18x - 18)/2) = 5 (x >= 1)
    sol_th13 = [v for v in sp.solve(sp.Eq(s(x - 1) + sp.Rational(3, 2) * s(4 * x - 4) - s((18 * x - 18) / 2), 5), x) if v >= 1]
    assert sol_th13 == [26]

    # VD BTVN
    # VD3: sqrt(63^3 + 1) / sqrt(63^2 - 62)
    assert sp.simplify(s(63 ** 3 + 1) / s(63 ** 2 - 62) - 8) == 0
    # VD4: sqrt(x - 1) + sqrt(x^2 - 3x + 2) = 0
    sol_vd4 = sp.solve([sp.Eq(x - 1, 0), sp.Eq(x ** 2 - 3 * x + 2, 0)], x)
    assert sol_vd4 == [(1,)]

    print("SymPy audit: ALL 50+ assertions PASSED.")


_FRAC_RE = re.compile(r"\\d?frac\b")


def hai_cot(head: str, items: list[str], nguon: str = "") -> str:
    """Căn 2 cột thẳng hàng bằng \\parbox[t]{0.48\\linewidth}, dãn dòng có phân số."""
    lines: list[str] = []
    for i in range(0, len(items), 2):
        row = items[i : i + 2]
        has_frac = any(_FRAC_RE.search(it) for it in row)
        is_last_row = i + 2 >= len(items)
        pad_top = r"\rule{0pt}{14pt}" if has_frac else ""
        pad_bot = r"\vspace{3pt}" if (has_frac and not is_last_row) else ""
        left = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row[0]}{pad_bot}}}"
        if len(row) == 2:
            right = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row[1]}{pad_bot}}}"
            lines.append(left + r"\hfill" + right)
        else:
            lines.append(left)
    sep = r"\\*[3pt]" if len(lines) >= 2 else "[[br]]"
    out = f"{head}{sep}" + "[[br]]".join(lines)
    if nguon:
        out += f" [[nguon:{nguon}]]"
    return out


def build_seed() -> dict:
    # =========================================================================
    # CHẶNG 1: KHÁM PHÁ (KIỂM TRA BÀI CŨ)
    # =========================================================================
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    "Thực hiện nhanh các yêu cầu sau:[[br]]"
                    "a) Tìm điều kiện xác định của căn thức $\\sqrt{2x - 6}$.[[br]]"
                    "b) Tính $\\sqrt{(1 - \\sqrt{2})^2}$.[[br]]"
                    "c) Tính $\\sqrt{9 \\cdot 16}$ và $\\sqrt{\\dfrac{25}{4}}$."
                ),
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
                    "$\\bullet$\\; $\\sqrt{A}$ xác định khi $A \\ge 0$; hằng đẳng thức $\\sqrt{A^2} = |A|$.[[br]]"
                    "$\\bullet$\\; Khai căn tích và thương: $\\sqrt{A \\cdot B} = \\sqrt{A}\\cdot\\sqrt{B}$ ($A \\ge 0, B \\ge 0$) và $\\sqrt{\\dfrac{A}{B}} = \\dfrac{\\sqrt{A}}{\\sqrt{B}}$ ($A \\ge 0, B > 0$).[[br]]"
                    "$\\bullet$\\; Hằng đẳng thức hiệu hai bình phương: $A^2 - B^2 = (A - B)(A + B)$ (Toán 8)."
                ),
            },
        ],
        "solution": (
            "a) Căn thức $\\sqrt{2x - 6}$ xác định khi $2x - 6 \\ge 0$, tức là $2x \\ge 6$, hay $x \\ge 3$.[[br]]"
            "Vậy điều kiện xác định là $x \\ge 3$.[[br]]"
            "b) Ta có $\\sqrt{(1 - \\sqrt{2})^2} = |1 - \\sqrt{2}|$.[[br]]"
            "Vì $1 = \\sqrt{1} < \\sqrt{2}$ nên $1 - \\sqrt{2} < 0$, do đó $|1 - \\sqrt{2}| = \\sqrt{2} - 1$.[[br]]"
            "Vậy $\\sqrt{(1 - \\sqrt{2})^2} = \\sqrt{2} - 1$.[[br]]"
            "c) Ta có $\\sqrt{9 \\cdot 16} = \\sqrt{9}\\cdot\\sqrt{16} = 3 \\cdot 4 = 12$ và $\\sqrt{\\dfrac{25}{4}} = \\dfrac{\\sqrt{25}}{\\sqrt{4}} = \\dfrac{5}{2}$.[[br]]"
            "Vậy $\\sqrt{9 \\cdot 16} = 12$ và $\\sqrt{\\dfrac{25}{4}} = \\dfrac{5}{2}$."
        ),
        "teacher_note": (
            "5 phút: 3 HS làm nhanh 3 ý trên bảng, cả lớp làm ra nháp. GV nhắc lại quy tắc bỏ dấu giá trị tuyệt đối "
            "và hằng đẳng thức hiệu hai bình phương để dẫn vào phép biến đổi đơn giản biểu thức chứa căn."
        ),
    }

    # =========================================================================
    # CHẶNG 2: KIẾN THỨC CẦN NHỚ
    # =========================================================================
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "Đưa thừa số ra ngoài và vào trong dấu căn",
                "text": (
                    "\\textit{Đưa thừa số ra ngoài dấu căn.} Với $B \\ge 0$, ta có $\\sqrt{A^2 B} = |A|\\sqrt{B}$:[[br]]"
                    "$\\bullet$\\; Nếu $A \\ge 0$ thì $\\sqrt{A^2 B} = A\\sqrt{B}$.[[br]]"
                    "$\\bullet$\\; Nếu $A < 0$ thì $\\sqrt{A^2 B} = -A\\sqrt{B}$.[[br]]"
                    "\\textit{Đưa thừa số vào trong dấu căn.} Với $B \\ge 0$:[[br]]"
                    "$\\bullet$\\; Nếu $A \\ge 0$ thì $A\\sqrt{B} = \\sqrt{A^2 B}$.[[br]]"
                    "$\\bullet$\\; Nếu $A < 0$ thì $A\\sqrt{B} = -\\sqrt{A^2 B}$ (giữ nguyên dấu trừ ở ngoài căn)."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "Khử mẫu của biểu thức lấy căn và trục căn thức ở mẫu",
                "text": (
                    "\\textit{Khử mẫu của biểu thức lấy căn.} Với $A \\cdot B \\ge 0$ và $B \\ne 0$: $\\sqrt{\\dfrac{A}{B}} = \\dfrac{\\sqrt{AB}}{|B|}$.[[br]]"
                    "\\textit{Trục căn thức ở mẫu (mẫu là một căn).} Với $B > 0$: $\\dfrac{A}{\\sqrt{B}} = \\dfrac{A\\sqrt{B}}{B}$.[[br]]"
                    "\\textit{Trục căn thức bằng biểu thức liên hợp.} Với $A \\ge 0, B \\ge 0$ và $A \\ne B$:[[br]]"
                    "$\\bullet$\\; $\\dfrac{C}{\\sqrt{A} \\pm B} = \\dfrac{C(\\sqrt{A} \\mp B)}{A - B^2}$ ($A \\ne B^2$).[[br]]"
                    "$\\bullet$\\; $\\dfrac{C}{\\sqrt{A} \\pm \\sqrt{B}} = \\dfrac{C(\\sqrt{A} \\mp \\sqrt{B})}{A - B}$."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "Giải phương trình chứa căn thức bậc hai",
                "text": (
                    "\\textit{Bước 1.} Tìm điều kiện xác định (biểu thức trong căn $\\ge 0$).[[br]]"
                    "\\textit{Bước 2.} Biến đổi theo dạng quen thuộc:[[br]]"
                    "$\\bullet$\\; $\\sqrt{A} = m$ ($m \\ge 0$) $\\Rightarrow A = m^2$ (nếu $m < 0$ thì phương trình vô nghiệm).[[br]]"
                    "$\\bullet$\\; $\\sqrt{A^2} = m$ ($m \\ge 0$) $\\Rightarrow |A| = m \\Rightarrow A = m$ hoặc $A = -m$.[[br]]"
                    "$\\bullet$\\; $\\sqrt{A^2} = B$ $\\Rightarrow$ đặt thêm điều kiện $B \\ge 0$, rồi giải $|A| = B$.[[br]]"
                    "$\\bullet$\\; Phương trình chứa nhiều căn đồng dạng: đưa thừa số ra ngoài dấu căn, rút gọn về $k\\sqrt{A} = m$.[[br]]"
                    "\\textit{Bước 3.} Đối chiếu điều kiện xác định và kết luận nghiệm."
                ),
            },
        ],
        "teacher_note": (
            "10 phút — đọc nhanh 3 thẻ cùng HS. Nhấn mạnh 3 lỗi hay mất điểm: đưa số âm vào căn phải giữ dấu trừ ngoài căn, "
            "nhân liên hợp phải nhân CẢ TỬ và mẫu, và giải phương trình chứa căn LUÔN phải kiểm tra ĐKXĐ trước khi kết luận."
        ),
    }

    # =========================================================================
    # CHẶNG 3: LUYỆN TẬP 1 — NHẬN BIẾT (NB1..NB22)
    # =========================================================================
    p1_blocks = [
        {
            "type": "para",
            "text": (
                "\\textbf{Đích của buổi học:} Bài 13 và Bài 14 — rút gọn biểu thức số có căn lồng kết hợp trục căn thức "
                "và giải phương trình chứa căn bằng phân tích thành nhân tử.[[br]]"
                "Bài 1--8 ôn đưa thừa số, rút gọn căn đồng dạng, so sánh và phương trình căn cơ bản; "
                "Bài 9--12 luyện trục căn thức và giải phương trình chứa căn; Bài 13--14 vận dụng."
            ),
        },
        {
            "type": "para",
            "variant": "heading",
            "text": "Nhận biết — Đưa thừa số và rút gọn căn đồng dạng",
        },
        # Bài 1: NB4 (trắc nghiệm — đặt đầu mạch theo luật chọn -> tự luận)
        {
            "type": "problem",
            "label": "Bài 1.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB4",
            "statement": (
                "[NB] Rút gọn biểu thức $\\sqrt{9a} - \\sqrt{16a} + \\sqrt{64a}$ với $a \\ge 0$, ta có kết quả "
                "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài tập cuối chương 3, Câu 6 (tr.57, tr.PDF 59)]]"
            ),
            "options": [
                "$15\\sqrt{a}$",
                "$15a$",
                "$7\\sqrt{a}$",
                "$7a$",
            ],
            "answer": "C",
            "solution": (
                "Với $a \\ge 0$, ta có $\\sqrt{9a} - \\sqrt{16a} + \\sqrt{64a} = 3\\sqrt{a} - 4\\sqrt{a} + 8\\sqrt{a} = (3 - 4 + 8)\\sqrt{a} = 7\\sqrt{a}$.[[br]]"
                "Vậy chọn C."
            ),
            "hints": [],
        },
        # Bài 2: NB1 (4 ý)
        {
            "type": "problem",
            "label": "Bài 2.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB1",
            "statement": hai_cot(
                "Thay mỗi dấu ? bằng số thích hợp:",
                [
                    "a) [NB] $\\sqrt{50} = \\sqrt{?} \\cdot \\sqrt{2} = ?\\sqrt{2}$;",
                    "b) [NB] $\\sqrt{3 \\cdot (-4)^2} = \\sqrt{?} \\cdot \\sqrt{3} = ?\\sqrt{3}$;",
                    "c) [NB] $3\\sqrt{2} = \\sqrt{?} \\cdot \\sqrt{2} = \\sqrt{?}$;",
                    "d) [NB] $-2\\sqrt{5} = -\\sqrt{?} \\cdot \\sqrt{5} = -\\sqrt{?}$.",
                ],
                "SGK Chân trời sáng tạo 9 tập 1, Bài 3 Hoạt động khám phá 3",
            ),
            "solution": (
                "a) Ta có $\\sqrt{50} = \\sqrt{25 \\cdot 2} = \\sqrt{25} \\cdot \\sqrt{2} = 5\\sqrt{2}$. Vậy hai số cần điền là $25$ và $5$.[[br]]"
                "b) Ta có $\\sqrt{3 \\cdot (-4)^2} = \\sqrt{16 \\cdot 3} = \\sqrt{16} \\cdot \\sqrt{3} = 4\\sqrt{3}$. Vậy hai số cần điền là $16$ và $4$.[[br]]"
                "c) Ta có $3\\sqrt{2} = \\sqrt{9} \\cdot \\sqrt{2} = \\sqrt{18}$. Vậy hai số cần điền là $9$ và $18$.[[br]]"
                "d) Ta có $-2\\sqrt{5} = -\\sqrt{4} \\cdot \\sqrt{5} = -\\sqrt{20}$. Vậy hai số cần điền là $4$ và $20$."
            ),
            "hints": [],
        },
        # Bài 3: NB2+NB16 (2 ý rút gọn 1 bước đưa thừa số)
        {
            "type": "problem",
            "label": "Bài 3.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB2+NB16",
            "statement": hai_cot(
                "Rút gọn các biểu thức sau:",
                [
                    "a) [NB] $\\sqrt{500}$;",
                    "b) [NB] $3\\sqrt{\\dfrac{1}{3}}$.",
                ],
                "SGK Chân trời sáng tạo 9 tập 1, Bài 3 Thực hành 4; SGK Cánh Diều 9 tập 1, §2 Ví dụ 8",
            ),
            "solution": (
                "a) Ta có $\\sqrt{500} = \\sqrt{100 \\cdot 5} = \\sqrt{10^2 \\cdot 5} = 10\\sqrt{5}$. Vậy $\\sqrt{500} = 10\\sqrt{5}$.[[br]]"
                "b) Ta có $3\\sqrt{\\dfrac{1}{3}} = \\sqrt{3^2 \\cdot \\dfrac{1}{3}} = \\sqrt{3}$. Vậy $3\\sqrt{\\dfrac{1}{3}} = \\sqrt{3}$."
            ),
            "hints": [],
        },
        # Bài 4: NB3+NB14 (2 ý đưa thừa số vào trong dấu căn)
        {
            "type": "problem",
            "label": "Bài 4.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB3+NB14",
            "statement": hai_cot(
                "Đưa thừa số vào trong dấu căn bậc hai:",
                [
                    "a) [NB] $5\\sqrt{2}$;",
                    "b) [NB] $4\\sqrt{3}$.",
                ],
                "SGK Chân trời sáng tạo 9 tập 1, Bài 3 Thực hành 5; SGK Chân trời sáng tạo 9 tập 1, Bài 3 Ví dụ 7",
            ),
            "solution": (
                "a) Vì $5 > 0$ nên $5\\sqrt{2} = \\sqrt{5^2 \\cdot 2} = \\sqrt{50}$. Vậy $5\\sqrt{2} = \\sqrt{50}$.[[br]]"
                "b) Vì $4 > 0$ nên $4\\sqrt{3} = \\sqrt{4^2 \\cdot 3} = \\sqrt{48}$. Vậy $4\\sqrt{3} = \\sqrt{48}$."
            ),
            "hints": [],
        },
        # Bài 5: NB5+NB6+NB7+NB8+NB9+NB10+NB11+NB12 (8 ý rút gọn căn đồng dạng)
        {
            "type": "problem",
            "label": "Bài 5.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB5+NB6+NB7+NB8+NB9+NB10+NB11+NB12",
            "statement": hai_cot(
                "Rút gọn các biểu thức sau:",
                [
                    "a) [NB] $\\sqrt{3} + \\sqrt{12} - \\sqrt{27}$;",
                    "b) [NB] $\\sqrt{12} - \\sqrt{27} + \\sqrt{75}$;",
                    "c) [NB] $9\\sqrt{\\dfrac{2}{9}} - 3\\sqrt{2}$;",
                    "d) [NB] $\\sqrt{20} - \\sqrt{5}$;",
                    "e) [NB] $2\\sqrt{8} - 3\\sqrt{18} + 4\\sqrt{50}$;",
                    "f) [NB] $2\\sqrt{20} + 5\\sqrt{45} - 3\\sqrt{5}$;",
                    "g) [NB] $\\sqrt{20} + \\dfrac{1}{3}\\sqrt{45} - 0{,}75\\sqrt{80}$;",
                    "h) [NB] $2\\sqrt{48} + 4\\sqrt{27} + \\sqrt{75} + 2\\sqrt{3}$.",
                ],
                (
                    "SGK Cánh Diều 9 tập 1, §2 Luyện tập 4; SGK Cánh Diều 9 tập 1, §2 Bài 4; "
                    "SGK Cánh Diều 9 tập 1, §2 Bài 5; SGK Chân trời sáng tạo 9 tập 1, Bài 4 Thực hành 3; "
                    "Đề cuối kì I Phòng GD\\&ĐT Quốc Oai 2024-2025, Bài 2.1; "
                    "Đề cuối kì I Phòng GD\\&ĐT Chương Mỹ (Hà Nội) 2024-2025, Bài 3.1; "
                    "Đề cuối kì I Phòng GD\\&ĐT Hoài Đức 2024-2025, Bài 2.1; "
                    "Đề học kì I THCS Marie Curie 2024-2025, Bài 1"
                ),
            ),
            "solution": (
                "a) $\\sqrt{3} + \\sqrt{12} - \\sqrt{27} = \\sqrt{3} + 2\\sqrt{3} - 3\\sqrt{3} = 0$. Vậy giá trị biểu thức bằng $0$.[[br]]"
                "b) $\\sqrt{12} - \\sqrt{27} + \\sqrt{75} = 2\\sqrt{3} - 3\\sqrt{3} + 5\\sqrt{3} = 4\\sqrt{3}$. Vậy giá trị biểu thức bằng $4\\sqrt{3}$.[[br]]"
                "c) $9\\sqrt{\\dfrac{2}{9}} - 3\\sqrt{2} = \\sqrt{9^2 \\cdot \\dfrac{2}{9}} - 3\\sqrt{2} = \\sqrt{18} - 3\\sqrt{2} = 3\\sqrt{2} - 3\\sqrt{2} = 0$. Vậy giá trị biểu thức bằng $0$.[[br]]"
                "d) $\\sqrt{20} - \\sqrt{5} = 2\\sqrt{5} - \\sqrt{5} = \\sqrt{5}$. Vậy giá trị biểu thức bằng $\\sqrt{5}$.[[br]]"
                "e) $2\\sqrt{8} - 3\\sqrt{18} + 4\\sqrt{50} = 2 \\cdot 2\\sqrt{2} - 3 \\cdot 3\\sqrt{2} + 4 \\cdot 5\\sqrt{2} = 4\\sqrt{2} - 9\\sqrt{2} + 20\\sqrt{2} = 15\\sqrt{2}$. Vậy giá trị biểu thức bằng $15\\sqrt{2}$.[[br]]"
                "f) $2\\sqrt{20} + 5\\sqrt{45} - 3\\sqrt{5} = 2 \\cdot 2\\sqrt{5} + 5 \\cdot 3\\sqrt{5} - 3\\sqrt{5} = 4\\sqrt{5} + 15\\sqrt{5} - 3\\sqrt{5} = 16\\sqrt{5}$. Vậy giá trị biểu thức bằng $16\\sqrt{5}$.[[br]]"
                "g) $\\sqrt{20} + \\dfrac{1}{3}\\sqrt{45} - 0{,}75\\sqrt{80} = 2\\sqrt{5} + \\dfrac{1}{3} \\cdot 3\\sqrt{5} - \\dfrac{3}{4} \\cdot 4\\sqrt{5} = 2\\sqrt{5} + \\sqrt{5} - 3\\sqrt{5} = 0$. Vậy giá trị biểu thức bằng $0$.[[br]]"
                "h) $2\\sqrt{48} + 4\\sqrt{27} + \\sqrt{75} + 2\\sqrt{3} = 2 \\cdot 4\\sqrt{3} + 4 \\cdot 3\\sqrt{3} + 5\\sqrt{3} + 2\\sqrt{3} = (8 + 12 + 5 + 2)\\sqrt{3} = 27\\sqrt{3}$. Vậy giá trị biểu thức bằng $27\\sqrt{3}$."
            ),
            "hints": [],
        },
        {
            "type": "para",
            "variant": "heading",
            "text": "Nhận biết — So sánh và khử mẫu, trục căn thức",
        },
        # Bài 6: NB13+NB18+NB22+NB15 (7 ý so sánh)
        {
            "type": "problem",
            "label": "Bài 6.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB13+NB18+NB22+NB15",
            "statement": hai_cot(
                "So sánh:",
                [
                    "a) [NB] $\\sqrt{3^2 \\cdot 11}$ và $3\\sqrt{11}$;",
                    "b) [NB] $\\sqrt{(-5)^2 \\cdot 2}$ và $-(-5\\sqrt{2})$; ",
                    "c) [NB] $\\sqrt{4 \\cdot 25}$ và $\\sqrt{4} \\cdot \\sqrt{25}$;",
                    "d) [NB] $\\sqrt{\\dfrac{16}{25}}$ và $\\dfrac{\\sqrt{16}}{\\sqrt{25}}$;",
                    "e) [NB] $2\\sqrt{3}$ và $3\\sqrt{2}$;",
                    "f) [NB] $7\\sqrt{\\dfrac{3}{7}}$ và $\\sqrt{2} \\cdot \\sqrt{11}$;",
                    "g) [NB] $\\dfrac{2}{\\sqrt{5}}$ và $\\dfrac{6}{\\sqrt{10}}$.",
                ],
                (
                    "SGK Cánh Diều 9 tập 1, §2 Hoạt động 4; SGK Cánh Diều 9 tập 1, §2 Hoạt động 2; "
                    "SGK Cánh Diều 9 tập 1, §2 Hoạt động 3; SGK Cánh Diều 9 tập 1, Bài tập cuối chương III, Bài 5"
                ),
            ),
            "solution": (
                "a) Ta có $\\sqrt{3^2 \\cdot 11} = \\sqrt{3^2} \\cdot \\sqrt{11} = 3\\sqrt{11}$. Vậy $\\sqrt{3^2 \\cdot 11} = 3\\sqrt{11}$.[[br]]"
                "b) Ta có $\\sqrt{(-5)^2 \\cdot 2} = |-5|\\sqrt{2} = 5\\sqrt{2}$ và $-(-5\\sqrt{2}) = 5\\sqrt{2}$. Vậy $\\sqrt{(-5)^2 \\cdot 2} = -(-5\\sqrt{2})$.[[br]]"
                "c) Ta có $\\sqrt{4 \\cdot 25} = \\sqrt{100} = 10$ và $\\sqrt{4} \\cdot \\sqrt{25} = 2 \\cdot 5 = 10$. Vậy $\\sqrt{4 \\cdot 25} = \\sqrt{4} \\cdot \\sqrt{25}$.[[br]]"
                "d) Ta có $\\sqrt{\\dfrac{16}{25}} = \\dfrac{4}{5}$ và $\\dfrac{\\sqrt{16}}{\\sqrt{25}} = \\dfrac{4}{5}$. Vậy $\\sqrt{\\dfrac{16}{25}} = \\dfrac{\\sqrt{16}}{\\sqrt{25}}$.[[br]]"
                "e) Ta có $2\\sqrt{3} = \\sqrt{12}$ và $3\\sqrt{2} = \\sqrt{18}$. Vì $12 < 18$ nên $\\sqrt{12} < \\sqrt{18}$. Vậy $2\\sqrt{3} < 3\\sqrt{2}$.[[br]]"
                "f) Ta có $7\\sqrt{\\dfrac{3}{7}} = \\sqrt{49 \\cdot \\dfrac{3}{7}} = \\sqrt{21}$ và $\\sqrt{2} \\cdot \\sqrt{11} = \\sqrt{22}$. Vì $21 < 22$ nên $\\sqrt{21} < \\sqrt{22}$. Vậy $7\\sqrt{\\dfrac{3}{7}} < \\sqrt{2} \\cdot \\sqrt{11}$.[[br]]"
                "g) Ta có $\\dfrac{2}{\\sqrt{5}} = \\sqrt{\\dfrac{4}{5}} = \\sqrt{\\dfrac{8}{10}}$ và $\\dfrac{6}{\\sqrt{10}} = \\sqrt{\\dfrac{36}{10}}$. Vì $\\dfrac{8}{10} < \\dfrac{36}{10}$ nên $\\sqrt{\\dfrac{8}{10}} < \\sqrt{\\dfrac{36}{10}}$. Vậy $\\dfrac{2}{\\sqrt{5}} < \\dfrac{6}{\\sqrt{10}}$."
            ),
            "hints": [],
        },
        # Bài 7: NB17
        {
            "type": "problem",
            "label": "Bài 7.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB17",
            "statement": (
                "[NB] Xét phép biến đổi $\\dfrac{5}{\\sqrt{3}} = \\dfrac{5 \\cdot \\sqrt{3}}{(\\sqrt{3})^2} = \\dfrac{5\\sqrt{3}}{3}$. "
                "Hãy xác định mẫu thức của mỗi biểu thức sau: $\\dfrac{5}{\\sqrt{3}}$; $\\dfrac{5\\sqrt{3}}{3}$. "
                "[[nguon:SGK Cánh Diều 9 tập 1, Hoạt động 4 - §4]]"
            ),
            "solution": (
                "Biểu thức $\\dfrac{5}{\\sqrt{3}}$ có mẫu thức là $\\sqrt{3}$ (chứa dấu căn bậc hai).[[br]]"
                "Biểu thức $\\dfrac{5\\sqrt{3}}{3}$ có mẫu thức là $3$ (không còn chứa dấu căn bậc hai).[[br]]"
                "Vậy mẫu thức lần lượt là $\\sqrt{3}$ và $3$."
            ),
            "hints": [],
        },
        {
            "type": "para",
            "variant": "heading",
            "text": "Nhận biết — Phương trình chứa căn cơ bản",
        },
        # Bài 8: NB21 (trắc nghiệm)
        {
            "type": "problem",
            "label": "Bài 8.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB21",
            "statement": (
                "[NB] Nếu $\\sqrt{x} = 16$ ($x \\ge 0$) thì $x$ bằng "
                "[[nguon:Chủ đề 3. Căn thức, A. Câu hỏi trắc nghiệm, Câu 5]]"
            ),
            "options": ["$8$", "$4$", "$256$", "$32$"],
            "answer": "C",
            "solution": (
                "Với $x \\ge 0$, từ $\\sqrt{x} = 16$ ta bình phương hai vế được $x = 16^2 = 256$ (thỏa mãn $x \\ge 0$).[[br]]"
                "Vậy chọn C."
            ),
            "hints": [],
        },
        # Bài 9: NB19+NB20 (2 ý giải phương trình căn cơ bản)
        {
            "type": "problem",
            "label": "Bài 9.",
            "level": 1,
            "tier": "onclass",
            "dang_id": "NB19+NB20",
            "statement": hai_cot(
                "Tìm $x$, biết:",
                [
                    "a) [NB] $\\sqrt{x} = 8$;",
                    "b) [NB] $\\sqrt{x} = 5$.",
                ],
                (
                    "SGK Chân trời sáng tạo 9 tập 1, Bài tập cuối chương 3, Bài 11; "
                    "Tài liệu Mathtech - Căn bậc hai và căn thức bậc hai, Dạng 5 - Bài 2"
                ),
            ),
            "solution": (
                "a) Điều kiện xác định: $x \\ge 0$.[[br]]"
                "Ta có $\\sqrt{x} = 8 \\Rightarrow x = 8^2 = 64$ (thỏa mãn điều kiện $x \\ge 0$).[[br]]"
                "Vậy $x = 64$.[[br]]"
                "b) Điều kiện xác định: $x \\ge 0$.[[br]]"
                "Ta có $\\sqrt{x} = 5 \\Rightarrow x = 5^2 = 25$ (thỏa mãn điều kiện $x \\ge 0$).[[br]]"
                "Vậy $x = 25$."
            ),
            "hints": [],
        },
    ]

    # Sửa lại tham chiếu số bài ở "Đích của buổi học" cho chính xác (NB có Bài 1..9, TH có Bài 10..12, VD có Bài 13..14)
    p1_blocks[0]["text"] = (
        "\\textbf{Đích của buổi học:} Bài 13 và Bài 14 — rút gọn biểu thức số có căn lồng kết hợp trục căn thức "
        "và giải phương trình chứa căn bằng phân tích thành nhân tử.[[br]]"
        "Bài 1--9 ôn đưa thừa số, rút gọn căn đồng dạng, so sánh và phương trình căn cơ bản; "
        "Bài 10--12 luyện trục căn thức, rút gọn phối hợp và giải phương trình chứa căn; Bài 13--14 vận dụng."
    )

    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Nhận biết",
        "blocks": p1_blocks,
        "teacher_note": (
            "Khoảng 42 phút — Bài 1--9 là câu nhận biết một bước: HS làm nhanh vào phiếu, GV chữa miệng và chốt quy tắc. "
            "Bài 1--5 đưa thừa số và rút gọn căn đồng dạng; Bài 6--7 so sánh và nhận biết mẫu thức; Bài 8--9 phương trình $\\sqrt{x} = m$."
        ),
    }

    # =========================================================================
    # CHẶNG 4: LUYỆN TẬP 2 — THÔNG HIỂU VÀ VẬN DỤNG (TH1..TH7, VD1..VD2)
    # =========================================================================
    vd1_de = hai_cot(
        "\\textbf{Ví dụ 1.} Trục căn thức ở mẫu các biểu thức sau:",
        [
            "a) $\\dfrac{4}{\\sqrt{3} - 1}$;",
            "b) $\\dfrac{2}{\\sqrt{5} + \\sqrt{3}}$.",
        ],
        "SGK Chân trời sáng tạo 9 tập 1, Bài 4, Ví dụ 3 (tr.53, tr.PDF 55)",
    )
    vd1_sol = (
        "[[br]]{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
        "\\hspace*{1.4em}a) Biểu thức liên hợp của mẫu $\\sqrt{3} - 1$ là $[[fill:\\sqrt{3} + 1]]$; tích $(\\sqrt{3} - 1)(\\sqrt{3} + 1) = 3 - 1 = [[fill:2]]$.[[br]]"
        "\\hspace*{1.4em}b) Biểu thức liên hợp của mẫu $\\sqrt{5} + \\sqrt{3}$ là $[[fill:\\sqrt{5} - \\sqrt{3}]]$; tích $(\\sqrt{5} + \\sqrt{3})(\\sqrt{5} - \\sqrt{3}) = 5 - 3 = [[fill:2]]$.[[br]]"
        "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
        "\\hspace*{1.4em}a) Ta có $\\dfrac{4}{\\sqrt{3} - 1} = \\dfrac{4([[fill:\\sqrt{3} + 1]])}{(\\sqrt{3} - 1)(\\sqrt{3} + 1)} = \\dfrac{4(\\sqrt{3} + 1)}{3 - 1} = \\dfrac{4(\\sqrt{3} + 1)}{[[fill:2]]} = [[fill:2(\\sqrt{3} + 1)]]$.[[br]]"
        "\\hspace*{1.4em}Vậy $\\dfrac{4}{\\sqrt{3} - 1} = [[fill:2(\\sqrt{3} + 1)]]$.[[br]]"
        "\\hspace*{1.4em}b) Ta có $\\dfrac{2}{\\sqrt{5} + \\sqrt{3}} = \\dfrac{2([[fill:\\sqrt{5} - \\sqrt{3}]])}{(\\sqrt{5} + \\sqrt{3})(\\sqrt{5} - \\sqrt{3})} = \\dfrac{2(\\sqrt{5} - \\sqrt{3})}{5 - 3} = \\dfrac{2(\\sqrt{5} - \\sqrt{3})}{[[fill:2]]} = [[fill:\\sqrt{5} - \\sqrt{3}]]$.[[br]]"
        "\\hspace*{1.4em}Vậy $\\dfrac{2}{\\sqrt{5} + \\sqrt{3}} = [[fill:\\sqrt{5} - \\sqrt{3}]]$."
    )

    vd2_text = (
        "\\textbf{Ví dụ 2.} Tìm $x$, biết: $\\sqrt{4x^2 - 28x + 49} = 7$. "
        "[[nguon:Tài liệu Mathtech - Căn bậc hai và căn thức bậc hai, Dạng 5 - Ví dụ 8 (tr.PDF 7)]][[br]]"
        "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
        "\\hspace*{1.4em}Nhận xét $4x^2 - 28x + 49 = (2x)^2 - 2 \\cdot 2x \\cdot 7 + 7^2 = ([[fill:2x - 7]])^2 \\ge 0$ với mọi $x \\in \\mathbb{R}$.[[br]]"
        "\\hspace*{1.4em}Áp dụng hằng đẳng thức $\\sqrt{A^2} = |A|$ để đưa về phương trình chứa dấu giá trị tuyệt đối.[[br]]"
        "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
        "\\hspace*{1.4em}Ta có $\\sqrt{4x^2 - 28x + 49} = 7$[[br]]"
        "\\hspace*{1.4em}$\\sqrt{([[fill:2x - 7]])^2} = 7$[[br]]"
        "\\hspace*{1.4em}$|[[fill:2x - 7]]| = 7$[[br]]"
        "\\hspace*{1.4em}Trường hợp 1: $2x - 7 = 7 \\Rightarrow 2x = 14 \\Rightarrow x = [[fill:7]]$.[[br]]"
        "\\hspace*{1.4em}Trường hợp 2: $2x - 7 = -7 \\Rightarrow 2x = 0 \\Rightarrow x = [[fill:0]]$.[[br]]"
        "\\hspace*{1.4em}Vậy $x \\in \\{[[fill:0; 7]]\\}$."
    )

    vd3_text = (
        "\\textbf{Ví dụ 3.} Trục căn thức ở mẫu và rút gọn biểu thức $\\sqrt{\\frac{2 - \\sqrt{3}}{2 + \\sqrt{3}}}$. "
        "[[nguon:3. Biến đổi đơn giản biểu thức chứa căn thức bậc hai (MATHTECH), Dạng 3 - Bài 3 (tr.PDF 7)]][[br]]"
        "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
        "\\hspace*{1.4em}Nhân cả tử và mẫu của phân thức trong căn với lượng liên hợp của mẫu là $[[fill:2 - \\sqrt{3}]] > 0$.[[br]]"
        "\\hspace*{1.4em}Mẫu trở thành $(2 + \\sqrt{3})(2 - \\sqrt{3}) = 4 - 3 = [[fill:1]]$; tử là $(2 - \\sqrt{3})^2$.[[br]]"
        "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
        "\\hspace*{1.4em}Ta có $\\sqrt{\\dfrac{2 - \\sqrt{3}}{2 + \\sqrt{3}}} = \\sqrt{\\dfrac{(2 - \\sqrt{3})^2}{(2 + \\sqrt{3})(2 - \\sqrt{3})}} = \\sqrt{\\dfrac{(2 - \\sqrt{3})^2}{[[fill:4 - 3]]}}$[[br]]"
        "\\hspace*{1.4em}$= \\sqrt{([[fill:2 - \\sqrt{3}]])^2} = |2 - \\sqrt{3}|$.[[br]]"
        "\\hspace*{1.4em}Vì $2 = \\sqrt{4} > \\sqrt{3}$ nên $2 - \\sqrt{3} > 0$, do đó $|2 - \\sqrt{3}| = [[fill:2 - \\sqrt{3}]]$.[[br]]"
        "\\hspace*{1.4em}Vậy $\\sqrt{\\dfrac{2 - \\sqrt{3}}{2 + \\sqrt{3}}} = [[fill:2 - \\sqrt{3}]]$."
    )

    p2_blocks = [
        {
            "type": "para",
            "variant": "heading",
            "text": "Thông hiểu",
        },
        {
            "type": "noted",
            "variant": "example",
            "text": vd1_de + vd1_sol,
        },
        # Bài 10: TH1+TH2+TH3 (4 ý rút gọn biểu thức số phối hợp trục căn)
        {
            "type": "problem",
            "label": "Bài 10.",
            "level": 2,
            "tier": "onclass",
            "dang_id": "TH1+TH2+TH3",
            "statement": hai_cot(
                "Rút gọn các biểu thức sau:",
                [
                    "a) [TH] $\\dfrac{2}{\\sqrt{3} + 1} + \\sqrt{(1 - \\sqrt{3})^2}$;",
                    "b) [TH] $\\dfrac{\\sqrt{10} - \\sqrt{20}}{\\sqrt{4} - \\sqrt{8}}$;",
                    "c) [TH] $\\sqrt{80} - \\sqrt{20} + \\dfrac{\\sqrt{90}}{\\sqrt{2}}$;",
                    "d) [TH] $\\dfrac{3}{\\sqrt{10} + \\sqrt{7}} - \\sqrt{10}$.",
                ],
                (
                    "Đề cuối kì I THCS Ngô Sĩ Liên (Hà Nội) 2024-2025, Bài 1; "
                    "Đề học kì I THCS và THPT Tạ Quang Bửu (Hà Nội) 2025-2026, Bài I.1; "
                    "Đề cuối kì I THCS và THPT M.V. Lô-mô-nô-xốp (Nam Từ Liêm, Hà Nội) 2024-2025, Đề 2, Bài I"
                ),
            ),
            "solution": (
                "a) Ta có $\\dfrac{2}{\\sqrt{3} + 1} + \\sqrt{(1 - \\sqrt{3})^2} = \\dfrac{2(\\sqrt{3} - 1)}{(\\sqrt{3} + 1)(\\sqrt{3} - 1)} + |1 - \\sqrt{3}|$.[[br]]"
                "Vì $1 < \\sqrt{3}$ nên $|1 - \\sqrt{3}| = \\sqrt{3} - 1$.[[br]]"
                "$= \\dfrac{2(\\sqrt{3} - 1)}{3 - 1} + (\\sqrt{3} - 1) = (\\sqrt{3} - 1) + (\\sqrt{3} - 1) = 2\\sqrt{3} - 2$.[[br]]"
                "Vậy giá trị biểu thức bằng $2\\sqrt{3} - 2$.[[br]]"
                "b) Ta có $\\dfrac{\\sqrt{10} - \\sqrt{20}}{\\sqrt{4} - \\sqrt{8}} = \\dfrac{\\sqrt{10}(1 - \\sqrt{2})}{2(1 - \\sqrt{2})} = \\dfrac{\\sqrt{10}}{2}$.[[br]]"
                "Vậy giá trị biểu thức bằng $\\dfrac{\\sqrt{10}}{2}$.[[br]]"
                "c) Ta có $\\sqrt{80} - \\sqrt{20} + \\dfrac{\\sqrt{90}}{\\sqrt{2}} = 4\\sqrt{5} - 2\\sqrt{5} + \\sqrt{45}$[[br]]"
                "$= 2\\sqrt{5} + 3\\sqrt{5} = 5\\sqrt{5}$.[[br]]"
                "Vậy giá trị biểu thức bằng $5\\sqrt{5}$.[[br]]"
                "d) Ta có $\\dfrac{3}{\\sqrt{10} + \\sqrt{7}} - \\sqrt{10} = \\dfrac{3(\\sqrt{10} - \\sqrt{7})}{(\\sqrt{10} + \\sqrt{7})(\\sqrt{10} - \\sqrt{7})} - \\sqrt{10}$[[br]]"
                "$= \\dfrac{3(\\sqrt{10} - \\sqrt{7})}{10 - 7} - \\sqrt{10} = \\sqrt{10} - \\sqrt{7} - \\sqrt{10} = -\\sqrt{7}$.[[br]]"
                "Vậy giá trị biểu thức bằng $-\\sqrt{7}$."
            ),
            "hints": [],
        },
        {
            "type": "noted",
            "variant": "example",
            "text": vd2_text,
        },
        # Bài 11: TH4+TH6 (2 ý giải PT đưa về căn đồng dạng)
        {
            "type": "problem",
            "label": "Bài 11.",
            "level": 2,
            "tier": "onclass",
            "dang_id": "TH4+TH6",
            "statement": hai_cot(
                "Giải các phương trình sau:",
                [
                    "a) [TH] $\\sqrt{4x - 8} + \\sqrt{x - 2} = 9$;",
                    "b) [TH] $\\sqrt{4x + 4} - 2\\sqrt{9x + 9} = \\sqrt{x + 1} - 15$.",
                ],
                (
                    "Đề học kì I Cụm chuyên môn số 14 (Hà Nội) 2025-2026, Bài 1.1; "
                    "Đề cuối kì I THCS Cầu Diễn (Hà Nội) 2025-2026, Bài 2"
                ),
            ),
            "solution": (
                "a) Điều kiện xác định: $x - 2 \\ge 0$, tức là $x \\ge 2$.[[br]]"
                "Với $x \\ge 2$, ta có $\\sqrt{4(x - 2)} + \\sqrt{x - 2} = 9$.[[br]]"
                "$2\\sqrt{x - 2} + \\sqrt{x - 2} = 9$[[br]]"
                "$3\\sqrt{x - 2} = 9$[[br]]"
                "$\\sqrt{x - 2} = 3$[[br]]"
                "$x - 2 = 9 \\Rightarrow x = 11$ (thỏa mãn điều kiện $x \\ge 2$).[[br]]"
                "Vậy nghiệm của phương trình là $x = 11$.[[br]]"
                "b) Điều kiện xác định: $x + 1 \\ge 0$, tức là $x \\ge -1$.[[br]]"
                "Với $x \\ge -1$, ta có $2\\sqrt{x + 1} - 2 \\cdot 3\\sqrt{x + 1} = \\sqrt{x + 1} - 15$.[[br]]"
                "$2\\sqrt{x + 1} - 6\\sqrt{x + 1} - \\sqrt{x + 1} = -15$[[br]]"
                "$-5\\sqrt{x + 1} = -15$[[br]]"
                "$\\sqrt{x + 1} = 3$[[br]]"
                "$x + 1 = 9 \\Rightarrow x = 8$ (thỏa mãn điều kiện $x \\ge -1$).[[br]]"
                "Vậy nghiệm của phương trình là $x = 8$."
            ),
            "hints": [],
        },
        # Bài 12: TH5+TH7 (2 ý giải PT dạng sqrt(A^2) = m và sqrt(A^2) = B)
        {
            "type": "problem",
            "label": "Bài 12.",
            "level": 2,
            "tier": "onclass",
            "dang_id": "TH5+TH7",
            "statement": hai_cot(
                "Giải các phương trình sau:",
                [
                    "a) [TH] $2\\sqrt{x^2 - 6x + 9} - 1 = 5$;",
                    "b) [TH] $\\sqrt{x^2 - 6x + 9} = 2x - 1$.",
                ],
                (
                    "Đề học kì I THCS Đức Giang (Hà Nội) 2025-2026, Bài I.2; "
                    "Đề học kì I THCS Nguyễn Du (Hoàn Kiếm, Hà Nội) 2025-2026, Bài 2.2"
                ),
            ),
            "solution": (
                "a) Ta có $x^2 - 6x + 9 = (x - 3)^2 \\ge 0$ với mọi $x \\in \\mathbb{R}$.[[br]]"
                "Phương trình đã cho trở thành $2\\sqrt{(x - 3)^2} = 6$.[[br]]"
                "$\\sqrt{(x - 3)^2} = 3$[[br]]"
                "$|x - 3| = 3$[[br]]"
                "Trường hợp 1: $x - 3 = 3 \\Rightarrow x = 6$.[[br]]"
                "Trường hợp 2: $x - 3 = -3 \\Rightarrow x = 0$.[[br]]"
                "Vậy tập nghiệm của phương trình là $S = \\{0; 6\\}$.[[br]]"
                "b) Điều kiện: $2x - 1 \\ge 0$, tức là $x \\ge \\dfrac{1}{2}$.[[br]]"
                "Phương trình đã cho trở thành $\\sqrt{(x - 3)^2} = 2x - 1$, hay $|x - 3| = 2x - 1$.[[br]]"
                "Trường hợp 1: $x - 3 = 2x - 1 \\Rightarrow -x = 2 \\Rightarrow x = -2$ (không thỏa mãn $x \\ge \\dfrac{1}{2}$, loại).[[br]]"
                "Trường hợp 2: $x - 3 = -(2x - 1) \\Rightarrow x - 3 = -2x + 1 \\Rightarrow 3x = 4 \\Rightarrow x = \\dfrac{4}{3}$ (thỏa mãn $x \\ge \\dfrac{1}{2}$).[[br]]"
                "Vậy nghiệm của phương trình là $x = \\dfrac{4}{3}$."
            ),
            "hints": [],
        },
        {
            "type": "para",
            "variant": "heading",
            "text": "Vận dụng",
        },
        {
            "type": "noted",
            "variant": "example",
            "text": vd3_text,
        },
        # Bài 13: VD1
        {
            "type": "problem",
            "label": "Bài 13.",
            "level": 3,
            "tier": "onclass",
            "dang_id": "VD1",
            "statement": (
                "[VD] Chứng minh giá trị của biểu thức sau là một số tự nhiên: "
                "$\\dfrac{4}{3 - \\sqrt{7}} - \\dfrac{6\\sqrt{2}}{\\sqrt{4 - \\sqrt{7}}}$. "
                "[[nguon:Chủ đề 3. Căn thức, B. Bài tập tự luận, Bài 3 (tr.PDF 26)]]"
            ),
            "solution": (
                "Đặt $A = \\dfrac{4}{3 - \\sqrt{7}} - \\dfrac{6\\sqrt{2}}{\\sqrt{4 - \\sqrt{7}}}$.[[br]]"
                "Ta có $\\dfrac{4}{3 - \\sqrt{7}} = \\dfrac{4(3 + \\sqrt{7})}{(3 - \\sqrt{7})(3 + \\sqrt{7})} = \\dfrac{4(3 + \\sqrt{7})}{9 - 7} = 6 + 2\\sqrt{7}$.[[br]]"
                "Lại có $\\dfrac{6\\sqrt{2}}{\\sqrt{4 - \\sqrt{7}}} = \\dfrac{6\\sqrt{2} \\cdot \\sqrt{2}}{\\sqrt{2(4 - \\sqrt{7})}} = \\dfrac{12}{\\sqrt{8 - 2\\sqrt{7}}} = \\dfrac{12}{\\sqrt{(\\sqrt{7} - 1)^2}}$.[[br]]"
                "Vì $\\sqrt{7} > 1$ nên $\\sqrt{(\\sqrt{7} - 1)^2} = \\sqrt{7} - 1$.[[br]]"
                "Trục căn thức ở mẫu, ta có $\\dfrac{12}{\\sqrt{7} - 1} = \\dfrac{12(\\sqrt{7} + 1)}{7 - 1} = 2\\sqrt{7} + 2$.[[br]]"
                "Khi đó $A = (6 + 2\\sqrt{7}) - (2\\sqrt{7} + 2) = 4 \\in \\mathbb{N}$.[[br]]"
                "Vậy giá trị của biểu thức đã cho là một số tự nhiên (điều phải chứng minh)."
            ),
            "hints": [],
        },
        # Bài 14: VD2
        {
            "type": "problem",
            "label": "Bài 14.",
            "level": 3,
            "tier": "onclass",
            "dang_id": "VD2",
            "statement": (
                "[VD] Giải phương trình: $x - 5\\sqrt{x} + 4 = 0$. "
                "[[nguon:Tài liệu Mathtech (Rút gọn biểu thức và các bài toán liên quan), Dạng 1, Bài 1 (tr.PDF 1)]]"
            ),
            "solution": (
                "Điều kiện xác định: $x \\ge 0$.[[br]]"
                "Với $x \\ge 0$, ta có:[[br]]"
                "$x - 5\\sqrt{x} + 4 = 0$[[br]]"
                "$x - \\sqrt{x} - 4\\sqrt{x} + 4 = 0$[[br]]"
                "$\\sqrt{x}(\\sqrt{x} - 1) - 4(\\sqrt{x} - 1) = 0$[[br]]"
                "$(\\sqrt{x} - 1)(\\sqrt{x} - 4) = 0$[[br]]"
                "Trường hợp 1: $\\sqrt{x} - 1 = 0 \\Rightarrow \\sqrt{x} = 1 \\Rightarrow x = 1$ (thỏa mãn $x \\ge 0$).[[br]]"
                "Trường hợp 2: $\\sqrt{x} - 4 = 0 \\Rightarrow \\sqrt{x} = 4 \\Rightarrow x = 16$ (thỏa mãn $x \\ge 0$).[[br]]"
                "Vậy tập nghiệm của phương trình là $S = \\{1; 16\\}$."
            ),
            "hints": [],
        },
    ]

    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Thông hiểu và vận dụng",
        "blocks": p2_blocks,
        "teacher_note": (
            "Khoảng 72 phút — GV giảng Ví dụ 1 (trục căn thức bằng liên hợp) trên bảng rồi HS tự làm Bài 10; "
            "giảng Ví dụ 2 ($\\sqrt{A^2} = m$) rồi HS tự làm Bài 11--12 (lưu ý đặt điều kiện $2x - 1 \\ge 0$ ở Bài 12b). "
            "Vận dụng: GV giảng Ví dụ 3 rồi HS tự làm Bài 13--14 cá nhân, gọi 2 HS lên bảng."
        ),
    }

    # =========================================================================
    # CHẶNG 5: TỔNG KẾT & BTVN (NB23..NB43, TH8..TH13, VD3..VD4)
    # =========================================================================
    btvn_blocks = [
        {
            "type": "mindmap",
            "caption": "Điền các ô trống để tự tóm tắt buổi học",
            "root": "Biến đổi căn \\& PT căn",
            "branches": [
                {
                    "label": "Đưa thừa số ($B \\ge 0$)",
                    "children": [
                        {"label": "$\\sqrt{A^2 B} =$ [[blank:1.6cm]] $\\sqrt{B}$"},
                        {"label": "$A < 0$: $A\\sqrt{B} = -$ [[blank:1.8cm]]"},
                    ],
                },
                {
                    "label": "Trục căn ở mẫu",
                    "children": [
                        {"label": "Mẫu $\\sqrt{B}$: nhân cả tử, mẫu với [[blank:1.4cm]]"},
                        {"label": "Mẫu $\\sqrt{A} \\pm \\sqrt{B}$: nhân [[blank:2.2cm]]"},
                    ],
                },
                {
                    "label": "Giải PT chứa căn",
                    "children": [
                        {"label": "Luôn đặt [[blank:2.0cm]] trước"},
                        {"label": "$\\sqrt{A^2} = m \\Rightarrow$ [[blank:1.8cm]] $= m$"},
                    ],
                },
            ],
        },
        {
            "type": "para",
            "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp.",
        },
        # Bài 15: NB24
        {
            "type": "problem",
            "label": "Bài 15.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB24",
            "statement": (
                "[NB] Đưa thừa số ra ngoài dấu căn: $\\sqrt{108}$. "
                "[[nguon:3. Biến đổi đơn giản biểu thức chứa căn thức bậc hai (MATHTECH), Dạng 1 - Bài 1]]"
            ),
            "solution": (
                "Ta có $\\sqrt{108} = \\sqrt{36 \\cdot 3} = \\sqrt{6^2 \\cdot 3} = 6\\sqrt{3}$.[[br]]"
                "Vậy $\\sqrt{108} = 6\\sqrt{3}$."
            ),
            "hints": [],
        },
        # Bài 16: NB25
        {
            "type": "problem",
            "label": "Bài 16.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB25",
            "statement": (
                "[NB] Đưa thừa số vào trong dấu căn: $3\\sqrt{5}$. "
                "[[nguon:3. Biến đổi đơn giản biểu thức chứa căn thức bậc hai (MATHTECH), Dạng 1 - Bài 2]]"
            ),
            "solution": (
                "Vì $3 > 0$ nên $3\\sqrt{5} = \\sqrt{3^2 \\cdot 5} = \\sqrt{45}$.[[br]]"
                "Vậy $3\\sqrt{5} = \\sqrt{45}$."
            ),
            "hints": [],
        },
        # Bài 17: NB23+NB26+NB27+NB28+NB29+NB30+NB31+NB32 (8 ý rút gọn căn đồng dạng)
        {
            "type": "problem",
            "label": "Bài 17.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB23+NB26+NB27+NB28+NB29+NB30+NB31+NB32",
            "statement": hai_cot(
                "Rút gọn các biểu thức sau:",
                [
                    "a) [NB] $\\sqrt{20} - \\sqrt{5}$;",
                    "b) [NB] $2\\sqrt{3} - \\sqrt{27}$;",
                    "c) [NB] $\\sqrt{75} + \\sqrt{48} - \\sqrt{300}$;",
                    "d) [NB] $2\\sqrt{48} - 3\\sqrt{75} + \\sqrt{27}$;",
                    "e) [NB] $2\\sqrt{27} + 5\\sqrt{12} - 3\\sqrt{48}$;",
                    "f) [NB] $\\sqrt{20} - 2\\sqrt{45} - 3\\sqrt{80} + \\sqrt{125}$;",
                    "g) [NB] $\\sqrt{32} - 3\\sqrt{8} + 2\\sqrt{50}$;",
                    "h) [NB] $2\\sqrt{3} - \\sqrt{12} + 5\\sqrt{48} - 7\\sqrt{75}$.",
                ],
                (
                    "SGK Cánh Diều 9 tập 1, §2 Ví dụ 6; SGK Chân trời sáng tạo 9 tập 1, Bài 4, Bài 4; "
                    "3. Biến đổi đơn giản biểu thức chứa căn thức bậc hai (MATHTECH), Dạng 1 - Bài 3; "
                    "Đề cuối kì I THCS Cầu Diễn (Hà Nội) 2025-2026, Bài 1; "
                    "Đề học kì I Cụm chuyên môn số 14 (Hà Nội) 2025-2026, Bài 1.2; "
                    "Đề học kì I Trường THCS Marie Curie (Hà Nội) 2025-2026, Bài 1; "
                    "Đề cuối kì I THCS Ngọc Thụy 2025-2026 (Mã đề T9-G1-901), Bài I.1; "
                    "Đề cuối kì I THCS Phúc Đồng 2025-2026, Đề số 902, Bài I.1"
                ),
            ),
            "solution": (
                "a) $\\sqrt{20} - \\sqrt{5} = 2\\sqrt{5} - \\sqrt{5} = \\sqrt{5}$. Vậy kết quả là $\\sqrt{5}$.[[br]]"
                "b) $2\\sqrt{3} - \\sqrt{27} = 2\\sqrt{3} - 3\\sqrt{3} = -\\sqrt{3}$. Vậy kết quả là $-\\sqrt{3}$.[[br]]"
                "c) $\\sqrt{75} + \\sqrt{48} - \\sqrt{300} = 5\\sqrt{3} + 4\\sqrt{3} - 10\\sqrt{3} = -\\sqrt{3}$. Vậy kết quả là $-\\sqrt{3}$.[[br]]"
                "d) $2\\sqrt{48} - 3\\sqrt{75} + \\sqrt{27} = 8\\sqrt{3} - 15\\sqrt{3} + 3\\sqrt{3} = -4\\sqrt{3}$. Vậy kết quả là $-4\\sqrt{3}$.[[br]]"
                "e) $2\\sqrt{27} + 5\\sqrt{12} - 3\\sqrt{48} = 6\\sqrt{3} + 10\\sqrt{3} - 12\\sqrt{3} = 4\\sqrt{3}$. Vậy kết quả là $4\\sqrt{3}$.[[br]]"
                "f) $\\sqrt{20} - 2\\sqrt{45} - 3\\sqrt{80} + \\sqrt{125} = 2\\sqrt{5} - 6\\sqrt{5} - 12\\sqrt{5} + 5\\sqrt{5} = -11\\sqrt{5}$. Vậy kết quả là $-11\\sqrt{5}$.[[br]]"
                "g) $\\sqrt{32} - 3\\sqrt{8} + 2\\sqrt{50} = 4\\sqrt{2} - 6\\sqrt{2} + 10\\sqrt{2} = 8\\sqrt{2}$. Vậy kết quả là $8\\sqrt{2}$.[[br]]"
                "h) $2\\sqrt{3} - \\sqrt{12} + 5\\sqrt{48} - 7\\sqrt{75} = 2\\sqrt{3} - 2\\sqrt{3} + 20\\sqrt{3} - 35\\sqrt{3} = -15\\sqrt{3}$. Vậy kết quả là $-15\\sqrt{3}$."
            ),
            "hints": [],
        },
        # Bài 18: NB33+NB34+NB35+NB36+NB38 (6 ý rút gọn căn đồng dạng & khử mẫu)
        {
            "type": "problem",
            "label": "Bài 18.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB33+NB34+NB35+NB36+NB38",
            "statement": hai_cot(
                "Thực hiện phép tính và rút gọn các biểu thức sau:",
                [
                    "a) [NB] $3\\sqrt{5} - \\sqrt{20} + 4\\sqrt{45} - 3\\sqrt{80}$;",
                    "b) [NB] $3\\sqrt{2} - 4\\sqrt{18} + 2\\sqrt{32} - \\sqrt{50}$;",
                    "c) [NB] $\\sqrt{24} - 4\\sqrt{6}$;",
                    "d) [NB] $2\\sqrt{27} - 2\\sqrt{12} + 4 - 2\\sqrt{3}$;",
                    "e) [NB] $-7\\sqrt{\\dfrac{1}{7}}$;",
                    "f) [NB] $6\\sqrt{\\dfrac{11}{6}} - \\sqrt{66}$.",
                ],
                (
                    "Đề cuối kì I THCS Phúc Đồng 2025-2026, Đề số 903, Bài I.1; "
                    "Đề cuối kì I THCS Xuân La (Hà Nội) 2024-2025, Bài 3.1; "
                    "SGK Chân trời sáng tạo 9 tập 1, Bài 4, Ví dụ 5; "
                    "Đề giữa kì I THCS Thái Thịnh 2025-2026, Câu II.1; "
                    "SGK Cánh Diều 9 tập 1, §2 Luyện tập 5"
                ),
            ),
            "solution": (
                "a) $3\\sqrt{5} - \\sqrt{20} + 4\\sqrt{45} - 3\\sqrt{80} = 3\\sqrt{5} - 2\\sqrt{5} + 12\\sqrt{5} - 12\\sqrt{5} = \\sqrt{5}$. Vậy kết quả là $\\sqrt{5}$.[[br]]"
                "b) $3\\sqrt{2} - 4\\sqrt{18} + 2\\sqrt{32} - \\sqrt{50} = 3\\sqrt{2} - 12\\sqrt{2} + 8\\sqrt{2} - 5\\sqrt{2} = -6\\sqrt{2}$. Vậy kết quả là $-6\\sqrt{2}$.[[br]]"
                "c) $\\sqrt{24} - 4\\sqrt{6} = 2\\sqrt{6} - 4\\sqrt{6} = -2\\sqrt{6}$. Vậy kết quả là $-2\\sqrt{6}$.[[br]]"
                "d) $2\\sqrt{27} - 2\\sqrt{12} + 4 - 2\\sqrt{3} = 6\\sqrt{3} - 4\\sqrt{3} + 4 - 2\\sqrt{3} = 4$. Vậy kết quả là $4$.[[br]]"
                "e) $-7\\sqrt{\\dfrac{1}{7}} = -\\sqrt{7^2 \\cdot \\dfrac{1}{7}} = -\\sqrt{7}$. Vậy kết quả là $-\\sqrt{7}$.[[br]]"
                "f) $6\\sqrt{\\dfrac{11}{6}} - \\sqrt{66} = \\sqrt{6^2 \\cdot \\dfrac{11}{6}} - \\sqrt{66} = \\sqrt{66} - \\sqrt{66} = 0$. Vậy kết quả là $0$."
            ),
            "hints": [],
        },
        # Bài 19: NB37+NB40 (3 ý so sánh)
        {
            "type": "problem",
            "label": "Bài 19.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB37+NB40",
            "statement": hai_cot(
                "So sánh:",
                [
                    "a) [NB] $3\\sqrt{5}$ và $\\sqrt{3^2 \\cdot 5}$;",
                    "b) [NB] $-5\\sqrt{2}$ và $-\\sqrt{(-5)^2 \\cdot 2}$;",
                    "c) [NB] $\\sqrt{3}$ và $\\sqrt{5}$.",
                ],
                "SGK Cánh Diều 9 tập 1, §2 Hoạt động 5; SGK Cánh Diều 9 tập 1, §1 Ví dụ 5",
            ),
            "solution": (
                "a) Ta có $3\\sqrt{5} = \\sqrt{3^2 \\cdot 5} = \\sqrt{45}$. Vậy $3\\sqrt{5} = \\sqrt{3^2 \\cdot 5}$.[[br]]"
                "b) Ta có $-\\sqrt{(-5)^2 \\cdot 2} = -|-5|\\sqrt{2} = -5\\sqrt{2}$. Vậy $-5\\sqrt{2} = -\\sqrt{(-5)^2 \\cdot 2}$.[[br]]"
                "c) Vì $3 < 5$ nên $\\sqrt{3} < \\sqrt{5}$. Vậy $\\sqrt{3} < \\sqrt{5}$."
            ),
            "hints": [],
        },
        # Bài 20: NB39
        {
            "type": "problem",
            "label": "Bài 20.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB39",
            "statement": (
                "[NB] Tính $\\sqrt{\\dfrac{4}{25}}$. "
                "[[nguon:SGK Cánh Diều 9 tập 1, §1 Ví dụ 4]]"
            ),
            "solution": (
                "Ta có $\\sqrt{\\dfrac{4}{25}} = \\dfrac{\\sqrt{4}}{\\sqrt{25}} = \\dfrac{2}{5}$.[[br]]"
                "Vậy $\\sqrt{\\dfrac{4}{25}} = \\dfrac{2}{5}$."
            ),
            "hints": [],
        },
        # Bài 21: NB41
        {
            "type": "problem",
            "label": "Bài 21.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB41",
            "statement": (
                "[NB] Khẳng định $\\sqrt{49} = 7$ là đúng hay sai? Giải thích vì sao. "
                "[[nguon:SGK Cánh Diều 9 tập 1, §1 Ví dụ 3]]"
            ),
            "solution": (
                "Vì $7 > 0$ và $7^2 = 49$ nên căn bậc hai số học của $49$ là $7$, tức là $\\sqrt{49} = 7$.[[br]]"
                "Vậy khẳng định $\\sqrt{49} = 7$ là đúng."
            ),
            "hints": [],
        },
        # Bài 22: NB42
        {
            "type": "problem",
            "label": "Bài 22.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB42",
            "statement": (
                "[NB] Biểu thức $\\sqrt{x + 1}$ có phải là một căn thức bậc hai hay không? Vì sao? "
                "[[nguon:SGK Cánh Diều 9 tập 1, §3 Ví dụ 1]]"
            ),
            "solution": (
                "Vì $x + 1$ là một biểu thức đại số nên $\\sqrt{x + 1}$ là một căn thức bậc hai.[[br]]"
                "Vậy $\\sqrt{x + 1}$ là một căn thức bậc hai."
            ),
            "hints": [],
        },
        # Bài 23: NB43
        {
            "type": "problem",
            "label": "Bài 23.",
            "level": 1,
            "tier": "btvn",
            "dang_id": "NB43",
            "statement": (
                "[NB] Tìm $x$, biết: $\\sqrt{x} = 4$. "
                "[[nguon:Chủ đề 3. Căn thức, B. Bài tập tự luận, Bài 4]]"
            ),
            "solution": (
                "Điều kiện xác định: $x \\ge 0$.[[br]]"
                "Ta có $\\sqrt{x} = 4 \\Rightarrow x = 4^2 = 16$ (thỏa mãn $x \\ge 0$).[[br]]"
                "Vậy $x = 16$."
            ),
            "hints": [],
        },
        # Bài 24: TH8+TH9+TH10 (4 ý tính giá trị biểu thức số)
        {
            "type": "problem",
            "label": "Bài 24.",
            "level": 2,
            "tier": "btvn",
            "dang_id": "TH8+TH9+TH10",
            "statement": hai_cot(
                "Tính giá trị các biểu thức sau:",
                [
                    "a) [TH] $M = \\sqrt{32} - 3\\sqrt{8} + 6\\sqrt{\\dfrac{1}{2}} + 2\\sqrt{50}$;",
                    "b) [TH] $A = (8\\sqrt{3} - 2\\sqrt{75} + \\sqrt{27})\\cdot\\sqrt{3}$;",
                    "c) [TH] $B = \\dfrac{14}{3 + \\sqrt{2}} + \\sqrt{(1 - 2\\sqrt{2})^2}$;",
                    "d) [TH] $N = \\dfrac{1}{\\sqrt{2} - 1} - \\sqrt{8} + \\sqrt{(2 - \\sqrt{2})^2} - 3$.",
                ],
                (
                    "Đề học kì I Phòng GD\\&ĐT Đông Anh (Hà Nội) 2024-2025, Bài I.3; "
                    "Đề cuối kì I THCS Ngô Sĩ Liên 2025-2026, Bài 1; "
                    "Đề học kì I lớp 9 Phường Ba Đình (Hà Nội) 2025-2026, Bài I.3"
                ),
            ),
            "solution": (
                "a) Ta có $M = 4\\sqrt{2} - 3 \\cdot 2\\sqrt{2} + 6 \\cdot \\dfrac{\\sqrt{2}}{2} + 2 \\cdot 5\\sqrt{2}$[[br]]"
                "$= 4\\sqrt{2} - 6\\sqrt{2} + 3\\sqrt{2} + 10\\sqrt{2} = 11\\sqrt{2}$.[[br]]"
                "Vậy $M = 11\\sqrt{2}$.[[br]]"
                "b) Ta có $A = (8\\sqrt{3} - 10\\sqrt{3} + 3\\sqrt{3})\\cdot\\sqrt{3}$[[br]]"
                "$= \\sqrt{3}\\cdot\\sqrt{3} = 3$.[[br]]"
                "Vậy $A = 3$.[[br]]"
                "c) Ta có $B = \\dfrac{14(3 - \\sqrt{2})}{(3 + \\sqrt{2})(3 - \\sqrt{2})} + |1 - 2\\sqrt{2}|$.[[br]]"
                "Vì $1 < 2\\sqrt{2}$ nên $|1 - 2\\sqrt{2}| = 2\\sqrt{2} - 1$.[[br]]"
                "$B = \\dfrac{14(3 - \\sqrt{2})}{9 - 2} + 2\\sqrt{2} - 1 = 2(3 - \\sqrt{2}) + 2\\sqrt{2} - 1 = 5$.[[br]]"
                "Vậy $B = 5$.[[br]]"
                "d) Ta có $N = \\dfrac{\\sqrt{2} + 1}{(\\sqrt{2} - 1)(\\sqrt{2} + 1)} - 2\\sqrt{2} + |2 - \\sqrt{2}| - 3$.[[br]]"
                "Vì $2 > \\sqrt{2}$ nên $|2 - \\sqrt{2}| = 2 - \\sqrt{2}$.[[br]]"
                "$N = (\\sqrt{2} + 1) - 2\\sqrt{2} + (2 - \\sqrt{2}) - 3 = -2\\sqrt{2}$.[[br]]"
                "Vậy $N = -2\\sqrt{2}$."
            ),
            "hints": [],
        },
        # Bài 25: TH11+TH12+TH13 (3 ý giải phương trình)
        {
            "type": "problem",
            "label": "Bài 25.",
            "level": 2,
            "tier": "btvn",
            "dang_id": "TH11+TH12+TH13",
            "statement": hai_cot(
                "Giải các phương trình sau:",
                [
                    "a) [TH] $\\sqrt{9x - 18} - 6\\sqrt{x - 2} = -12$;",
                    "b) [TH] $\\sqrt{x^2 + 4x + 4} = 3$;",
                    "c) [TH] $\\sqrt{x - 1} + \\dfrac{3}{2}\\sqrt{4x - 4} - \\sqrt{\\dfrac{18x - 18}{2}} = 5$.",
                ],
                (
                    "Đề cuối kì I Phòng GD\\&ĐT Hà Đông 2024-2025, Bài 1.2; "
                    "Đề cuối kì I THCS Ngô Sĩ Liên (Hà Nội) 2024-2025, Bài 2; "
                    "Đề học kì I THCS và THPT Tạ Quang Bửu (Hà Nội) 2025-2026, Bài I.2"
                ),
            ),
            "solution": (
                "a) Điều kiện xác định: $x - 2 \\ge 0$, tức là $x \\ge 2$.[[br]]"
                "Phương trình trở thành $3\\sqrt{x - 2} - 6\\sqrt{x - 2} = -12$.[[br]]"
                "$-3\\sqrt{x - 2} = -12 \\Rightarrow \\sqrt{x - 2} = 4 \\Rightarrow x - 2 = 16 \\Rightarrow x = 18$ (thỏa mãn $x \\ge 2$).[[br]]"
                "Vậy nghiệm của phương trình là $x = 18$.[[br]]"
                "b) Ta có $x^2 + 4x + 4 = (x + 2)^2 \\ge 0$ với mọi $x \\in \\mathbb{R}$.[[br]]"
                "Phương trình trở thành $\\sqrt{(x + 2)^2} = 3$, hay $|x + 2| = 3$.[[br]]"
                "Trường hợp 1: $x + 2 = 3 \\Rightarrow x = 1$.[[br]]"
                "Trường hợp 2: $x + 2 = -3 \\Rightarrow x = -5$.[[br]]"
                "Vậy tập nghiệm của phương trình là $S = \\{-5; 1\\}$.[[br]]"
                "c) Điều kiện xác định: $x - 1 \\ge 0$, tức là $x \\ge 1$.[[br]]"
                "Phương trình trở thành $\\sqrt{x - 1} + \\dfrac{3}{2} \\cdot 2\\sqrt{x - 1} - \\sqrt{9(x - 1)} = 5$.[[br]]"
                "$\\sqrt{x - 1} + 3\\sqrt{x - 1} - 3\\sqrt{x - 1} = 5$[[br]]"
                "$\\sqrt{x - 1} = 5 \\Rightarrow x - 1 = 25 \\Rightarrow x = 26$ (thỏa mãn $x \\ge 1$).[[br]]"
                "Vậy nghiệm của phương trình là $x = 26$."
            ),
            "hints": [],
        },
        # Bài 26: VD3
        {
            "type": "problem",
            "label": "Bài 26.",
            "level": 3,
            "tier": "btvn",
            "dang_id": "VD3",
            "statement": (
                "[VD] Rút gọn biểu thức: $C = \\dfrac{\\sqrt{63^3 + 1}}{\\sqrt{63^2 - 62}}$. "
                "[[nguon:SGK Cánh Diều 9 tập 1, Bài tập cuối chương III, Bài 3 (tr.PDF 73)]]"
            ),
            "solution": (
                "Áp dụng hằng đẳng thức $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$ với $a = 63$, $b = 1$, ta có:[[br]]"
                "$63^3 + 1 = (63 + 1)(63^2 - 63 + 1) = 64(63^2 - 62)$.[[br]]"
                "Thay vào $C$, ta có $C = \\dfrac{\\sqrt{64(63^2 - 62)}}{\\sqrt{63^2 - 62}} = \\sqrt{64} = 8$.[[br]]"
                "Vậy $C = 8$."
            ),
            "hints": [],
        },
        # Bài 27: VD4
        {
            "type": "problem",
            "label": "Bài 27.",
            "level": 3,
            "tier": "btvn",
            "dang_id": "VD4",
            "statement": (
                "[VD] Giải phương trình: $\\sqrt{x - 1} + \\sqrt{x^2 - 3x + 2} = 0$. "
                "[[nguon:Tài liệu Mathtech (Rút gọn biểu thức và các bài toán liên quan), Dạng 5, Bài 1 (tr.PDF 6)]]"
            ),
            "solution": (
                "Điều kiện xác định: $x - 1 \\ge 0$ và $x^2 - 3x + 2 \\ge 0$.[[br]]"
                "Vì $\\sqrt{x - 1} \\ge 0$ và $\\sqrt{x^2 - 3x + 2} \\ge 0$ nên tổng của chúng bằng $0$ khi và chỉ khi cả hai số hạng cùng bằng $0$:[[br]]"
                "$x - 1 = 0$ và $x^2 - 3x + 2 = 0$.[[br]]"
                "Từ $x - 1 = 0$ ta có $x = 1$.[[br]]"
                "Thay $x = 1$ vào $x^2 - 3x + 2$ ta được $1^2 - 3 \\cdot 1 + 2 = 0$ (thỏa mãn điều kiện xác định).[[br]]"
                "Vậy nghiệm của phương trình là $x = 1$."
            ),
            "hints": [],
        },
    ]

    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "blocks": btvn_blocks,
        "teacher_note": (
            "5 phút cuối buổi: HS điền sơ đồ tư duy tóm tắt 3 mảng kiến thức (đưa thừa số, trục căn thức, giải PT chứa căn). "
            "Giao BTVN Bài 15--27 (xếp từ NB đến TH, VD), nhắc HS kiểm tra ĐKXĐ ở Bài 25 và Bài 27."
        ),
    }

    return {
        "slug": "phieu-2-bien-doi-don-gian-va-phuong-trinh-chua-can",
        "title": "Bài 9 (phần 1). Biến đổi đơn giản biểu thức chứa căn và giải phương trình chứa căn",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG III · PHIẾU 2",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-03-can-bac-hai-can-bac-ba",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "stages": [stage1, stage2, stage3, stage4, stage5],
    }


def main() -> None:
    kiem_toan_sympy()
    seed = build_seed()
    OUT_PATH.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
