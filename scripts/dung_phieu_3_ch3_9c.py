#!/usr/bin/env python3
"""Dựng Phiếu 3 — Chương III Đại số 9C (Bài 9 phần 2 — Câu II)
theo đúng thuyet-minh.json và luật 30/11 (cập nhật 12/12/2026).
"""
from __future__ import annotations

import json
from pathlib import Path

OUT_PATH = Path(
    "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba/"
    "phieu-3-rut-gon-bieu-thuc-va-cau-phu-so-sanh.json"
)


def _hai_cot(items: list[str], has_frac: bool = True) -> str:
    """Xếp danh sách các ý thành 2 cột thẳng hàng bằng \\parbox[t]{0.48\\linewidth}."""
    rows: list[str] = []
    n = len(items)
    for i in range(0, n, 2):
        is_last_row = (i + 2 >= n)
        pair = items[i : i + 2]
        row_has_frac = has_frac and any(("\\dfrac" in it or "\\frac" in it) for it in pair)
        rule = "\\rule{0pt}{14pt}" if row_has_frac else ""
        vspace = "\\vspace{3pt}" if (row_has_frac and not is_last_row) else ""
        left = f"\\parbox[t]{{0.48\\linewidth}}{{\\raggedright {rule}{pair[0]}{vspace}}}"
        if len(pair) == 2:
            right = f"\\parbox[t]{{0.48\\linewidth}}{{\\raggedright {rule}{pair[1]}{vspace}}}"
            rows.append(f"{left}\\hfill{right}")
        else:
            rows.append(left)
    return "[[br]]".join(rows)


