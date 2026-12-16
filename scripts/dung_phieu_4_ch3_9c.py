#!/usr/bin/env python3
"""Sinh Phiếu 4 — Chương III Đại số 9C (Bài 10 + Ôn tập chương III & kiểm tra chương 90 phút)
bám sát 100% thuyet-minh.json (luật 30/11, cập nhật 12/12/2026).
"""
from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = (
    ROOT
    / "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
    / "phieu-4-can-bac-ba-va-on-tap-chuong-iii.json"
)

_FRAC_RE = re.compile(r"\\d?frac\b")


def two_col(items: list[str]) -> str:
    """Căn 2 cột thẳng hàng bằng \\parbox[t]{0.48\\linewidth}, dãn nhẹ dòng có phân số."""
    lines: list[str] = []
    for i in range(0, len(items), 2):
        row = items[i : i + 2]
        has_frac = any(_FRAC_RE.search(x) for x in row)
        is_last_row = i + 2 >= len(items)
        pad_top = r"\rule{0pt}{14pt}" if has_frac else ""
        pad_bot = r"\vspace{3pt}" if (has_frac and not is_last_row) else ""
        left = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row[0]}{pad_bot}}}"
        if len(row) == 2:
            right = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row[1]}{pad_bot}}}"
            lines.append(left + r"\hfill" + right)
        else:
            lines.append(left)
    return "[[br]]".join(lines)


