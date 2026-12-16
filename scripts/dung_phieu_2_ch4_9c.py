#!/usr/bin/env python3
"""Dựng Phiếu 2 — Chương IV Hình học 9C (Bài 12: Một số hệ thức giữa cạnh, góc
trong tam giác vuông và ứng dụng) theo thuyet-minh.json và luật 30/11 (cập nhật 12/12/2026).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = (
    ROOT
    / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong/"
    / "phieu-2-he-thuc-canh-va-goc.json"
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

# 1. Hình Kiểm tra bài cũ: tam giác ABC vuông tại A, AB = 6 cm, AC = 8 cm, BC = 10 cm
TIKZ_OPENER_KTBC = (
    r"\begin{tikzpicture}[scale=0.62]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (C) at (3.2,0);"
    r"\coordinate (B) at (0,2.4);"
    r"\fill[brand!8] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.28,0) -- (0.28,0.28) -- (0,0.28);"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, above left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\scriptsize, left] at (-0.08,1.2) {$6\text{ cm}$};"
    r"\node[font=\scriptsize, below] at (1.6,-0.08) {$8\text{ cm}$};"
    r"\node[font=\scriptsize, above right] at (1.68,1.25) {$10\text{ cm}$};"
    r"\end{tikzpicture}"
)

# 2. Hình nhắc lại kiến thức nền: công thức sin, cos, tan, cot góc nhọn
TIKZ_NEN_TSLG = (
    r"\begin{tikzpicture}[scale=0.52]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.4,0);"
    r"\coordinate (C) at (0,2.1);"
    r"\fill[brand!7] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    # atan2(2.1, 3.4) = 31.70°
    r"\draw[thick, red!75!black] (2.75,0) arc (180:148.3:0.65);"
    r"\node[font=\scriptsize, red!75!black] at (2.45,0.22) {$B$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\node[font=\scriptsize, left] at (-0.06,1.05) {$b$};"
    r"\node[font=\scriptsize, below] at (1.7,-0.08) {$c$};"
    r"\node[font=\scriptsize, above right] at (1.75,1.10) {$a$};"
    r"\end{tikzpicture}"
)

# 3. Hình lý thuyết 1: Hệ thức giữa cạnh và góc trong tam giác vuông ABC (vuông tại A)
TIKZ_LT_HE_THUC = (
    r"\begin{tikzpicture}[scale=0.78]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.8,0);"
    r"\coordinate (C) at (0,2.4);"
    r"\fill[brand!7] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    # góc B = atan2(2.4, 3.8) = 32.275°
    r"\draw[thick, red!75!black] (3.15,0) arc (180:147.725:0.65);"
    r"\node[font=\scriptsize, red!75!black] at (2.82,0.24) {$B$};"
    # góc C = 57.725°
    r"\draw[thick, blue!75!black] (0,1.82) arc (-90:-32.275:0.58);"
    r"\node[font=\scriptsize, blue!75!black] at (0.34,1.62) {$C$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\node[font=\footnotesize, left, red!75!black] at (-0.08,1.2) {$b$};"
    r"\node[font=\footnotesize, below, blue!75!black] at (1.9,-0.08) {$c$};"
    r"\node[font=\footnotesize, above right, brand!85!black] at (2.0,1.26) {$a$};"
    r"\end{tikzpicture}"
)

# 4. Hình lý thuyết 2: Mô hình hóa bài toán thực tế (1 tam giác vuông)
TIKZ_LT_MO_HINH = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.6,0);"
    r"\coordinate (C) at (3.6,2.1);"
    r"\fill[orange!8] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (3.34,0) -- (3.34,0.26) -- (3.6,0.26);"
    # atan2(2.1, 3.6) = 30.256°
    r"\draw[thick, orange!85!black] (0.68,0) arc (0:30.256:0.68);"
    r"\node[font=\scriptsize, orange!85!black] at (1.02,0.24) {$\alpha$};"
    r"\node[font=\scriptsize, below] at (1.8,-0.08) {khoảng cách ngang};"
    r"\node[font=\scriptsize, right] at (3.68,1.05) {độ cao $h$};"
    r"\node[font=\scriptsize, above left, brand!85!black] at (1.75,1.15) {đoạn nghiêng};"
    r"\end{tikzpicture}"
)

# 5. Hình 1 (Bài 2 - NB2): ĐÚNG Hình 14 SGK Cánh Diều 9 tập 1 tr.83
# Cạnh huyền nằm ngang dài 3 cm (tỉ lệ vẽ 4.0); góc trái 54°; đỉnh góc vuông ở trên tại (1.382, 1.902)
TIKZ_BAI2_H14 = (
    r"\begin{tikzpicture}[scale=0.78]"
    r"\coordinate (P) at (0,0);"
    r"\coordinate (Q) at (4.0,0);"
    r"\coordinate (R) at (1.382,1.902);"
    r"\draw[thick, ink] (P) -- (Q) -- (R) -- cycle;"
    # Góc vuông tại R dọc theo RP(-0.5878,-0.8090) và RQ(0.8090,-0.5878), bước 0.25
    r"\draw[thin] (1.235,1.700) -- (1.437,1.553) -- (1.584,1.755);"
    # Cung góc 54° tại P
    r"\draw[thick, brand!85!black] (0.62,0) arc (0:54:0.62);"
    r"\node[font=\scriptsize, brand!85!black] at (0.95,0.34) {$54^\circ$};"
    r"\node[font=\scriptsize, above left] at (0.62,0.98) {$x\text{ (cm)}$};"
    r"\node[font=\scriptsize, above right] at (2.75,0.98) {$y\text{ (cm)}$};"
    r"\node[font=\scriptsize, below] at (2.0,-0.08) {$3\text{ cm}$};"
    r"\end{tikzpicture}"
)

# 6. Hình 2 (Bài 4 - NB4): Robot lặn tự hành từ C trên mặt nước xuống B ở độ sâu AB = 150 m, góc 40°
# tan 40° = 0.8391 -> AC = 2.50, AB = 2.10
TIKZ_BAI4_ROBOT = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,2.10);"
    r"\coordinate (C) at (2.50,2.10);"
    r"\coordinate (B) at (0,0);"
    r"\fill[cyan!7] (-0.35,0) rectangle (2.95,2.10);"
    r"\draw[thick, cyan!65!black] (-0.35,2.10) -- (2.95,2.10);"
    r"\draw[thick, ink] (A) -- (B) -- (C);"
    r"\draw[thin] (0.24,2.10) -- (0.24,1.86) -- (0,1.86);"
    # Cung góc 40° tại C (180° đến 220°)
    r"\draw[thick, brand!85!black] (1.88,2.10) arc (180:220:0.62);"
    r"\node[font=\scriptsize, brand!85!black] at (1.56,1.80) {$40^\circ$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, above] at (C) {$C$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\scriptsize, left] at (-0.06,1.05) {$150\text{ m}$};"
    r"\node[font=\scriptsize, above] at (1.25,2.16) {mặt nước};"
    r"\end{tikzpicture}"
)

# 7. Hình 3 (Bài 5 - NB5): ĐÚNG Hình 4.27 SGK KNTT tr.80 — chiều rộng d dòng sông, bờ 50 m, góc 40°
TIKZ_BAI5_H427 = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\fill[cyan!10] (-0.3,0) rectangle (3.1,2.10);"
    r"\draw[thick, teal!75!black] (-0.3,0) -- (3.1,0);"
    r"\draw[thick, teal!75!black] (-0.3,2.10) -- (3.1,2.10);"
    r"\draw[thick, ink] (0,0) -- (2.50,2.10);"
    r"\draw[thick, dashed, brand!85!black] (2.50,0) -- (2.50,2.10);"
    r"\draw[thin] (2.26,0) -- (2.26,0.24) -- (2.50,0.24);"
    # Góc 40° tại (0,0) và (2.50,2.10)
    r"\draw[thick, red!75!black] (0.62,0) arc (0:40:0.62);"
    r"\node[font=\scriptsize, red!75!black] at (0.98,0.25) {$40^\circ$};"
    r"\draw[thick, red!75!black] (1.88,2.10) arc (180:220:0.62);"
    r"\node[font=\scriptsize, red!75!black] at (1.52,1.84) {$40^\circ$};"
    r"\node[font=\scriptsize, below] at (1.25,-0.08) {$50\text{ m}$};"
    r"\node[font=\footnotesize, right, brand!85!black] at (2.56,1.05) {$d$};"
    r"\end{tikzpicture}"
)

# 8. Hình 4 (Ví dụ 1): Tam giác ABC vuông tại A, AB = 3, góc B = 42°
# tan 42° = 0.9004 -> AB = 3.0, AC = 2.7
TIKZ_VD1_H420 = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.0,0);"
    r"\coordinate (C) at (0,2.7);"
    r"\draw[thick, ink] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.28,0) -- (0.28,0.28) -- (0,0.28);"
    r"\draw[thick, brand!85!black] (2.35,0) arc (180:138:0.65);"
    r"\node[font=\scriptsize, brand!85!black] at (2.00,0.30) {$42^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\node[font=\scriptsize, below] at (1.5,-0.08) {$3$};"
    r"\end{tikzpicture}"
)

# 9. Hình 5 (Ví dụ 2): Thang dài 3 m tựa tường tạo góc 65° với mặt đất
# tan 65° = 2.1445 -> AC = 1.35, AB = 2.90
TIKZ_VD2_THANG = (
    r"\begin{tikzpicture}[scale=0.62]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (C) at (1.35,0);"
    r"\coordinate (B) at (0,2.90);"
    r"\draw[very thick, gray!70!black] (0,-0.1) -- (0,3.20);"
    r"\draw[thick, gray!70!black] (-0.25,0) -- (2.15,0);"
    r"\draw[very thick, orange!80!black] (C) -- (B);"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    r"\draw[thick, brand!85!black] (0.88,0) arc (180:115:0.47);"
    r"\node[font=\scriptsize, brand!85!black] at (0.56,0.28) {$65^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, left] at (-0.06,2.90) {$B$};"
    r"\node[font=\footnotesize, below] at (C) {$C$};"
    r"\node[font=\scriptsize, above right, orange!80!black] at (0.76,1.50) {$3\text{ m}$};"
    r"\node[font=\scriptsize, below] at (0.68,-0.12) {$?$};"
    r"\end{tikzpicture}"
)

# 10. Hình 6 (Bài 7 - TH2): Đường dốc AB nghiêng 6°, đỉnh B cao BH = 34 m
TIKZ_BAI7_DOC = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (H) at (3.8,0);"
    r"\coordinate (B) at (3.8,1.25);"
    r"\fill[brand!7] (A) -- (H) -- (B) -- cycle;"
    r"\draw[thick, ink] (A) -- (H) -- (B) -- cycle;"
    r"\draw[thin] (3.56,0) -- (3.56,0.24) -- (3.8,0.24);"
    # atan2(1.25, 3.8) = 18.21°
    r"\draw[thick, brand!85!black] (0.82,0) arc (0:18.21:0.82);"
    r"\node[font=\scriptsize, brand!85!black] at (1.22,0.19) {$6^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (H) {$H$};"
    r"\node[font=\footnotesize, above right] at (B) {$B$};"
    r"\node[font=\scriptsize, right] at (3.86,0.62) {$34\text{ m}$};"
    r"\end{tikzpicture}"
)

# 11. Hình 7 (Ví dụ 3): Thang cứu hộ tòa nhà AC -> DE
# BC = 1.67, AB = 2.90 (tan 60° = 1.732), AC = 3.35; AD = 0.76 -> BD = 2.14, BE = sqrt(3.35^2 - 2.14^2) = 2.58
TIKZ_VD3_CUU_HO = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (A) at (0,2.90);"
    r"\coordinate (D) at (0,2.14);"
    r"\coordinate (C) at (1.67,0);"
    r"\coordinate (E) at (2.58,0);"
    r"\draw[very thick, gray!75!black] (0,-0.08) -- (0,3.20);"
    r"\draw[thick, gray!75!black] (-0.25,0) -- (3.05,0);"
    r"\draw[very thick, brand!85!black] (A) -- (C);"
    r"\draw[very thick, dashed, orange!80!black] (D) -- (E);"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    # Góc 60° tại C
    r"\draw[thick, brand!85!black] (1.15,0) arc (180:120:0.52);"
    r"\node[font=\scriptsize, brand!85!black] at (0.94,0.34) {$60^\circ$};"
    # Góc BED tại E: atan2(2.14, 2.58) = 39.67°
    r"\draw[thick, orange!80!black] (2.06,0) arc (180:140.33:0.52);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (A) {$A$};"
    r"\node[font=\footnotesize, below left] at (0,2.16) {$D$};"
    r"\node[font=\footnotesize, below] at (C) {$C$};"
    r"\node[font=\footnotesize, below] at (E) {$E$};"
    r"\node[font=\scriptsize, left] at (-0.12,2.54) {$2{,}5\text{ m}$};"
    r"\node[font=\scriptsize, below] at (0.84,-0.14) {$5{,}5\text{ m}$};"
    r"\end{tikzpicture}"
)

# 12. Hình 8 (Bài 8 - VD1): Tàu ngầm lặn xuống tạo góc 21° với mặt nước biển, độ sâu 200 m
# tan 21° = 0.3839 -> AB = 3.60, BH = 1.38
TIKZ_BAI8_TAU_NGAM = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,1.50);"
    r"\coordinate (B) at (3.60,1.50);"
    r"\coordinate (H) at (3.60,0.12);"
    r"\fill[cyan!8] (-0.3,0) rectangle (3.95,1.50);"
    r"\draw[thick, cyan!65!black] (-0.3,1.50) -- (3.95,1.50);"
    r"\draw[thick, ink] (A) -- (H);"
    r"\draw[thick, dashed, ink] (B) -- (H);"
    r"\draw[thin] (3.36,1.50) -- (3.36,1.26) -- (3.60,1.26);"
    # Góc 21° tại A (0° xuống -21°)
    r"\draw[thick, brand!85!black] (0.85,1.50) arc (0:-21:0.85);"
    r"\node[font=\scriptsize, brand!85!black] at (1.28,1.26) {$21^\circ$};"
    r"\node[font=\footnotesize, above left] at (A) {$A$};"
    r"\node[font=\footnotesize, above right] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (H) {$H$};"
    r"\node[font=\scriptsize, right] at (3.66,0.81) {$200\text{ m}$};"
    r"\node[font=\scriptsize, above] at (1.8,1.56) {mặt biển};"
    r"\end{tikzpicture}"
)

# 13. Hình 9 (Bài 9 - BTVN NB6): ĐÚNG Hình 12b SGK Cánh Diều tr.82 — ABC vuông tại A, B = 25°, BC = 20 m
# tan 25° = 0.4663 -> BA = 3.60, AC = 1.68
TIKZ_BAI9_H12B = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (A) at (3.60,0);"
    r"\coordinate (C) at (3.60,1.68);"
    r"\draw[thick, ink] (B) -- (A) -- (C) -- cycle;"
    r"\draw[thin] (3.36,0) -- (3.36,0.24) -- (3.60,0.24);"
    r"\draw[thick, brand!85!black] (0.76,0) arc (0:25:0.76);"
    r"\node[font=\scriptsize, brand!85!black] at (1.16,0.22) {$25^\circ$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (A) {$A$};"
    r"\node[font=\footnotesize, above right] at (C) {$C$};"
    r"\node[font=\scriptsize, above left] at (1.78,0.92) {$20\text{ m}$};"
    r"\end{tikzpicture}"
)

# 14. Hình 10 (Bài 11 - BTVN NB8): Đoạn dốc xe lăn dài 4 m, cao 0,4 m, góc alpha
TIKZ_BAI11_XE_LAN = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (H) at (3.8,0);"
    r"\coordinate (B) at (3.8,1.05);"
    r"\fill[brand!7] (A) -- (H) -- (B) -- cycle;"
    r"\draw[thick, ink] (A) -- (H) -- (B) -- cycle;"
    r"\draw[thin] (3.56,0) -- (3.56,0.24) -- (3.8,0.24);"
    # atan2(1.05, 3.8) = 15.45°
    r"\draw[thick, brand!85!black] (0.85,0) arc (0:15.45:0.85);"
    r"\node[font=\scriptsize, brand!85!black] at (1.22,0.16) {$\alpha$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (H) {$H$};"
    r"\node[font=\footnotesize, above right] at (B) {$B$};"
    r"\node[font=\scriptsize, above left] at (1.92,0.60) {$4\text{ m}$};"
    r"\node[font=\scriptsize, right] at (3.86,0.52) {$0{,}4\text{ m}$};"
    r"\end{tikzpicture}"
)

# 15. Hình 11 (Bài 12 - BTVN NB9): Tia nắng mặt trời tạo góc alpha = ABH, AH = 2 m, BH = 5 m
# tan alpha = 2/5 = 0.4 -> BH = 3.50, AH = 1.40
TIKZ_BAI12_TIA_NANG = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (H) at (0,0);"
    r"\coordinate (B) at (3.50,0);"
    r"\coordinate (A) at (0,1.40);"
    r"\draw[thick, ink] (H) -- (B) -- (A) -- cycle;"
    r"\draw[thin] (0.24,0) -- (0.24,0.24) -- (0,0.24);"
    # atan2(1.40, 3.50) = 21.80°
    r"\draw[thick, orange!85!black] (2.78,0) arc (180:158.2:0.72);"
    r"\node[font=\scriptsize, orange!85!black] at (2.46,0.19) {$\alpha$};"
    r"\node[font=\footnotesize, below left] at (H) {$H$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (A) {$A$};"
    r"\node[font=\scriptsize, left] at (-0.06,0.70) {$2\text{ m}$};"
    r"\node[font=\scriptsize, below] at (1.75,-0.08) {$5\text{ m}$};"
    r"\end{tikzpicture}"
)

# 16. Hình 12 (Bài 15 - BTVN VD2): Máy bay cất cánh tạo góc 28° với mặt đất, độ cao hành trình 10 600 m
# tan 28° = 0.5317 -> AH = 3.50, BH = 1.86
TIKZ_BAI15_MAY_BAY = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (H) at (3.50,0);"
    r"\coordinate (B) at (3.50,1.86);"
    r"\fill[brand!6] (A) -- (H) -- (B) -- cycle;"
    r"\draw[thick, ink] (A) -- (H) -- (B) -- cycle;"
    r"\draw[thin] (3.26,0) -- (3.26,0.24) -- (3.50,0.24);"
    r"\draw[thick, brand!85!black] (0.76,0) arc (0:28:0.76);"
    r"\node[font=\scriptsize, brand!85!black] at (1.16,0.25) {$28^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (H) {$H$};"
    r"\node[font=\footnotesize, above right] at (B) {$B$};"
    r"\node[font=\scriptsize, right] at (3.56,0.93) {$10\,600\text{ m}$};"
    r"\end{tikzpicture}"
)


def build_seed() -> dict:
    # ── Chặng 1: Khám phá ────────────────────────────────────────────────────
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": (
            "Khoảng 5 phút kiểm tra bài cũ: gọi 2 học sinh nhắc nhanh định nghĩa $\\sin, \\cos, \\tan, \\cot$ "
            "trên $\\triangle ABC$ vuông tại $A$ ($AB = 6\\text{ cm}, AC = 8\\text{ cm}, BC = 10\\text{ cm}$) và "
            "giá trị lượng giác các góc đặc biệt $30^\\circ, 45^\\circ, 60^\\circ$. Từ đẳng thức $\\sin B = \\dfrac{AC}{BC}$, "
            "hỏi học sinh rút ra $AC$ theo $BC$ và $\\sin B$ để dẫn vào bài mới."
        ),
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    "Cho $\\triangle ABC$ vuông tại $A$ có $AB = 6\\text{ cm}$, $AC = 8\\text{ cm}$, $BC = 10\\text{ cm}$ (hình bên).[[br]]"
                    "1) Viết tỉ số $\\sin B$, $\\cos B$, $\\tan B$ của tam giác vuông $ABC$.[[br]]"
                    "2) Từ $\\sin B = \\dfrac{AC}{BC}$ và $\\tan B = \\dfrac{AC}{AB}$, hãy biểu diễn cạnh $AC$ theo cạnh huyền $BC$ và theo cạnh góc vuông $AB$."
                ),
                "tikz": TIKZ_OPENER_KTBC,
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại kiến thức bài trước (Bài 11):} Xét $\\triangle ABC$ vuông tại $A$ ($BC = a, AC = b, AB = c$):[[br]]"
                    "$\\bullet$ $\\sin B = \\dfrac{b}{a}$ ; $\\cos B = \\dfrac{c}{a}$ ; $\\tan B = \\dfrac{b}{c}$ ; $\\cot B = \\dfrac{c}{b}$.[[br]]"
                    "$\\bullet$ Hai góc nhọn $B, C$ phụ nhau ($\\widehat{B} + \\widehat{C} = 90^\\circ$) nên $\\sin B = \\cos C$, $\\tan B = \\cot C$."
                ),
                "figure": {
                    "tikz": TIKZ_NEN_TSLG,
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
            "Giảng khoảng 15 phút. Nhấn mạnh quy tắc chọn đúng công thức: biết cạnh huyền dùng $\\sin$/$\\cos$, "
            "biết hai cạnh góc vuông dùng $\\tan$/$\\cot$. Lưu ý khi giải tam giác vuông và bài toán thực tế: "
            "giữ nguyên biểu thức chính xác ở bước trung gian, chỉ làm tròn một lần ở bước cuối."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Hệ thức giữa cạnh và góc trong tam giác vuông",
                "text": (
                    "Trong $\\triangle ABC$ vuông tại $A$ ($BC = a, AC = b, AB = c$):[[br]]"
                    "$\\bullet$ \\textbf{Định lí 1:} Cạnh góc vuông $=$ cạnh huyền $\\cdot \\sin$ góc đối $=$ cạnh huyền $\\cdot \\cos$ góc kề:[[br]]"
                    "$\\quad b = a\\sin B = a\\cos C$ ; $\\quad c = a\\sin C = a\\cos B$.[[br]]"
                    "$\\bullet$ \\textbf{Định lí 2:} Cạnh góc vuông $=$ cạnh góc vuông kia $\\cdot \\tan$ góc đối $=$ cạnh góc vuông kia $\\cdot \\cot$ góc kề:[[br]]"
                    "$\\quad b = c\\tan B = c\\cot C$ ; $\\quad c = b\\tan C = b\\cot B$."
                ),
                "figure": {
                    "tikz": TIKZ_LT_HE_THUC,
                    "caption": "Hệ thức cạnh và góc trong $\\triangle ABC$",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Giải tam giác vuông và ứng dụng thực tế",
                "text": (
                    "$\\bullet$ \\textbf{Giải tam giác vuông:} tìm các cạnh và góc còn lại khi biết 2 yếu tố (ít nhất 1 cạnh).[[br]]"
                    "$\\bullet$ \\textbf{Bài toán thực tế:} mô hình hoá bằng tam giác vuông $\\to$ xét tam giác vuông, viết hệ thức $\\to$ tính, làm tròn và kết luận ``Vậy \\dots'' kèm đơn vị."
                ),
                "figure": {
                    "tikz": TIKZ_LT_MO_HINH,
                    "caption": "Mô hình hoá bằng tam giác vuông",
                },
            },
            {
                "type": "noted",
                "variant": "trap",
                "title": "Bẫy mất điểm cần tránh",
                "text": (
                    "$\\bullet$ Làm tròn sớm ở bước trung gian gây lệch kết quả cuối cùng.[[br]]"
                    "$\\bullet$ Quên ``Xét $\\triangle \\dots$ vuông tại $\\dots$'', quên đổi đơn vị hoặc thiếu ``Vậy \\dots''."
                ),
            },
        ],
    }

    # ── Chặng 3: Luyện tập 1 (Toàn bộ NB: Bài 1 – Bài 5) ────────────────────
    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1",
        "teacher_note": (
            "Khoảng 22 phút cho 5 bài Nhận biết (Bài 1--Bài 5, tổng 8 ý NB). "
            "Bài 1--2 luyện chọn đúng $\\sin, \\cos, \\tan$ trực tiếp; Bài 3 ôn tìm góc nhọn và cạnh còn lại; "
            "Bài 4--5 làm quen bài toán thực tế trên 1 tam giác vuông có hình vẽ sẵn (lưu ý giữ biểu thức chính xác ở Bài 4b)."
        ),
        "blocks": [
            {
                "type": "problem",
                "label": "Bài 1.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB1",
                "statement": (
                    "[NB] Cho tam giác vuông có một góc nhọn $60^\\circ$ và cạnh kề với góc $60^\\circ$ bằng $3\\text{ cm}$. "
                    "Hãy tính cạnh đối của góc này. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 11, Bài 4.2]]"
                ),
                "solution": (
                    "Trong tam giác vuông đã cho, gọi cạnh đối của góc $60^\\circ$ là $x$ ($x > 0$, đơn vị: $\\text{cm}$).[[br]]"
                    "Ta có: $x = 3 \\cdot \\tan 60^\\circ = 3\\sqrt{3}\\text{ cm}$.[[br]]"
                    "Vậy cạnh đối của góc $60^\\circ$ bằng $3\\sqrt{3}\\text{ cm}$."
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
                    "Tìm $x, y$ trong Hình 1 (làm tròn kết quả đến hàng phần trăm của centimét): "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §2, Ví dụ 1]][[br]]"
                    + two_col([
                        ("a) [NB] Tính độ dài $x$;", "b) [NB] Tính độ dài $y$."),
                    ])
                ),
                "figure": {
                    "tikz": TIKZ_BAI2_H14,
                    "caption": "Hình 1",
                    "pos": "ben",
                    "width": "0.26",
                },
                "solution": (
                    "Từ Hình 1, áp dụng hệ thức giữa cạnh và góc trong tam giác vuông, ta có:[[br]]"
                    "a) $x = 3 \\cdot \\cos 54^\\circ \\approx 1{,}76\\text{ (cm)}$.[[br]]"
                    "b) $y = 3 \\cdot \\sin 54^\\circ \\approx 2{,}43\\text{ (cm)}$.[[br]]"
                    "Vậy $x \\approx 1{,}76\\text{ cm}$ và $y \\approx 2{,}43\\text{ cm}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 3.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB3",
                "statement": (
                    "Cho tam giác $ABC$ vuông tại $A$, có $AB = 2\\text{ cm}$, $BC = 4\\text{ cm}$. "
                    "[[nguon:Đề giữa kì I THCS \\& THPT M.V. Lô-mô-nô-xốp (Hà Nội) 2024--2025, Đề 2, Bài IV.2a]][[br]]"
                    + two_col([
                        ("a) [NB] Tính số đo góc $B$;", "b) [NB] Tính độ dài cạnh $AC$."),
                    ])
                ),
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\cos B = \\dfrac{AB}{BC} = \\dfrac{2}{4} = \\dfrac{1}{2}$[[br]]"
                    "$\\Rightarrow \\widehat{B} = 60^\\circ$.[[br]]"
                    "b) Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$AC^2 = BC^2 - AB^2 = 4^2 - 2^2 = 12$[[br]]"
                    "$\\Rightarrow AC = 2\\sqrt{3}\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "Vậy $\\widehat{B} = 60^\\circ$ và $AC = 2\\sqrt{3}\\text{ cm}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 4.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB4",
                "figure_given": True,
                "statement": (
                    "Trong một buổi khảo sát đại dương, một robot lặn tự hành bắt đầu rời khỏi tàu mẹ tại điểm $C$ trên mặt nước "
                    "và di chuyển theo đường thẳng nghiêng góc $40^\\circ$ so với mặt nước (Hình 2). "
                    "Khi robot lặn đến độ sâu $AB = 150\\text{ m}$ so với mặt nước, nó dừng lại để thu thập dữ liệu tại điểm $B$. "
                    "[[nguon:Đề giữa kì I THCS Giảng Võ (Hà Nội) 2025--2026, Bài III]][[br]]"
                    "a) [NB] Tính quãng đường $CB$ mà robot đã di chuyển (kết quả làm tròn đến hàng đơn vị).[[br]]"
                    "b) [NB] Biết vận tốc trung bình của robot là $10\\text{ m/s}$. Tính thời gian để robot di chuyển hết quãng đường $CB$ (làm tròn đến giây)."
                ),
                "figure": {
                    "tikz": TIKZ_BAI4_ROBOT,
                    "caption": "Hình 2",
                    "pos": "ben",
                    "width": "0.26",
                },
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$AB = CB \\cdot \\sin C \\Rightarrow CB = \\dfrac{AB}{\\sin 40^\\circ} = \\dfrac{150}{\\sin 40^\\circ} \\approx 233\\text{ (m)}$.[[br]]"
                    "b) Thời gian để robot di chuyển hết quãng đường $CB$ là:[[br]]"
                    "$t = \\dfrac{CB}{10} = \\dfrac{150}{10\\sin 40^\\circ} \\approx 23\\text{ (giây)}$.[[br]]"
                    "Vậy quãng đường $CB \\approx 233\\text{ m}$ và thời gian di chuyển khoảng $23$ giây."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 5.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB5",
                "figure_given": True,
                "statement": (
                    "[NB] Tìm chiều rộng $d$ của dòng sông trong Hình 3 (làm tròn kết quả đến hàng đơn vị của mét). "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Luyện tập chung Chương IV, Bài 4.16]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI5_H427,
                    "caption": "Hình 3",
                    "pos": "ben",
                    "width": "0.25",
                },
                "solution": (
                    "Từ Hình 3, áp dụng hệ thức giữa cạnh và góc trong tam giác vuông, ta có:[[br]]"
                    "$d = 50 \\cdot \\tan 40^\\circ \\approx 42\\text{ (m)}$.[[br]]"
                    "Vậy chiều rộng của dòng sông khoảng $42\\text{ m}$."
                ),
            },
        ],
    }

    # ── Chặng 4: Luyện tập 2 (TH: Ví dụ 1 -> Bài 6, Ví dụ 2 -> Bài 7; VD: Ví dụ 3 -> Bài 8)
    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2",
        "teacher_note": (
            "Khoảng 43 phút cho 3 Ví dụ mẫu (GV trình bày mẫu trên bảng) và 3 bài tập tương ứng (Bài 6--Bài 8). "
            "Nhấn mạnh trình bày đủ căn cứ, giữ giá trị chính xác ở bước trung gian trong Ví dụ 3 và Bài 8, "
            "chỉ làm tròn một lần ở kết quả cuối cùng."
        ),
        "blocks": [
            # ── Ví dụ 1 -> Bài 6 (TH1) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 1",
                "text": (
                    "\\textbf{Ví dụ 1.} Cho tam giác $ABC$ vuông tại $A$ có $AB = 3$, $\\widehat{B} = 42^\\circ$ (Hình 4). "
                    "Tính góc $C$ và các cạnh $AC, BC$ (làm tròn đến chữ số thập phân thứ ba). "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 12, Ví dụ 4]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "\\hspace*{1.4em}$\\widehat{C} = 90^\\circ - \\widehat{B} = 90^\\circ - 42^\\circ = [[fill:48^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}$AC = AB \\cdot \\tan B = 3 \\cdot \\tan 42^\\circ \\approx [[fill:2{,}701]]$.[[br]]"
                    "\\hspace*{1.4em}$BC = \\dfrac{AB}{\\cos B} = \\dfrac{3}{\\cos 42^\\circ} \\approx [[fill:4{,}037]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\widehat{C} = [[fill:48^\\circ]]$, $AC \\approx [[fill:2{,}701]]$, $BC \\approx [[fill:4{,}037]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD1_H420,
                    "caption": "Hình 4",
                },
            },
            {
                "type": "problem",
                "label": "Bài 6.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH1",
                "statement": (
                    "[TH] Giải tam giác $ABC$ vuông tại $A$ biết $AB = 10\\text{ cm}$ và $\\widehat{C} = 42^\\circ$ "
                    "(kết quả độ dài làm tròn đến hàng phần mười). "
                    "[[nguon:Đề giữa kì I Ban Mai School (Hà Nội) 2024--2025, Mã đề 001, Bài 4.1]]"
                ),
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\widehat{B} = 90^\\circ - \\widehat{C} = 90^\\circ - 42^\\circ = 48^\\circ$.[[br]]"
                    "$AC = \\dfrac{AB}{\\tan C} = \\dfrac{10}{\\tan 42^\\circ} \\approx 11{,}1\\text{ (cm)}$.[[br]]"
                    "$BC = \\dfrac{AB}{\\sin C} = \\dfrac{10}{\\sin 42^\\circ} \\approx 14{,}9\\text{ (cm)}$.[[br]]"
                    "Vậy $\\widehat{B} = 48^\\circ$, $AC \\approx 11{,}1\\text{ cm}$ và $BC \\approx 14{,}9\\text{ cm}$."
                ),
            },
            # ── Ví dụ 2 -> Bài 7 (TH2) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 2",
                "text": (
                    "\\textbf{Ví dụ 2.} Một chiếc thang dài $3\\text{ m}$. Cần đặt chân thang cách chân tường một khoảng bằng bao nhiêu mét "
                    "(làm tròn đến chữ số thập phân thứ hai) để nó tạo được với mặt đất một góc ``an toàn'' $65^\\circ$ (Hình 5)? "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 12, Luyện tập 1.1]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Mô hình hoá bài toán bằng $\\triangle ABC$ vuông tại $A$ (Hình 5), với $BC = 3\\text{ m}$ là chiều dài thang và $\\widehat{C} = 65^\\circ$.[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "\\hspace*{1.4em}$AC = BC \\cdot [[fill:\\cos C]] = 3 \\cdot \\cos 65^\\circ \\approx [[fill:1{,}27]]\\text{ (m)}$.[[br]]"
                    "\\hspace*{1.4em}Vậy cần đặt chân thang cách chân tường khoảng $[[fill:1{,}27\\text{ m}]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD2_THANG,
                    "caption": "Hình 5",
                },
            },
            {
                "type": "problem",
                "label": "Bài 7.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH2",
                "statement": (
                    "[TH] Một người đi xe đạp lên một đoạn đường dốc từ $A$ đến $B$ có độ nghiêng $6^\\circ$ so với mặt đất. "
                    "Biết đỉnh dốc cao khoảng $34\\text{ m}$ so với phương nằm ngang (Hình 6). "
                    "Hỏi đoạn đường dốc đó dài bao nhiêu mét? (Kết quả làm tròn đến hàng đơn vị). "
                    "[[nguon:Đề cuối HK1 Phòng GDĐT Ba Đình (Hà Nội) 2024--2025, Bài IV.1]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI7_DOC,
                    "caption": "Hình 6",
                    "pos": "ben",
                    "width": "0.28",
                },
                "solution": (
                    "Xét $\\triangle AHB$ vuông tại $H$ (Hình 6), có $BH = 34\\text{ m}$ và $\\widehat{BAH} = 6^\\circ$.[[br]]"
                    "Ta có: $BH = AB \\cdot \\sin A \\Rightarrow AB = \\dfrac{BH}{\\sin 6^\\circ} = \\dfrac{34}{\\sin 6^\\circ} \\approx 325\\text{ (m)}$.[[br]]"
                    "Vậy đoạn đường dốc đó dài khoảng $325\\text{ m}$."
                ),
            },
            # ── Ví dụ 3 -> Bài 8 (VD1) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 3",
                "text": (
                    "\\textbf{Ví dụ 3.} Trong một buổi diễn tập cứu hộ tại tòa nhà cao tầng, đội cứu hỏa sử dụng một chiếc thang dài $AC$ để tiếp cận ban công tại vị trí $A$, "
                    "biết chân $C$ cách chân tòa nhà $B$ một khoảng $5{,}5\\text{ m}$ và thang tạo với mặt sân nằm ngang góc $60^\\circ$. "
                    "Để tiếp cận ban công tại vị trí $D$ thấp hơn $A$ một khoảng $2{,}5\\text{ m}$, đội cứu hỏa giữ nguyên chiều dài thang và dịch chuyển chân thang từ $C$ đến $E$ (Hình 7). "
                    "Tính số đo $\\widehat{BED}$ tạo bởi thang và mặt sân (kết quả làm tròn đến hàng đơn vị của độ). "
                    "[[nguon:Đề minh họa số 02 giữa kì I THCS Nghĩa Tân (Hà Nội) 2026--2027, Bài III.1b]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABC$ vuông tại $B$, ta có:[[br]]"
                    "\\hspace*{1.4em}$BC = AC \\cdot \\cos 60^\\circ \\Rightarrow AC = \\dfrac{5{,}5}{\\cos 60^\\circ} = [[fill:11]]\\text{ (m)}$.[[br]]"
                    "\\hspace*{1.4em}$AB = BC \\cdot \\tan 60^\\circ = [[fill:5{,}5\\sqrt{3}]]\\text{ (m)}$.[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow BD = AB - AD = [[fill:5{,}5\\sqrt{3}]] - 2{,}5\\text{ (m)}$.[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle BDE$ vuông tại $B$ có $DE = AC = [[fill:11]]\\text{ m}$:[[br]]"
                    "\\hspace*{1.4em}$\\sin \\widehat{BED} = \\dfrac{BD}{DE} = \\dfrac{5{,}5\\sqrt{3} - 2{,}5}{[[fill:11]]} \\Rightarrow \\widehat{BED} \\approx [[fill:40^\\circ]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\widehat{BED} \\approx [[fill:40^\\circ]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD3_CUU_HO,
                    "caption": "Hình 7",
                },
            },
            {
                "type": "problem",
                "label": "Bài 8.",
                "tier": "onclass",
                "level": 3,
                "dang_id": "VD1",
                "statement": (
                    "[VD] Trong một buổi luyện tập, một tàu ngầm ở trên mặt biển bắt đầu lặn xuống và di chuyển theo một đường thẳng tạo với mặt nước biển một góc $21^\\circ$ "
                    "với tốc độ trung bình $9\\text{ km/h}$ (Hình 8). Hỏi sau bao lâu (tính từ lúc bắt đầu lặn, làm tròn đến phút) thì tàu ở độ sâu $200\\text{ m}$ so với mặt nước biển? "
                    "[[nguon:Đề kiểm tra cuối học kì I THCS Hoàng Liệt (Hà Nội) 2025--2026, Bài 4.1b]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI8_TAU_NGAM,
                    "caption": "Hình 8",
                    "pos": "ben",
                    "width": "0.28",
                },
                "solution": (
                    "Đổi tốc độ: $9\\text{ km/h} = \\dfrac{9000}{60} = 150\\text{ m/phút}$.[[br]]"
                    "Xét $\\triangle ABH$ vuông tại $B$ (Hình 8), có $BH = 200\\text{ m}$ và $\\widehat{BAH} = 21^\\circ$.[[br]]"
                    "Quãng đường tàu ngầm đã lặn là:[[br]]"
                    "$AH = \\dfrac{BH}{\\sin 21^\\circ} = \\dfrac{200}{\\sin 21^\\circ}\\text{ (m)}$.[[br]]"
                    "Thời gian để tàu đạt độ sâu $200\\text{ m}$ là:[[br]]"
                    "$t = \\dfrac{AH}{150} = \\dfrac{200}{150 \\cdot \\sin 21^\\circ} \\approx 4\\text{ (phút)}$.[[br]]"
                    "Vậy sau khoảng $4$ phút kể từ lúc bắt đầu lặn thì tàu ở độ sâu $200\\text{ m}$ so với mặt nước biển."
                ),
            },
        ],
    }

    # ── Chặng 5: Tổng kết & Bài tập về nhà (4 bài NB / 5 ý NB + 2 TH + 1 VD) ──
    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "teacher_note": (
            "Nhắc HS thuộc 2 định lí hệ thức giữa cạnh và góc, phân biệt rõ lúc dùng $\\sin, \\cos$ với lúc dùng $\\tan, \\cot$, "
            "và luôn giữ biểu thức chính xác ở bước trung gian. Phần BTVN in tách thành Phiếu BTVN riêng (Bài 9--Bài 15)."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "note",
                "title": "Ghi nhớ cuối buổi",
                "text": (
                    "$\\bullet$ \\textbf{Theo cạnh huyền:} $b = a\\sin B = a\\cos C$ ; $c = a\\sin C = a\\cos B$.[[br]]"
                    "$\\bullet$ \\textbf{Theo cạnh góc vuông kia:} $b = c\\tan B = c\\cot C$ ; $c = b\\tan C = b\\cot B$.[[br]]"
                    "$\\bullet$ \\textbf{Đi thi:} xét tam giác vuông $\\to$ viết hệ thức $\\to$ làm tròn 1 lần ở cuối kèm đơn vị và ``Vậy \\dots''."
                ),
            },
            # ── BTVN: NB (Bài 9 – Bài 12) ──
            {
                "type": "problem",
                "label": "Bài 9.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB6",
                "figure_given": True,
                "statement": (
                    "[NB] Tính độ cao $AC$ trong Hình 9 khi $BC = 20\\text{ m}$ (làm tròn kết quả đến hàng phần mười của mét). "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §2, Luyện tập 1]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI9_H12B,
                    "caption": "Hình 9",
                    "pos": "ben",
                },
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$ (Hình 9), ta có:[[br]]"
                    "$AC = BC \\cdot \\sin B = 20 \\cdot \\sin 25^\\circ \\approx 8{,}5\\text{ (m)}$.[[br]]"
                    "Vậy độ cao $AC \\approx 8{,}5\\text{ m}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 10.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB7",
                "statement": (
                    "Cho tam giác $ABC$ vuông tại $A$, biết $AB = 6\\text{ cm}$, $BC = 10\\text{ cm}$. "
                    "[[nguon:Đề giữa kì I THCS Ngọc Lâm (Hà Nội) 2024--2025, Mã đề T901, Bài 4.2a]][[br]]"
                    + two_col([
                        ("a) [NB] Tính độ dài cạnh $AC$;", "b) [NB] Tính số đo $\\widehat{ACB}$ (làm tròn đến độ)."),
                    ])
                ),
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$AC^2 = BC^2 - AB^2 = 10^2 - 6^2 = 64$[[br]]"
                    "$\\Rightarrow AC = 8\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "b) Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\sin \\widehat{ACB} = \\dfrac{AB}{BC} = \\dfrac{6}{10} = 0{,}6 \\Rightarrow \\widehat{ACB} \\approx 37^\\circ$.[[br]]"
                    "Vậy $AC = 8\\text{ cm}$ và $\\widehat{ACB} \\approx 37^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 11.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB8",
                "figure_given": True,
                "statement": (
                    "[NB] Góc dốc $\\alpha$ được tạo bởi mặt nghiêng của dốc và phương ngang như Hình 10. "
                    "Trong các tòa chung cư, người ta thường thiết kế đoạn dốc cho người đi xe lăn với góc dốc tiêu chuẩn nhỏ hơn $6^\\circ$. "
                    "Ở một tòa chung cư có đoạn dốc vào sảnh tòa nhà dài $4\\text{ m}$, độ cao của đỉnh dốc là $0{,}4\\text{ m}$. "
                    "[[nguon:Đề giữa kì I THCS Lý Nam Đế (Hà Nội) 2024--2025, Bài IV.1]][[br]]"
                    "a) Hãy tính góc dốc $\\alpha$ (làm tròn đến hàng phần mười của độ).[[br]]"
                    "b) Hỏi góc dốc $\\alpha$ có đạt tiêu chuẩn của dốc dành cho người đi xe lăn không?"
                ),
                "figure": {
                    "tikz": TIKZ_BAI11_XE_LAN,
                    "caption": "Hình 10",
                    "pos": "ben",
                },
                "solution": (
                    "a) Xét $\\triangle AHB$ vuông tại $H$ (Hình 10), ta có:[[br]]"
                    "$\\sin\\alpha = \\dfrac{BH}{AB} = \\dfrac{0{,}4}{4} = 0{,}1 \\Rightarrow \\alpha \\approx 5{,}7^\\circ$.[[br]]"
                    "b) Vì $\\alpha \\approx 5{,}7^\\circ < 6^\\circ$ nên góc dốc đạt tiêu chuẩn của dốc dành cho người đi xe lăn.[[br]]"
                    "Vậy $\\alpha \\approx 5{,}7^\\circ$ và đoạn dốc đạt tiêu chuẩn."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 12.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB9",
                "figure_given": True,
                "statement": (
                    "[NB] Hình 11 mô tả tia nắng mặt trời tạo với phương nằm ngang trên mặt đất một góc $\\alpha = \\widehat{ABH}$ ($\\triangle ABH$ vuông tại $H$). "
                    "Sử dụng máy tính cầm tay, tính số đo góc $\\alpha$ (làm tròn kết quả đến hàng đơn vị của độ), biết $AH = 2\\text{ m}$, $BH = 5\\text{ m}$. "
                    "[[nguon:Tài liệu Tỉ số lượng giác của góc nhọn, Dạng 4 Bài 3]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI12_TIA_NANG,
                    "caption": "Hình 11",
                    "pos": "ben",
                },
                "solution": (
                    "Xét $\\triangle ABH$ vuông tại $H$ (Hình 11), ta có:[[br]]"
                    "$\\tan\\alpha = \\dfrac{AH}{BH} = \\dfrac{2}{5} = 0{,}4 \\Rightarrow \\alpha \\approx 22^\\circ$.[[br]]"
                    "Vậy $\\alpha \\approx 22^\\circ$."
                ),
            },
            # ── BTVN: TH (Bài 13 – Bài 14) ──
            {
                "type": "problem",
                "label": "Bài 13.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH3",
                "statement": (
                    "[TH] Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), biết $AB = 6\\text{ cm}$ và $\\widehat{ABC} = 53^\\circ$. "
                    "Giải tam giác vuông $ABC$ (làm tròn kết quả độ dài đến chữ số thập phân thứ hai; số đo góc làm tròn đến độ). "
                    "[[nguon:Đề giữa kì I THCS Bát Tràng (Hà Nội) 2025--2026, Đề 1, Bài 3.2a]]"
                ),
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\widehat{ACB} = 90^\\circ - \\widehat{ABC} = 90^\\circ - 53^\\circ = 37^\\circ$.[[br]]"
                    "$AC = AB \\cdot \\tan 53^\\circ = 6 \\cdot \\tan 53^\\circ \\approx 7{,}96\\text{ (cm)}$.[[br]]"
                    "$BC = \\dfrac{AB}{\\cos 53^\\circ} = \\dfrac{6}{\\cos 53^\\circ} \\approx 9{,}97\\text{ (cm)}$.[[br]]"
                    "Vậy $\\widehat{ACB} = 37^\\circ$, $AC \\approx 7{,}96\\text{ cm}$ và $BC \\approx 9{,}97\\text{ cm}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 14.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH4",
                "statement": (
                    "[TH] Một máy bay cất cánh từ vị trí $A$, đường bay lên tạo với phương nằm ngang một góc $\\alpha = 30^\\circ$. "
                    "Sau $30$ giây kể từ khi cất cánh, máy bay đạt được độ cao $2{,}8\\text{ km}$. "
                    "Tính tốc độ trung bình của máy bay (đơn vị: $\\text{km/h}$). "
                    "[[nguon:Đề học kì I THCS Chu Văn An (Hà Nội) 2024--2025, Bài IV.1]]"
                ),
                "solution": (
                    "Mô hình hoá đường bay bằng $\\triangle ABH$ vuông tại $H$, với $BH = 2{,}8\\text{ km}$ và $\\widehat{BAH} = 30^\\circ$.[[br]]"
                    "Xét $\\triangle ABH$ vuông tại $H$, quãng đường máy bay bay được là:[[br]]"
                    "$AB = \\dfrac{BH}{\\sin 30^\\circ} = \\dfrac{2{,}8}{0{,}5} = 5{,}6\\text{ (km)}$.[[br]]"
                    "Đổi thời gian: $30\\text{ giây} = \\dfrac{30}{3600} = \\dfrac{1}{120}\\text{ (giờ)}$.[[br]]"
                    "Tốc độ trung bình của máy bay là: $v = \\dfrac{5{,}6}{\\dfrac{1}{120}} = 672\\text{ (km/h)}$.[[br]]"
                    "Vậy tốc độ trung bình của máy bay là $672\\text{ km/h}$."
                ),
            },
            # ── BTVN: VD (Bài 15) ──
            {
                "type": "problem",
                "label": "Bài 15.",
                "tier": "btvn",
                "level": 3,
                "dang_id": "VD2",
                "statement": (
                    "[VD] Một chiếc máy bay cất cánh với vận tốc $320\\text{ km/h}$ và bay lên theo một đường thẳng tạo với mặt đất một góc $28^\\circ$ (Hình 12). "
                    "Khi thực hiện các chuyến bay quốc tế, để đảm bảo an toàn và tiết kiệm nhiên liệu, máy bay thường giữ độ cao hành trình là $10\\,600\\text{ m}$. "
                    "Nếu giữ nguyên tốc độ bay cất cánh thì sau khi cất cánh bao nhiêu phút máy bay đạt độ cao hành trình? (Kết quả làm tròn đến chữ số thập phân thứ nhất). "
                    "[[nguon:Đề giữa kì I THCS Văn Yên (Hà Nội) 2025--2026, Bài 3b]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI15_MAY_BAY,
                    "caption": "Hình 12",
                    "pos": "ben",
                    "width": "0.28",
                },
                "solution": (
                    "Đổi độ cao hành trình: $10\\,600\\text{ m} = 10{,}6\\text{ km}$.[[br]]"
                    "Xét $\\triangle ABH$ vuông tại $H$ (Hình 12), có $BH = 10{,}6\\text{ km}$ và $\\widehat{BAH} = 28^\\circ$.[[br]]"
                    "Quãng đường máy bay bay được đến khi đạt độ cao hành trình là:[[br]]"
                    "$AB = \\dfrac{BH}{\\sin 28^\\circ} = \\dfrac{10{,}6}{\\sin 28^\\circ}\\text{ (km)}$.[[br]]"
                    "Thời gian máy bay đạt độ cao hành trình là:[[br]]"
                    "$t = \\dfrac{AB}{320} = \\dfrac{10{,}6}{320 \\cdot \\sin 28^\\circ}\\text{ (giờ)} = \\dfrac{10{,}6 \\cdot 60}{320 \\cdot \\sin 28^\\circ} \\approx 4{,}2\\text{ (phút)}$.[[br]]"
                    "Vậy sau khoảng $4{,}2$ phút kể từ khi cất cánh thì máy bay đạt độ cao hành trình."
                ),
            },
        ],
    }

    return {
        "slug": "phieu-2-he-thuc-canh-va-goc",
        "title": "Bài 12. Một số hệ thức giữa cạnh và góc trong tam giác vuông",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IV · PHIẾU 2",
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
