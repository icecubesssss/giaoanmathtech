#!/usr/bin/env python3
"""Dựng Phiếu 1 — Chương IV Hình học 9C (Bài 11: Tỉ số lượng giác của góc nhọn)
theo thuyet-minh.json và luật 30/11 (cập nhật 12/12/2026).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = (
    ROOT
    / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong/"
    / "phieu-1-ti-so-luong-giac-goc-nhon.json"
)


def two_col(rows: list[tuple[str, str]], frac_pad: bool = False) -> str:
    """Xếp các ý a), b), c), d)... thành 2 cột thẳng hàng bằng \\parbox[t]{0.48\\linewidth}."""
    lines: list[str] = []
    for idx, (left, right) in enumerate(rows):
        pad_top = r"\rule{0pt}{14pt}" if frac_pad else ""
        if right:
            row_str = (
                f"{pad_top}\\parbox[t]{{0.48\\linewidth}}{{{left}}}"
                f"\\hfill\\parbox[t]{{0.48\\linewidth}}{{{right}}}"
            )
        else:
            row_str = f"{pad_top}\\parbox[t]{{0.96\\linewidth}}{{{left}}}"
        if frac_pad and idx < len(rows) - 1:
            row_str += r"\vspace{3pt}"
        lines.append(row_str)
    return "[[br]]".join(lines)


# ── Hình TikZ (tọa độ chính xác giải tích, nhãn đặt thoáng ngoài đường nét) ──

# 1. Hình mở màn: hai đường dốc trượt ván có cùng góc nghiêng alpha
TIKZ_OPENER_RAMP = (
    r"\begin{tikzpicture}[scale=0.68, >=stealth]"
    # Đường dốc 1 (nhỏ): đáy 2.4, cao 1.2
    r"\fill[brand!10] (0,0) -- (2.4,0) -- (2.4,1.2) -- cycle;"
    r"\draw[thick, brand!80!black] (0,0) -- (2.4,0) -- (2.4,1.2) -- cycle;"
    r"\draw[thin] (2.15,0) -- (2.15,0.25) -- (2.4,0.25);"
    r"\draw[brand!85!black, thick] (0.55,0) arc (0:26.565:0.55);"
    r"\node[font=\scriptsize, brand!85!black] at (0.85,0.18) {$\alpha$};"
    r"\node[font=\scriptsize, below] at (1.2,-0.06) {$2{,}4\text{ m}$};"
    r"\node[font=\scriptsize, right] at (2.46,0.6) {$1{,}2\text{ m}$};"
    r"\node[font=\scriptsize\bfseries, brand!80!black] at (1.2,1.55) {Dốc nhỏ};"
    # Đường dốc 2 (lớn): đáy 3.6, cao 1.8, dịch sang phải
    r"\fill[orange!12] (3.8,0) -- (7.4,0) -- (7.4,1.8) -- cycle;"
    r"\draw[thick, orange!80!black] (3.8,0) -- (7.4,0) -- (7.4,1.8) -- cycle;"
    r"\draw[thin] (7.15,0) -- (7.15,0.25) -- (7.4,0.25);"
    r"\draw[orange!85!black, thick] (4.35,0) arc (0:26.565:0.55);"
    r"\node[font=\scriptsize, orange!85!black] at (4.65,0.18) {$\alpha$};"
    r"\node[font=\scriptsize, below] at (5.6,-0.06) {$3{,}6\text{ m}$};"
    r"\node[font=\scriptsize, right] at (7.46,0.9) {$1{,}8\text{ m}$};"
    r"\node[font=\scriptsize\bfseries, orange!80!black] at (5.6,2.05) {Dốc lớn};"
    r"\end{tikzpicture}"
)

# 2. Hình nhắc lại kiến thức nền (tam giác vuông ABC vuông tại A)
TIKZ_NEN_TGV = (
    r"\begin{tikzpicture}[scale=0.48]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (C) at (3.6,0);"
    r"\coordinate (B) at (0,1.45);"
    r"\fill[brand!7] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.28,0) -- (0.28,0.28) -- (0,0.28);"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, above left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\scriptsize, above right, brand!80!black] at (1.9,0.92) {cạnh huyền};"
    r"\node[font=\scriptsize, below] at (1.8,-0.10) {cạnh góc vuông};"
    r"\end{tikzpicture}"
)

# 3. Hình lý thuyết 1: cạnh đối, cạnh kề, cạnh huyền ứng với góc nhọn alpha
TIKZ_LT_DINH_NGHIA = (
    r"\begin{tikzpicture}[scale=0.82]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.8,0);"
    r"\coordinate (C) at (0,2.4);"
    r"\fill[brand!7] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    # Cung góc alpha tại B (góc CBA = atan2(2.4, 3.8) ≈ 32.275°)
    r"\draw[thick, red!75!black] (3.15,0) arc (180:147.725:0.65);"
    r"\node[font=\footnotesize, red!75!black] at (2.82,0.24) {$\alpha$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\node[font=\scriptsize, left, red!75!black] at (-0.08,1.2) {cạnh đối};"
    r"\node[font=\scriptsize, below, blue!75!black] at (1.9,-0.1) {cạnh kề};"
    r"\node[font=\scriptsize, above right, brand!85!black] at (2.05,1.25) {cạnh huyền};"
    r"\end{tikzpicture}"
)

# 4. Hình lý thuyết 2: hai góc nhọn phụ nhau trong tam giác vuông
TIKZ_LT_PHU_NHAU = (
    r"\begin{tikzpicture}[scale=0.78]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.6,0);"
    r"\coordinate (C) at (0,2.4);"
    r"\fill[orange!8] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    # Góc alpha tại B (atan2(2.4, 3.6) = 33.69°)
    r"\draw[thick, red!75!black] (2.98,0) arc (180:146.31:0.62);"
    r"\node[font=\footnotesize, red!75!black] at (2.68,0.24) {$\alpha$};"
    # Góc beta tại C (56.31°)
    r"\draw[thick, blue!75!black] (0,1.82) arc (-90:-33.69:0.58);"
    r"\node[font=\footnotesize, blue!75!black] at (0.34,1.62) {$\beta$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\end{tikzpicture}"
)

# 5. Hình Bài 1 (NB1): Tam giác DEF vuông tại D
TIKZ_BAI1_DEF = (
    r"\begin{tikzpicture}[scale=0.74]"
    r"\coordinate (D) at (0,0);"
    r"\coordinate (E) at (3.4,0);"
    r"\coordinate (F) at (0,2.2);"
    r"\draw[thick, ink] (D) -- (E) -- (F) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    r"\node[font=\footnotesize, below left] at (D) {$D$};"
    r"\node[font=\footnotesize, below right] at (E) {$E$};"
    r"\node[font=\footnotesize, above left] at (F) {$F$};"
    r"\end{tikzpicture}"
)

# 6. Hình Bài 2 (NB2): ĐÚNG Hình 4.32 SGK Toán 9 tập 1 KNTT tr.81
# Đáy ngang dài 5 từ (0,0) đến (5,0); đỉnh góc vuông tại (1.8, 2.4): cạnh trái = 3, cạnh phải = 4.
# Góc alpha ở (0,0), kề cạnh 3, đối cạnh 4 => cos(alpha) = 3/5.
TIKZ_BAI2_H432 = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (P) at (0,0);"
    r"\coordinate (Q) at (5,0);"
    r"\coordinate (R) at (1.8,2.4);"
    r"\draw[thick, ink] (P) -- (Q) -- (R) -- cycle;"
    # Ký hiệu góc vuông tại R(1.8, 2.4) dọc theo 2 cạnh RP(-0.6,-0.8) và RQ(0.8,-0.6)
    r"\draw[thin] (1.62,2.16) -- (1.86,1.98) -- (2.04,2.22);"
    # Cung góc alpha tại P(0,0): atan2(2.4, 1.8) = 53.13°
    r"\draw[thick, brand!85!black] (0.68,0) arc (0:53.13:0.68);"
    r"\node[font=\footnotesize, brand!85!black] at (0.95,0.34) {$\alpha$};"
    r"\node[font=\footnotesize, above left] at (0.85,1.25) {$3$};"
    r"\node[font=\footnotesize, above right] at (3.45,1.25) {$4$};"
    r"\node[font=\footnotesize, below] at (2.5,-0.08) {$5$};"
    r"\end{tikzpicture}"
)

# 7. Hình Ví dụ 1: Tam giác ABC vuông tại A, AB = 6 cm, BC = 10 cm
TIKZ_VD1_ABC = (
    r"\begin{tikzpicture}[scale=0.74]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (2.4,0);"
    r"\coordinate (C) at (0,3.2);"
    r"\draw[thick, ink] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\node[font=\scriptsize, below] at (1.2,-0.08) {$6\text{ cm}$};"
    r"\node[font=\scriptsize, above right] at (1.28,1.65) {$10\text{ cm}$};"
    r"\end{tikzpicture}"
)


def build_seed() -> dict:
    # ── Chặng 1: Khám phá ────────────────────────────────────────────────────
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": (
            "Khoảng 5 phút: cho học sinh quan sát hai đường dốc trượt ván có cùng góc nghiêng $\\alpha$, "
            "tính tỉ số chiều cao chia độ dài đáy của mỗi dốc ($1{,}2/2{,}4 = 1{,}8/3{,}6 = 0{,}5$) để thấy "
            "tỉ số các cạnh trong tam giác vuông chỉ phụ thuộc vào góc nhọn $\\alpha$, chưa nhắc tên "
            "$\\sin, \\cos, \\tan, \\cot$. Sau đó nhắc nhanh định lí Pythagore và hai góc nhọn phụ nhau."
        ),
        "blocks": [
            {
                "type": "opener",
                "title": "MỞ MÀN THỰC TẾ (3--5 phút)",
                "text": (
                    "Ở khu trượt ván công viên có hai đường dốc cùng góc nghiêng $\\alpha$ so với mặt đất: "
                    "dốc nhỏ cao $1{,}2\\text{ m}$, đáy dài $2{,}4\\text{ m}$; dốc lớn cao $1{,}8\\text{ m}$, đáy dài $3{,}6\\text{ m}$.[[br]]"
                    "1) Hai tam giác vuông tạo bởi hai đường dốc có đồng dạng với nhau không? Vì sao?[[br]]"
                    "2) So sánh tỉ số giữa chiều cao và độ dài đáy của hai đường dốc đó. Tỉ số này có thay đổi khi ta kéo dài đường dốc nhưng giữ nguyên góc nghiêng $\\alpha$ không?"
                ),
                "tikz": TIKZ_OPENER_RAMP,
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại kiến thức đã học (Lớp 8 $\\to$ Lớp 9):} Cho $\\triangle ABC$ vuông tại $A$:[[br]]"
                    "$\\bullet$ Cạnh $BC$ đối diện góc vuông là \\textbf{cạnh huyền}; hai cạnh $AB, AC$ là \\textbf{hai cạnh góc vuông}.[[br]]"
                    "$\\bullet$ \\textbf{Định lí Pythagore:} $BC^2 = AB^2 + AC^2$.[[br]]"
                    "$\\bullet$ \\textbf{Hai góc nhọn phụ nhau:} $\\widehat{B} + \\widehat{C} = 90^\\circ$."
                ),
                "figure": {
                    "tikz": TIKZ_NEN_TGV,
                    "caption": "Tam giác $ABC$ vuông tại $A$",
                    "width": "0.24",
                },
            },
        ],
    }

    # ── Chặng 2: Kiến thức cần nhớ ───────────────────────────────────────────
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": (
            "Giảng khoảng 18--20 phút. Nhấn mạnh bước đầu tiên luôn là xác định cạnh huyền, cạnh đối, cạnh kề "
            "ứng với góc nhọn đang xét (luyện nhanh miệng khi đổi từ góc $B$ sang góc $C$). "
            "Hướng dẫn học sinh bấm máy tính cầm tay cả hai chiều (tìm tỉ số khi biết góc và tìm góc khi biết tỉ số), "
            "lưu ý phím \\texttt{SHIFT} và cách tính $\\cot\\alpha = \\dfrac{1}{\\tan\\alpha}$."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Định nghĩa tỉ số lượng giác của góc nhọn",
                "text": (
                    "Xét $\\triangle ABC$ vuông tại $A$ có góc nhọn $\\widehat{B} = \\alpha$:[[br]]"
                    "$\\bullet$ $\\sin\\alpha = \\dfrac{\\text{cạnh đối}}{\\text{cạnh huyền}} = \\dfrac{AC}{BC}$[[br]]"
                    "$\\bullet$ $\\cos\\alpha = \\dfrac{\\text{cạnh kề}}{\\text{cạnh huyền}} = \\dfrac{AB}{BC}$[[br]]"
                    "$\\bullet$ $\\tan\\alpha = \\dfrac{\\text{cạnh đối}}{\\text{cạnh kề}} = \\dfrac{AC}{AB}$[[br]]"
                    "$\\bullet$ $\\cot\\alpha = \\dfrac{\\text{cạnh kề}}{\\text{cạnh đối}} = \\dfrac{AB}{AC}$[[br]]"
                    "\\textbf{Nhận xét:} $0 < \\sin\\alpha < 1$, $0 < \\cos\\alpha < 1$, "
                    "$\\tan\\alpha = \\dfrac{\\sin\\alpha}{\\cos\\alpha}$, $\\cot\\alpha = \\dfrac{1}{\\tan\\alpha}$, "
                    "$\\sin^2\\alpha + \\cos^2\\alpha = 1$."
                ),
                "figure": {
                    "tikz": TIKZ_LT_DINH_NGHIA,
                    "caption": "Cạnh đối, cạnh kề, cạnh huyền của góc $\\alpha$",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Tỉ số lượng giác của hai góc phụ nhau và góc đặc biệt",
                "text": (
                    "Nếu $\\alpha + \\beta = 90^\\circ$ thì:[[br]]"
                    "$\\bullet$ $\\sin\\alpha = \\cos\\beta$ ; $\\cos\\alpha = \\sin\\beta$ ;[[br]]"
                    "$\\bullet$ $\\tan\\alpha = \\cot\\beta$ ; $\\cot\\alpha = \\tan\\beta$.[[br]]"
                    "\\textbf{Bảng giá trị lượng giác các góc đặc biệt:}\\\\[4pt]"
                    "\\renewcommand{\\arraystretch}{1.65}"
                    "\\begin{tabular}{|c|c|c|c|}\\hline "
                    "$\\alpha$ & $30^\\circ$ & $45^\\circ$ & $60^\\circ$ \\\\\\hline "
                    "$\\sin\\alpha$ & $\\frac{1}{2}$ & $\\frac{\\sqrt{2}}{2}$ & $\\frac{\\sqrt{3}}{2}$ \\\\\\hline "
                    "$\\cos\\alpha$ & $\\frac{\\sqrt{3}}{2}$ & $\\frac{\\sqrt{2}}{2}$ & $\\frac{1}{2}$ \\\\\\hline "
                    "$\\tan\\alpha$ & $\\frac{1}{\\sqrt{3}}$ & $1$ & $\\sqrt{3}$ \\\\\\hline "
                    "$\\cot\\alpha$ & $\\sqrt{3}$ & $1$ & $\\frac{1}{\\sqrt{3}}$ \\\\\\hline "
                    "\\end{tabular}"
                ),
                "figure": {
                    "tikz": TIKZ_LT_PHU_NHAU,
                    "caption": "Hai góc nhọn $\\alpha, \\beta$ phụ nhau",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "3. Sử dụng máy tính cầm tay (MTCT)",
                "text": (
                    "$\\bullet$ \\textbf{Tính tỉ số lượng giác khi biết góc:} nhập phím \\texttt{sin}, \\texttt{cos}, \\texttt{tan} rồi nhập số đo góc (dùng phím độ--phút--giây). Với $\\cot\\alpha$, bấm $\\dfrac{1}{\\tan\\alpha}$.[[br]]"
                    "$\\bullet$ \\textbf{Tìm góc $\\alpha$ khi biết tỉ số:} bấm \\texttt{SHIFT} + \\texttt{sin} (hoặc \\texttt{cos}, \\texttt{tan}), nhập giá trị, bấm \\texttt{=} rồi bấm phím độ--phút--giây để đổi ra độ, phút. Với $\\cot\\alpha = k$, bấm \\texttt{SHIFT} + \\texttt{tan} của $\\dfrac{1}{k}$."
                ),
            },
            {
                "type": "noted",
                "variant": "trap",
                "title": "Bẫy mất điểm cần tránh",
                "text": (
                    "$\\bullet$ Nhầm cạnh đối và cạnh kề khi đổi góc nhọn đang xét hoặc khi tam giác vuông vẽ xoay nghiêng.[[br]]"
                    "$\\bullet$ Quên bấm phím \\texttt{SHIFT} khi tìm số đo góc trên MTCT, hoặc quên làm tròn đúng yêu cầu đề bài (hàng phần trăm, đến độ, đến phút)."
                ),
            },
        ],
    }

    # ── Chặng 3: Luyện tập 1 (Toàn bộ NB: Bài 1 – Bài 7) ────────────────────
    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1",
        "teacher_note": (
            "Khoảng 20 phút cho 7 bài Nhận biết (Bài 1--Bài 7). "
            "Bài 1--4 làm nhanh miệng/trắc nghiệm; chú ý Bài 2 hình tam giác vuông xoay nghiêng. "
            "Bài 6--7 cho học sinh bấm trực tiếp trên MTCT và đối chiếu kết quả làm tròn ngay tại lớp."
        ),
        "blocks": [
            {
                "type": "problem",
                "label": "Bài 1.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB1",
                "figure_given": True,
                "statement": (
                    "[NB] Cho tam giác $DEF$ vuông tại $D$. Chọn khẳng định đúng. "
                    "[[nguon:Đề giữa kì I THCS \\& THPT M.V. Lô-mô-nô-xốp (Hà Nội) 2024--2025, Đề 2, Phần I Câu 4]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI1_DEF,
                    "caption": "Hình 1",
                    "pos": "ben",
                },
                "options": [
                    "$\\cos E = \\dfrac{DF}{EF}$.",
                    "$\\sin E = \\dfrac{DF}{EF}$.",
                    "$DE = DF \\cdot \\tan E$.",
                    "$DE = DF \\cdot \\cot F$.",
                ],
                "answer": "B. $\\sin E = \\dfrac{DF}{EF}$.",
                "solution": (
                    "Xét $\\triangle DEF$ vuông tại $D$, ta có: $\\sin E = \\dfrac{DF}{EF}$.[[br]]"
                    "Vậy chọn đáp án \\textbf{B}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 2.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB2",
                "figure_given": True,
                "statement": (
                    "[NB] Trong Hình 2, $\\cos\\alpha$ bằng "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài tập cuối chương IV, Bài 4.21]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI2_H432,
                    "caption": "Hình 2",
                    "pos": "ben",
                },
                "options": [
                    "$\\dfrac{5}{3}$.",
                    "$\\dfrac{3}{4}$.",
                    "$\\dfrac{3}{5}$.",
                    "$\\dfrac{4}{5}$.",
                ],
                "answer": "C. $\\dfrac{3}{5}$.",
                "solution": (
                    "Trong tam giác vuông ở Hình 2, cạnh kề góc $\\alpha$ bằng $3$, cạnh huyền bằng $5$.[[br]]"
                    "$\\Rightarrow \\cos\\alpha = \\dfrac{3}{5}$.[[br]]"
                    "Vậy chọn đáp án \\textbf{C}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 3.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB3",
                "statement": (
                    "[NB] Với mọi góc nhọn $\\alpha$, ta có "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài tập cuối chương IV, Bài 4.24]]"
                ),
                "options": [
                    "$\\sin(90^\\circ - \\alpha) = \\cos\\alpha$.",
                    "$\\tan(90^\\circ - \\alpha) = \\cos\\alpha$.",
                    "$\\cot(90^\\circ - \\alpha) = 1 - \\tan\\alpha$.",
                    "$\\cot(90^\\circ - \\alpha) = \\sin\\alpha$.",
                ],
                "answer": "A. $\\sin(90^\\circ - \\alpha) = \\cos\\alpha$.",
                "solution": (
                    "Hai góc $(90^\\circ - \\alpha)$ và $\\alpha$ phụ nhau nên $\\sin(90^\\circ - \\alpha) = \\cos\\alpha$.[[br]]"
                    "Vậy chọn đáp án \\textbf{A}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 4.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB4",
                "statement": (
                    "[NB] Giá trị $\\tan 30^\\circ$ bằng "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài tập cuối chương IV, Bài 4.25]]"
                ),
                "options": [
                    "$\\sqrt{3}$.",
                    "$\\dfrac{\\sqrt{3}}{2}$.",
                    "$\\dfrac{1}{\\sqrt{3}}$.",
                    "$1$.",
                ],
                "answer": "C. $\\dfrac{1}{\\sqrt{3}}$.",
                "solution": (
                    "Theo bảng giá trị lượng giác góc đặc biệt, $\\tan 30^\\circ = \\dfrac{1}{\\sqrt{3}}$.[[br]]"
                    "Vậy chọn đáp án \\textbf{C}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 5.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB5",
                "statement": (
                    "[NB] Hãy giải thích tại sao $\\sin 35^\\circ = \\cos 55^\\circ$ và $\\tan 35^\\circ = \\cot 55^\\circ$. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 11, Luyện tập 3]]"
                ),
                "solution": (
                    "Vì $35^\\circ + 55^\\circ = 90^\\circ$ nên hai góc $35^\\circ$ và $55^\\circ$ là hai góc phụ nhau.[[br]]"
                    "$\\Rightarrow \\sin 35^\\circ = \\cos 55^\\circ$ và $\\tan 35^\\circ = \\cot 55^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 6.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB6",
                "statement": (
                    "[NB] Sử dụng máy tính cầm tay để tính các tỉ số lượng giác sau (làm tròn kết quả đến hàng phần trăm): "
                    "[[nguon:Đề giữa kì I THCS Phúc Lợi (Hà Nội) 2024--2025, Mã đề 902, Bài 4.2]][[br]]"
                    + two_col([
                        ("a) $\\sin 43^\\circ 45'$;", "b) $\\cos 60^\\circ 45' 46''$."),
                    ])
                ),
                "solution": (
                    "a) $\\sin 43^\\circ 45' \\approx 0{,}69$.[[br]]"
                    "b) $\\cos 60^\\circ 45' 46'' \\approx 0{,}49$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 7.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB7",
                "statement": (
                    "Dùng máy tính cầm tay, tìm số đo góc nhọn $\\alpha$ (làm tròn kết quả đến phút), biết: "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 11, Luyện tập 5]][[br]]"
                    + two_col([
                        ("a) [NB] $\\sin\\alpha = 0{,}3782$ ; $\\cos\\alpha = 0{,}6251$;",
                         "b) [NB] $\\tan\\alpha = 2{,}154$ ; $\\cot\\alpha = 3{,}253$."),
                    ])
                ),
                "solution": (
                    "a) $\\sin\\alpha = 0{,}3782 \\Rightarrow \\alpha \\approx 22^\\circ 13'$; "
                    "$\\cos\\alpha = 0{,}6251 \\Rightarrow \\alpha \\approx 51^\\circ 19'$.[[br]]"
                    "b) $\\tan\\alpha = 2{,}154 \\Rightarrow \\alpha \\approx 65^\\circ 6'$; "
                    "$\\cot\\alpha = 3{,}253 \\Rightarrow \\tan\\alpha = \\dfrac{1}{3{,}253} \\Rightarrow \\alpha \\approx 17^\\circ 5'$."
                ),
            },
        ],
    }

    # ── Chặng 4: Luyện tập 2 (TH: Ví dụ 1 -> Bài 8, Ví dụ 2 -> Bài 9; VD: Ví dụ 3 -> Bài 10)
    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2",
        "teacher_note": (
            "Khoảng 40 phút cho 3 Ví dụ mẫu (GV trình bày trên bảng) và 3 bài tập tương ứng (Bài 8--Bài 10). "
            "Yêu cầu HS trình bày chuẩn bài thi: xét tam giác vuông trước khi viết Pythagore và tỉ số lượng giác, "
            "không tự ý dùng lại kết quả của bài khác. Bài 8--10 là bài TH/VD chỉ có đề để HS tự lập luận."
        ),
        "blocks": [
            # ── Ví dụ 1 -> Bài 8 (TH1) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 1",
                "text": (
                    "\\textbf{Ví dụ 1.} Cho $\\triangle ABC$ vuông tại $A$, biết cạnh góc vuông $AB = 6\\text{ cm}$ và cạnh huyền $BC = 10\\text{ cm}$. "
                    "Tìm độ dài cạnh $AC$ rồi viết bốn tỉ số $\\sin B, \\cos B, \\tan B, \\cot B$. "
                    "[[nguon:Đề giữa kì I THCS Ngọc Lâm (Hà Nội) 2024--2025, Mã đề T901, Bài 4.2]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "\\hspace*{1.4em}$AC^2 = BC^2 - AB^2 = 10^2 - 6^2 = [[fill:64]]$[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow AC = [[fill:8]]\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "\\hspace*{1.4em}$\\sin B = \\dfrac{AC}{BC} = \\dfrac{8}{10} = [[fill:\\dfrac{4}{5}]]$[[br]]"
                    "\\hspace*{1.4em}$\\cos B = \\dfrac{AB}{BC} = \\dfrac{6}{10} = [[fill:\\dfrac{3}{5}]]$[[br]]"
                    "\\hspace*{1.4em}$\\tan B = \\dfrac{AC}{AB} = \\dfrac{8}{6} = [[fill:\\dfrac{4}{3}]]$[[br]]"
                    "\\hspace*{1.4em}$\\cot B = \\dfrac{AB}{AC} = \\dfrac{6}{8} = [[fill:\\dfrac{3}{4}]]$[[br]]"
                    "\\hspace*{1.4em}Vậy $AC = [[fill:8\\text{ cm}]]$, $\\sin B = [[fill:\\dfrac{4}{5}]]$, "
                    "$\\cos B = [[fill:\\dfrac{3}{5}]]$, $\\tan B = [[fill:\\dfrac{4}{3}]]$, $\\cot B = [[fill:\\dfrac{3}{4}]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD1_ABC,
                    "caption": "Hình 3",
                },
            },
            {
                "type": "problem",
                "label": "Bài 8.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH1",
                "statement": (
                    "[TH] Cho tam giác $DEF$ vuông tại $D$, biết $DE = 5\\text{ cm}$, $DF = 12\\text{ cm}$. "
                    "Tính các tỉ số lượng giác của góc $E$. "
                    "[[nguon:Đề giữa kì I THCS Phúc Lợi (Hà Nội) 2024--2025, Mã đề 902, Bài 4.1a]]"
                ),
                "solution": (
                    "Xét $\\triangle DEF$ vuông tại $D$, theo định lí Pythagore:[[br]]"
                    "$EF^2 = DE^2 + DF^2 = 5^2 + 12^2 = 169$[[br]]"
                    "$\\Rightarrow EF = 13\\text{ cm}$ (vì $EF > 0$).[[br]]"
                    "Xét $\\triangle DEF$ vuông tại $D$, ta có:[[br]]"
                    "$\\sin E = \\dfrac{DF}{EF} = \\dfrac{12}{13}$[[br]]"
                    "$\\cos E = \\dfrac{DE}{EF} = \\dfrac{5}{13}$[[br]]"
                    "$\\tan E = \\dfrac{DF}{DE} = \\dfrac{12}{5}$[[br]]"
                    "$\\cot E = \\dfrac{DE}{DF} = \\dfrac{5}{12}$[[br]]"
                    "Vậy $\\sin E = \\dfrac{12}{13}$, $\\cos E = \\dfrac{5}{13}$, $\\tan E = \\dfrac{12}{5}$, $\\cot E = \\dfrac{5}{12}$."
                ),
            },
            # ── Ví dụ 2 -> Bài 9 (TH2) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 2",
                "text": (
                    "\\textbf{Ví dụ 2.} Không dùng máy tính cầm tay, hãy rút gọn biểu thức sau bằng liên hệ hai góc phụ nhau: "
                    "$A = \\sin 15^\\circ - \\cos 64^\\circ + \\sin 26^\\circ - \\cos 75^\\circ + 5$. "
                    "[[nguon:Đề giữa kì I THCS Hoàng Hoa Thám (Hà Nội) 2025--2026, Bài III.1]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Vì $15^\\circ + 75^\\circ = 90^\\circ$ và $26^\\circ + 64^\\circ = 90^\\circ$ nên "
                    "$\\sin 15^\\circ = [[fill:\\cos 75^\\circ]]$ và $\\sin 26^\\circ = [[fill:\\cos 64^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}Ta có: $A = (\\sin 15^\\circ - \\cos 75^\\circ) + (\\sin 26^\\circ - \\cos 64^\\circ) + 5$[[br]]"
                    "\\hspace*{1.4em}$A = ([[fill:\\cos 75^\\circ]] - \\cos 75^\\circ) + ([[fill:\\cos 64^\\circ]] - \\cos 64^\\circ) + 5 = [[fill:5]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy $A = [[fill:5]]$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 9.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH2",
                "statement": (
                    "[TH] Tính giá trị của biểu thức: "
                    "$N = \\dfrac{\\sin 58^\\circ}{\\cos 32^\\circ} - \\cos 60^\\circ + \\tan 37^\\circ \\cdot \\tan 53^\\circ + \\sin 30^\\circ$. "
                    "[[nguon:Đề giữa kì I THCS Phan Chu Trinh (Hà Nội) 2025--2026, Bài III.1]]"
                ),
                "solution": (
                    "Vì $58^\\circ + 32^\\circ = 90^\\circ$ và $37^\\circ + 53^\\circ = 90^\\circ$ nên "
                    "$\\sin 58^\\circ = \\cos 32^\\circ$ và $\\tan 53^\\circ = \\cot 37^\\circ$.[[br]]"
                    "Ta có: $N = \\dfrac{\\cos 32^\\circ}{\\cos 32^\\circ} - \\dfrac{1}{2} + \\tan 37^\\circ \\cdot \\cot 37^\\circ + \\dfrac{1}{2}$[[br]]"
                    "$\\Rightarrow N = 1 - \\dfrac{1}{2} + 1 + \\dfrac{1}{2} = 2$.[[br]]"
                    "Vậy $N = 2$."
                ),
            },
            # ── Ví dụ 3 -> Bài 10 (VD1) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 3",
                "text": (
                    "\\textbf{Ví dụ 3.} Áp dụng tính chất hai góc phụ nhau và hệ thức $\\sin^2\\alpha + \\cos^2\\alpha = 1$, "
                    "hãy tìm tổng $D = \\cos^2 15^\\circ + \\cos^2 35^\\circ + \\cos^2 55^\\circ + \\cos^2 75^\\circ$. "
                    "[[nguon:Đề giữa kì I THCS Lê Quý Đôn (Hà Nội) 2024--2025, Đề số 02, Bài IV.1]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Vì $15^\\circ + 75^\\circ = 90^\\circ$ và $35^\\circ + 55^\\circ = 90^\\circ$ nên "
                    "$\\cos 75^\\circ = [[fill:\\sin 15^\\circ]]$ và $\\cos 55^\\circ = [[fill:\\sin 35^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}Ta có: $D = (\\cos^2 15^\\circ + \\cos^2 75^\\circ) + (\\cos^2 35^\\circ + \\cos^2 55^\\circ)$[[br]]"
                    "\\hspace*{1.4em}$D = (\\cos^2 15^\\circ + [[fill:\\sin^2 15^\\circ]]) + (\\cos^2 35^\\circ + [[fill:\\sin^2 35^\\circ]]) = 1 + 1 = [[fill:2]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy $D = [[fill:2]]$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 10.",
                "tier": "onclass",
                "level": 3,
                "dang_id": "VD1",
                "statement": (
                    "[VD] Tính giá trị biểu thức sau: "
                    "$A = \\sin^2 25^\\circ + \\tan 64^\\circ + \\sin^2 65^\\circ - \\cot 26^\\circ + 2025$. "
                    "[[nguon:Đề giữa kì I THCS Phú Châu (Hà Nội) 2025--2026, Bài III.1]]"
                ),
                "solution": (
                    "Vì $25^\\circ + 65^\\circ = 90^\\circ$ và $64^\\circ + 26^\\circ = 90^\\circ$ nên "
                    "$\\sin 65^\\circ = \\cos 25^\\circ$ và $\\cot 26^\\circ = \\tan 64^\\circ$.[[br]]"
                    "Ta có: $A = (\\sin^2 25^\\circ + \\sin^2 65^\\circ) + (\\tan 64^\\circ - \\cot 26^\\circ) + 2025$[[br]]"
                    "$\\Rightarrow A = (\\sin^2 25^\\circ + \\cos^2 25^\\circ) + (\\tan 64^\\circ - \\tan 64^\\circ) + 2025$[[br]]"
                    "$\\Rightarrow A = 1 + 0 + 2025 = 2026$ (vì $\\sin^2 25^\\circ + \\cos^2 25^\\circ = 1$).[[br]]"
                    "Vậy $A = 2026$."
                ),
            },
        ],
    }

    # ── Chặng 5: Tổng kết & Bài tập về nhà (5 NB + 2 TH + 1 VD) ─────────────
    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "teacher_note": (
            "Nhắc HS thuộc 4 định nghĩa tỉ số lượng giác, bảng góc đặc biệt $30^\\circ, 45^\\circ, 60^\\circ$ "
            "và hệ thức hai góc phụ nhau trước khi sang Bài 12. Phần BTVN in tách thành Phiếu BTVN riêng (8 bài: 5 NB, 2 TH, 1 VD)."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "note",
                "title": "Ghi nhớ cuối buổi",
                "text": (
                    "$\\bullet$ \\textbf{Xác định đúng cạnh} (huyền, đối, kề) ứng với góc nhọn đang xét trước khi viết $\\sin, \\cos, \\tan, \\cot$.[[br]]"
                    "$\\bullet$ \\textbf{Hai góc phụ nhau:} $\\sin$ góc này bằng $\\cos$ góc kia; $\\tan$ góc này bằng $\\cot$ góc kia.[[br]]"
                    "$\\bullet$ \\textbf{Hệ thức cơ bản:} $\\sin^2\\alpha + \\cos^2\\alpha = 1$, $\\tan\\alpha \\cdot \\cot\\alpha = 1$."
                ),
            },
            # ── BTVN: NB (Bài 11 – Bài 15) ──
            {
                "type": "problem",
                "label": "Bài 11.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB8",
                "statement": (
                    "[NB] Cho $\\alpha$ là góc nhọn bất kì. Chọn khẳng định đúng. "
                    "[[nguon:Sách HD thi vào 10 (Chủ đề 6), mục II.A, Câu 5]]"
                ),
                "options": [
                    "$\\sin\\alpha - \\cos\\alpha = 1$.",
                    "$\\sin\\alpha + \\cos\\alpha = 1$.",
                    "$\\sin^2\\alpha + \\cos^2\\alpha = 1$.",
                    "$\\sin^2\\alpha - \\cos^2\\alpha = 1$.",
                ],
                "answer": "C. $\\sin^2\\alpha + \\cos^2\\alpha = 1$.",
                "solution": (
                    "Với mọi góc nhọn $\\alpha$, ta luôn có $\\sin^2\\alpha + \\cos^2\\alpha = 1$.[[br]]"
                    "Vậy chọn đáp án \\textbf{C}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 12.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB9",
                "statement": (
                    "[NB] Mỗi tỉ số lượng giác sau đây bằng tỉ số lượng giác nào của góc $63^\\circ$? Vì sao? "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1 Bài tập 4]][[br]]"
                    + two_col([
                        ("a) $\\sin 27^\\circ$;", "b) $\\cos 27^\\circ$;"),
                        ("c) $\\tan 27^\\circ$;", "d) $\\cot 27^\\circ$."),
                    ])
                ),
                "solution": (
                    "Vì $27^\\circ + 63^\\circ = 90^\\circ$ (hai góc phụ nhau) nên:[[br]]"
                    "a) $\\sin 27^\\circ = \\cos 63^\\circ$; $\\quad$ b) $\\cos 27^\\circ = \\sin 63^\\circ$;[[br]]"
                    "c) $\\tan 27^\\circ = \\cot 63^\\circ$; $\\quad$ d) $\\cot 27^\\circ = \\tan 63^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 13.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB10",
                "statement": (
                    "[NB] Viết các tỉ số lượng giác sau thành tỉ số lượng giác của các góc nhỏ hơn $45^\\circ$: "
                    "$\\sin 55^\\circ$, $\\cos 62^\\circ$, $\\tan 57^\\circ$, $\\cot 64^\\circ$. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 11, Bài 4.5a]]"
                ),
                "solution": (
                    "Áp dụng tỉ số lượng giác của hai góc phụ nhau:[[br]]"
                    "$\\sin 55^\\circ = \\cos 35^\\circ$ ; $\\cos 62^\\circ = \\sin 28^\\circ$ ; "
                    "$\\tan 57^\\circ = \\cot 33^\\circ$ ; $\\cot 64^\\circ = \\tan 26^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 14.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB11",
                "statement": (
                    "[NB] Dùng máy tính cầm tay, tính (làm tròn kết quả đến chữ số thập phân thứ ba): "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 11, Bài 4.6]][[br]]"
                    + two_col([
                        ("a) $\\sin 40^\\circ 12'$;", "b) $\\cos 52^\\circ 54'$;"),
                        ("c) $\\tan 63^\\circ 36'$;", "d) $\\cot 35^\\circ 20'$."),
                    ])
                ),
                "solution": (
                    "a) $\\sin 40^\\circ 12' \\approx 0{,}645$; $\\quad$ b) $\\cos 52^\\circ 54' \\approx 0{,}603$;[[br]]"
                    "c) $\\tan 63^\\circ 36' \\approx 2{,}014$; $\\quad$ d) $\\cot 35^\\circ 20' = \\dfrac{1}{\\tan 35^\\circ 20'} \\approx 1{,}411$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 15.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB12",
                "statement": (
                    "[NB] Tìm số đo góc nhọn $\\alpha$ (làm tròn kết quả đến hàng đơn vị của độ), biết: "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1 Ví dụ 8]][[br]]"
                    + two_col([
                        ("a) $\\cos\\alpha = 0{,}97$;", "b) $\\tan\\alpha = 0{,}68$;"),
                        ("c) $\\sin\\alpha = 0{,}45$.", ""),
                    ])
                ),
                "solution": (
                    "a) $\\cos\\alpha = 0{,}97 \\Rightarrow \\alpha \\approx 14^\\circ$.[[br]]"
                    "b) $\\tan\\alpha = 0{,}68 \\Rightarrow \\alpha \\approx 34^\\circ$.[[br]]"
                    "c) $\\sin\\alpha = 0{,}45 \\Rightarrow \\alpha \\approx 27^\\circ$."
                ),
            },
            # ── BTVN: TH (Bài 16 – Bài 17) ──
            {
                "type": "problem",
                "label": "Bài 16.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH3",
                "statement": (
                    "[TH] Cho tam giác $ABC$ vuông tại $A$, biết $AB = 8\\text{ cm}$, $BC = 17\\text{ cm}$. "
                    "Tính các tỉ số lượng giác $\\sin$, $\\cos$, $\\tan$, $\\cot$ của các góc nhọn $B$ và $C$. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 11, Bài 4.1a]]"
                ),
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$AC^2 = BC^2 - AB^2 = 17^2 - 8^2 = 225$[[br]]"
                    "$\\Rightarrow AC = 15\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\sin B = \\cos C = \\dfrac{AC}{BC} = \\dfrac{15}{17}$[[br]]"
                    "$\\cos B = \\sin C = \\dfrac{AB}{BC} = \\dfrac{8}{17}$[[br]]"
                    "$\\tan B = \\cot C = \\dfrac{AC}{AB} = \\dfrac{15}{8}$[[br]]"
                    "$\\cot B = \\tan C = \\dfrac{AB}{AC} = \\dfrac{8}{15}$[[br]]"
                    "Vậy $\\sin B = \\cos C = \\dfrac{15}{17}$, $\\cos B = \\sin C = \\dfrac{8}{17}$, "
                    "$\\tan B = \\cot C = \\dfrac{15}{8}$, $\\cot B = \\tan C = \\dfrac{8}{15}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 17.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH4",
                "statement": (
                    "[TH] Tính giá trị của biểu thức: "
                    "$A = \\dfrac{2\\cos 45^\\circ}{\\sqrt{2}} + \\sqrt{3}\\tan 30^\\circ$. "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 1, Thực hành 2a]]"
                ),
                "solution": (
                    "Ta có $\\cos 45^\\circ = \\dfrac{\\sqrt{2}}{2}$ và $\\tan 30^\\circ = \\dfrac{1}{\\sqrt{3}}$.[[br]]"
                    "$\\Rightarrow A = \\dfrac{2 \\cdot \\dfrac{\\sqrt{2}}{2}}{\\sqrt{2}} + \\sqrt{3} \\cdot \\dfrac{1}{\\sqrt{3}} = 1 + 1 = 2$.[[br]]"
                    "Vậy $A = 2$."
                ),
            },
            # ── BTVN: VD (Bài 18) ──
            {
                "type": "problem",
                "label": "Bài 18.",
                "tier": "btvn",
                "level": 3,
                "dang_id": "VD2",
                "statement": (
                    "[VD] Tính giá trị biểu thức: "
                    "$A = \\dfrac{2\\sin 60^\\circ}{\\sqrt{3}} + \\sin 52^\\circ + \\sqrt{3}\\cos 30^\\circ - \\cos 38^\\circ$. "
                    "[[nguon:Đề giữa kì I THCS Thành Công (Hà Nội) 2024--2025, Câu III.1]]"
                ),
                "solution": (
                    "Ta có $\\sin 60^\\circ = \\cos 30^\\circ = \\dfrac{\\sqrt{3}}{2}$.[[br]]"
                    "Vì $52^\\circ + 38^\\circ = 90^\\circ$ nên $\\cos 38^\\circ = \\sin 52^\\circ$.[[br]]"
                    "Khi đó: $A = \\dfrac{2 \\cdot \\dfrac{\\sqrt{3}}{2}}{\\sqrt{3}} + \\sqrt{3} \\cdot \\dfrac{\\sqrt{3}}{2} + (\\sin 52^\\circ - \\cos 38^\\circ)$[[br]]"
                    "$\\Rightarrow A = 1 + \\dfrac{3}{2} + (\\sin 52^\\circ - \\sin 52^\\circ) = 1 + \\dfrac{3}{2} + 0 = \\dfrac{5}{2}$.[[br]]"
                    "Vậy $A = \\dfrac{5}{2}$."
                ),
            },
        ],
    }

    return {
        "slug": "phieu-1-ti-so-luong-giac-goc-nhon",
        "title": "Bài 11. Tỉ số lượng giác của góc nhọn",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IV · PHIẾU 1",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-04-he-thuc-luong-tam-giac-vuong",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "ve_vao_vo": True,
        "hinh_to": True,
        "stages": [stage1, stage2, stage3, stage4, stage5],
    }


def main() -> None:
    seed = build_seed()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