def build_seed() -> dict:
    # --- Chặng 1: Khám phá ---
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": (
            "Kiểm tra bài cũ 3--5 phút: HS trả lời miệng 3 câu hỏi ôn nhanh kiến thức trọng tâm "
            "Phiếu 3 (quy đồng rút gọn, so sánh và giải bất phương trình chứa căn) trước khi học "
            "Bài 10 và ôn tập chương III."
        ),
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    "Trả lời nhanh các câu hỏi sau:[[br]]"
                    "1) Nêu các bước quy đồng mẫu thức và rút gọn biểu thức chứa căn bậc hai.[[br]]"
                    "2) Khi giải bất phương trình chứa căn dạng $\\dfrac{a}{\\sqrt{x}-c} < 0$ (với $a > 0$), "
                    "ta xét dấu mẫu thức như thế nào?[[br]]"
                    "3) Sau khi tìm được giá trị $x$ thoả mãn phương trình hoặc bất phương trình chứa căn, "
                    "bước bắt buộc trước khi kết luận là gì?"
                ),
            },
            {
                "type": "para",
                "text": r"\textbf{Nhắc lại kiến thức đã học.}",
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "$\\bullet$\\; Căn bậc hai số học $\\sqrt{a}$ ($a \\ge 0$); hằng đẳng thức $\\sqrt{A^2} = |A|$.[[br]]"
                    "$\\bullet$\\; Khai căn tích, thương: $\\sqrt{A\\cdot B} = \\sqrt{A}\\cdot\\sqrt{B}$ ($A, B \\ge 0$) "
                    "và $\\sqrt{\\dfrac{A}{B}} = \\dfrac{\\sqrt{A}}{\\sqrt{B}}$ ($A \\ge 0, B > 0$).[[br]]"
                    "$\\bullet$\\; Hằng đẳng thức lập phương (Toán 8): $(a \\pm b)^3 = a^3 \\pm 3a^2b + 3ab^2 \\pm b^3$; "
                    "$a^3 + b^3 = (a + b)(a^2 - ab + b^2)$."
                ),
            },
        ],
    }

    # --- Chặng 2: Kiến thức cần nhớ ---
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": (
            "Giảng nhanh Bài 10 (Căn bậc ba, khoảng 5 phút) và hệ thống lại mạch kiến thức Chương III "
            "cùng khuôn giải dạng tìm $x \\in \\mathbb{Z}$ để $P \\in \\mathbb{Z}$."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Căn bậc ba và căn thức bậc ba (Bài 10)",
                "text": (
                    "$\\bullet$\\; Căn bậc ba của số thực $a$ là số thực $x$ sao cho $x^3 = a$, kí hiệu $\\sqrt[3]{a}$. "
                    "Mọi số thực $a$ đều có duy nhất một căn bậc ba.[[br]]"
                    "$\\bullet$\\; Tính chất: $(\\sqrt[3]{a})^3 = a$ và $\\sqrt[3]{a^3} = a$ với mọi số thực $a$.[[br]]"
                    "$\\bullet$\\; Điều kiện xác định của căn thức bậc ba $\\sqrt[3]{A}$ là điều kiện xác định của biểu thức $A$ "
                    "(không cần $A \\ge 0$)."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Tổng hợp kiến thức căn bậc hai (Bài 7 -- Bài 9)",
                "text": (
                    "$\\bullet$\\; Điều kiện xác định: $\\sqrt{A}$ xác định khi $A \\ge 0$; phân thức xác định khi mẫu thức khác $0$.[[br]]"
                    "$\\bullet$\\; Biến đổi đơn giản: $\\sqrt{A^2B} = |A|\\sqrt{B}$ ($B \\ge 0$); trục căn thức ở mẫu bằng nhân $\\sqrt{B}$ "
                    "hoặc biểu thức liên hợp $\\sqrt{A} \\mp \\sqrt{B}$.[[br]]"
                    "$\\bullet$\\; Rút gọn biểu thức chứa căn: tìm ĐKXĐ $\\rightarrow$ phân tích mẫu thành nhân tử $\\rightarrow$ "
                    "quy đồng, đổi dấu nếu cần $\\rightarrow$ thu gọn tử và rút gọn nhân tử chung."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "3. Tìm $x \\in \\mathbb{Z}$ để biểu thức $P$ nhận giá trị nguyên",
                "text": (
                    "$\\bullet$\\; Bước 1: Ghi rõ ĐKXĐ và rút gọn $P$ (nếu đề chưa rút gọn).[[br]]"
                    "$\\bullet$\\; Bước 2: Nếu tử còn chứa $\\sqrt{x}$ hoặc $x$, chia tử cho mẫu để tách phần nguyên: "
                    "$P = Q(\\sqrt{x}) + \\dfrac{b}{M(\\sqrt{x})}$ ($b \\in \\mathbb{Z}$).[[br]]"
                    "$\\bullet$\\; Bước 3: Xét trường hợp $x$ không chính phương (chú ý khả năng $P = 0$) và trường hợp "
                    "$\\sqrt{x} \\in \\mathbb{N}$ để $M(\\sqrt{x}) \\in \\text{Ư}(b)$. Giải tìm $x$, đối chiếu ĐKXĐ và $x \\in \\mathbb{Z}$."
                ),
            },
        ],
    }

    # --- Chặng 3: Luyện tập 1 — Nhận biết ---
    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Nhận biết",
        "teacher_note": (
            "Khoảng 18 phút — Bài 1--6 là các câu nhận biết: HS làm nhanh vào vở rồi GV chữa nhanh. "
            "Bài 1--2 luyện tính căn bậc ba và tìm ĐKXĐ căn thức bậc ba; Bài 3--6 ôn nhanh ĐKXĐ căn bậc hai, "
            "tính giá trị tại $x_0$, hằng đẳng thức $\\sqrt{A^2} = |A|$ và rút gọn biểu thức số."
        ),
        "blocks": [
            {
                "type": "para",
                "text": (
                    "\\textbf{Đích của buổi học:} Bài 11 --- tìm $x \\in \\mathbb{Z}$ để biểu thức $P$ nhận giá trị nguyên "
                    "trước khi làm bài kiểm tra chương III (90 phút).[[br]]"
                    "Bài 1--2 luyện căn bậc ba và ĐKXĐ căn thức bậc ba; Bài 3--6 ôn nhanh căn bậc hai; "
                    "Bài 7--10 thông hiểu tổng hợp (căn bậc ba, rút gọn, phương trình chứa căn, bài toán thực tế hình cầu); "
                    "Bài 11 vận dụng."
                ),
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — căn bậc ba và căn thức bậc ba",
            },
            {
                "type": "problem",
                "label": "Bài 1.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB1+NB2+NB3",
                "statement": (
                    "Tính giá trị của các biểu thức sau:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $A = \\sqrt[3]{-125} - \\sqrt[3]{8} - 2\\sqrt[3]{64}$;",
                        "b) [NB] $\\sqrt[3]{-8}$;",
                        "c) [NB] $\\sqrt[3]{0{,}125}$;",
                        "d) [NB] $\\sqrt[3]{0}$;",
                        "e) [NB] $B = \\sqrt[3]{8000} + \\sqrt[3]{0{,}125}$.",
                    ])
                    + " [[nguon:Đề cuối kì I THCS Hát Môn 2025-2026, Bài II.1a; "
                    "SGK Cánh Diều 9 tập 1, §1 Luyện tập 2; "
                    "SGK Chân trời sáng tạo 9 tập 1, Bài 2 - Thực hành 2, ý a]]"
                ),
                "solution": (
                    "a) $A = \\sqrt[3]{-125} - \\sqrt[3]{8} - 2\\sqrt[3]{64}$[[br]]"
                    "\\hspace*{1.4em}$A = -5 - 2 - 2\\cdot 4$[[br]]"
                    "\\hspace*{1.4em}$A = -5 - 2 - 8 = -15$.[[br]]"
                    "\\hspace*{1.4em}Vậy $A = -15$.[[br]]"
                    "b) Vì $(-2)^3 = -8$ nên $\\sqrt[3]{-8} = -2$.[[br]]"
                    "c) Vì $(0{,}5)^3 = 0{,}125$ nên $\\sqrt[3]{0{,}125} = 0{,}5$.[[br]]"
                    "d) Vì $0^3 = 0$ nên $\\sqrt[3]{0} = 0$.[[br]]"
                    "e) $B = \\sqrt[3]{8000} + \\sqrt[3]{0{,}125} = 20 + 0{,}5 = 20{,}5$.[[br]]"
                    "\\hspace*{1.4em}Vậy $B = 20{,}5$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 2.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB4",
                "statement": (
                    "Tìm điều kiện xác định cho mỗi căn thức bậc ba sau:[[br]]"
                    + two_col([
                        "a) [NB] $\\sqrt[3]{x^2 + x}$;",
                        "b) [NB] $\\sqrt[3]{\\dfrac{1}{x - 9}}$.",
                    ])
                    + " [[nguon:SGK Cánh Diều 9 tập 1, Luyện tập 6 - §3]]"
                ),
                "solution": (
                    "a) Biểu thức $x^2 + x$ xác định với mọi số thực $x$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt[3]{x^2 + x}$ xác định với mọi $x \\in \\mathbb{R}$.[[br]]"
                    "b) Biểu thức $\\dfrac{1}{x - 9}$ xác định khi $x - 9 \\ne 0$, tức là $x \\ne 9$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt[3]{\\dfrac{1}{x - 9}}$ xác định khi $x \\ne 9$."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — ôn tập căn bậc hai",
            },
            {
                "type": "problem",
                "label": "Bài 3.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB5",
                "statement": (
                    "Tìm điều kiện xác định cho mỗi căn thức bậc hai sau:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt{\\dfrac{x}{19}}$;",
                        "b) [NB] $\\sqrt{x - 2025}$;",
                        "c) [NB] $\\sqrt{2024 - x}$.",
                    ])
                    + " [[nguon:Tài liệu Mathtech - Căn bậc hai và căn thức bậc hai, Dạng 3 - Ví dụ 4]]"
                ),
                "solution": (
                    "a) $\\sqrt{\\dfrac{x}{19}}$ xác định khi $\\dfrac{x}{19} \\ge 0$, tức là $x \\ge 0$.[[br]]"
                    "b) $\\sqrt{x - 2025}$ xác định khi $x - 2025 \\ge 0$, tức là $x \\ge 2025$.[[br]]"
                    "c) $\\sqrt{2024 - x}$ xác định khi $2024 - x \\ge 0$, tức là $x \\le 2024$.[[br]]"
                    "Vậy ĐKXĐ là: a) $x \\ge 0$; b) $x \\ge 2025$; c) $x \\le 2024$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 4.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB6",
                "statement": (
                    "Tính giá trị của $\\sqrt{x^2 - 9}$ tại:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $x = 5$;",
                        "b) [NB] $x = -7$;",
                        "c) [NB] $x = \\sqrt{10}$.",
                    ])
                    + " [[nguon:SGK Cánh Diều 9 tập 1, §3 Ví dụ 2]]"
                ),
                "solution": (
                    "a) Tại $x = 5$: $\\sqrt{5^2 - 9} = \\sqrt{25 - 9} = \\sqrt{16} = 4$.[[br]]"
                    "b) Tại $x = -7$: $\\sqrt{(-7)^2 - 9} = \\sqrt{49 - 9} = \\sqrt{40} = 2\\sqrt{10}$.[[br]]"
                    "c) Tại $x = \\sqrt{10}$: $\\sqrt{(\\sqrt{10})^2 - 9} = \\sqrt{10 - 9} = \\sqrt{1} = 1$.[[br]]"
                    "Vậy giá trị của biểu thức lần lượt là: a) $4$; b) $2\\sqrt{10}$; c) $1$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 5.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB7",
                "statement": (
                    "[NB] Rút gọn biểu thức: $\\sqrt{a^4}$. "
                    "[[nguon:Tài liệu Mathtech - Căn bậc hai và căn thức bậc hai, A.II.2 - Ví dụ, ý a]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{a^4} = \\sqrt{(a^2)^2} = |a^2|$.[[br]]"
                    "Vì $a^2 \\ge 0$ với mọi số thực $a$ nên $|a^2| = a^2$.[[br]]"
                    "Vậy $\\sqrt{a^4} = a^2$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 6.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB8",
                "statement": (
                    "[NB] Thực hiện phép tính: $A = \\sqrt{20} + \\dfrac{1}{3}\\sqrt{45} - 0{,}75\\sqrt{80}$. "
                    "[[nguon:Đề cuối kì I THCS Phúc Đồng 2025-2026, Đề số 901, Bài I.1]]"
                ),
                "solution": (
                    "$A = \\sqrt{20} + \\dfrac{1}{3}\\sqrt{45} - 0{,}75\\sqrt{80}$[[br]]"
                    "$A = 2\\sqrt{5} + \\dfrac{1}{3}\\cdot 3\\sqrt{5} - \\dfrac{3}{4}\\cdot 4\\sqrt{5}$[[br]]"
                    "$A = 2\\sqrt{5} + \\sqrt{5} - 3\\sqrt{5} = 0$.[[br]]"
                    "Vậy $A = 0$."
                ),
                "hints": [],
            },
        ],
    }

    # --- Chặng 4: Luyện tập 2 — Thông hiểu và Vận dụng ---
    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Thông hiểu và Vận dụng",
        "teacher_note": (
            "Khoảng 36 phút — HS TỰ làm các bài TH (Bài 7--10), không gợi ý, GV gọi lên bảng chữa. "
            "Sang mục Vận dụng, GV giảng Ví dụ 1 trực tiếp trên bảng để chốt khuôn giải dạng tìm $x \\in \\mathbb{Z}$ "
            "để $P \\in \\mathbb{Z}$, rồi HS tự làm Bài 11 (nhấn mạnh kiểm tra thêm trường hợp $P = 0$ ứng với $x = 8$)."
        ),
        "blocks": [
            {
                "type": "para",
                "variant": "heading",
                "text": "Thông hiểu",
            },
            {
                "type": "problem",
                "label": "Bài 7.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH1",
                "statement": (
                    "[TH] Rút gọn rồi tính giá trị của biểu thức $\\sqrt[3]{27x^3 - 27x^2 + 9x - 1}$ tại $x = 7$. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 10, Bài 3.27]]"
                ),
                "solution": (
                    "Ta có $27x^3 - 27x^2 + 9x - 1 = (3x)^3 - 3\\cdot(3x)^2\\cdot 1 + 3\\cdot(3x)\\cdot 1^2 - 1^3 = (3x - 1)^3$.[[br]]"
                    "$\\sqrt[3]{27x^3 - 27x^2 + 9x - 1} = \\sqrt[3]{(3x - 1)^3} = 3x - 1$.[[br]]"
                    "Thay $x = 7$ vào biểu thức rút gọn, ta được: $3\\cdot 7 - 1 = 20$.[[br]]"
                    "Vậy biểu thức rút gọn là $3x - 1$ và giá trị của biểu thức tại $x = 7$ bằng $20$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 8.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH2",
                "statement": (
                    "[TH] Chứng minh: $\\left(1 + \\dfrac{a + \\sqrt{a}}{\\sqrt{a} + 1}\\right)"
                    "\\left(1 - \\dfrac{a - \\sqrt{a}}{\\sqrt{a} - 1}\\right) = 1 - a$ với $a \\ge 0$ và $a \\ne 1$. "
                    "[[nguon:3. Biến đổi đơn giản biểu thức chứa căn thức bậc hai (MATHTECH), Dạng 3 - Bài 7, ý 2]]"
                ),
                "solution": (
                    "Với $a \\ge 0$ và $a \\ne 1$, biến đổi vế trái ta có:[[br]]"
                    "$VT = \\left(1 + \\dfrac{\\sqrt{a}(\\sqrt{a} + 1)}{\\sqrt{a} + 1}\\right)"
                    "\\left(1 - \\dfrac{\\sqrt{a}(\\sqrt{a} - 1)}{\\sqrt{a} - 1}\\right)$[[br]]"
                    "$VT = (1 + \\sqrt{a})(1 - \\sqrt{a})$[[br]]"
                    "$VT = 1^2 - (\\sqrt{a})^2 = 1 - a = VP$.[[br]]"
                    "Vậy đẳng thức được chứng minh."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 9.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH3",
                "statement": (
                    "[TH] Giải phương trình: $\\sqrt{x - 2} + 3\\sqrt{9x - 18} = 10$. "
                    "[[nguon:Đề cuối kì I THCS Ngọc Thụy 2025-2026 (Mã đề T9-G1-901), Bài I.2a]]"
                ),
                "solution": (
                    "Điều kiện xác định: $x - 2 \\ge 0 \\Rightarrow x \\ge 2$.[[br]]"
                    "Ta có $\\sqrt{x - 2} + 3\\sqrt{9(x - 2)} = 10$[[br]]"
                    "$\\sqrt{x - 2} + 3\\cdot 3\\sqrt{x - 2} = 10$[[br]]"
                    "$\\sqrt{x - 2} + 9\\sqrt{x - 2} = 10$[[br]]"
                    "$10\\sqrt{x - 2} = 10$[[br]]"
                    "$\\sqrt{x - 2} = 1$[[br]]"
                    "$x - 2 = 1$[[br]]"
                    "$x = 3$ (thoả mãn ĐKXĐ $x \\ge 2$).[[br]]"
                    "Vậy phương trình có nghiệm $x = 3$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 10.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH4",
                "statement": (
                    "[TH] Một ly nước dạng hình trụ có chiều cao là $15$ cm, đường kính đáy là $5$ cm. "
                    "Bên trong ly có chứa một lượng nước cao $10$ cm. Người ta thả vào ly nước $5$ viên bi "
                    "hình cầu có cùng thể tích ngập hoàn toàn trong nước làm nước trong ly dâng lên bằng miệng ly "
                    "(giả sử độ dày của ly là không đáng kể). Tính bán kính của mỗi viên bi "
                    "(làm tròn kết quả đến hàng phần nghìn). "
                    "[[nguon:Đề thi thử vào 10 THCS Tự Lập Hà Nội 2026, Câu IV.1, ý b]]"
                ),
                "solution": (
                    "Bán kính đáy của ly nước hình trụ là: $R = \\dfrac{5}{2} = 2{,}5$ (cm).[[br]]"
                    "Chiều cao phần nước dâng lên bằng: $h = 15 - 10 = 5$ (cm).[[br]]"
                    "Thể tích phần nước dâng lên (cũng là tổng thể tích của $5$ viên bi) là:[[br]]"
                    "\\hspace*{1.4em}$V = \\pi R^2 h = \\pi \\cdot (2{,}5)^2 \\cdot 5 = 31{,}25\\pi$ (cm$^3$).[[br]]"
                    "Gọi $r$ (cm) là bán kính của mỗi viên bi ($r > 0$).[[br]]"
                    "Thể tích của $5$ viên bi hình cầu là: $5 \\cdot \\dfrac{4}{3}\\pi r^3 = \\dfrac{20}{3}\\pi r^3$ (cm$^3$).[[br]]"
                    "Ta có phương trình: $\\dfrac{20}{3}\\pi r^3 = 31{,}25\\pi$[[br]]"
                    "\\hspace*{1.4em}$r^3 = \\dfrac{31{,}25 \\cdot 3}{20} = \\dfrac{75}{16} = 4{,}6875$[[br]]"
                    "\\hspace*{1.4em}$r = \\sqrt[3]{4{,}6875} \\approx 1{,}674$ (cm).[[br]]"
                    "Vậy bán kính của mỗi viên bi xấp xỉ $1{,}674$ cm."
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
                "text": (
                    "\\textbf{Ví dụ 1.} Cho $P = \\dfrac{2}{\\sqrt{x} + 1}$ ($x \\ge 0$). "
                    "Với giá trị nguyên nào của $x$ thì $P$ là số nguyên? "
                    "[[nguon:Tài liệu Tìm x để P nguyên (MathTech), Dạng 1 - Ví dụ]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Điều kiện xác định: $x \\ge 0$.[[br]]"
                    "\\hspace*{1.4em}Với $x \\in \\mathbb{Z}$ và $x \\ge 0$, để $P \\in \\mathbb{Z}$ "
                    "thì $\\sqrt{x} + 1$ là [[fill:ước nguyên dương]] của $2$ (vì $\\sqrt{x} + 1 \\ge 1$).[[br]]"
                    "\\hspace*{1.4em}$\\bullet$\\; Với $\\sqrt{x} + 1 = 1 \\Rightarrow \\sqrt{x} = [[fill:0]] \\Rightarrow x = [[fill:0]]$ (thoả mãn ĐKXĐ).[[br]]"
                    "\\hspace*{1.4em}$\\bullet$\\; Với $\\sqrt{x} + 1 = 2 \\Rightarrow \\sqrt{x} = [[fill:1]] \\Rightarrow x = [[fill:1]]$ (thoả mãn ĐKXĐ).[[br]]"
                    "\\hspace*{1.4em}Vậy $x \\in \\{[[fill:0;\\, 1]]\\}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 11.",
                "level": 3,
                "tier": "onclass",
                "dang_id": "VD1",
                "statement": (
                    "[VD] Tìm $x \\in \\mathbb{Z}$ để biểu thức $P = \\dfrac{x - 8}{\\sqrt{x} - 3}$ ($x \\ge 0$, $x \\ne 9$) "
                    "nhận giá trị nguyên. "
                    "[[nguon:Tài liệu Tìm x để P nguyên (MathTech), Dạng 2 - Ví dụ]]"
                ),
                "solution": (
                    "Điều kiện xác định: $x \\ge 0$, $x \\ne 9$.[[br]]"
                    "Ta biến đổi $P = \\dfrac{x - 9 + 1}{\\sqrt{x} - 3} = \\dfrac{(\\sqrt{x} - 3)(\\sqrt{x} + 3) + 1}{\\sqrt{x} - 3} "
                    "= \\sqrt{x} + 3 + \\dfrac{1}{\\sqrt{x} - 3}$.[[br]]"
                    "Xét hai trường hợp với $x \\in \\mathbb{Z}$, $x \\ge 0$, $x \\ne 9$:[[br]]"
                    "$\\bullet$\\; Trường hợp 1: $x$ không là số chính phương (khi đó $\\sqrt{x}$ là số vô tỉ).[[br]]"
                    "\\hspace*{1.4em}Giả sử $P = k \\in \\mathbb{Z}$, ta có $x - 8 = k(\\sqrt{x} - 3) \\Rightarrow k\\sqrt{x} = x - 8 + 3k$.[[br]]"
                    "\\hspace*{1.4em}Vì $\\sqrt{x}$ vô tỉ còn $x - 8 + 3k \\in \\mathbb{Z}$ nên đẳng thức chỉ xảy ra khi $k = 0$ "
                    "và $x - 8 = 0 \\Rightarrow x = 8$ (thoả mãn ĐKXĐ).[[br]]"
                    "\\hspace*{1.4em}Thử lại: với $x = 8$ thì $P = 0 \\in \\mathbb{Z}$ (nhận).[[br]]"
                    "$\\bullet$\\; Trường hợp 2: $x$ là số chính phương (khi đó $\\sqrt{x} \\in \\mathbb{N}$).[[br]]"
                    "\\hspace*{1.4em}Vì $\\sqrt{x} + 3 \\in \\mathbb{Z}$ nên $P \\in \\mathbb{Z}$ khi $\\dfrac{1}{\\sqrt{x} - 3} \\in \\mathbb{Z}$, "
                    "tức là $(\\sqrt{x} - 3) \\in \\text{Ư}(1) = \\{-1;\\, 1\\}$.[[br]]"
                    "\\hspace*{1.4em}-- Với $\\sqrt{x} - 3 = -1 \\Rightarrow \\sqrt{x} = 2 \\Rightarrow x = 4$ (thoả mãn ĐKXĐ).[[br]]"
                    "\\hspace*{1.4em}-- Với $\\sqrt{x} - 3 = 1 \\Rightarrow \\sqrt{x} = 4 \\Rightarrow x = 16$ (thoả mãn ĐKXĐ).[[br]]"
                    "Vậy $x \\in \\{4;\\, 8;\\, 16\\}$."
                ),
                "hints": [],
            },
        ],
    }

    # --- Chặng 5: Tổng kết + Bài tập về nhà ---
    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "teacher_note": (
            "Sơ đồ tư duy 3--5 phút cuối phần ôn tập. Bài tập về nhà Bài 12--27 in thành phiếu riêng. "
            "Dành 90 phút còn lại làm đề kiểm tra chương III."
        ),
        "blocks": [
            {
                "type": "mindmap",
                "root": "Chương III",
                "caption": "Điền các ô trống để tự tóm tắt chương III",
                "branches": [
                    {
                        "label": "Căn bậc hai",
                        "children": [
                            {"label": "ĐKXĐ của $\\sqrt{A}$: $A [[blank:1.2cm]] 0$"},
                            {"label": "$\\sqrt{A^2} = [[blank:1.4cm]]$"},
                        ],
                    },
                    {
                        "label": "Biến đổi và rút gọn",
                        "children": [
                            {"label": "$\\sqrt{A^2B} = [[blank:1.8cm]]$ ($B \\ge 0$)"},
                            {"label": "Trục căn: nhân biểu thức [[blank:2.0cm]]"},
                        ],
                    },
                    {
                        "label": "Căn bậc ba",
                        "children": [
                            {"label": "$\\sqrt[3]{a^3} = [[blank:1.2cm]]$ với mọi $a \\in \\mathbb{R}$"},
                            {"label": "ĐKXĐ $\\sqrt[3]{A}$: không cần $A [[blank:1.2cm]] 0$"},
                        ],
                    },
                ],
            },
            {
                "type": "para",
                "text": r"\textbf{Bài tập về nhà}",
            },
            {
                "type": "problem",
                "label": "Bài 12.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB9",
                "statement": (
                    "Tìm căn bậc ba của mỗi số sau:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $-1$;",
                        "b) [NB] $64$;",
                        "c) [NB] $-0{,}064$;",
                        "d) [NB] $\\dfrac{1}{27}$.",
                    ])
                    + " [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 2 - Thực hành 1]]"
                ),
                "solution": (
                    "a) Vì $(-1)^3 = -1$ nên $\\sqrt[3]{-1} = -1$.[[br]]"
                    "b) Vì $4^3 = 64$ nên $\\sqrt[3]{64} = 4$.[[br]]"
                    "c) Vì $(-0{,}4)^3 = -0{,}064$ nên $\\sqrt[3]{-0{,}064} = -0{,}4$.[[br]]"
                    "d) Vì $\\left(\\dfrac{1}{3}\\right)^3 = \\dfrac{1}{27}$ nên $\\sqrt[3]{\\dfrac{1}{27}} = \\dfrac{1}{3}$.[[br]]"
                    "Vậy căn bậc ba của các số lần lượt là: a) $-1$; b) $4$; c) $-0{,}4$; d) $\\dfrac{1}{3}$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 13.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB10",
                "statement": (
                    "Tính:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt[3]{-27}$;",
                        "b) [NB] $\\sqrt[3]{\\dfrac{8}{125}}$;",
                        "c) [NB] $\\sqrt[3]{1000} + (\\sqrt[3]{8{,}9})^3$.",
                    ])
                    + " [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 2 - Ví dụ 2]]"
                ),
                "solution": (
                    "a) $\\sqrt[3]{-27} = \\sqrt[3]{(-3)^3} = -3$.[[br]]"
                    "b) $\\sqrt[3]{\\dfrac{8}{125}} = \\sqrt[3]{\\left(\\dfrac{2}{5}\\right)^3} = \\dfrac{2}{5}$.[[br]]"
                    "c) $\\sqrt[3]{1000} + (\\sqrt[3]{8{,}9})^3 = 10 + 8{,}9 = 18{,}9$.[[br]]"
                    "Vậy kết quả lần lượt là: a) $-3$; b) $\\dfrac{2}{5}$; c) $18{,}9$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 14.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB11",
                "statement": (
                    "Tìm điều kiện xác định cho mỗi căn thức bậc ba sau:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt[3]{2023 + x}$;",
                        "b) [NB] $\\sqrt[3]{\\dfrac{2022}{x^2}}$;",
                        "c) [NB] $\\sqrt[3]{\\dfrac{5}{x - 4}}$.",
                    ])
                    + " [[nguon:Tài liệu MathTech: Căn bậc ba. Căn thức bậc ba, Ví dụ 4]]"
                ),
                "solution": (
                    "a) Biểu thức $2023 + x$ xác định với mọi $x \\in \\mathbb{R}$.[[br]]"
                    "b) Biểu thức $\\dfrac{2022}{x^2}$ xác định khi $x^2 \\ne 0$, tức là $x \\ne 0$.[[br]]"
                    "c) Biểu thức $\\dfrac{5}{x - 4}$ xác định khi $x - 4 \\ne 0$, tức là $x \\ne 4$.[[br]]"
                    "Vậy ĐKXĐ là: a) mọi $x \\in \\mathbb{R}$; b) $x \\ne 0$; c) $x \\ne 4$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 15.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB12",
                "statement": (
                    "Tính giá trị của căn thức bậc ba:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt[3]{-\\dfrac{x}{5}}$ tại $x = -135$; $x = 320$;",
                        "b) [NB] $\\sqrt[3]{\\dfrac{1}{3x + 1}}$ tại $x = 21$; $x = \\dfrac{7}{3}$.",
                    ])
                    + " [[nguon:Tài liệu MathTech: Căn bậc ba. Căn thức bậc ba, Ví dụ 3]]"
                ),
                "solution": (
                    "a) $\\bullet$\\; Tại $x = -135$: $\\sqrt[3]{-\\dfrac{-135}{5}} = \\sqrt[3]{27} = 3$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$\\; Tại $x = 320$: $\\sqrt[3]{-\\dfrac{320}{5}} = \\sqrt[3]{-64} = -4$.[[br]]"
                    "b) $\\bullet$\\; Tại $x = 21$: $\\sqrt[3]{\\dfrac{1}{3\\cdot 21 + 1}} = \\sqrt[3]{\\dfrac{1}{64}} = \\dfrac{1}{4}$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$\\; Tại $x = \\dfrac{7}{3}$: $\\sqrt[3]{\\dfrac{1}{3\\cdot \\dfrac{7}{3} + 1}} = \\sqrt[3]{\\dfrac{1}{8}} = \\dfrac{1}{2}$.[[br]]"
                    "Vậy kết quả là: a) $3$ và $-4$; b) $\\dfrac{1}{4}$ và $\\dfrac{1}{2}$."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — ôn tập căn bậc hai",
            },
            {
                "type": "problem",
                "label": "Bài 16.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB13",
                "statement": (
                    "Tìm các căn bậc hai của mỗi số sau:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $36$;",
                        "b) [NB] $\\dfrac{4}{49}$;",
                        "c) [NB] $1{,}44$;",
                        "d) [NB] $0$.",
                    ])
                    + " [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 1 - Thực hành 1]]"
                ),
                "solution": (
                    "a) Căn bậc hai của $36$ là $6$ và $-6$ (vì $6^2 = (-6)^2 = 36$).[[br]]"
                    "b) Căn bậc hai của $\\dfrac{4}{49}$ là $\\dfrac{2}{7}$ và $-\\dfrac{2}{7}$.[[br]]"
                    "c) Căn bậc hai của $1{,}44$ là $1{,}2$ và $-1{,}2$.[[br]]"
                    "d) Căn bậc hai của $0$ là $0$.[[br]]"
                    "Vậy các căn bậc hai lần lượt là: a) $\\pm 6$; b) $\\pm\\dfrac{2}{7}$; c) $\\pm 1{,}2$; d) $0$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 17.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB14+NB15",
                "statement": (
                    "Tìm điều kiện xác định của mỗi biểu thức sau:[[br]]"
                    + two_col([
                        "a) [NB] $\\sqrt{x - 2}$;",
                        "b) [NB] $\\sqrt{5 - 2x}$.",
                    ])
                    + " [[nguon:Chủ đề 3. Căn thức, Ví dụ 2, ý a; SGK Chân trời sáng tạo 9 tập 1, Bài 1 - Ví dụ 6, ý a]]"
                ),
                "solution": (
                    "a) Biểu thức $\\sqrt{x - 2}$ xác định khi $x - 2 \\ge 0$, tức là $x \\ge 2$.[[br]]"
                    "b) Biểu thức $\\sqrt{5 - 2x}$ xác định khi $5 - 2x \\ge 0 \\Rightarrow 2x \\le 5 \\Rightarrow x \\le \\dfrac{5}{2}$.[[br]]"
                    "Vậy ĐKXĐ là: a) $x \\ge 2$; b) $x \\le \\dfrac{5}{2}$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 18.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB16",
                "statement": (
                    "Áp dụng quy tắc về căn bậc hai của một tích, hãy tính:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt{81 \\cdot 49}$;",
                        "b) [NB] $\\sqrt{5} \\cdot \\sqrt{20}$;",
                        "c) [NB] $\\sqrt{1{,}3} \\cdot \\sqrt{10} \\cdot \\sqrt{13}$.",
                    ])
                    + " [[nguon:SGK Cánh Diều 9 tập 1, §2 Ví dụ 2]]"
                ),
                "solution": (
                    "a) $\\sqrt{81 \\cdot 49} = \\sqrt{81} \\cdot \\sqrt{49} = 9 \\cdot 7 = 63$.[[br]]"
                    "b) $\\sqrt{5} \\cdot \\sqrt{20} = \\sqrt{5 \\cdot 20} = \\sqrt{100} = 10$.[[br]]"
                    "c) $\\sqrt{1{,}3} \\cdot \\sqrt{10} \\cdot \\sqrt{13} = \\sqrt{1{,}3 \\cdot 10 \\cdot 13} = \\sqrt{13^2} = 13$.[[br]]"
                    "Vậy kết quả lần lượt là: a) $63$; b) $10$; c) $13$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 19.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB17",
                "statement": (
                    "Áp dụng quy tắc về căn bậc hai của một thương, hãy tính:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt{\\dfrac{4}{25}}$;",
                        "b) [NB] $\\sqrt{\\dfrac{1{,}69}{0{,}25}}$;",
                        "c) [NB] $\\dfrac{\\sqrt{216}}{\\sqrt{6}}$.",
                    ])
                    + " [[nguon:SGK Cánh Diều 9 tập 1, §2 Ví dụ 4]]"
                ),
                "solution": (
                    "a) $\\sqrt{\\dfrac{4}{25}} = \\dfrac{\\sqrt{4}}{\\sqrt{25}} = \\dfrac{2}{5}$.[[br]]"
                    "b) $\\sqrt{\\dfrac{1{,}69}{0{,}25}} = \\dfrac{\\sqrt{1{,}69}}{\\sqrt{0{,}25}} = \\dfrac{1{,}3}{0{,}5} = 2{,}6$.[[br]]"
                    "c) $\\dfrac{\\sqrt{216}}{\\sqrt{6}} = \\sqrt{\\dfrac{216}{6}} = \\sqrt{36} = 6$.[[br]]"
                    "Vậy kết quả lần lượt là: a) $\\dfrac{2}{5}$; b) $2{,}6$; c) $6$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 20.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB18",
                "statement": (
                    "Đưa thừa số ra ngoài dấu căn:\\\\*[3pt]"
                    + two_col([
                        "a) [NB] $\\sqrt{7^2 \\cdot 2}$;",
                        "b) [NB] $\\sqrt{(-11)^2 \\cdot 3}$;",
                        "c) [NB] $\\sqrt{50}$.",
                    ])
                    + " [[nguon:SGK Cánh Diều 9 tập 1, §2 Ví dụ 5]]"
                ),
                "solution": (
                    "a) $\\sqrt{7^2 \\cdot 2} = |7|\\sqrt{2} = 7\\sqrt{2}$.[[br]]"
                    "b) $\\sqrt{(-11)^2 \\cdot 3} = |-11|\\sqrt{3} = 11\\sqrt{3}$.[[br]]"
                    "c) $\\sqrt{50} = \\sqrt{25 \\cdot 2} = \\sqrt{5^2 \\cdot 2} = 5\\sqrt{2}$.[[br]]"
                    "Vậy kết quả lần lượt là: a) $7\\sqrt{2}$; b) $11\\sqrt{3}$; c) $5\\sqrt{2}$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 21.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB19",
                "statement": (
                    "[NB] Dùng máy tính cầm tay để tính giá trị (đúng hoặc gần đúng) của $\\sqrt{0{,}35}$ "
                    "(làm tròn kết quả đến hàng phần nghìn). "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1 Ví dụ 10, ý a]]"
                ),
                "solution": (
                    "Dùng máy tính cầm tay, ta có $\\sqrt{0{,}35} \\approx 0{,}5916079\\ldots \\approx 0{,}592$.[[br]]"
                    "Vậy $\\sqrt{0{,}35} \\approx 0{,}592$."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Thông hiểu",
            },
            {
                "type": "problem",
                "label": "Bài 22.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH5+TH6",
                "statement": (
                    "Rút gọn các biểu thức sau:\\\\*[3pt]"
                    + two_col([
                        "a) [TH] $A = 14\\sqrt{125} - \\dfrac{4\\sqrt{15}}{\\sqrt{3}} - 13\\sqrt{15}\\cdot\\sqrt{3}$;",
                        "b) [TH] $B = \\sqrt{(2 - \\sqrt{3})^2} - \\sqrt{75} + \\dfrac{3 - \\sqrt{3}}{\\sqrt{3} - 1} + \\sqrt{3\\cdot(-5)^2}$;",
                        "c) [TH] $C = \\sqrt{20} - \\dfrac{1}{3}\\sqrt{45} + 2\\sqrt{(1 - \\sqrt{5})^2}$.",
                    ])
                    + " [[nguon:Đề cuối kì I Phòng GD\\&ĐT Hà Đông 2024-2025, Bài 1.1; "
                    "Đề cuối kì I THCS Ngô Gia Tự (Hà Nội) 2025-2026, Mã đề 01, Câu I.3]]"
                ),
                "solution": (
                    "a) $A = 14\\sqrt{125} - \\dfrac{4\\sqrt{15}}{\\sqrt{3}} - 13\\sqrt{15}\\cdot\\sqrt{3}$[[br]]"
                    "\\hspace*{1.4em}$A = 14\\cdot 5\\sqrt{5} - 4\\sqrt{5} - 13\\sqrt{45}$[[br]]"
                    "\\hspace*{1.4em}$A = 70\\sqrt{5} - 4\\sqrt{5} - 13\\cdot 3\\sqrt{5} = 70\\sqrt{5} - 4\\sqrt{5} - 39\\sqrt{5} = 27\\sqrt{5}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $A = 27\\sqrt{5}$.[[br]]"
                    "b) $B = |2 - \\sqrt{3}| - 5\\sqrt{3} + \\dfrac{\\sqrt{3}(\\sqrt{3} - 1)}{\\sqrt{3} - 1} + |-5|\\sqrt{3}$[[br]]"
                    "\\hspace*{1.4em}Vì $2 > \\sqrt{3}$ nên $|2 - \\sqrt{3}| = 2 - \\sqrt{3}$.[[br]]"
                    "\\hspace*{1.4em}$B = 2 - \\sqrt{3} - 5\\sqrt{3} + \\sqrt{3} + 5\\sqrt{3} = 2$.[[br]]"
                    "\\hspace*{1.4em}Vậy $B = 2$.[[br]]"
                    "c) $C = 2\\sqrt{5} - \\dfrac{1}{3}\\cdot 3\\sqrt{5} + 2|1 - \\sqrt{5}|$[[br]]"
                    "\\hspace*{1.4em}Vì $1 < \\sqrt{5}$ nên $|1 - \\sqrt{5}| = \\sqrt{5} - 1$.[[br]]"
                    "\\hspace*{1.4em}$C = 2\\sqrt{5} - \\sqrt{5} + 2(\\sqrt{5} - 1) = \\sqrt{5} + 2\\sqrt{5} - 2 = 3\\sqrt{5} - 2$.[[br]]"
                    "\\hspace*{1.4em}Vậy $C = 3\\sqrt{5} - 2$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 23.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH7",
                "statement": (
                    "[TH] Tìm điều kiện xác định của biểu thức "
                    "$A = \\left(\\dfrac{1}{\\sqrt{x} - 2} - \\dfrac{1}{x - 2\\sqrt{x}}\\right) : "
                    "\\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x} + 2}$. "
                    "[[nguon:Đề KSCL giữa học kì I Hệ thống giáo dục Newton - Pascal 2026-2027, Bài II.2]]"
                ),
                "solution": (
                    "Để biểu thức $A$ xác định, ta có các điều kiện sau:[[br]]"
                    "$\\bullet$\\; $x \\ge 0$ (để $\\sqrt{x}$ xác định).[[br]]"
                    "$\\bullet$\\; $\\sqrt{x} - 2 \\ne 0 \\Rightarrow \\sqrt{x} \\ne 2 \\Rightarrow x \\ne 4$.[[br]]"
                    "$\\bullet$\\; $x - 2\\sqrt{x} = \\sqrt{x}(\\sqrt{x} - 2) \\ne 0 \\Rightarrow x \\ne 0$ và $x \\ne 4$.[[br]]"
                    "$\\bullet$\\; $\\sqrt{x} + 2 \\ne 0$ (luôn đúng với $x \\ge 0$).[[br]]"
                    "$\\bullet$\\; $\\dfrac{(\\sqrt{x} - 1)^2}{\\sqrt{x} + 2} \\ne 0 \\Rightarrow (\\sqrt{x} - 1)^2 \\ne 0 "
                    "\\Rightarrow \\sqrt{x} \\ne 1 \\Rightarrow x \\ne 1$.[[br]]"
                    "Vậy điều kiện xác định của $A$ là $x > 0$, $x \\ne 1$ và $x \\ne 4$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 24.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH8+TH9",
                "statement": (
                    "Giải các phương trình:[[br]]"
                    + two_col([
                        "a) [TH] $\\sqrt{4x + 8} - \\sqrt{x + 2} + \\dfrac{3}{2}\\sqrt{16x + 32} = 14$;",
                        "b) [TH] $\\sqrt{x - 2} + \\sqrt{4x - 8} = 6$.",
                    ])
                    + " [[nguon:Đề kiểm tra cuối kì I THCS Giang Biên 2025-2026 - Đề 01, Câu 1.2, ý b; "
                    "Đề kiểm tra cuối học kì 1 Trường THCS và THPT M.V. Lô-mô-nô-xốp (Nam Từ Liêm, Hà Nội) 2024-2025, Đề 2, Bài II.1, ý a]]"
                ),
                "solution": (
                    "a) Điều kiện xác định: $x + 2 \\ge 0 \\Rightarrow x \\ge -2$.[[br]]"
                    "\\hspace*{1.4em}Ta có $\\sqrt{4(x + 2)} - \\sqrt{x + 2} + \\dfrac{3}{2}\\sqrt{16(x + 2)} = 14$[[br]]"
                    "\\hspace*{1.4em}$2\\sqrt{x + 2} - \\sqrt{x + 2} + \\dfrac{3}{2}\\cdot 4\\sqrt{x + 2} = 14$[[br]]"
                    "\\hspace*{1.4em}$(2 - 1 + 6)\\sqrt{x + 2} = 14$[[br]]"
                    "\\hspace*{1.4em}$7\\sqrt{x + 2} = 14$[[br]]"
                    "\\hspace*{1.4em}$\\sqrt{x + 2} = 2$[[br]]"
                    "\\hspace*{1.4em}$x + 2 = 4 \\Rightarrow x = 2$ (thoả mãn ĐKXĐ).[[br]]"
                    "\\hspace*{1.4em}Vậy phương trình có nghiệm $x = 2$.[[br]]"
                    "b) Điều kiện xác định: $x - 2 \\ge 0 \\Rightarrow x \\ge 2$.[[br]]"
                    "\\hspace*{1.4em}Ta có $\\sqrt{x - 2} + \\sqrt{4(x - 2)} = 6$[[br]]"
                    "\\hspace*{1.4em}$\\sqrt{x - 2} + 2\\sqrt{x - 2} = 6$[[br]]"
                    "\\hspace*{1.4em}$3\\sqrt{x - 2} = 6$[[br]]"
                    "\\hspace*{1.4em}$\\sqrt{x - 2} = 2$[[br]]"
                    "\\hspace*{1.4em}$x - 2 = 4 \\Rightarrow x = 6$ (thoả mãn ĐKXĐ).[[br]]"
                    "\\hspace*{1.4em}Vậy phương trình có nghiệm $x = 6$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 25.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH10",
                "statement": (
                    "[TH] Chứng minh: $(\\sqrt[3]{2} + 1)\\left[(\\sqrt[3]{2})^2 - \\sqrt[3]{2} + 1\\right] = 3$. "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1 Bài 5, ý b]]"
                ),
                "solution": (
                    "Áp dụng hằng đẳng thức $(a + b)(a^2 - ab + b^2) = a^3 + b^3$, ta có:[[br]]"
                    "$VT = (\\sqrt[3]{2} + 1)\\left[(\\sqrt[3]{2})^2 - \\sqrt[3]{2}\\cdot 1 + 1^2\\right]$[[br]]"
                    "$VT = (\\sqrt[3]{2})^3 + 1^3 = 2 + 1 = 3 = VP$.[[br]]"
                    "Vậy đẳng thức được chứng minh."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Vận dụng",
            },
            {
                "type": "problem",
                "label": "Bài 26.",
                "level": 3,
                "tier": "btvn",
                "dang_id": "VD2",
                "statement": (
                    "[VD] Cho hai biểu thức $A = \\dfrac{\\sqrt{x}}{3\\sqrt{x} + 1}$ và "
                    "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 3}$ với $x > 0$, $x \\ne 9$. "
                    "Đặt $P = B : A$. Tìm giá trị nguyên lớn nhất của $x$ để $P < 3$. "
                    "[[nguon:Đề cuối kì I THCS Tân Triều 2025-2026, Câu 2, ý 3]]"
                ),
                "solution": (
                    "Với $x > 0$, $x \\ne 9$, ta có:[[br]]"
                    "$P = B : A = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 3} : \\dfrac{\\sqrt{x}}{3\\sqrt{x} + 1} "
                    "= \\dfrac{\\sqrt{x}}{\\sqrt{x} - 3} \\cdot \\dfrac{3\\sqrt{x} + 1}{\\sqrt{x}} "
                    "= \\dfrac{3\\sqrt{x} + 1}{\\sqrt{x} - 3}$.[[br]]"
                    "Để $P < 3$, ta có bất phương trình:[[br]]"
                    "\\hspace*{1.4em}$\\dfrac{3\\sqrt{x} + 1}{\\sqrt{x} - 3} < 3$[[br]]"
                    "\\hspace*{1.4em}$\\dfrac{3\\sqrt{x} + 1}{\\sqrt{x} - 3} - 3 < 0$[[br]]"
                    "\\hspace*{1.4em}$\\dfrac{3\\sqrt{x} + 1 - 3(\\sqrt{x} - 3)}{\\sqrt{x} - 3} < 0$[[br]]"
                    "\\hspace*{1.4em}$\\dfrac{10}{\\sqrt{x} - 3} < 0$.[[br]]"
                    "Vì $10 > 0$ nên $\\sqrt{x} - 3 < 0 \\Rightarrow \\sqrt{x} < 3 \\Rightarrow x < 9$.[[br]]"
                    "Kết hợp với ĐKXĐ $x > 0$, $x \\ne 9$, ta được $0 < x < 9$.[[br]]"
                    "Vì $x$ nguyên và lớn nhất nên $x = 8$.[[br]]"
                    "Vậy giá trị nguyên lớn nhất của $x$ để $P < 3$ là $x = 8$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 27.",
                "level": 3,
                "tier": "btvn",
                "dang_id": "VD3",
                "statement": (
                    "[VD] Cho hai biểu thức $A = \\dfrac{3 - \\sqrt{x}}{\\sqrt{x} - 1}$ và "
                    "$B = \\dfrac{\\sqrt{x}}{\\sqrt{x} - 1}$ với $x \\ge 0$, $x \\ne 1$. "
                    "Tìm các giá trị nguyên của $x$ để $A + B$ nhận giá trị nguyên. "
                    "[[nguon:Đề kiểm tra chất lượng học kì II Toán 9 Phòng GD\\&ĐT Hai Bà Trưng (Hà Nội) 2024-2025, Bài II, ý 3]]"
                ),
                "solution": (
                    "Với $x \\ge 0$, $x \\ne 1$, ta có:[[br]]"
                    "$A + B = \\dfrac{3 - \\sqrt{x}}{\\sqrt{x} - 1} + \\dfrac{\\sqrt{x}}{\\sqrt{x} - 1} "
                    "= \\dfrac{3}{\\sqrt{x} - 1}$.[[br]]"
                    "Với $x \\in \\mathbb{Z}$, $x \\ge 0$, $x \\ne 1$, để $\\dfrac{3}{\\sqrt{x} - 1} \\in \\mathbb{Z}$ "
                    "thì $\\sqrt{x} - 1$ phải là số nguyên (vì $3 \\ne 0$) và là ước của $3$.[[br]]"
                    "Vì $\\sqrt{x} \\ge 0$ nên $\\sqrt{x} - 1 \\ge -1$; các ước của $3$ không nhỏ hơn $-1$ là $-1$, $1$, $3$.[[br]]"
                    "$\\bullet$\\; Với $\\sqrt{x} - 1 = -1 \\Rightarrow \\sqrt{x} = 0 \\Rightarrow x = 0$ (thoả mãn ĐKXĐ).[[br]]"
                    "$\\bullet$\\; Với $\\sqrt{x} - 1 = 1 \\Rightarrow \\sqrt{x} = 2 \\Rightarrow x = 4$ (thoả mãn ĐKXĐ).[[br]]"
                    "$\\bullet$\\; Với $\\sqrt{x} - 1 = 3 \\Rightarrow \\sqrt{x} = 4 \\Rightarrow x = 16$ (thoả mãn ĐKXĐ).[[br]]"
                    "Vậy $x \\in \\{0;\\, 4;\\, 16\\}$."
                ),
                "hints": [],
            },
        ],
    }

    return {
        "slug": "phieu-4-can-bac-ba-va-on-tap-chuong-iii",
        "title": "Bài 10 + Ôn tập chương III",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG III · PHIẾU 4",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-03-can-bac-hai-can-bac-ba",
        "btvn_phieu_rieng": True,
        "kiem_tra_phut": 90,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "stages": [stage1, stage2, stage3, stage4, stage5],
    }


def main() -> None:
    seed = build_seed()
    OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Đã ghi: {OUT}")


if __name__ == "__main__":
    main()
