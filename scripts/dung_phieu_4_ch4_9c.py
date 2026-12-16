#!/usr/bin/env python3
"""Dựng Phiếu 4 — Chương IV Hình học 9C (Luyện tập chung, ôn tập chương IV & kiểm tra chương 45 phút)
bám sát 100% thuyet-minh.json và luật 30/11 (cập nhật 12/12/2026).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = (
    ROOT
    / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong"
    / "phieu-4-luyen-tap-chung-chuong-iv.json"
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

# 1. Hình Kiểm tra bài cũ: Tam giác ABC vuông tại A, đường cao AH
# B(0,0), C(5,0), A(1.8, 2.4) => AB=3, AC=4, BC=5, H(1.8, 0)
TIKZ_OPENER_DUONG_CAO = (
    r"\begin{tikzpicture}[scale=0.66]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5.0,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\coordinate (H) at (1.8,0);"
    r"\fill[brand!7] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, orange!85!black] (A) -- (H);"
    # Góc vuông tại H(1.8, 0)
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    # Góc vuông tại A(1.8, 2.4): hướng AB=(-0.6,-0.8), AC=(0.8,-0.6)
    r"\draw[thin] (1.62,2.16) -- (1.86,1.98) -- (2.04,2.22);"
    r"\node[font=\footnotesize, above] at (1.8,2.48) {$A$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, below] at (1.8,-0.06) {$H$};"
    r"\end{tikzpicture}"
)

# 2. Hình Lý thuyết 1: Tổng hợp tam giác vuông ABC, góc alpha và đường cao AH
TIKZ_LT_TONG_HOP = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5.0,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\coordinate (H) at (1.8,0);"
    r"\fill[brand!6] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, dashed, orange!85!black] (A) -- (H);"
    r"\draw[thin] (1.8,0.25) -- (2.05,0.25) -- (2.05,0);"
    r"\draw[thin] (1.62,2.16) -- (1.86,1.98) -- (2.04,2.22);"
    # Cung góc B = 53.13°
    r"\draw[thick, red!75!black] (0.62,0) arc (0:53.13:0.62);"
    r"\node[font=\scriptsize, red!75!black] at (0.86,0.32) {$\alpha$};"
    r"\node[font=\footnotesize, above] at (1.8,2.48) {$A$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, below] at (1.8,-0.06) {$H$};"
    r"\end{tikzpicture}"
)

# 3. Hình Lý thuyết 2: Mô hình ghép 2 tam giác vuông chung đường cao h
TIKZ_LT_GHEP_2TGV = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (H) at (0,0);"
    r"\coordinate (A) at (0,2.2);"
    r"\coordinate (C) at (1.9,0);"
    r"\coordinate (D) at (4.4,0);"
    r"\fill[brand!7] (H) -- (A) -- (C) -- cycle;"
    r"\fill[orange!8] (A) -- (C) -- (D) -- cycle;"
    r"\draw[thick, brand!85!black] (H) -- (D) -- (A) -- cycle;"
    r"\draw[thick, orange!85!black] (A) -- (C);"
    r"\draw[thin] (0.24,0) -- (0.24,0.24) -- (0,0.24);"
    # Cung góc alpha tại C (atan2(2.2, 1.9) = 49.18°)
    r"\draw[thick, red!75!black] (1.42,0) arc (180:130.82:0.48);"
    r"\node[font=\scriptsize, red!75!black] at (1.22,0.26) {$\alpha$};"
    # Cung góc beta tại D (atan2(2.2, 4.4) = 26.57°)
    r"\draw[thick, blue!75!black] (3.65,0) arc (180:153.43:0.75);"
    r"\node[font=\scriptsize, blue!75!black] at (3.38,0.20) {$\beta$};"
    r"\node[font=\footnotesize, above left] at (A) {$A$};"
    r"\node[font=\footnotesize, below left] at (H) {$H$};"
    r"\node[font=\footnotesize, below] at (1.9,-0.06) {$C$};"
    r"\node[font=\footnotesize, below right] at (D) {$D$};"
    r"\node[font=\scriptsize, left] at (-0.06,1.1) {$h$};"
    r"\node[font=\scriptsize, below] at (3.15,-0.14) {$d$};"
    r"\end{tikzpicture}"
)

# 4. Hình 1 (Bài 2 - TH1): Lối đi xe lăn △ABC vuông tại A, AB = 0,5 m, BC = 6 m
TIKZ_BAI2_DOC_XE_LAN = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (C) at (4.6,0);"
    r"\coordinate (B) at (0,1.25);"
    r"\fill[brand!8] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, ink] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.25,0) -- (0.25,0.25) -- (0,0.25);"
    # Cung góc tại C: atan2(1.25, 4.6) = 15.20°
    r"\draw[thick, red!75!black] (3.65,0) arc (180:164.80:0.95);"
    r"\node[font=\scriptsize, red!75!black] at (3.35,0.18) {$\alpha$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, above left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\scriptsize, left] at (-0.06,0.62) {$0{,}5\text{ m}$};"
    r"\node[font=\scriptsize, above right] at (2.2,0.72) {$6\text{ m}$};"
    r"\end{tikzpicture}"
)

# 5. Hình 2 (Ví dụ 2): △ABC vuông tại A, đường cao AH, HM ⊥ AB tại M, HN ⊥ AC tại N
# B(0,0), C(5,0), A(1.8,2.4), H(1.8,0), M(0.648,0.864), N(2.952,1.536)
TIKZ_VD2_VAN_YEN = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5.0,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (M) at (0.648,0.864);"
    r"\coordinate (N) at (2.952,1.536);"
    r"\fill[brand!6] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (H);"
    r"\draw[thick, orange!85!black] (H) -- (M);"
    r"\draw[thick, orange!85!black] (H) -- (N);"
    # Góc vuông tại A, H, M, N
    r"\draw[thin] (1.62,2.16) -- (1.86,1.98) -- (2.04,2.22);"
    r"\draw[thin] (1.8,0.24) -- (2.04,0.24) -- (2.04,0);"
    r"\draw[thin] (0.780,1.040) -- (0.956,0.908) -- (0.824,0.732);"
    r"\draw[thin] (2.776,1.668) -- (2.644,1.492) -- (2.820,1.360);"
    r"\node[font=\footnotesize, above] at (1.8,2.48) {$A$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, below] at (1.8,-0.06) {$H$};"
    r"\node[font=\footnotesize, above left] at (M) {$M$};"
    r"\node[font=\footnotesize, above right] at (N) {$N$};"
    r"\end{tikzpicture}"
)

# 6. Hình 6 (Bài 11 BTVN - VD2): Ngọn núi đỉnh D, chân đường cao C, A và B thẳng hàng với C
# AB = 1000 m, ∠DAC = 32°, ∠DBC = 40°
TIKZ_BAI11_NUI = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (2.0,0);"
    r"\coordinate (C) at (4.6,0);"
    r"\coordinate (D) at (4.6,2.4);"
    r"\fill[brand!7] (B) -- (C) -- (D) -- cycle;"
    r"\draw[thick, ink] (A) -- (C) -- (D) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (D);"
    r"\draw[thin] (4.36,0) -- (4.36,0.24) -- (4.6,0.24);"
    # Cung góc DAC = 32° tại A(0,0), hướng AD: atan2(2.4, 4.6) = 27.55°
    r"\draw[thick, blue!75!black] (0.85,0) arc (0:27.55:0.85);"
    r"\node[font=\scriptsize, blue!75!black] at (1.20,0.24) {$32^\circ$};"
    # Cung góc DBC = 40° tại B(2.0,0), hướng BD: atan2(2.4, 2.6) = 42.71°
    r"\draw[thick, red!75!black] (2.62,0) arc (0:42.71:0.62);"
    r"\node[font=\scriptsize, red!75!black] at (2.96,0.30) {$40^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (2.0,-0.04) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above right] at (D) {$D$};"
    # Đường kích thước AB = 1000 m tách thoáng bên dưới
    r"\draw[<->, thin, gray!80!black] (0,-0.55) -- (2.0,-0.55);"
    r"\node[font=\scriptsize, below] at (1.0,-0.57) {$1000\text{ m}$};"
    r"\end{tikzpicture}"
)

# 7. Hình 4 (Bài 7 BTVN - NB5): Tam giác ABC vuông tại A, góc B = alpha (H.4.37 SGK)
TIKZ_BAI7_H437 = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.6,0);"
    r"\coordinate (C) at (0,2.2);"
    r"\draw[thick, ink] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.25,0) -- (0.25,0.25) -- (0,0.25);"
    # Góc alpha tại B: atan2(2.2, 3.6) = 31.43°
    r"\draw[thick, brand!85!black] (2.96,0) arc (180:148.57:0.64);"
    r"\node[font=\footnotesize, brand!85!black] at (2.66,0.22) {$\alpha$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\end{tikzpicture}"
)

# 8. Hình 5 (Bài 8 BTVN - NB6): Tam giác ABC vuông tại A, đường cao AH, góc B = alpha (Hình 40)
TIKZ_BAI8_H40 = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (4.6,0);"
    r"\coordinate (A) at (1.656,2.208);"
    r"\coordinate (H) at (1.656,0);"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (H);"
    r"\draw[thin] (1.656,0.24) -- (1.896,0.24) -- (1.896,0);"
    r"\draw[thin] (1.494,1.992) -- (1.710,1.830) -- (1.872,2.046);"
    # Góc alpha tại B(0,0): atan2(2.208, 1.656) = 53.13°
    r"\draw[thick, red!75!black] (0.58,0) arc (0:53.13:0.58);"
    r"\node[font=\footnotesize, red!75!black] at (0.82,0.30) {$\alpha$};"
    r"\node[font=\footnotesize, above] at (1.656,2.28) {$A$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, below] at (1.656,-0.06) {$H$};"
    r"\end{tikzpicture}"
)

# 9. Hình 6 (Bài 10 BTVN - TH3): Hải đăng AB = 75 m, thuyền tại C và D, góc hạ 30° và 45°
# A(0,0), B(0,2.6), D(2.6,0) (góc 45°), C(4.50,0) (góc 30°), tia ngang Bx: (0,2.6) -- (4.7,2.6)
TIKZ_BAI10_HAI_DANG = (
    r"\begin{tikzpicture}[scale=0.62]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (0,2.6);"
    r"\coordinate (D) at (2.6,0);"
    r"\coordinate (C) at (4.50,0);"
    r"\coordinate (X) at (4.7,2.6);"
    r"\fill[brand!7] (A) -- (B) -- (D) -- cycle;"
    r"\draw[thick, ink] (A) -- (C) -- (B) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (D);"
    r"\draw[dashed, thick, gray!80!black] (B) -- (X);"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    # Góc hạ 30° giữa BX và BC tại B(0,2.6)
    r"\draw[thick, blue!75!black] (1.00,2.6) arc (0:-30:1.00);"
    r"\node[font=\scriptsize, blue!75!black] at (1.42,2.34) {$30^\circ$};"
    # Góc hạ 45° giữa BX và BD tại B(0,2.6)
    r"\draw[thick, red!75!black] (1.85,2.6) arc (0:-45:1.85);"
    r"\node[font=\scriptsize, red!75!black] at (1.81,1.21) {$45^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, above left] at (B) {$B$};"
    r"\node[font=\footnotesize, below] at (2.6,-0.06) {$D$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, right] at (X) {$x$};"
    r"\node[font=\scriptsize, left] at (-0.06,1.3) {$75\text{ m}$};"
    r"\end{tikzpicture}"
)


def build_seed() -> dict:
    # ── Chặng 1: Khám phá ────────────────────────────────────────────────────
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": (
            "Kiểm tra bài cũ 3--5 phút: HS nhìn hình tam giác vuông có đường cao $AH$, trả lời miệng nhanh "
            "hai cặp tam giác vuông đồng dạng và nhắc lại yêu cầu chứng minh hệ thức đường cao trước khi dùng. "
            "Sau đó chuyển ngay sang ôn tập chương IV (45 phút) và kiểm tra chương (45 phút)."
        ),
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    "Quan sát hình bên ($\\triangle ABC$ vuông tại $A$, đường cao $AH$) và trả lời nhanh:[[br]]"
                    "1) Chỉ ra hai cặp tam giác vuông đồng dạng trong hình để chứng minh $AB^2 = BH \\cdot BC$ và $AH^2 = BH \\cdot HC$.[[br]]"
                    "2) Trong bài làm đi thi, có được dùng thẳng hệ thức $AH^2 = BH \\cdot HC$ mà không chứng minh không?"
                ),
                "tikz": TIKZ_OPENER_DUONG_CAO,
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại trọng tâm Chương IV:}[[br]]"
                    "$\\bullet$ Tỉ số lượng giác của góc nhọn $\\alpha$ trong tam giác vuông: "
                    "$\\sin\\alpha = \\dfrac{\\text{đối}}{\\text{huyền}}$, "
                    "$\\cos\\alpha = \\dfrac{\\text{kề}}{\\text{huyền}}$, "
                    "$\\tan\\alpha = \\dfrac{\\text{đối}}{\\text{kề}}$, "
                    "$\\cot\\alpha = \\dfrac{\\text{kề}}{\\text{đối}}$.[[br]]"
                    "$\\bullet$ Hai góc nhọn phụ nhau ($\\alpha + \\beta = 90^\\circ$): "
                    "$\\sin\\alpha = \\cos\\beta$, $\\tan\\alpha = \\cot\\beta$; "
                    "hệ thức cơ bản $\\sin^2\\alpha + \\cos^2\\alpha = 1$, $\\tan\\alpha \\cdot \\cot\\alpha = 1$.[[br]]"
                    "$\\bullet$ \\textbf{Góc đặc biệt:} "
                    "$\\sin 30^\\circ = \\cos 60^\\circ = \\dfrac{1}{2}$; "
                    "$\\sin 45^\\circ = \\cos 45^\\circ = \\dfrac{\\sqrt{2}}{2}$; "
                    "$\\sin 60^\\circ = \\cos 30^\\circ = \\dfrac{\\sqrt{3}}{2}$; "
                    "$\\tan 30^\\circ = \\cot 60^\\circ = \\dfrac{1}{\\sqrt{3}}$; "
                    "$\\tan 45^\\circ = \\cot 45^\\circ = 1$; "
                    "$\\tan 60^\\circ = \\cot 30^\\circ = \\sqrt{3}$."
                ),
            },
        ],
    }

    # ── Chặng 2: Kiến thức cần nhớ ───────────────────────────────────────────
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": (
            "Hệ thống nhanh khoảng 8--10 phút toàn bộ mạch kiến thức Chương IV và cách giải bài toán thực tế "
            "ghép 2 tam giác vuông chung đường cao trước khi cho HS luyện tập và làm bài kiểm tra 45 phút."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Hệ thức cạnh -- góc và hệ thức đường cao",
                "text": (
                    "Xét $\\triangle ABC$ vuông tại $A$, đường cao $AH$:[[br]]"
                    "$\\bullet$ \\textbf{Hệ thức cạnh -- góc:} "
                    "$AC = BC \\cdot \\sin B = BC \\cdot \\cos C$; "
                    "$AB = BC \\cdot \\cos B = BC \\cdot \\sin C$; "
                    "$AC = AB \\cdot \\tan B = AB \\cdot \\cot C$.[[br]]"
                    "$\\bullet$ \\textbf{Hệ thức đường cao} (phải chứng minh qua đồng dạng trước khi dùng): "
                    "$\\triangle ABH \\backsim \\triangle CBA \\Rightarrow AB^2 = BH \\cdot BC$, $AB \\cdot AC = AH \\cdot BC$; "
                    "$\\triangle ABH \\backsim \\triangle CAH \\Rightarrow AH^2 = BH \\cdot HC$."
                ),
                "figure": {
                    "tikz": TIKZ_LT_TONG_HOP,
                    "caption": "Tam giác $ABC$ vuông tại $A$, đường cao $AH$",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Bài toán thực tế ghép hai tam giác vuông",
                "text": (
                    "Với hai tam giác vuông $\\triangle AHC$ và $\\triangle AHD$ chung đường cao $AH = h$ ($C$ nằm giữa $H$ và $D$, $CD = d$):[[br]]"
                    "$\\bullet$ Bước 1: Xét $\\triangle AHC$ vuông tại $H$ và $\\triangle AHD$ vuông tại $H$, biểu diễn $HC = h\\cot\\alpha$, $HD = h\\cot\\beta$.[[br]]"
                    "$\\bullet$ Bước 2: Dùng $CD = HD - HC = h(\\cot\\beta - \\cot\\alpha)$ để tính $CD$ (khi biết $h$) hoặc tính $h = \\dfrac{CD}{\\cot\\beta - \\cot\\alpha}$ (khi biết $CD$).[[br]]"
                    "$\\bullet$ Bước 3: Giữ nguyên biểu thức ở bước trung gian, chỉ làm tròn \\textbf{một lần} ở kết quả cuối kèm đơn vị."
                ),
                "figure": {
                    "tikz": TIKZ_LT_GHEP_2TGV,
                    "caption": "Mô hình ghép hai tam giác vuông chung đường cao $AH$",
                },
            },
            {
                "type": "noted",
                "variant": "trap",
                "title": "Bẫy mất điểm cần tránh khi làm bài kiểm tra chương",
                "text": (
                    "$\\bullet$ Dùng thẳng $AH^2 = BH \\cdot HC$, $AB^2 = BH \\cdot BC$ mà không chứng minh qua tam giác đồng dạng.[[br]]"
                    "$\\bullet$ Làm tròn số ở bước trung gian gây sai lệch kết quả cuối; thiếu câu mở ``Xét $\\triangle\\ldots$ vuông tại $\\ldots$'' hoặc thiếu ``Vậy $\\ldots$'' kèm đơn vị."
                ),
            },
        ],
    }

    # ── Chặng 3: Luyện tập 1 (Nhận biết: Ví dụ 1 -> Bài 1) ──────────────────
    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1",
        "teacher_note": (
            "Khoảng 8 phút: GV chữa nhanh Ví dụ 1 trên bảng để ôn lại tỉ số lượng giác hai góc phụ nhau, "
            "sau đó HS tự làm nhanh Bài 1 vào vở."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 1",
                "text": (
                    "\\textbf{Ví dụ 1.} Hãy viết các tỉ số lượng giác sau thành tỉ số lượng giác của góc nhỏ hơn $45^\\circ$: "
                    "$\\sin 60^\\circ$, $\\cos 75^\\circ$, $\\sin 52^\\circ 30'$, $\\tan 80^\\circ$, $\\cot 82^\\circ$. "
                    "[[nguon:SGK Toán 9 tập 1 (KNTT), Bài 11, Ví dụ 3]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Áp dụng tỉ số lượng giác của hai góc phụ nhau, ta có:[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Vì $60^\\circ + 30^\\circ = 90^\\circ$ nên $\\sin 60^\\circ = [[fill:\\cos 30^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Vì $75^\\circ + 15^\\circ = 90^\\circ$ nên $\\cos 75^\\circ = [[fill:\\sin 15^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Vì $52^\\circ 30' + 37^\\circ 30' = 90^\\circ$ nên $\\sin 52^\\circ 30' = [[fill:\\cos 37^\\circ 30']]$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Vì $80^\\circ + 10^\\circ = 90^\\circ$ nên $\\tan 80^\\circ = [[fill:\\cot 10^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Vì $82^\\circ + 8^\\circ = 90^\\circ$ nên $\\cot 82^\\circ = [[fill:\\tan 8^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy các tỉ số lượng giác viết lại lần lượt là $[[fill:\\cos 30^\\circ]]$, "
                    "$[[fill:\\sin 15^\\circ]]$, $[[fill:\\cos 37^\\circ 30']]$, $[[fill:\\cot 10^\\circ]]$ và $[[fill:\\tan 8^\\circ]]$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 1.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB1",
                "statement": (
                    "[NB] Tính: "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1 Luyện tập 2]][[br]]"
                    + two_col([
                        ("a) $\\sin 61^\\circ - \\cos 29^\\circ$;", "b) $\\cos 15^\\circ - \\sin 75^\\circ$;"),
                        ("c) $\\tan 28^\\circ - \\cot 62^\\circ$;", "d) $\\cot 47^\\circ - \\tan 43^\\circ$."),
                    ])
                ),
                "solution": (
                    "a) Vì $61^\\circ + 29^\\circ = 90^\\circ$ nên $\\sin 61^\\circ = \\cos 29^\\circ$.[[br]]"
                    "$\\Rightarrow \\sin 61^\\circ - \\cos 29^\\circ = \\cos 29^\\circ - \\cos 29^\\circ = 0$.[[br]]"
                    "b) Vì $15^\\circ + 75^\\circ = 90^\\circ$ nên $\\cos 15^\\circ = \\sin 75^\\circ$.[[br]]"
                    "$\\Rightarrow \\cos 15^\\circ - \\sin 75^\\circ = \\sin 75^\\circ - \\sin 75^\\circ = 0$.[[br]]"
                    "c) Vì $28^\\circ + 62^\\circ = 90^\\circ$ nên $\\tan 28^\\circ = \\cot 62^\\circ$.[[br]]"
                    "$\\Rightarrow \\tan 28^\\circ - \\cot 62^\\circ = \\cot 62^\\circ - \\cot 62^\\circ = 0$.[[br]]"
                    "d) Vì $47^\\circ + 43^\\circ = 90^\\circ$ nên $\\cot 47^\\circ = \\tan 43^\\circ$.[[br]]"
                    "$\\Rightarrow \\cot 47^\\circ - \\tan 43^\\circ = \\tan 43^\\circ - \\tan 43^\\circ = 0$.[[br]]"
                    "Vậy cả bốn biểu thức đều có giá trị bằng $0$."
                ),
            },
        ],
    }

    # ── Chặng 4: Luyện tập 2 (TH: Bài 2; VD: Ví dụ 2 -> Bài 3) ──────────────
    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2",
        "teacher_note": (
            "Khoảng 22 phút: HS tự làm Bài 2 (Thông hiểu, chuẩn Câu IV.1 đề CK1), GV chữa nhanh. "
            "Sang phần Vận dụng, GV trình bày Ví dụ 2 trên bảng (chứng minh đẳng thức đoạn thẳng qua tam giác đồng dạng "
            "và đẳng thức lượng giác dùng góc phụ nhau), rồi HS tự vẽ hình vào vở và làm Bài 3."
        ),
        "blocks": [
            {
                "type": "problem",
                "label": "Bài 2.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH1",
                "statement": (
                    "[TH] Bậc thềm của tòa nhà cao $0{,}5\\text{ m}$ so với mặt đất. "
                    "Để hỗ trợ người khuyết tật đi lại, người ta thiết kế lối đi dành cho xe lăn là một dốc nghiêng "
                    "với khoảng cách từ chân dốc đến đỉnh dốc là $6\\text{ m}$ (Hình 1). "
                    "Hỏi đường lên dốc tạo với phương nằm ngang một góc bao nhiêu độ? (Số đo góc làm tròn đến độ). "
                    "[[nguon:Đề cuối kì I Phòng GD\\&ĐT Cầu Giấy 2024--2025, Câu IV.1]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI2_DOC_XE_LAN,
                    "caption": "Hình 1",
                    "pos": "ben",
                },
                "solution": (
                    "Mô hình hóa bài toán bằng $\\triangle ABC$ vuông tại $A$ với $AB = 0{,}5\\text{ m}$, $BC = 6\\text{ m}$ "
                    "và góc tạo bởi đường lên dốc với phương nằm ngang là $\\widehat{ACB} = \\alpha$.[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\sin\\alpha = \\dfrac{AB}{BC} = \\dfrac{0{,}5}{6} = \\dfrac{1}{12}$[[br]]"
                    "$\\Rightarrow \\alpha \\approx 5^\\circ$.[[br]]"
                    "Vậy đường lên dốc tạo với phương nằm ngang một góc khoảng $5^\\circ$."
                ),
            },
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 2",
                "text": (
                    "\\textbf{Ví dụ 2.} Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$ ($H \\in BC$). "
                    "Gọi $M$ và $N$ lần lượt là chân các đường vuông góc kẻ từ điểm $H$ đến các đường thẳng $AB$ và $AC$ (Hình 2). "
                    "Chứng minh rằng $HN \\cdot AC = HA \\cdot HC$ và $HN = AB \\cdot \\sin^2 B$. "
                    "[[nguon:Đề giữa kì I THCS Văn Yên (Hà Nội) 2025--2026, Bài 4b]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Xét $\\triangle HNC$ và $\\triangle AHC$ có: "
                    "$\\widehat{HNC} = \\widehat{AHC} = 90^\\circ$ và $\\widehat{C}$ chung.[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\triangle HNC \\backsim \\triangle AHC$ (g.g) "
                    "$\\Rightarrow \\dfrac{HN}{HA} = [[fill:\\dfrac{HC}{AC}]] \\Rightarrow HN \\cdot AC = [[fill:HA \\cdot HC]]$.[[br]]"
                    "\\hspace*{1.4em}$\\bullet$ Trong $\\triangle ABC$ vuông tại $A$ có $\\widehat{B} + \\widehat{C} = 90^\\circ$; "
                    "trong $\\triangle AHC$ vuông tại $H$ có $\\widehat{HAN} + \\widehat{C} = 90^\\circ$ "
                    "$\\Rightarrow \\widehat{HAN} = [[fill:\\widehat{B}]]$.[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle AHN$ vuông tại $N$, ta có: "
                    "$HN = AH \\cdot \\sin\\widehat{HAN} = [[fill:AH \\cdot \\sin B]]$.[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABH$ vuông tại $H$, ta có: "
                    "$AH = [[fill:AB \\cdot \\sin B]]$.[[br]]"
                    "\\hspace*{1.4em}Thay $AH$ vào biểu thức trên, ta được: "
                    "$HN = [[fill:AB \\cdot \\sin^2 B]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy $HN \\cdot AC = [[fill:HA \\cdot HC]]$ và $HN = [[fill:AB \\cdot \\sin^2 B]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD2_VAN_YEN,
                    "caption": "Hình 2",
                },
            },
            {
                "type": "problem",
                "label": "Bài 3.",
                "tier": "onclass",
                "level": 3,
                "dang_id": "VD1",
                "draw": True,
                "statement": (
                    "[VD] Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. "
                    "Kẻ $HE$ vuông góc với $AB$ tại $E$. Chứng minh $BE = BC \\cdot \\cos^3 B$. "
                    "[[nguon:Đề giữa kì I THCS Chu Văn An (Hà Nội) 2024--2025, Bài 4.2c]]"
                ),
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có: $\\cos B = \\dfrac{AB}{BC} \\Rightarrow AB = BC \\cdot \\cos B$.[[br]]"
                    "Xét $\\triangle ABH$ vuông tại $H$, ta có: $\\cos B = \\dfrac{BH}{AB} \\Rightarrow BH = AB \\cdot \\cos B$.[[br]]"
                    "Xét $\\triangle BHE$ vuông tại $E$, ta có: $\\cos B = \\dfrac{BE}{BH} \\Rightarrow BE = BH \\cdot \\cos B$.[[br]]"
                    "Thay lần lượt $BH = AB \\cdot \\cos B$ và $AB = BC \\cdot \\cos B$ vào hệ thức trên, ta được:[[br]]"
                    "$BE = BH \\cdot \\cos B = (AB \\cdot \\cos B) \\cdot \\cos B = (BC \\cdot \\cos B) \\cdot \\cos^2 B = BC \\cdot \\cos^3 B$.[[br]]"
                    "Vậy $BE = BC \\cdot \\cos^3 B$."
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
            "Chốt nhanh 2 phút rồi phát đề kiểm tra chương IV (45 phút). "
            "Phần BTVN gồm 8 bài (5 NB, 2 TH, 1 VD) in thành Phiếu BTVN riêng; Bài 9 là bài chứng minh, "
            "HS tự vẽ hình vào vở; Bài 10--11 là bài toán thực tế ghép hai tam giác vuông."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "note",
                "title": "Ghi nhớ trước giờ kiểm tra chương IV (45 phút)",
                "text": (
                    "$\\bullet$ \\textbf{Đủ căn cứ:} luôn viết ``Xét $\\triangle\\ldots$ vuông tại $\\ldots$'' trước khi dùng Pythagore hoặc tỉ số lượng giác.[[br]]"
                    "$\\bullet$ \\textbf{Hệ thức đường cao:} chứng minh cặp tam giác vuông đồng dạng (g.g) rồi lập tỉ số, tuyệt đối không dùng thẳng công thức.[[br]]"
                    "$\\bullet$ \\textbf{Làm tròn và kết luận:} giữ biểu thức chính xác ở bước trung gian, làm tròn đúng một lần ở bước cuối kèm đơn vị và câu ``Vậy $\\ldots$''."
                ),
            },
            # ── BTVN: NB (Bài 4 – Bài 8; trắc nghiệm đứng đầu trước tự luận) ──
            {
                "type": "problem",
                "label": "Bài 4.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB2",
                "figure_given": True,
                "statement": (
                    "[NB] Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$ và $\\widehat{B} = \\alpha$ (Hình 3). "
                    "Tỉ số $\\dfrac{HA}{AC}$ bằng "
                    "[[nguon:SGK Cánh Diều 9 tập 1, Bài tập cuối chương IV, Bài 1c]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI8_H40,
                    "caption": "Hình 3",
                    "pos": "ben",
                },
                "options": [
                    "$\\sin\\alpha$.",
                    "$\\cos\\alpha$.",
                    "$\\tan\\alpha$.",
                    "$\\cot\\alpha$.",
                ],
                "answer": "B. $\\cos\\alpha$.",
                "solution": (
                    "Trong $\\triangle ABC$ vuông tại $A$ có $\\widehat{B} + \\widehat{C} = 90^\\circ$.[[br]]"
                    "Trong $\\triangle AHC$ vuông tại $H$ có $\\widehat{HAC} + \\widehat{C} = 90^\\circ$.[[br]]"
                    "$\\Rightarrow \\widehat{HAC} = \\widehat{B} = \\alpha$.[[br]]"
                    "Xét $\\triangle AHC$ vuông tại $H$, ta có: $\\dfrac{HA}{AC} = \\cos\\widehat{HAC} = \\cos\\alpha$.[[br]]"
                    "Vậy chọn đáp án \\textbf{B}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 5.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB3",
                "statement": (
                    "[NB] Cho tam giác vuông có một góc nhọn bằng $30^\\circ$ và cạnh đối với góc này bằng $5\\text{ cm}$. "
                    "Tính độ dài cạnh huyền của tam giác. "
                    "[[nguon:SGK Toán 9 tập 1 (KNTT), Bài 11, Bài 4.3]]"
                ),
                "solution": (
                    "Gọi tam giác vuông là $\\triangle ABC$ vuông tại $A$ có $\\widehat{B} = 30^\\circ$ và $AC = 5\\text{ cm}$.[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\sin B = \\dfrac{AC}{BC} \\Rightarrow BC = \\dfrac{AC}{\\sin B} = \\dfrac{5}{\\sin 30^\\circ} = \\dfrac{5}{\\dfrac{1}{2}} = 10\\text{ (cm)}$.[[br]]"
                    "Vậy độ dài cạnh huyền của tam giác bằng $10\\text{ cm}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 6.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB4",
                "statement": (
                    "[NB] Cho hình chữ nhật có chiều dài và chiều rộng lần lượt là $3$ và $\\sqrt{3}$. "
                    "Tính góc giữa đường chéo và cạnh ngắn hơn của hình chữ nhật (sử dụng bảng giá trị lượng giác các góc đặc biệt). "
                    "[[nguon:SGK Toán 9 tập 1 (KNTT), Bài 11, Bài 4.4]]"
                ),
                "solution": (
                    "Xét hình chữ nhật $ABCD$ có chiều dài $AB = 3$ và chiều rộng $BC = \\sqrt{3}$. "
                    "Góc giữa đường chéo $AC$ và cạnh ngắn hơn $BC$ là $\\widehat{ACB}$.[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $B$, ta có:[[br]]"
                    "$\\tan\\widehat{ACB} = \\dfrac{AB}{BC} = \\dfrac{3}{\\sqrt{3}} = \\sqrt{3}$[[br]]"
                    "$\\Rightarrow \\widehat{ACB} = 60^\\circ$.[[br]]"
                    "Vậy góc giữa đường chéo và cạnh ngắn hơn của hình chữ nhật bằng $60^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 7.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB5",
                "statement": (
                    "[NB] Dùng máy tính cầm tay, tìm số đo của góc nhọn $x$ (làm tròn đến phút), biết rằng: "
                    "[[nguon:SGK Toán 9 tập 1 (KNTT), Bài 11, Bài 4.7]][[br]]"
                    + two_col([
                        ("a) $\\sin x = 0{,}2368$;", "b) $\\cos x = 0{,}6224$;"),
                        ("c) $\\tan x = 1{,}236$;", "d) $\\cot x = 2{,}154$."),
                    ])
                ),
                "solution": (
                    "a) $\\sin x = 0{,}2368 \\Rightarrow x \\approx 13^\\circ 42'$.[[br]]"
                    "b) $\\cos x = 0{,}6224 \\Rightarrow x \\approx 51^\\circ 31'$.[[br]]"
                    "c) $\\tan x = 1{,}236 \\Rightarrow x \\approx 51^\\circ 2'$.[[br]]"
                    "d) $\\cot x = 2{,}154 \\Rightarrow \\tan x = \\dfrac{1}{2{,}154} \\Rightarrow x \\approx 24^\\circ 54'$.[[br]]"
                    "Vậy số đo góc $x$ lần lượt là: a) $13^\\circ 42'$; b) $51^\\circ 31'$; c) $51^\\circ 2'$; d) $24^\\circ 54'$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 8.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB6",
                "figure_given": True,
                "statement": (
                    "[NB] Cho tam giác $ABC$ vuông tại $A$, có $\\widehat{B} = \\alpha$ (Hình 4).[[br]]"
                    "a) Hãy viết các tỉ số lượng giác $\\sin\\alpha$, $\\cos\\alpha$.[[br]]"
                    "b) Sử dụng định lí Pythagore, chứng minh rằng $\\sin^2\\alpha + \\cos^2\\alpha = 1$. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 4.29]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI7_H437,
                    "caption": "Hình 4",
                    "pos": "ben",
                },
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, ta có: "
                    "$\\sin\\alpha = \\dfrac{AC}{BC}$ và $\\cos\\alpha = \\dfrac{AB}{BC}$.[[br]]"
                    "b) Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore: $AB^2 + AC^2 = BC^2$.[[br]]"
                    "Ta có $\\sin^2\\alpha + \\cos^2\\alpha = \\left(\\dfrac{AC}{BC}\\right)^2 + \\left(\\dfrac{AB}{BC}\\right)^2 "
                    "= \\dfrac{AC^2 + AB^2}{BC^2} = \\dfrac{BC^2}{BC^2} = 1$.[[br]]"
                    "Vậy $\\sin^2\\alpha + \\cos^2\\alpha = 1$."
                ),
            },
            # ── BTVN: TH (Bài 9 – Bài 10) ──
            {
                "type": "problem",
                "label": "Bài 9.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH2",
                "draw": True,
                "statement": (
                    "[TH] Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. "
                    "Chứng minh: $AB \\cdot \\cos B + AC \\cdot \\cos C = BC$. "
                    "[[nguon:Đề giữa kì I THCS Ngô Sỹ Liên (Hà Nội) 2024--2025, Bài III.1b]]"
                ),
                "solution": (
                    "Xét $\\triangle ABH$ vuông tại $H$, ta có: $\\cos B = \\dfrac{BH}{AB} \\Rightarrow AB \\cdot \\cos B = BH$.[[br]]"
                    "Xét $\\triangle ACH$ vuông tại $H$, ta có: $\\cos C = \\dfrac{CH}{AC} \\Rightarrow AC \\cdot \\cos C = CH$.[[br]]"
                    "Cộng vế theo vế hai đẳng thức trên: $AB \\cdot \\cos B + AC \\cdot \\cos C = BH + CH$.[[br]]"
                    "Vì $\\triangle ABC$ vuông tại $A$ nên $\\widehat{B}$ và $\\widehat{C}$ đều nhọn $\\Rightarrow H$ nằm giữa $B$ và $C$ $\\Rightarrow BH + CH = BC$.[[br]]"
                    "Vậy $AB \\cdot \\cos B + AC \\cdot \\cos C = BC$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 10.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH3",
                "statement": (
                    "[TH] Từ trên một ngọn hải đăng cao $75\\text{ m}$, người ta quan sát hai lần thấy một chiếc thuyền "
                    "đang hướng về phía hải đăng với góc hạ lần lượt là $30^\\circ$ và $45^\\circ$ (Hình 5). "
                    "Hỏi thuyền đi được bao nhiêu mét giữa hai lần quan sát? (Kết quả làm tròn đến hàng phần mười). "
                    "[[nguon:Ứng dụng của tỉ số lượng giác của góc nhọn, Dạng 1 -- Bài 11]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI10_HAI_DANG,
                    "caption": "Hình 5",
                    "width": "0.44",
                },
                "solution": (
                    "Gọi $AB = 75\\text{ m}$ là chiều cao ngọn hải đăng ($AB \\perp AC$ tại $A$), "
                    "$C$ và $D$ là hai vị trí của thuyền ($D$ nằm giữa $A$ và $C$), tia $Bx \\parallel AC$.[[br]]"
                    "Vì $Bx \\parallel AC$ nên theo tính chất hai góc so le trong, ta có: "
                    "$\\widehat{ACB} = \\widehat{xBC} = 30^\\circ$ và $\\widehat{ADB} = \\widehat{xBD} = 45^\\circ$.[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có: $AC = AB \\cdot \\cot 30^\\circ = 75\\sqrt{3}\\text{ (m)}$.[[br]]"
                    "Xét $\\triangle ABD$ vuông tại $A$, ta có: $AD = AB \\cdot \\cot 45^\\circ = 75\\text{ (m)}$.[[br]]"
                    "Vì $D$ nằm giữa $A$ và $C$ nên quãng đường thuyền đi được là:[[br]]"
                    "$CD = AC - AD = 75\\sqrt{3} - 75 = 75(\\sqrt{3} - 1) \\approx 54{,}9\\text{ (m)}$.[[br]]"
                    "Vậy giữa hai lần quan sát, thuyền đi được khoảng $54{,}9\\text{ m}$."
                ),
            },
            # ── BTVN: VD (Bài 11) ──
            {
                "type": "problem",
                "label": "Bài 11.",
                "tier": "btvn",
                "level": 3,
                "dang_id": "VD2",
                "statement": (
                    "[VD] Tính chiều cao của một ngọn núi (Hình 6) cho biết tại hai điểm cách nhau $1000\\text{ m}$ "
                    "trên mặt đất người ta nhìn thấy đỉnh núi với góc nâng lần lượt là $40^\\circ$ và $32^\\circ$. "
                    "(Kết quả làm tròn đến hàng đơn vị). "
                    "[[nguon:Đề giữa kì I THCS Bát Tràng (Hà Nội) 2025--2026, Đề 1, Bài 4]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI11_NUI,
                    "caption": "Hình 6",
                    "width": "0.42",
                },
                "solution": (
                    "Gọi $DC$ là chiều cao ngọn núi ($DC \\perp AC$ tại $C$), $A$ và $B$ là hai vị trí quan sát "
                    "trên mặt đất ($B$ nằm giữa $A$ và $C$), ta có $AB = 1000\\text{ m}$, $\\widehat{DAC} = 32^\\circ$, $\\widehat{DBC} = 40^\\circ$.[[br]]"
                    "Xét $\\triangle ACD$ vuông tại $C$, ta có: $AC = DC \\cdot \\cot 32^\\circ$.[[br]]"
                    "Xét $\\triangle BCD$ vuông tại $C$, ta có: $BC = DC \\cdot \\cot 40^\\circ$.[[br]]"
                    "Vì $B$ nằm giữa $A$ và $C$ nên $AC - BC = AB = 1000\\text{ m}$.[[br]]"
                    "$\\Rightarrow DC \\cdot \\cot 32^\\circ - DC \\cdot \\cot 40^\\circ = 1000$[[br]]"
                    "$\\Rightarrow DC(\\cot 32^\\circ - \\cot 40^\\circ) = 1000$[[br]]"
                    "$\\Rightarrow DC = \\dfrac{1000}{\\cot 32^\\circ - \\cot 40^\\circ} \\approx 2447\\text{ (m)}$.[[br]]"
                    "Vậy chiều cao của ngọn núi khoảng $2447\\text{ m}$."
                ),
            },
        ],
    }

    return {
        "slug": "phieu-4-luyen-tap-chung-chuong-iv",
        "title": "Luyện tập chung và Ôn tập chương IV",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IV · PHIẾU 4",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-04-he-thuc-luong-tam-giac-vuong",
        "kiem_tra_phut": 45,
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