def build_seed() -> dict:
    # ── Chặng 1: Khám phá (Kiểm tra bài cũ) ──
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    "1) Đưa thừa số ra ngoài dấu căn: $\\sqrt{18}$; $\\sqrt{45}$.[[br]]"
                    "2) Trục căn thức ở mẫu: $\\dfrac{6}{\\sqrt{3}}$; $\\dfrac{2}{\\sqrt{5}-1}$.[[br]]"
                    "3) Phân tích thành nhân tử (với $x \\ge 0$): $x - 9$; $x - 4$; $x + 2\\sqrt{x}$."
                ),
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
                    "$\\bullet$\\; Với $a \\ge 0$, ta có $a = (\\sqrt{a})^2$, do đó $x - a = (\\sqrt{x} - \\sqrt{a})(\\sqrt{x} + \\sqrt{a})$ (với $x \\ge 0$).[[br]]"
                    "$\\bullet$\\; Quy tắc đổi dấu: $a - x = -(x - a) = -(\\sqrt{x} - \\sqrt{a})(\\sqrt{x} + \\sqrt{a})$.[[br]]"
                    "$\\bullet$\\; Muốn cộng, trừ các phân thức khác mẫu, ta phân tích các mẫu thành nhân tử, tìm mẫu thức chung rồi quy đồng."
                ),
            },
        ],
        "solution": (
            "1) $\\sqrt{18} = \\sqrt{9 \\cdot 2} = 3\\sqrt{2}$; $\\sqrt{45} = \\sqrt{9 \\cdot 5} = 3\\sqrt{5}$.[[br]]"
            "2) $\\dfrac{6}{\\sqrt{3}} = \\dfrac{6\\sqrt{3}}{3} = 2\\sqrt{3}$; "
            "$\\dfrac{2}{\\sqrt{5}-1} = \\dfrac{2(\\sqrt{5}+1)}{5-1} = \\dfrac{\\sqrt{5}+1}{2}$.[[br]]"
            "3) $x - 9 = (\\sqrt{x}-3)(\\sqrt{x}+3)$; $x - 4 = (\\sqrt{x}-2)(\\sqrt{x}+2)$; $x + 2\\sqrt{x} = \\sqrt{x}(\\sqrt{x}+2)$."
        ),
        "teacher_note": (
            "Kiểm tra bài cũ 3--5 phút: ôn nhanh đưa thừa số ra ngoài dấu căn, trục căn thức ở mẫu và "
            "phân tích mẫu dạng $x - a$, $x + k\\sqrt{x}$ để vào trực tiếp mạch Câu II rút gọn."
        ),
    }

    # ── Chặng 2: Kiến thức cần nhớ ──
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Tính giá trị và rút gọn biểu thức chứa căn (Câu II.1 -- II.2)",
                "text": (
                    "\\textit{Tính giá trị tại $x = x_0$.} Kiểm tra $x_0$ có thỏa mãn điều kiện xác định (ĐKXĐ) không $\\rightarrow$ thay $x = x_0$ vào biểu thức $\\rightarrow$ tính gọn và kết luận.[[br]]"
                    "\\textit{Rút gọn biểu thức chứa căn (4 bước).}[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 1:} Kiểm tra ĐKXĐ của biểu thức.[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 2:} Phân tích các mẫu thức thành nhân tử (thường dùng $x - a = (\\sqrt{x}-\\sqrt{a})(\\sqrt{x}+\\sqrt{a})$ hoặc đặt $\\sqrt{x}$ làm nhân tử chung); đổi dấu nếu gặp mẫu $a - x = -(x - a)$.[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 3:} Chọn mẫu thức chung, quy đồng và giữ nguyên mẫu chung, cộng trừ các tử thức.[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 4:} Thu gọn tử thức, phân tích tử thành nhân tử và rút gọn nhân tử chung với mẫu."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Câu phụ sau rút gọn: giải $P = k$, so sánh và bất phương trình (Câu II.3)",
                "text": (
                    "\\textit{Dạng $P = k$ (hoặc $P = f(\\sqrt{x})$):} Quy đồng khử mẫu (với ĐKXĐ) để đưa về phương trình theo $\\sqrt{x}$, giải tìm $\\sqrt{x} \\ge 0$, bình phương tìm $x$ rồi \\textbf{đối chiếu ĐKXĐ}.[[br]]"
                    "\\textit{Dạng so sánh $P$ với $k$ (hoặc $P$ với $P^2$):} Xét hiệu $P - k$ (hoặc $P - P^2 = P(1-P)$), quy đồng rồi đánh giá dấu của tử và mẫu dựa vào ĐKXĐ.[[br]]"
                    "\\textit{Dạng bất phương trình $P < k$ (hoặc $P \\ge k$, $P \\le k$):} Chuyển vế $P - k < 0$, quy đồng về một phân thức $\\dfrac{T(\\sqrt{x})}{M(\\sqrt{x})} < 0$, xét dấu tử và mẫu (lưu ý nếu mẫu dương sẵn như $\\sqrt{x} + c > 0$ thì chỉ cần xét dấu tử), giải tìm $x$ rồi \\textbf{kết hợp ĐKXĐ} (và điều kiện nguyên / số nguyên tố nếu đề yêu cầu)."
                ),
            },
            {
                "type": "noted",
                "variant": "tip",
                "text": (
                    "\\textbf{Lưu ý tránh mất điểm.}[[br]]"
                    "$\\bullet$\\; Khi đổi mẫu $4 - x$ thành $x - 4$, phải đổi dấu phân thức phía trước: $+\\dfrac{T}{4-x} = -\\dfrac{T}{x-4}$ và $-\\dfrac{T}{4-x} = +\\dfrac{T}{x-4}$.[[br]]"
                    "$\\bullet$\\; \\textbf{Không} nhân chéo khử mẫu khi giải bất phương trình $P < k$ nếu chưa biết chắc dấu của mẫu thức.[[br]]"
                    "$\\bullet$\\; Luôn kết hợp ĐKXĐ ($x \\ge 0$ hoặc $x > 0$, $x \\ne a$) trước khi kết luận ``Vậy \\ldots''."
                ),
            },
        ],
        "teacher_note": (
            "5--7 phút --- chốt 4 bước rút gọn và 3 lưu ý tránh mất điểm (đổi dấu $a-x$, không nhân chéo BPT "
            "khi chưa rõ dấu mẫu, luôn kết hợp ĐKXĐ)."
        ),
    }

    # ── Chặng 3: Luyện tập 1 — Nhận biết ──
    # Ví dụ 1 (NB) + 6 bài (NB1, NB2, NB3..9, NB10..16, NB17..23, NB24) = 28 ý NB
    vd1 = {
        "type": "noted",
        "variant": "example",
        "text": (
            "\\textbf{Ví dụ 1.} Cho biểu thức $A = \\dfrac{\\sqrt{x}}{\\sqrt{x}+1}$ với $x \\ge 0$, $x \\ne 9$. "
            "Tính giá trị biểu thức $A$ với $x = 4$. [[nguon:HK1 Phòng GD\\&ĐT Ba Đình, 2024--2025, Bài II.1]][[br]]"
            "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
            "\\hspace*{1.4em}Kiểm tra $x = 4$ có thỏa mãn [[fill:điều kiện xác định]] không, rồi thay vào $A$ và tính giá trị.[[br]]"
            "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
            "\\hspace*{1.4em}Thay $x = 4$ (thỏa mãn ĐKXĐ) vào biểu thức $A$, ta được:[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{\\sqrt{4}}{\\sqrt{4}+1} = \\dfrac{[[fill:2]]}{[[fill:2]]+1} = [[fill:\\dfrac{2}{3}]]$[[br]]"
            "\\hspace*{1.4em}Vậy khi $x = 4$ thì $A = [[fill:\\dfrac{2}{3}]]$."
        ),
    }

    b1_items = [
        "a) [NB] $x = 2$;",
        "b) [NB] $x = -\\sqrt{12}$.",
    ]
    b1 = {
        "type": "problem",
        "label": "Bài 1.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB1",
        "statement": (
            "Tính giá trị của căn thức $\\sqrt{2x^2 + 1}$ tại:\\\\*[3pt]"
            + _hai_cot(b1_items, has_frac=False)
            + " [[nguon:SGK Toán 9 tập một (Cánh Diều), §3, Luyện tập 2]]"
        ),
        "solution": (
            "a) Thay $x = 2$ vào biểu thức, ta được: $\\sqrt{2 \\cdot 2^2 + 1} = \\sqrt{9} = 3$.[[br]]"
            "\\hspace*{1.4em}Vậy giá trị của biểu thức tại $x = 2$ là $3$.[[br]]"
            "b) Thay $x = -\\sqrt{12}$ vào biểu thức, ta được: $\\sqrt{2 \\cdot (-\\sqrt{12})^2 + 1} = \\sqrt{2 \\cdot 12 + 1} = \\sqrt{25} = 5$.[[br]]"
            "\\hspace*{1.4em}Vậy giá trị của biểu thức tại $x = -\\sqrt{12}$ là $5$."
        ),
        "hints": [],
    }

    b2_items = [
        "a) [NB] $\\sqrt{x} + \\sqrt{y}$;",
        "b) [NB] $\\sqrt{x + y}$;",
        "c) [NB] $\\dfrac{1}{2}\\sqrt{xy}$;",
        "d) [NB] $\\dfrac{1}{6}x\\sqrt{y}$.",
    ]
    b2 = {
        "type": "problem",
        "label": "Bài 2.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB2",
        "statement": (
            "Tính giá trị của các biểu thức sau khi $x = 16$, $y = 9$:\\\\*[3pt]"
            + _hai_cot(b2_items, has_frac=True)
            + " [[nguon:SGK Toán 9 tập một (Chân trời sáng tạo), Bài 1, Bài tập 7]]"
        ),
        "solution": (
            "Thay $x = 16$, $y = 9$ vào từng biểu thức, ta có:[[br]]"
            "a) $\\sqrt{16} + \\sqrt{9} = 4 + 3 = 7$.[[br]]"
            "b) $\\sqrt{16 + 9} = \\sqrt{25} = 5$.[[br]]"
            "c) $\\dfrac{1}{2}\\sqrt{16 \\cdot 9} = \\dfrac{1}{2} \\cdot 4 \\cdot 3 = 6$.[[br]]"
            "d) $\\dfrac{1}{6} \\cdot 16 \\cdot \\sqrt{9} = \\dfrac{16 \\cdot 3}{6} = 8$."
        ),
        "hints": [],
    }

    # Bài 3: gộp NB3..NB9 (7 ý)
    b3_items = [
        "a) [NB] $A = \\dfrac{\\sqrt{x}+4}{\\sqrt{x}+1}$ ($x > 0$) tại $x = 9$;",
        "b) [NB] $A = \\dfrac{\\sqrt{x}+7}{\\sqrt{x}}$ ($x > 0$, $x \\ne 4$) khi $x = 9$;",
        "c) [NB] $A = \\dfrac{x+7}{3\\sqrt{x}}$ ($x > 0$, $x \\ne 9$) khi $x = 4$;",
        "d) [NB] $A = \\dfrac{\\sqrt{x}+2}{\\sqrt{x}-4}$ ($x \\ge 0$, $x \\ne 4$, $x \\ne 16$) khi $x = 9$;",
        "e) [NB] $A = \\dfrac{\\sqrt{x}+2}{\\sqrt{x}-1}$ ($x \\ge 0$, $x \\ne 1$) với $x = 4$;",
        "f) [NB] $A = \\dfrac{\\sqrt{x}+1}{\\sqrt{x}-3}$ ($x \\ge 0$, $x \\ne 9$) khi $x = 16$;",
        "g) [NB] $A = \\dfrac{\\sqrt{x}+3}{\\sqrt{x}+1}$ ($x \\ge 0$, $x \\ne 9$) khi $x = 25$.",
    ]
    b3 = {
        "type": "problem",
        "label": "Bài 3.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB3+NB4+NB5+NB6+NB7+NB8+NB9",
        "statement": (
            "Tính giá trị của biểu thức $A$ tại giá trị $x$ đã cho:\\\\*[3pt]"
            + _hai_cot(b3_items, has_frac=True)
            + " [[nguon:HK1 THCS Chu Văn An (Tây Hồ), 2024--2025, Bài I.1; "
            "HK1 phường Giảng Võ, 2025--2026, Bài II.1; "
            "CK1 THCS Ngô Gia Tự (Mã đề 01), 2025--2026, Câu II.1; "
            "HK1 Trường Ban Mai School (Mã đề 001), 2024--2025, Bài 1a; "
            "HK1 THCS Chu Văn An, 2025--2026, Bài I.1; "
            "CK1 THCS Đống Đa, 2025--2026, Bài II.1; "
            "HK1 THCS Đức Giang, 2025--2026, Bài II.1]]"
        ),
        "solution": (
            "a) Thay $x = 9$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{9}+4}{\\sqrt{9}+1} = \\dfrac{3+4}{3+1} = \\dfrac{7}{4}$.[[br]]"
            "b) Thay $x = 9$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{9}+7}{\\sqrt{9}} = \\dfrac{3+7}{3} = \\dfrac{10}{3}$.[[br]]"
            "c) Thay $x = 4$ (TMĐK) vào $A$: $A = \\dfrac{4+7}{3\\sqrt{4}} = \\dfrac{11}{3 \\cdot 2} = \\dfrac{11}{6}$.[[br]]"
            "d) Thay $x = 9$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{9}+2}{\\sqrt{9}-4} = \\dfrac{3+2}{3-4} = -5$.[[br]]"
            "e) Thay $x = 4$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{4}+2}{\\sqrt{4}-1} = \\dfrac{2+2}{2-1} = 4$.[[br]]"
            "f) Thay $x = 16$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{16}+1}{\\sqrt{16}-3} = \\dfrac{4+1}{4-3} = 5$.[[br]]"
            "g) Thay $x = 25$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{25}+3}{\\sqrt{25}+1} = \\dfrac{5+3}{5+1} = \\dfrac{8}{6} = \\dfrac{4}{3}$."
        ),
        "hints": [],
    }

    # Bài 4: gộp NB10..NB16 (7 ý)
    b4_items = [
        "a) [NB] $A = \\dfrac{\\sqrt{x}+3}{\\sqrt{x}-3}$ ($x \\ge 0$, $x \\ne 9$) khi $x = 121$;",
        "b) [NB] $A = \\dfrac{\\sqrt{x}+1}{\\sqrt{x}}$ ($x > 0$, $x \\ne 9$) khi $x = 4$;",
        "c) [NB] $A = \\dfrac{\\sqrt{x}+2}{\\sqrt{x}}$ ($x > 0$) khi $x = 4$;",
        "d) [NB] $A = \\dfrac{5}{\\sqrt{x}-2}$ ($x \\ge 0$, $x \\ne 4$) với $x = 25$;",
        "e) [NB] $A = \\dfrac{2\\sqrt{x}-1}{\\sqrt{x}+1}$ ($x \\ge 0$, $x \\ne 1$) tại $x = 4$;",
        "f) [NB] $A = \\dfrac{\\sqrt{x}+4}{\\sqrt{x}}$ ($x > 0$, $x \\ne 4$) khi $x = 9$;",
        "g) [NB] $A = \\dfrac{\\sqrt{x}}{\\sqrt{x}+1}$ ($x > 0$, $x \\ne 4$) khi $x = 9$.",
    ]
    b4 = {
        "type": "problem",
        "label": "Bài 4.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB10+NB11+NB12+NB13+NB14+NB15+NB16",
        "statement": (
            "Tính giá trị của biểu thức $A$ tại giá trị $x$ đã cho:\\\\*[3pt]"
            + _hai_cot(b4_items, has_frac=True)
            + " [[nguon:CK1 Phòng GD\\&ĐT Hà Đông, 2024--2025, Bài 2.1; "
            "HK1 Phòng GD\\&ĐT Hai Bà Trưng, 2024--2025, Bài III.1; "
            "CK1 Phòng GD\\&ĐT Long Biên, 2024--2025, Câu II.1; "
            "HK1 THCS Nguyễn Du (Hoàn Kiếm), 2025--2026, Bài 1a; "
            "HK1 THCS Nguyễn Trường Tộ, 2025--2026, Bài II.1; "
            "CK1 THCS Nhật Tân, 2024--2025, Bài III.1; "
            "CK1 THCS Nhật Tân, 2025--2026, Bài II.1]]"
        ),
        "solution": (
            "a) Thay $x = 121$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{121}+3}{\\sqrt{121}-3} = \\dfrac{11+3}{11-3} = \\dfrac{14}{8} = \\dfrac{7}{4}$.[[br]]"
            "b) Thay $x = 4$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{4}+1}{\\sqrt{4}} = \\dfrac{2+1}{2} = \\dfrac{3}{2}$.[[br]]"
            "c) Thay $x = 4$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{4}+2}{\\sqrt{4}} = \\dfrac{2+2}{2} = 2$.[[br]]"
            "d) Thay $x = 25$ (TMĐK) vào $A$: $A = \\dfrac{5}{\\sqrt{25}-2} = \\dfrac{5}{5-2} = \\dfrac{5}{3}$.[[br]]"
            "e) Thay $x = 4$ (TMĐK) vào $A$: $A = \\dfrac{2\\sqrt{4}-1}{\\sqrt{4}+1} = \\dfrac{4-1}{2+1} = 1$.[[br]]"
            "f) Thay $x = 9$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{9}+4}{\\sqrt{9}} = \\dfrac{3+4}{3} = \\dfrac{7}{3}$.[[br]]"
            "g) Thay $x = 9$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{9}}{\\sqrt{9}+1} = \\dfrac{3}{3+1} = \\dfrac{3}{4}$."
        ),
        "hints": [],
    }

    # Bài 5: gộp NB17..NB23 (7 ý)
    b5_items = [
        "a) [NB] $A = \\dfrac{\\sqrt{x}}{3\\sqrt{x}+1}$ ($x \\ge 0$, $x \\ne 4$) khi $x = 25$;",
        "b) [NB] $A = \\dfrac{\\sqrt{x}-2}{\\sqrt{x}-3}$ ($x \\ge 0$, $x \\ne 4$, $x \\ne 9$) khi $x = 16$;",
        "c) [NB] $A = \\dfrac{3+\\sqrt{x}}{\\sqrt{x}}$ ($x > 0$, $x \\ne 9$) khi $x = 36$;",
        "d) [NB] $A = \\dfrac{5}{\\sqrt{x}(\\sqrt{x}+3)}$ ($x > 0$, $x \\ne 9$) khi $x = 4$;",
        "e) [NB] $A = \\dfrac{\\sqrt{x}+2}{\\sqrt{x}-3}$ ($x > 0$, $x \\ne 9$) với $x = 25$;",
        "f) [NB] $A = \\dfrac{\\sqrt{x}-5}{3}$ ($x \\ge 0$, $x \\ne 4$) khi $x = 9$;",
        "g) [NB] $A = \\dfrac{x+3}{\\sqrt{x}-2}$ ($x > 0$, $x \\ne 4$) khi $x = 16$.",
    ]
    b5 = {
        "type": "problem",
        "label": "Bài 5.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB17+NB18+NB19+NB20+NB21+NB22+NB23",
        "statement": (
            "Tính giá trị của biểu thức $A$ tại giá trị $x$ đã cho:\\\\*[3pt]"
            + _hai_cot(b5_items, has_frac=True)
            + " [[nguon:HK1 THCS Phan Đình Giót, 2024--2025, Bài II.1; "
            "CK1 Phường Hà Đông, 2025--2026, Bài 2.1; "
            "CK1 THCS Phúc Đồng (Đề 902), 2025--2026, Bài II.1; "
            "CK1 THCS Phúc Đồng (Đề 903), 2025--2026, Bài II.1; "
            "HK1 Phường Ba Đình, 2025--2026, Bài II.1; "
            "CK1 Phòng GD\\&ĐT Quốc Oai, 2024--2025, Bài 2.2a; "
            "HK1 THCS \\& THPT Tạ Quang Bửu, 2025--2026, Bài III.1]]"
        ),
        "solution": (
            "a) Thay $x = 25$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{25}}{3\\sqrt{25}+1} = \\dfrac{5}{3 \\cdot 5 + 1} = \\dfrac{5}{16}$.[[br]]"
            "b) Thay $x = 16$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{16}-2}{\\sqrt{16}-3} = \\dfrac{4-2}{4-3} = 2$.[[br]]"
            "c) Thay $x = 36$ (TMĐK) vào $A$: $A = \\dfrac{3+\\sqrt{36}}{\\sqrt{36}} = \\dfrac{3+6}{6} = \\dfrac{3}{2}$.[[br]]"
            "d) Thay $x = 4$ (TMĐK) vào $A$: $A = \\dfrac{5}{\\sqrt{4}(\\sqrt{4}+3)} = \\dfrac{5}{2 \\cdot 5} = \\dfrac{1}{2}$.[[br]]"
            "e) Thay $x = 25$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{25}+2}{\\sqrt{25}-3} = \\dfrac{5+2}{5-3} = \\dfrac{7}{2}$.[[br]]"
            "f) Thay $x = 9$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{9}-5}{3} = \\dfrac{3-5}{3} = -\\dfrac{2}{3}$.[[br]]"
            "g) Thay $x = 16$ (TMĐK) vào $A$: $A = \\dfrac{16+3}{\\sqrt{16}-2} = \\dfrac{19}{4-2} = \\dfrac{19}{2}$."
        ),
        "hints": [],
    }

    b6 = {
        "type": "problem",
        "label": "Bài 6.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB24",
        "statement": (
            "[NB] Tìm $x$ không âm, biết $\\sqrt{x} < 3$. "
            "[[nguon:tài liệu MathTech, Căn bậc hai và căn thức bậc hai, Bài tập mở rộng, Bài 3.1]]"
        ),
        "solution": (
            "Với $x \\ge 0$, vì hai vế không âm nên bình phương hai vế của $\\sqrt{x} < 3$, ta được $x < 9$.[[br]]"
            "\\hspace*{1.4em}Kết hợp điều kiện $x \\ge 0$, ta được $0 \\le x < 9$.[[br]]"
            "\\hspace*{1.4em}Vậy $0 \\le x < 9$."
        ),
        "hints": [],
    }

    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Nhận biết",
        "blocks": [
            {
                "type": "para",
                "text": (
                    "\\textbf{Đích của buổi học:} Bài 15--16 — giải câu phụ so sánh và bất phương trình chứa căn "
                    "sau rút gọn: chuyển vế quy đồng, xét dấu tử và mẫu, giải tìm $x$ và kết hợp điều kiện xác định."
                ),
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết",
            },
            vd1,
            b1,
            b2,
            b3,
            b4,
            b5,
            b6,
        ],
        "teacher_note": (
            "Khoảng 42 phút --- GV chữa nhanh Ví dụ 1 (1--2 phút) rồi cho HS làm Bài 1--6 (28 ý NB). "
            "Bài 3--5 là 21 câu tính giá trị Câu II.1 chuẩn đề thi vào 10, HS làm theo nhịp nhanh, chú ý kiểm tra ĐKXĐ và rút gọn phân số."
        ),
    }

    # ── Chặng 4: Luyện tập 2 — Thông hiểu và vận dụng ──
    vd2 = {
        "type": "noted",
        "variant": "example",
        "text": (
            "\\textbf{Ví dụ 2.} Cho biểu thức $P = \\dfrac{\\sqrt{x}}{\\sqrt{x}+1} + \\dfrac{\\sqrt{x}}{\\sqrt{x}-1}$ "
            "với $x \\ge 0$ và $x \\ne 1$.\\\\*[3pt]"
            + _hai_cot(["a) Rút gọn $P$.", "b) Sử dụng kết quả câu a, tính giá trị của $P$ khi $x = 101$."], has_frac=False)
            + " [[nguon:SGK Toán 9 tập một (Kết nối tri thức), Luyện tập chung, Ví dụ 2]][[br]]"
            "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
            "\\hspace*{1.4em}Hai mẫu thức là $\\sqrt{x}+1$ và $\\sqrt{x}-1$ nên mẫu thức chung là $[[fill:(\\sqrt{x}+1)(\\sqrt{x}-1) = x-1]]$.[[br]]"
            "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
            "\\hspace*{1.4em}a) Với $x \\ge 0$ và $x \\ne 1$, ta có:[[br]]"
            "\\hspace*{1.4em}$P = \\dfrac{\\sqrt{x}(\\sqrt{x}-1) + \\sqrt{x}(\\sqrt{x}+1)}{(\\sqrt{x}+1)(\\sqrt{x}-1)}$[[br]]"
            "\\hspace*{1.4em}$P = \\dfrac{[[fill:x - \\sqrt{x}]] + x + \\sqrt{x}}{[[fill:x-1]]} = \\dfrac{[[fill:2x]]}{x-1}$[[br]]"
            "\\hspace*{1.4em}Vậy $P = [[fill:\\dfrac{2x}{x-1}]]$ với $x \\ge 0$ và $x \\ne 1$.[[br]]"
            "\\hspace*{1.4em}b) Thay $x = 101$ (thỏa mãn ĐKXĐ) vào $P$, ta được:[[br]]"
            "\\hspace*{1.4em}$P = \\dfrac{2 \\cdot 101}{101 - 1} = \\dfrac{202}{[[fill:100]]} = [[fill:\\dfrac{101}{50}]]$[[br]]"
            "\\hspace*{1.4em}Vậy khi $x = 101$ thì $P = [[fill:\\dfrac{101}{50}]]$."
        ),
    }

    b7 = {
        "type": "problem",
        "label": "Bài 7.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH1",
        "statement": (
            "[TH] Cho biểu thức $N = \\left(\\dfrac{1}{\\sqrt{x}} + \\dfrac{\\sqrt{x}}{\\sqrt{x}+1}\\right) \\cdot \\dfrac{x+\\sqrt{x}}{\\sqrt{x}}$ "
            "với $x > 0$. Rút gọn biểu thức $N$. "
            "[[nguon:tài liệu MathTech, Liên hệ giữa phép nhân và phép chia với phép khai phương, Bài 6a]]"
        ),
        "solution": (
            "Với $x > 0$, ta có:[[br]]"
            "\\hspace*{1.4em}$N = \\dfrac{\\sqrt{x}+1 + x}{\\sqrt{x}(\\sqrt{x}+1)} \\cdot \\dfrac{\\sqrt{x}(\\sqrt{x}+1)}{\\sqrt{x}}$[[br]]"
            "\\hspace*{1.4em}$N = \\dfrac{x + \\sqrt{x} + 1}{\\sqrt{x}}$[[br]]"
            "\\hspace*{1.4em}Vậy $N = \\dfrac{x + \\sqrt{x} + 1}{\\sqrt{x}}$ với $x > 0$."
        ),
        "hints": [],
    }

    vd3 = {
        "type": "noted",
        "variant": "example",
        "text": (
            "\\textbf{Ví dụ 3.} Rút gọn biểu thức $K = \\dfrac{1 + a\\sqrt{a}}{1 + \\sqrt{a}}$ với $a \\ge 0$. "
            "[[nguon:SGK Toán 9 tập một (Chân trời sáng tạo), Bài 4, Ví dụ 6b]][[br]]"
            "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
            "\\hspace*{1.4em}Viết $a\\sqrt{a} = (\\sqrt{a})^3$ rồi áp dụng hằng đẳng thức tổng hai lập phương $A^3 + B^3 = [[fill:(A+B)(A^2-AB+B^2)]]$.[[br]]"
            "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
            "\\hspace*{1.4em}Với $a \\ge 0$, ta có:[[br]]"
            "\\hspace*{1.4em}$1 + a\\sqrt{a} = 1^3 + (\\sqrt{a})^3 = (1 + \\sqrt{a})([[fill:1 - \\sqrt{a} + a]])$[[br]]"
            "\\hspace*{1.4em}$K = \\dfrac{(1 + \\sqrt{a})(1 - \\sqrt{a} + a)}{1 + \\sqrt{a}} = [[fill:a - \\sqrt{a} + 1]]$ (vì $1 + \\sqrt{a} > 0$).[[br]]"
            "\\hspace*{1.4em}Vậy $K = [[fill:a - \\sqrt{a} + 1]]$ với $a \\ge 0$."
        ),
    }

    b8 = {
        "type": "problem",
        "label": "Bài 8.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH2",
        "statement": (
            "[TH] Cho biểu thức $B = \\dfrac{x+4}{x-4} - \\dfrac{2}{\\sqrt{x}-2}$ với $x \\ge 0$, $x \\ne 4$. "
            "Chứng minh $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}+2}$. "
            "[[nguon:CK1 THCS Hoàng Liệt, 2025--2026, Bài 3.3b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, ta có:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x+4}{(\\sqrt{x}-2)(\\sqrt{x}+2)} - \\dfrac{2(\\sqrt{x}+2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x + 4 - 2\\sqrt{x} - 4}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x - 2\\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{\\sqrt{x}(\\sqrt{x}-2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{\\sqrt{x}}{\\sqrt{x}+2}$[[br]]"
            "\\hspace*{1.4em}Vậy $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}+2}$ với $x \\ge 0$, $x \\ne 4$."
        ),
        "hints": [],
    }

    b9 = {
        "type": "problem",
        "label": "Bài 9.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH3",
        "statement": (
            "[TH] Cho biểu thức $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}-3} - \\dfrac{6\\sqrt{x}}{x-9} - \\dfrac{3}{\\sqrt{x}+3}$ "
            "với $x > 0$, $x \\ne 9$. Chứng minh $B = \\dfrac{\\sqrt{x}-3}{\\sqrt{x}+3}$. "
            "[[nguon:CK1 Phòng GD\\&ĐT Cầu Giấy, 2024--2025, Câu Ib]]"
        ),
        "solution": (
            "Với $x > 0$, $x \\ne 9$, ta có:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{\\sqrt{x}(\\sqrt{x}+3) - 6\\sqrt{x} - 3(\\sqrt{x}-3)}{(\\sqrt{x}-3)(\\sqrt{x}+3)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x + 3\\sqrt{x} - 6\\sqrt{x} - 3\\sqrt{x} + 9}{(\\sqrt{x}-3)(\\sqrt{x}+3)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x - 6\\sqrt{x} + 9}{(\\sqrt{x}-3)(\\sqrt{x}+3)} = \\dfrac{(\\sqrt{x}-3)^2}{(\\sqrt{x}-3)(\\sqrt{x}+3)} = \\dfrac{\\sqrt{x}-3}{\\sqrt{x}+3}$[[br]]"
            "\\hspace*{1.4em}Vậy $B = \\dfrac{\\sqrt{x}-3}{\\sqrt{x}+3}$ với $x > 0$, $x \\ne 9$."
        ),
        "hints": [],
    }

    b10 = {
        "type": "problem",
        "label": "Bài 10.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH4",
        "statement": (
            "[TH] Cho biểu thức $A = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2} + \\dfrac{x-2\\sqrt{x}}{4-x} + \\dfrac{\\sqrt{x}}{\\sqrt{x}+2}$ "
            "với $x \\ge 0$, $x \\ne 4$. Rút gọn biểu thức $A$. "
            "[[nguon:CK1 Phòng GD\\&ĐT Gia Lâm, 2024--2025, Bài 1b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, đổi dấu $4 - x = -(x - 4) = -(\\sqrt{x}-2)(\\sqrt{x}+2)$, ta có:[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2} - \\dfrac{x-2\\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)} + \\dfrac{\\sqrt{x}}{\\sqrt{x}+2}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{\\sqrt{x}(\\sqrt{x}+2) - (x-2\\sqrt{x}) + \\sqrt{x}(\\sqrt{x}-2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{x + 2\\sqrt{x} - x + 2\\sqrt{x} + x - 2\\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{x + 2\\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{\\sqrt{x}(\\sqrt{x}+2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$[[br]]"
            "\\hspace*{1.4em}Vậy $A = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$ với $x \\ge 0$, $x \\ne 4$."
        ),
        "hints": [],
    }

    b11 = {
        "type": "problem",
        "label": "Bài 11.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH5",
        "statement": (
            "[TH] Cho biểu thức $A = \\dfrac{\\sqrt{x}+1}{\\sqrt{x}-2} + \\dfrac{2\\sqrt{x}}{\\sqrt{x}+2} + \\dfrac{2+5\\sqrt{x}}{4-x}$ "
            "với $x \\ge 0$, $x \\ne 4$. Rút gọn biểu thức $A$. "
            "[[nguon:CK1 Phòng GD\\&ĐT Hoài Đức, 2024--2025, Bài 2.2a]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, đổi dấu $4 - x = -(\\sqrt{x}-2)(\\sqrt{x}+2)$, ta có:[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{(\\sqrt{x}+1)(\\sqrt{x}+2) + 2\\sqrt{x}(\\sqrt{x}-2) - (2+5\\sqrt{x})}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{x + 3\\sqrt{x} + 2 + 2x - 4\\sqrt{x} - 2 - 5\\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{3x - 6\\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{3\\sqrt{x}(\\sqrt{x}-2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{3\\sqrt{x}}{\\sqrt{x}+2}$[[br]]"
            "\\hspace*{1.4em}Vậy $A = \\dfrac{3\\sqrt{x}}{\\sqrt{x}+2}$ với $x \\ge 0$, $x \\ne 4$."
        ),
        "hints": [],
    }

    b12 = {
        "type": "problem",
        "label": "Bài 12.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH6",
        "statement": (
            "[TH] Cho biểu thức $D = \\dfrac{3-2\\sqrt{x}}{\\sqrt{x}-2} + \\dfrac{2x-4}{x-4}$ "
            "với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$. Chứng tỏ rằng $D = \\dfrac{-1}{\\sqrt{x}+2}$. "
            "[[nguon:CK1 THCS Ngô Sĩ Liên, 2025--2026, Bài 3b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$, ta có:[[br]]"
            "\\hspace*{1.4em}$D = \\dfrac{(3-2\\sqrt{x})(\\sqrt{x}+2) + 2x - 4}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$D = \\dfrac{3\\sqrt{x} + 6 - 2x - 4\\sqrt{x} + 2x - 4}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$D = \\dfrac{2 - \\sqrt{x}}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{-(\\sqrt{x}-2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{-1}{\\sqrt{x}+2}$[[br]]"
            "\\hspace*{1.4em}Vậy $D = \\dfrac{-1}{\\sqrt{x}+2}$ với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$."
        ),
        "hints": [],
    }

    b13 = {
        "type": "problem",
        "label": "Bài 13.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH7",
        "statement": (
            "[TH] Cho biểu thức $C = \\dfrac{\\sqrt{x}}{\\sqrt{x}+2} + \\dfrac{\\sqrt{x}}{\\sqrt{x}-2} + \\dfrac{4\\sqrt{x}}{x-4}$ "
            "với $x \\ge 0$ và $x \\ne 4$. Tìm $x$ để $C = -2$. "
            "[[nguon:tài liệu Chủ đề 3. Căn thức, B. Bài tập tự luận, Bài 14b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, trước hết ta rút gọn $C$:[[br]]"
            "\\hspace*{1.4em}$C = \\dfrac{\\sqrt{x}(\\sqrt{x}-2) + \\sqrt{x}(\\sqrt{x}+2) + 4\\sqrt{x}}{(\\sqrt{x}+2)(\\sqrt{x}-2)}$[[br]]"
            "\\hspace*{1.4em}$C = \\dfrac{x - 2\\sqrt{x} + x + 2\\sqrt{x} + 4\\sqrt{x}}{(\\sqrt{x}+2)(\\sqrt{x}-2)} = \\dfrac{2x + 4\\sqrt{x}}{(\\sqrt{x}+2)(\\sqrt{x}-2)} = \\dfrac{2\\sqrt{x}(\\sqrt{x}+2)}{(\\sqrt{x}+2)(\\sqrt{x}-2)} = \\dfrac{2\\sqrt{x}}{\\sqrt{x}-2}$[[br]]"
            "\\hspace*{1.4em}Để $C = -2$, ta có: $\\dfrac{2\\sqrt{x}}{\\sqrt{x}-2} = -2$[[br]]"
            "\\hspace*{1.4em}$2\\sqrt{x} = -2(\\sqrt{x}-2)$[[br]]"
            "\\hspace*{1.4em}$2\\sqrt{x} = -2\\sqrt{x} + 4$[[br]]"
            "\\hspace*{1.4em}$4\\sqrt{x} = 4$[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} = 1$[[br]]"
            "\\hspace*{1.4em}$x = 1$ (thỏa mãn ĐKXĐ).[[br]]"
            "\\hspace*{1.4em}Vậy $x = 1$."
        ),
        "hints": [],
    }

    b14 = {
        "type": "problem",
        "label": "Bài 14.",
        "level": 2,
        "tier": "onclass",
        "dang_id": "TH8",
        "statement": (
            "[TH] Cho hai biểu thức $A = \\dfrac{2}{\\sqrt{x}+4} + \\dfrac{\\sqrt{x}}{\\sqrt{x}-4} - \\dfrac{10\\sqrt{x}-8}{x-16}$ "
            "và $B = \\sqrt{x}+4$ (với $x \\ge 0$, $x \\ne 16$). "
            "Cho biểu thức $Q = A \\cdot B$. Tìm tất cả các giá trị của $x$ thỏa mãn $Q = x - 3\\sqrt{x}$. "
            "[[nguon:CK2 THCS \\& THPT M.V. Lô-mô-nô-xốp, 2024--2025, Bài II.3]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 16$, ta rút gọn $A$:[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{2(\\sqrt{x}-4) + \\sqrt{x}(\\sqrt{x}+4) - (10\\sqrt{x}-8)}{(\\sqrt{x}+4)(\\sqrt{x}-4)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{2\\sqrt{x} - 8 + x + 4\\sqrt{x} - 10\\sqrt{x} + 8}{(\\sqrt{x}+4)(\\sqrt{x}-4)} = \\dfrac{x - 4\\sqrt{x}}{(\\sqrt{x}+4)(\\sqrt{x}-4)} = \\dfrac{\\sqrt{x}}{\\sqrt{x}+4}$[[br]]"
            "\\hspace*{1.4em}Khi đó $Q = A \\cdot B = \\dfrac{\\sqrt{x}}{\\sqrt{x}+4} \\cdot (\\sqrt{x}+4) = \\sqrt{x}$.[[br]]"
            "\\hspace*{1.4em}Để $Q = x - 3\\sqrt{x}$, ta có: $\\sqrt{x} = x - 3\\sqrt{x}$[[br]]"
            "\\hspace*{1.4em}$x - 4\\sqrt{x} = 0$[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x}(\\sqrt{x} - 4) = 0$[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} = 0$ hoặc $\\sqrt{x} = 4$[[br]]"
            "\\hspace*{1.4em}$x = 0$ (thỏa mãn ĐKXĐ) hoặc $x = 16$ (không thỏa mãn ĐKXĐ, loại).[[br]]"
            "\\hspace*{1.4em}Vậy $x = 0$."
        ),
        "hints": [],
    }

    # Phần Vận dụng: VD4 + Bài 15 (VD1) + VD5 + Bài 16 (VD2)
    vd4 = {
        "type": "noted",
        "variant": "example",
        "text": (
            "\\textbf{Ví dụ 4.} Cho biểu thức $A = \\dfrac{\\sqrt{x}-3}{\\sqrt{x}-2}$ và $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$ "
            "với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$. Biết $P = B : A$. Tìm tất cả các giá trị nguyên của $x$ sao cho $P < 1$. "
            "[[nguon:HK1 Phòng GD\\&ĐT Đông Anh, 2024--2025, Bài II.3]][[br]]"
            "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
            "\\hspace*{1.4em}Rút gọn $P = B : A$, chuyển $1$ sang vế trái rồi [[fill:quy đồng]] để xét dấu tử và mẫu.[[br]]"
            "\\hspace*{1.4em}Không nhân chéo vì chưa biết dấu của mẫu; cuối cùng kết hợp [[fill:ĐKXĐ]] và $x \\in \\mathbb{Z}$.[[br]]"
            "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
            "\\hspace*{1.4em}Với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$, ta có: $P = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2} : \\dfrac{\\sqrt{x}-3}{\\sqrt{x}-2} = [[fill:\\dfrac{\\sqrt{x}}{\\sqrt{x}-3}]]$.[[br]]"
            "\\hspace*{1.4em}Để $P < 1$ thì $P - 1 < 0$:[[br]]"
            "\\hspace*{1.4em}$\\dfrac{\\sqrt{x}}{\\sqrt{x}-3} - 1 < 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{\\sqrt{x} - ([[fill:\\sqrt{x}-3]])}{\\sqrt{x}-3} < 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{[[fill:3]]}{\\sqrt{x}-3} < 0$[[br]]"
            "\\hspace*{1.4em}Vì tử số dương nên mẫu thức phải [[fill:âm]]: $\\sqrt{x} - 3 [[fill:<]] 0$.[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} < [[fill:3]]$[[br]]"
            "\\hspace*{1.4em}$x < [[fill:9]]$[[br]]"
            "\\hspace*{1.4em}Kết hợp ĐKXĐ $x \\ge 0$, $x \\ne 4$, $x \\ne 9$, ta được $[[fill:0 \\le x < 9]]$ và $x \\ne [[fill:4]]$.[[br]]"
            "\\hspace*{1.4em}Vậy các giá trị nguyên của $x$ thỏa mãn là $x \\in [[fill:\\{0; 1; 2; 3; 5; 6; 7; 8\\}]]$."
        ),
    }

    b15 = {
        "type": "problem",
        "label": "Bài 15.",
        "level": 3,
        "tier": "onclass",
        "dang_id": "VD1",
        "statement": (
            "[VD] Cho biểu thức $A = \\dfrac{2}{2+\\sqrt{x}}$ với $x \\ge 0$, $x \\ne 4$. "
            "Tìm các giá trị của $x$ để $A \\ge \\dfrac{1}{2}$. "
            "[[nguon:HK1 Phòng GD\\&ĐT Phúc Thọ, 2024--2025, Bài 2 Câu 1b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, để $A \\ge \\dfrac{1}{2}$ thì $A - \\dfrac{1}{2} \\ge 0$:[[br]]"
            "\\hspace*{1.4em}$\\dfrac{2}{2+\\sqrt{x}} - \\dfrac{1}{2} \\ge 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{4 - (2+\\sqrt{x})}{2(2+\\sqrt{x})} \\ge 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{2 - \\sqrt{x}}{2(2+\\sqrt{x})} \\ge 0$[[br]]"
            "\\hspace*{1.4em}Vì $x \\ge 0$ nên $2(2+\\sqrt{x}) > 0$, từ đó $2 - \\sqrt{x} \\ge 0$.[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} \\le 2$[[br]]"
            "\\hspace*{1.4em}$x \\le 4$[[br]]"
            "\\hspace*{1.4em}Kết hợp ĐKXĐ $x \\ge 0$, $x \\ne 4$, ta được $0 \\le x < 4$.[[br]]"
            "\\hspace*{1.4em}Vậy $0 \\le x < 4$."
        ),
        "hints": [],
    }

    vd5 = {
        "type": "noted",
        "variant": "example",
        "text": (
            "\\textbf{Ví dụ 5.} Cho biểu thức $Q = \\dfrac{\\sqrt{x}+6}{\\sqrt{x}+5}$ với $x > 0$, $x \\ne 25$. "
            "So sánh $Q$ và $Q^2$. [[nguon:CK1 Trường Ngôi Sao Hà Nội (Mã đề 01), 2024--2025, Bài 2c]][[br]]"
            "{\\sffamily\\bfseries\\color{brand}Phân tích}[[br]]"
            "\\hspace*{1.4em}Muốn so sánh $Q$ và $Q^2$, ta xét hiệu $Q - Q^2 = [[fill:Q(1-Q)]]$ rồi đánh giá [[fill:dấu]] dựa vào ĐKXĐ $x > 0$.[[br]]"
            "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
            "\\hspace*{1.4em}Với $x > 0$, $x \\ne 25$, ta xét hiệu:[[br]]"
            "\\hspace*{1.4em}$Q - Q^2 = Q(1 - Q) = \\dfrac{\\sqrt{x}+6}{\\sqrt{x}+5} \\cdot \\left(1 - \\dfrac{\\sqrt{x}+6}{\\sqrt{x}+5}\\right)$[[br]]"
            "\\hspace*{1.4em}$Q - Q^2 = \\dfrac{\\sqrt{x}+6}{\\sqrt{x}+5} \\cdot \\dfrac{[[fill:-1]]}{\\sqrt{x}+5} = \\dfrac{[[fill:-(\\sqrt{x}+6)]]}{[[fill:(\\sqrt{x}+5)^2]]}$[[br]]"
            "\\hspace*{1.4em}Vì $x > 0$ nên $\\sqrt{x}+6 [[fill:>]] 0$ và $(\\sqrt{x}+5)^2 [[fill:>]] 0$.[[br]]"
            "\\hspace*{1.4em}Khi đó $Q - Q^2 [[fill:<]] 0$.[[br]]"
            "\\hspace*{1.4em}Vậy $Q [[fill:<]] Q^2$ với mọi $x > 0$, $x \\ne 25$."
        ),
    }

    b16 = {
        "type": "problem",
        "label": "Bài 16.",
        "level": 3,
        "tier": "onclass",
        "dang_id": "VD2",
        "statement": (
            "[VD] Cho biểu thức $P = \\dfrac{\\sqrt{x}-2}{\\sqrt{x}+1}$ với $x \\ge 0$, $x \\ne 1$. "
            "Tìm giá trị $x$ là số nguyên tố lớn nhất để $P < \\dfrac{1}{2}$. "
            "[[nguon:CK1 THCS Hát Môn, 2025--2026, Bài Ic]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 1$, để $P < \\dfrac{1}{2}$ thì $P - \\dfrac{1}{2} < 0$:[[br]]"
            "\\hspace*{1.4em}$\\dfrac{\\sqrt{x}-2}{\\sqrt{x}+1} - \\dfrac{1}{2} < 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{2(\\sqrt{x}-2) - (\\sqrt{x}+1)}{2(\\sqrt{x}+1)} < 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{\\sqrt{x}-5}{2(\\sqrt{x}+1)} < 0$[[br]]"
            "\\hspace*{1.4em}Vì $x \\ge 0$ nên $2(\\sqrt{x}+1) > 0$, từ đó $\\sqrt{x} - 5 < 0$.[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} < 5$[[br]]"
            "\\hspace*{1.4em}$x < 25$[[br]]"
            "\\hspace*{1.4em}Kết hợp ĐKXĐ $x \\ge 0$, $x \\ne 1$, ta được $0 \\le x < 25$ và $x \\ne 1$.[[br]]"
            "\\hspace*{1.4em}Vì $x$ là số nguyên tố lớn nhất nhỏ hơn $25$ nên $x = 23$.[[br]]"
            "\\hspace*{1.4em}Vậy $x = 23$."
        ),
        "hints": [],
    }

    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Thông hiểu và vận dụng",
        "blocks": [
            {
                "type": "para",
                "variant": "heading",
                "text": "Thông hiểu",
            },
            vd2,
            b7,
            vd3,
            b8,
            b9,
            b10,
            b11,
            b12,
            b13,
            b14,
            {
                "type": "para",
                "variant": "heading",
                "text": "Vận dụng",
            },
            vd4,
            b15,
            vd5,
            b16,
        ],
        "teacher_note": (
            "Khoảng 72 phút --- GV giảng mẫu Ví dụ 2--3 rồi HS tự làm Bài 7--14 (quy đồng rút gọn, đổi dấu $a-x$, "
            "và câu phụ $P = k$); tiếp theo GV giảng mẫu Ví dụ 4--5 rồi HS tự làm Bài 15--16 (câu phụ bất phương trình "
            "chứa căn, xét dấu tử/mẫu và kết hợp ĐKXĐ)."
        ),
    }

    # ── Chặng 5: Tổng kết + BTVN (tách thành phiếu BTVN riêng) ──
    b17_items = [
        "a) [NB] $\\sqrt{17 - x^2}$ tại $x = 1$; $x = -3$; $x = 2\\sqrt{2}$;",
        "b) [NB] $\\sqrt{x^2 + x + 1}$ tại $x = 0$; $x = -1$; $x = -7$.",
    ]
    b17 = {
        "type": "problem",
        "label": "Bài 17.",
        "level": 1,
        "tier": "btvn",
        "dang_id": "NB25",
        "statement": (
            "Tính giá trị của mỗi căn thức bậc hai sau:\\\\*[3pt]"
            + _hai_cot(b17_items, has_frac=False)
            + " [[nguon:SGK Toán 9 tập một (Cánh Diều), §3, Bài 1]]"
        ),
        "solution": (
            "a) Tại $x = 1$: $\\sqrt{17 - 1^2} = \\sqrt{16} = 4$.[[br]]"
            "\\hspace*{1.4em}Tại $x = -3$: $\\sqrt{17 - (-3)^2} = \\sqrt{8} = 2\\sqrt{2}$.[[br]]"
            "\\hspace*{1.4em}Tại $x = 2\\sqrt{2}$: $\\sqrt{17 - (2\\sqrt{2})^2} = \\sqrt{17 - 8} = \\sqrt{9} = 3$.[[br]]"
            "b) Tại $x = 0$: $\\sqrt{0^2 + 0 + 1} = 1$.[[br]]"
            "\\hspace*{1.4em}Tại $x = -1$: $\\sqrt{(-1)^2 + (-1) + 1} = 1$.[[br]]"
            "\\hspace*{1.4em}Tại $x = -7$: $\\sqrt{(-7)^2 + (-7) + 1} = \\sqrt{43}$."
        ),
        "hints": [],
    }

    b18_items = [
        "a) [NB] $a = 5$, $b = 0$;",
        "b) [NB] $a = 5$, $b = -5$;",
        "c) [NB] $a = 2$, $b = -4$.",
    ]
    b18 = {
        "type": "problem",
        "label": "Bài 18.",
        "level": 1,
        "tier": "btvn",
        "dang_id": "NB26",
        "statement": (
            "Cho biểu thức $P = \\sqrt{a^2 - b^2}$. Tính giá trị của $P$ khi:\\\\*[3pt]"
            + _hai_cot(b18_items, has_frac=False)
            + " [[nguon:SGK Toán 9 tập một (Chân trời sáng tạo), Bài 1, Thực hành 8]]"
        ),
        "solution": (
            "a) Khi $a = 5$, $b = 0$: $P = \\sqrt{5^2 - 0^2} = \\sqrt{25} = 5$.[[br]]"
            "b) Khi $a = 5$, $b = -5$: $P = \\sqrt{5^2 - (-5)^2} = \\sqrt{0} = 0$.[[br]]"
            "c) Khi $a = 2$, $b = -4$: $a^2 - b^2 = 2^2 - (-4)^2 = 4 - 16 = -12 < 0$ nên $P$ không xác định."
        ),
        "hints": [],
    }

    b19_items = [
        "a) [NB] $x = 3$, $y = -2$;",
        "b) [NB] $x = 1$, $y = 4$.",
    ]
    b19 = {
        "type": "problem",
        "label": "Bài 19.",
        "level": 1,
        "tier": "btvn",
        "dang_id": "NB27",
        "statement": (
            "Cho biểu thức $P = \\sqrt{x^2 - xy + 1}$. Tính giá trị của $P$ khi:\\\\*[3pt]"
            + _hai_cot(b19_items, has_frac=False)
            + " [[nguon:SGK Toán 9 tập một (Chân trời sáng tạo), Bài 1, Bài tập 8]]"
        ),
        "solution": (
            "a) Khi $x = 3$, $y = -2$: $P = \\sqrt{3^2 - 3 \\cdot (-2) + 1} = \\sqrt{9 + 6 + 1} = \\sqrt{16} = 4$.[[br]]"
            "b) Khi $x = 1$, $y = 4$: $x^2 - xy + 1 = 1^2 - 1 \\cdot 4 + 1 = -2 < 0$ nên $P$ không xác định."
        ),
        "hints": [],
    }

    b20_items = [
        "a) [NB] $A = \\dfrac{\\sqrt{x}+2}{\\sqrt{x}-1}$ ($x \\ge 0$, $x \\ne 1$) khi $x = 25$;",
        "b) [NB] $A = \\dfrac{3\\sqrt{x}}{\\sqrt{x}+4}$ ($x \\ge 0$, $x \\ne 25$) tại $x = 64$;",
        "c) [NB] $A = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$ ($x \\ge 0$, $x \\ne 4$) khi $x = \\dfrac{16}{9}$.",
    ]
    b20 = {
        "type": "problem",
        "label": "Bài 20.",
        "level": 1,
        "tier": "btvn",
        "dang_id": "NB28+NB29+NB30",
        "statement": (
            "Tính giá trị của biểu thức $A$ tại giá trị $x$ đã cho:\\\\*[3pt]"
            + _hai_cot(b20_items, has_frac=True)
            + " [[nguon:CK1 THCS Cầu Diễn, 2025--2026, Bài 3a; "
            "CK1 THCS Giang Biên (Đề 01), 2025--2026, Câu 2a; "
            "CK1 THCS \\& THPT M.V. Lô-mô-nô-xốp (Đề 2), 2024--2025, Bài II.2a]]"
        ),
        "solution": (
            "a) Thay $x = 25$ (TMĐK) vào $A$: $A = \\dfrac{\\sqrt{25}+2}{\\sqrt{25}-1} = \\dfrac{5+2}{5-1} = \\dfrac{7}{4}$.[[br]]"
            "b) Thay $x = 64$ (TMĐK) vào $A$: $A = \\dfrac{3\\sqrt{64}}{\\sqrt{64}+4} = \\dfrac{3 \\cdot 8}{8+4} = \\dfrac{24}{12} = 2$.[[br]]"
            "c) Thay $x = \\dfrac{16}{9}$ (TMĐK) vào $A$, có $\\sqrt{x} = \\dfrac{4}{3}$: "
            "$A = \\dfrac{\\frac{4}{3}}{\\frac{4}{3}-2} = \\dfrac{\\frac{4}{3}}{-\\frac{2}{3}} = -2$."
        ),
        "hints": [],
    }

    b21 = {
        "type": "problem",
        "label": "Bài 21.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH9",
        "statement": (
            "[TH] Cho biểu thức $A = \\dfrac{\\sqrt{x}+2}{\\sqrt{x}-2} - \\dfrac{4}{\\sqrt{x}+2}$ "
            "với $x \\ge 0$ và $x \\ne 4$. Rút gọn biểu thức $A$. "
            "[[nguon:SGK Toán 9 tập một (Kết nối tri thức), Bài tập cuối chương III, Bài 3.38a]]"
        ),
        "solution": (
            "Với $x \\ge 0$ và $x \\ne 4$, ta có:[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{(\\sqrt{x}+2)^2 - 4(\\sqrt{x}-2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{x + 4\\sqrt{x} + 4 - 4\\sqrt{x} + 8}{x - 4} = \\dfrac{x + 12}{x - 4}$[[br]]"
            "\\hspace*{1.4em}Vậy $A = \\dfrac{x + 12}{x - 4}$ với $x \\ge 0$ và $x \\ne 4$."
        ),
        "hints": [],
    }

    b22 = {
        "type": "problem",
        "label": "Bài 22.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH10",
        "statement": (
            "[TH] Cho biểu thức $M = \\dfrac{a\\sqrt{a} + b\\sqrt{b}}{\\sqrt{a} + \\sqrt{b}}$ "
            "với $a > 0$, $b > 0$. Rút gọn biểu thức $M$. "
            "[[nguon:SGK Toán 9 tập một (Cánh Diều), Bài tập cuối chương III, Bài 6a]]"
        ),
        "solution": (
            "Với $a > 0$, $b > 0$, ta có:[[br]]"
            "\\hspace*{1.4em}$M = \\dfrac{(\\sqrt{a})^3 + (\\sqrt{b})^3}{\\sqrt{a} + \\sqrt{b}} = \\dfrac{(\\sqrt{a} + \\sqrt{b})(a - \\sqrt{ab} + b)}{\\sqrt{a} + \\sqrt{b}} = a - \\sqrt{ab} + b$[[br]]"
            "\\hspace*{1.4em}Vậy $M = a - \\sqrt{ab} + b$ với $a > 0$, $b > 0$."
        ),
        "hints": [],
    }

    b23 = {
        "type": "problem",
        "label": "Bài 23.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH11",
        "statement": (
            "[TH] Cho biểu thức $P = \\left(\\dfrac{1}{a+\\sqrt{a}} - \\dfrac{1}{\\sqrt{a}+1}\\right) : \\dfrac{\\sqrt{a}-1}{a+2\\sqrt{a}+1}$ "
            "với $a > 0$ và $a \\ne 1$. Rút gọn biểu thức $P$. "
            "[[nguon:SGK Toán 9 tập một (Chân trời sáng tạo), Bài tập cuối chương 3, Bài 19a]]"
        ),
        "solution": (
            "Với $a > 0$ và $a \\ne 1$, ta có:[[br]]"
            "\\hspace*{1.4em}$P = \\dfrac{1 - \\sqrt{a}}{\\sqrt{a}(\\sqrt{a}+1)} \\cdot \\dfrac{(\\sqrt{a}+1)^2}{\\sqrt{a}-1}$[[br]]"
            "\\hspace*{1.4em}$P = \\dfrac{-(\\sqrt{a}-1)(\\sqrt{a}+1)^2}{\\sqrt{a}(\\sqrt{a}+1)(\\sqrt{a}-1)} = -\\dfrac{\\sqrt{a}+1}{\\sqrt{a}}$[[br]]"
            "\\hspace*{1.4em}Vậy $P = -\\dfrac{\\sqrt{a}+1}{\\sqrt{a}}$ với $a > 0$ và $a \\ne 1$."
        ),
        "hints": [],
    }

    b24_items = [
        "a) [TH] $\\dfrac{a\\sqrt{b} - b\\sqrt{a}}{\\sqrt{ab}} : \\dfrac{1}{\\sqrt{a}+\\sqrt{b}} = a - b$ với $a > 0$, $b > 0$;",
        "b) [TH] $\\left(1 + \\dfrac{a+\\sqrt{a}}{\\sqrt{a}+1}\\right)\\left(1 - \\dfrac{a-\\sqrt{a}}{\\sqrt{a}-1}\\right) = 1 - a$ với $a \\ge 0$ và $a \\ne 1$.",
    ]
    b24 = {
        "type": "problem",
        "label": "Bài 24.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH12",
        "statement": (
            "Chứng minh rằng:\\\\*[3pt]"
            + _hai_cot(b24_items, has_frac=True)
            + " [[nguon:SGK Toán 9 tập một (Chân trời sáng tạo), Bài 4, Bài 6]]"
        ),
        "solution": (
            "a) Với $a > 0$, $b > 0$, xét vế trái, ta có:[[br]]"
            "\\hspace*{1.4em}$\\text{VT} = \\dfrac{\\sqrt{ab}(\\sqrt{a}-\\sqrt{b})}{\\sqrt{ab}} \\cdot (\\sqrt{a}+\\sqrt{b}) = (\\sqrt{a}-\\sqrt{b})(\\sqrt{a}+\\sqrt{b}) = a - b = \\text{VP}$.[[br]]"
            "\\hspace*{1.4em}Vậy đẳng thức được chứng minh.[[br]]"
            "b) Với $a \\ge 0$, $a \\ne 1$, xét vế trái, ta có:[[br]]"
            "\\hspace*{1.4em}$\\text{VT} = \\left(1 + \\dfrac{\\sqrt{a}(\\sqrt{a}+1)}{\\sqrt{a}+1}\\right)\\left(1 - \\dfrac{\\sqrt{a}(\\sqrt{a}-1)}{\\sqrt{a}-1}\\right) = (1 + \\sqrt{a})(1 - \\sqrt{a}) = 1 - a = \\text{VP}$.[[br]]"
            "\\hspace*{1.4em}Vậy đẳng thức được chứng minh."
        ),
        "hints": [],
    }

    b25 = {
        "type": "problem",
        "label": "Bài 25.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH13",
        "statement": (
            "[TH] Cho biểu thức $B = \\dfrac{\\sqrt{x}-1}{\\sqrt{x}+2} + \\dfrac{5\\sqrt{x}-2}{x-4}$ "
            "với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$. Chứng minh rằng $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$. "
            "[[nguon:HK1 Cụm chuyên môn số 14 (Hà Nội), 2025--2026, Bài 2b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$, ta có:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{(\\sqrt{x}-1)(\\sqrt{x}-2) + 5\\sqrt{x} - 2}{(\\sqrt{x}+2)(\\sqrt{x}-2)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x - 3\\sqrt{x} + 2 + 5\\sqrt{x} - 2}{(\\sqrt{x}+2)(\\sqrt{x}-2)} = \\dfrac{x + 2\\sqrt{x}}{(\\sqrt{x}+2)(\\sqrt{x}-2)} = \\dfrac{\\sqrt{x}(\\sqrt{x}+2)}{(\\sqrt{x}+2)(\\sqrt{x}-2)} = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$[[br]]"
            "\\hspace*{1.4em}Vậy $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}-2}$ với $x \\ge 0$, $x \\ne 4$, $x \\ne 9$."
        ),
        "hints": [],
    }

    b26 = {
        "type": "problem",
        "label": "Bài 26.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH14",
        "statement": (
            "[TH] Cho biểu thức $A = \\dfrac{3}{\\sqrt{x}-2} - \\dfrac{\\sqrt{x}+10}{x-4}$ "
            "với $x \\ge 0$, $x \\ne 4$. Rút gọn biểu thức $A$. "
            "[[nguon:CK1 THCS Lý Sơn (Mã đề 901), 2025--2026, Bài IIIb]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 4$, ta có:[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{3(\\sqrt{x}+2) - (\\sqrt{x}+10)}{(\\sqrt{x}-2)(\\sqrt{x}+2)}$[[br]]"
            "\\hspace*{1.4em}$A = \\dfrac{3\\sqrt{x} + 6 - \\sqrt{x} - 10}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{2\\sqrt{x} - 4}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{2(\\sqrt{x}-2)}{(\\sqrt{x}-2)(\\sqrt{x}+2)} = \\dfrac{2}{\\sqrt{x}+2}$[[br]]"
            "\\hspace*{1.4em}Vậy $A = \\dfrac{2}{\\sqrt{x}+2}$ với $x \\ge 0$, $x \\ne 4$."
        ),
        "hints": [],
    }

    b27 = {
        "type": "problem",
        "label": "Bài 27.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH15",
        "statement": (
            "[TH] Cho biểu thức $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}+1} + \\dfrac{2\\sqrt{x}+4}{1-x} + \\dfrac{4}{\\sqrt{x}-1}$ "
            "với $x \\ge 0$, $x \\ne 1$. Chứng minh rằng $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}-1}$. "
            "[[nguon:HK1 THCS Marie Curie, 2024--2025, Bài 2b]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 1$, đổi dấu $1 - x = -(\\sqrt{x}-1)(\\sqrt{x}+1)$, ta có:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{\\sqrt{x}(\\sqrt{x}-1) - (2\\sqrt{x}+4) + 4(\\sqrt{x}+1)}{(\\sqrt{x}+1)(\\sqrt{x}-1)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{x - \\sqrt{x} - 2\\sqrt{x} - 4 + 4\\sqrt{x} + 4}{(\\sqrt{x}+1)(\\sqrt{x}-1)} = \\dfrac{x + \\sqrt{x}}{(\\sqrt{x}+1)(\\sqrt{x}-1)} = \\dfrac{\\sqrt{x}(\\sqrt{x}+1)}{(\\sqrt{x}+1)(\\sqrt{x}-1)} = \\dfrac{\\sqrt{x}}{\\sqrt{x}-1}$[[br]]"
            "\\hspace*{1.4em}Vậy $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}-1}$ với $x \\ge 0$, $x \\ne 1$."
        ),
        "hints": [],
    }

    b28 = {
        "type": "problem",
        "label": "Bài 28.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH16",
        "statement": (
            "[TH] Cho biểu thức $B = \\dfrac{2\\sqrt{x}}{\\sqrt{x}+3} + \\dfrac{\\sqrt{x}}{\\sqrt{x}-3} + \\dfrac{2x}{9-x}$ "
            "với $x > 0$, $x \\ne 9$. Chứng minh $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}+3}$. "
            "[[nguon:HK1 THCS Marie Curie, 2025--2026, Bài 2b]]"
        ),
        "solution": (
            "Với $x > 0$, $x \\ne 9$, đổi dấu $9 - x = -(\\sqrt{x}-3)(\\sqrt{x}+3)$, ta có:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{2\\sqrt{x}(\\sqrt{x}-3) + \\sqrt{x}(\\sqrt{x}+3) - 2x}{(\\sqrt{x}+3)(\\sqrt{x}-3)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{2x - 6\\sqrt{x} + x + 3\\sqrt{x} - 2x}{(\\sqrt{x}+3)(\\sqrt{x}-3)} = \\dfrac{x - 3\\sqrt{x}}{(\\sqrt{x}+3)(\\sqrt{x}-3)} = \\dfrac{\\sqrt{x}(\\sqrt{x}-3)}{(\\sqrt{x}+3)(\\sqrt{x}-3)} = \\dfrac{\\sqrt{x}}{\\sqrt{x}+3}$[[br]]"
            "\\hspace*{1.4em}Vậy $B = \\dfrac{\\sqrt{x}}{\\sqrt{x}+3}$ với $x > 0$, $x \\ne 9$."
        ),
        "hints": [],
    }

    b29 = {
        "type": "problem",
        "label": "Bài 29.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH17",
        "statement": (
            "[TH] Cho hai biểu thức $A = \\dfrac{\\sqrt{x}+1}{\\sqrt{x}+3}$ và "
            "$B = \\dfrac{2\\sqrt{x}-3}{\\sqrt{x}-1} + \\dfrac{3-\\sqrt{x}}{x-1}$ với $x > 0$, $x \\ne 1$. "
            "Tìm các giá trị của $x$ để $A \\cdot B = \\dfrac{1}{\\sqrt{x}}$. "
            "[[nguon:CK1 THCS Giang Biên (Đề 02), 2025--2026, Bài 2c]]"
        ),
        "solution": (
            "Với $x > 0$, $x \\ne 1$, trước hết ta rút gọn $B$:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{(2\\sqrt{x}-3)(\\sqrt{x}+1) + 3 - \\sqrt{x}}{(\\sqrt{x}-1)(\\sqrt{x}+1)} = \\dfrac{2x - \\sqrt{x} - 3 + 3 - \\sqrt{x}}{(\\sqrt{x}-1)(\\sqrt{x}+1)} = \\dfrac{2\\sqrt{x}(\\sqrt{x}-1)}{(\\sqrt{x}-1)(\\sqrt{x}+1)} = \\dfrac{2\\sqrt{x}}{\\sqrt{x}+1}$[[br]]"
            "\\hspace*{1.4em}Khi đó $A \\cdot B = \\dfrac{\\sqrt{x}+1}{\\sqrt{x}+3} \\cdot \\dfrac{2\\sqrt{x}}{\\sqrt{x}+1} = \\dfrac{2\\sqrt{x}}{\\sqrt{x}+3}$.[[br]]"
            "\\hspace*{1.4em}Để $A \\cdot B = \\dfrac{1}{\\sqrt{x}}$, ta có: $\\dfrac{2\\sqrt{x}}{\\sqrt{x}+3} = \\dfrac{1}{\\sqrt{x}}$[[br]]"
            "\\hspace*{1.4em}$2x = \\sqrt{x} + 3$[[br]]"
            "\\hspace*{1.4em}$2x - \\sqrt{x} - 3 = 0$[[br]]"
            "\\hspace*{1.4em}$(2\\sqrt{x}-3)(\\sqrt{x}+1) = 0$[[br]]"
            "\\hspace*{1.4em}Vì $\\sqrt{x}+1 > 0$ nên $2\\sqrt{x} - 3 = 0$.[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} = \\dfrac{3}{2}$[[br]]"
            "\\hspace*{1.4em}$x = \\dfrac{9}{4}$ (thỏa mãn ĐKXĐ).[[br]]"
            "\\hspace*{1.4em}Vậy $x = \\dfrac{9}{4}$."
        ),
        "hints": [],
    }

    b30 = {
        "type": "problem",
        "label": "Bài 30.",
        "level": 2,
        "tier": "btvn",
        "dang_id": "TH18",
        "statement": (
            "[TH] Cho các biểu thức $A = \\dfrac{\\sqrt{x}+4}{\\sqrt{x}+1}$ và "
            "$B = \\dfrac{4}{\\sqrt{x}+1} - \\dfrac{2-3\\sqrt{x}}{\\sqrt{x}} + \\dfrac{\\sqrt{x}+2}{x+\\sqrt{x}}$ với $x > 0$. "
            "Tìm $x$ biết $2A = B$. "
            "[[nguon:Đề minh họa tuyển sinh lớp 10 Phòng GD\\&ĐT Đống Đa (Đề 04), 2025--2026, Câu IIb]]"
        ),
        "solution": (
            "Với $x > 0$, ta rút gọn $B$:[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{4\\sqrt{x} - (2-3\\sqrt{x})(\\sqrt{x}+1) + \\sqrt{x}+2}{\\sqrt{x}(\\sqrt{x}+1)}$[[br]]"
            "\\hspace*{1.4em}$B = \\dfrac{4\\sqrt{x} - (2\\sqrt{x} + 2 - 3x - 3\\sqrt{x}) + \\sqrt{x} + 2}{\\sqrt{x}(\\sqrt{x}+1)} = \\dfrac{3x + 6\\sqrt{x}}{\\sqrt{x}(\\sqrt{x}+1)} = \\dfrac{3(\\sqrt{x}+2)}{\\sqrt{x}+1}$[[br]]"
            "\\hspace*{1.4em}Để $2A = B$, ta có: $\\dfrac{2(\\sqrt{x}+4)}{\\sqrt{x}+1} = \\dfrac{3(\\sqrt{x}+2)}{\\sqrt{x}+1}$[[br]]"
            "\\hspace*{1.4em}Vì $\\sqrt{x}+1 > 0$ nên $2\\sqrt{x} + 8 = 3\\sqrt{x} + 6$.[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} = 2$[[br]]"
            "\\hspace*{1.4em}$x = 4$ (thỏa mãn ĐKXĐ).[[br]]"
            "\\hspace*{1.4em}Vậy $x = 4$."
        ),
        "hints": [],
    }

    b31 = {
        "type": "problem",
        "label": "Bài 31.",
        "level": 3,
        "tier": "btvn",
        "dang_id": "VD3",
        "statement": (
            "[VD] Cho biểu thức $P = \\dfrac{\\sqrt{x}-2}{\\sqrt{x}-3}$ với $x \\ge 0$, $x \\ne 9$. "
            "Tìm số tự nhiên $x$ lớn nhất để $P \\le \\dfrac{1}{3}$. "
            "[[nguon:CK1 Phòng GD\\&ĐT Chương Mỹ, 2024--2025, Bài 1c]]"
        ),
        "solution": (
            "Với $x \\ge 0$, $x \\ne 9$, để $P \\le \\dfrac{1}{3}$ thì $P - \\dfrac{1}{3} \\le 0$, ta có:[[br]]"
            "\\hspace*{1.4em}$\\dfrac{\\sqrt{x}-2}{\\sqrt{x}-3} - \\dfrac{1}{3} \\le 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{3(\\sqrt{x}-2) - (\\sqrt{x}-3)}{3(\\sqrt{x}-3)} \\le 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{2\\sqrt{x}-3}{3(\\sqrt{x}-3)} \\le 0$[[br]]"
            "\\hspace*{1.4em}Trường hợp 1: $2\\sqrt{x} - 3 \\ge 0$ và $\\sqrt{x} - 3 < 0$, ta được $\\dfrac{3}{2} \\le \\sqrt{x} < 3$, hay $\\dfrac{9}{4} \\le x < 9$.[[br]]"
            "\\hspace*{1.4em}Trường hợp 2: $2\\sqrt{x} - 3 \\le 0$ và $\\sqrt{x} - 3 > 0$, ta được $\\sqrt{x} \\le \\dfrac{3}{2}$ và $\\sqrt{x} > 3$ (vô lí).[[br]]"
            "\\hspace*{1.4em}Kết hợp ĐKXĐ $x \\ge 0$, $x \\ne 9$ và $x \\in \\mathbb{N}$, ta được $x \\in \\{3; 4; 5; 6; 7; 8\\}$.[[br]]"
            "\\hspace*{1.4em}Vậy số tự nhiên $x$ lớn nhất thỏa mãn là $x = 8$."
        ),
        "hints": [],
    }

    b32 = {
        "type": "problem",
        "label": "Bài 32.",
        "level": 3,
        "tier": "btvn",
        "dang_id": "VD4",
        "statement": (
            "[VD] Cho biểu thức $A = \\dfrac{x+7}{\\sqrt{x}+3}$ với $x > 0$, $x \\ne 9$. "
            "Tìm các giá trị của $x$ để $A \\le 2$. "
            "[[nguon:HK1 THCS Nguyễn Bỉnh Khiêm (Mã đề 901), 2025--2026, Câu 2c]]"
        ),
        "solution": (
            "Với $x > 0$, $x \\ne 9$, để $A \\le 2$ thì $A - 2 \\le 0$:[[br]]"
            "\\hspace*{1.4em}$\\dfrac{x+7}{\\sqrt{x}+3} - 2 \\le 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{x + 7 - 2(\\sqrt{x}+3)}{\\sqrt{x}+3} \\le 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{x - 2\\sqrt{x} + 1}{\\sqrt{x}+3} \\le 0$[[br]]"
            "\\hspace*{1.4em}$\\dfrac{(\\sqrt{x}-1)^2}{\\sqrt{x}+3} \\le 0$[[br]]"
            "\\hspace*{1.4em}Vì $x > 0$ nên $\\sqrt{x}+3 > 0$ và $(\\sqrt{x}-1)^2 \\ge 0$.[[br]]"
            "\\hspace*{1.4em}Bất phương trình xảy ra khi và chỉ khi $(\\sqrt{x}-1)^2 = 0$.[[br]]"
            "\\hspace*{1.4em}$\\sqrt{x} = 1$[[br]]"
            "\\hspace*{1.4em}$x = 1$ (thỏa mãn ĐKXĐ).[[br]]"
            "\\hspace*{1.4em}Vậy $x = 1$."
        ),
        "hints": [],
    }

    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "blocks": [
            {
                "type": "mindmap",
                "caption": "Điền các ô trống để tự tóm tắt buổi học",
                "root": "Rút gọn biểu thức[[br]]và câu phụ BPT",
                "branches": [
                    {
                        "label": "Tính giá trị",
                        "children": [
                            {"label": "kiểm tra [[blank:1.6cm]] trước khi thay"},
                            {"label": "tính gọn rồi kết luận ``Vậy \\ldots''"},
                        ],
                    },
                    {
                        "label": "Rút gọn",
                        "children": [
                            {"label": "phân tích $x - a =$ [[blank:2.2cm]]"},
                            {"label": "đổi dấu $a - x =$ [[blank:1.8cm]]"},
                        ],
                    },
                    {
                        "label": "Câu phụ BPT",
                        "children": [
                            {"label": "chuyển vế, quy đồng, [[blank:1.8cm]]"},
                            {"label": "luôn kết hợp [[blank:1.6cm]]"},
                        ],
                    },
                ],
            },
            {
                "type": "para",
                "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp.",
            },
            b17,
            b18,
            b19,
            b20,
            b21,
            b22,
            b23,
            b24,
            b25,
            b26,
            b27,
            b28,
            b29,
            b30,
            b31,
            b32,
        ],
        "teacher_note": (
            "Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà Bài 17--32 in thành phiếu riêng. "
            "Buổi sau chữa kỹ các bài đổi dấu mẫu (Bài 27--28) và câu phụ bất phương trình (Bài 31--32)."
        ),
    }

    return {
        "slug": "phieu-3-rut-gon-bieu-thuc-va-cau-phu-so-sanh",
        "title": "Bài 9 (phần 2). Tính giá trị, quy đồng rút gọn và câu phụ so sánh, bất phương trình",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG III · PHIẾU 3",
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
    seed = build_seed()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Đã ghi: {OUT_PATH}")


if __name__ == "__main__":
    main()
