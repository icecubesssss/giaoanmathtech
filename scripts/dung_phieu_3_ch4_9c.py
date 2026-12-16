#!/usr/bin/env python3
"""Dựng Phiếu 3 — Chương IV Hình học 9C (Hệ thức về cạnh và đường cao trong tam giác vuông)
theo thuyet-minh.json và luật 30/11 (cập nhật 12/12/2026).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = (
    ROOT
    / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong/"
    / "phieu-3-he-thuc-duong-cao.json"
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

# 1. Hình kiểm tra bài cũ (Opener): tam giác vuông ABC vuông tại A, BC = 10, góc B = 30°
TIKZ_OPENER_KTBC = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (A) at (0,0);"
    r"\coordinate (B) at (3.8,0);"
    r"\coordinate (C) at (0,2.2);"
    r"\fill[brand!8] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (B) -- (C) -- cycle;"
    r"\draw[thin] (0.26,0) -- (0.26,0.26) -- (0,0.26);"
    r"\draw[thick, red!75!black] (3.12,0) arc (180:150:0.68);"
    r"\node[font=\scriptsize, red!75!black] at (2.75,0.22) {$30^\circ$};"
    r"\node[font=\footnotesize, below left] at (A) {$A$};"
    r"\node[font=\footnotesize, below right] at (B) {$B$};"
    r"\node[font=\footnotesize, above left] at (C) {$C$};"
    r"\node[font=\scriptsize, above right, brand!85!black] at (1.98,1.18) {$10\text{ cm}$};"
    r"\end{tikzpicture}"
)

# 2. Hình nhắc lại kiến thức nền: tam giác vuông ABC (tỉ lệ 3-4-5) có đường cao AH
# B=(0,0), C=(5,0), H=(1.8,0), A=(1.8,2.4) => AB=3, AC=4, BC=5, AH=2.4
TIKZ_NEN_DONG_DANG = (
    r"\begin{tikzpicture}[scale=0.58]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\fill[brand!7] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, orange!85!black] (A) -- (H);"
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\end{tikzpicture}"
)

# 3. Hình lý thuyết 1: Ba tam giác vuông đồng dạng (đánh dấu góc B = góc CAH, góc C = góc BAH)
TIKZ_LT_BA_TAM_GIAC = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\fill[brand!6] (B) -- (H) -- (A) -- cycle;"
    r"\fill[orange!8] (H) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, red!75!black] (A) -- (H);"
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    # Cung góc B = 53.13° và góc CAH = 53.13° (từ -90° đến -36.87°)
    r"\draw[thick, blue!75!black] (0.62,0) arc (0:53.13:0.62);"
    r"\draw[thick, blue!75!black] (1.8,1.76) arc (-90:-36.87:0.64);"
    # Cung đôi góc C = 36.87° và góc BAH = 36.87°
    r"\draw[thick, orange!85!black] (4.30,0) arc (180:143.13:0.70);"
    r"\draw[thick, orange!85!black] (1.8,1.82) arc (-90:-126.87:0.58);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\end{tikzpicture}"
)

# 4. Hình lý thuyết 2: Đường cao AH và hình chiếu BH, CH
TIKZ_LT_HE_THUC = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\fill[brand!6] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, red!75!black] (A) -- (H);"
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\node[font=\scriptsize, right, red!75!black] at (1.84,1.15) {$h$};"
    r"\node[font=\scriptsize, above left, brand!85!black] at (0.85,1.25) {$c$};"
    r"\node[font=\scriptsize, above right, brand!85!black] at (3.45,1.25) {$b$};"
    r"\node[font=\scriptsize, below, blue!75!black] at (0.9,-0.08) {$c'$};"
    r"\node[font=\scriptsize, below, blue!75!black] at (3.4,-0.08) {$b'$};"
    r"\end{tikzpicture}"
)

# 5. Hình Bài 1 (NB1): Tam giác ABC vuông tại A, đường cao AH, AB = 3 cm, AC = 2 cm
# Tỉ lệ đúng: BC = sqrt(13) ≈ 3.606; BH = 9/sqrt(13) ≈ 2.496; AH = 6/sqrt(13) ≈ 1.664
TIKZ_BAI1_ABC = (
    r"\begin{tikzpicture}[scale=0.78]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (3.606,0);"
    r"\coordinate (H) at (2.496,0);"
    r"\coordinate (A) at (2.496,1.664);"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, ink] (A) -- (H);"
    r"\draw[thin] (2.496,0.22) -- (2.276,0.22) -- (2.276,0);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\node[font=\scriptsize, above left] at (1.20,0.88) {$3\text{ cm}$};"
    r"\node[font=\scriptsize, above right] at (3.10,0.88) {$2\text{ cm}$};"
    r"\end{tikzpicture}"
)

# 6. Hình Bài 2 (NB2): ĐÚNG Hình 4.33 SGK KNTT tr.81 (tam giác MNP vuông tại M ở dưới-trái)
TIKZ_BAI2_H433 = (
    r"\begin{tikzpicture}[scale=0.74]"
    r"\coordinate (M) at (0,0);"
    r"\coordinate (P) at (3.6,0);"
    r"\coordinate (N) at (0,2.0);"
    r"\draw[thick, ink] (M) -- (P) -- (N) -- cycle;"
    r"\draw[thin] (0.24,0) -- (0.24,0.24) -- (0,0.24);"
    r"\node[font=\footnotesize, below left] at (M) {$M$};"
    r"\node[font=\footnotesize, above left] at (N) {$N$};"
    r"\node[font=\footnotesize, below right] at (P) {$P$};"
    r"\end{tikzpicture}"
)

# 7. Hình Bài 3 (NB3): ĐÚNG Hình 4.34 SGK KNTT tr.81 (tam giác ABC vuông tại A ở dưới-phải)
TIKZ_BAI3_H434 = (
    r"\begin{tikzpicture}[scale=0.74]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (A) at (3.6,0);"
    r"\coordinate (C) at (3.6,2.0);"
    r"\draw[thick, ink] (B) -- (A) -- (C) -- cycle;"
    r"\draw[thin] (3.36,0) -- (3.36,0.24) -- (3.6,0.24);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (A) {$A$};"
    r"\node[font=\footnotesize, above right] at (C) {$C$};"
    r"\end{tikzpicture}"
)

# 8. Hình Bài 4 (NB4): ĐÚNG 4 hình a, b, c, d của Hình 4.28 SGK KNTT tr.80 (xếp 1 hàng ngang gọn, tọa độ trực tiếp)
TIKZ_BAI4_H428 = (
    r"\begin{tikzpicture}[scale=0.62]"
    # (a) Tam giác vuông góc 40°, kề 3, đối ?
    r"\draw[thick, ink] (0,0) -- (2.5,0) -- (2.5,2.1) -- cycle;"
    r"\draw[thin] (2.26,0) -- (2.26,0.24) -- (2.5,0.24);"
    r"\draw[thick, brand!85!black] (0.60,0) arc (0:40:0.60);"
    r"\node[font=\scriptsize] at (1.02,0.28) {$40^\circ$};"
    r"\node[font=\scriptsize] at (1.25,-0.32) {$3$};"
    r"\node[font=\scriptsize, red!75!black] at (2.82,1.05) {\textbf{?}};"
    r"\node[font=\scriptsize\itshape] at (1.25,-1.00) {a)};"
    # (b) Hình chữ nhật cao 7, đường chéo 10, góc ? ở dưới-phải (x + 3.8)
    r"\draw[thick, ink] (3.8,0) -- (5.9,0) -- (5.9,2.0) -- (3.8,2.0) -- cycle;"
    r"\draw[thick, ink] (3.8,2.0) -- (5.9,0);"
    r"\draw[thin] (4.02,0) -- (4.02,0.22) -- (3.8,0.22);"
    r"\draw[thin] (5.68,2.0) -- (5.68,1.78) -- (5.9,1.78);"
    r"\draw[thick, brand!85!black] (5.38,0) arc (180:136.4:0.52);"
    r"\node[font=\scriptsize, red!75!black] at (5.14,0.28) {\textbf{?}};"
    r"\node[font=\scriptsize] at (5.16,1.28) {$10$};"
    r"\node[font=\scriptsize] at (6.24,1.0) {$7$};"
    r"\node[font=\scriptsize\itshape] at (4.85,-1.00) {b)};"
    # (c) Tam giác vuông đỉnh trên, hai cạnh góc vuông 5 và 7, tìm góc ? dưới-trái (x + 7.2)
    r"\coordinate (C1) at (7.2,0);"
    r"\coordinate (C2) at (10.8,0);"
    r"\coordinate (C3) at (8.416,1.703);"
    r"\draw[thick, ink] (C1) -- (C2) -- (C3) -- cycle;"
    r"\draw[thin] (8.288,1.524) -- (8.467,1.396) -- (8.595,1.575);"
    r"\draw[thick, brand!85!black] (7.78,0) arc (0:54.46:0.58);"
    r"\node[font=\scriptsize, red!75!black] at (8.02,0.34) {\textbf{?}};"
    r"\node[font=\scriptsize] at (7.48,1.08) {$5$};"
    r"\node[font=\scriptsize] at (9.95,1.08) {$7$};"
    r"\node[font=\scriptsize\itshape] at (9.0,-1.00) {c)};"
    # (d) Hai tam giác vuông lồng nhau góc 35°, cạnh huyền 3 và 2, hai cạnh đứng ? và ? (x + 11.7)
    r"\coordinate (D0) at (11.7,0);"
    r"\coordinate (D1) at (13.50,0);"
    r"\coordinate (D2) at (14.70,0);"
    r"\coordinate (E1) at (13.50,1.26);"
    r"\coordinate (E2) at (14.70,2.10);"
    r"\draw[thick, ink] (D0) -- (D2) -- (E2) -- cycle;"
    r"\draw[thick, ink] (D1) -- (E1);"
    r"\draw[thin] (13.28,0) -- (13.28,0.22) -- (13.50,0.22);"
    r"\draw[thin] (14.48,0) -- (14.48,0.22) -- (14.70,0.22);"
    r"\draw[thick, brand!85!black] (12.28,0) arc (0:35:0.58);"
    r"\node[font=\scriptsize] at (12.74,0.22) {$35^\circ$};"
    r"\node[font=\scriptsize] at (12.35,0.92) {$3$};"
    r"\node[font=\scriptsize] at (13.85,1.95) {$2$};"
    r"\node[font=\scriptsize, red!75!black] at (13.78,0.58) {\textbf{?}};"
    r"\node[font=\scriptsize, red!75!black] at (15.02,1.05) {\textbf{?}};"
    r"\node[font=\scriptsize\itshape] at (13.2,-1.00) {d)};"
    r"\end{tikzpicture}"
)

# 9. Hình Ví dụ 1: Tam giác ABC vuông tại A (AB < AC), đường cao AH
TIKZ_VD1_AH = (
    r"\begin{tikzpicture}[scale=1.12]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (H);"
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\end{tikzpicture}"
)

# 10. Hình Ví dụ 2: Tam giác ABC vuông tại A, đường cao AH, AB = 6 cm, AC = 8 cm
TIKZ_VD2_68 = (
    r"\begin{tikzpicture}[scale=1.12]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (H);"
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\node[font=\scriptsize, above left] at (0.85,1.25) {$6\text{ cm}$};"
    r"\node[font=\scriptsize, above right] at (3.45,1.25) {$8\text{ cm}$};"
    r"\end{tikzpicture}"
)

# 11. Hình Ví dụ 3: Tam giác ABC vuông tại A, đường cao AH, hình chiếu M trên AB, N trên AC
# B=(0,0), C=(5,0), H=(1.8,0), A=(1.8,2.4)
# M là hình chiếu của H(1.8,0) lên AB (pt y = 4/3 x): t = (1.8*1.8)/(1.8^2+2.4^2) = 0.36 => M=(0.648, 0.864)
# N là hình chiếu của H(1.8,0) lên AC (vec AC=(3.2,-2.4), |AC|^2=16): vec AH=(0,-2.4), dot=5.76, t=0.36 => N=(1.8+1.152, 2.4-0.864)=(2.952, 1.536)
TIKZ_VD3_MN = (
    r"\begin{tikzpicture}[scale=0.72]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\coordinate (M) at (0.648,0.864);"
    r"\coordinate (N) at (2.952,1.536);"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, brand!85!black] (A) -- (H);"
    r"\draw[thick, orange!85!black] (H) -- (M);"
    r"\draw[thick, orange!85!black] (H) -- (N);"
    r"\draw[thin] (1.8,0.24) -- (2.04,0.24) -- (2.04,0);"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\node[font=\footnotesize, above left] at (M) {$M$};"
    r"\node[font=\footnotesize, above right] at (N) {$N$};"
    r"\end{tikzpicture}"
)

# 12. Hình Bài 11 (BTVN NB8): ĐÚNG Hình 40 SGK Cánh Diều tr.92 (tam giác ABC vuông tại A, AH ⊥ BC, góc B = alpha)
TIKZ_BTVN_H40 = (
    r"\begin{tikzpicture}[scale=0.68]"
    r"\coordinate (B) at (0,0);"
    r"\coordinate (C) at (5,0);"
    r"\coordinate (H) at (1.8,0);"
    r"\coordinate (A) at (1.8,2.4);"
    r"\draw[thick, ink] (B) -- (C) -- (A) -- cycle;"
    r"\draw[thick, ink] (A) -- (H);"
    r"\draw[thin] (1.8,0.26) -- (2.06,0.26) -- (2.06,0);"
    r"\draw[thick, red!75!black] (0.62,0) arc (0:53.13:0.62);"
    r"\node[font=\footnotesize, red!75!black] at (0.86,0.34) {$\alpha$};"
    r"\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};"
    r"\node[font=\footnotesize, above] at (A) {$A$};"
    r"\node[font=\footnotesize, below] at (H) {$H$};"
    r"\end{tikzpicture}"
)


def build_seed() -> dict:
    # ── Chặng 1: Khám phá ────────────────────────────────────────────────────
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": (
            "Khoảng 5 phút kiểm tra bài cũ: gọi 2 HS lên bảng hoặc trả lời miệng tính nhanh hai cạnh góc vuông "
            "của $\\triangle ABC$ vuông tại $A$ khi biết cạnh huyền $BC = 10\\text{ cm}$ và $\\widehat{B} = 30^\\circ$. "
            "Sau đó nhắc lại kiến thức Lớp 8 về hai tam giác vuông đồng dạng (trường hợp góc--góc) để dẫn sang "
            "tự chứng minh các hệ thức cạnh và đường cao."
        ),
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    "Cho tam giác $ABC$ vuông tại $A$, biết cạnh huyền $BC = 10\\text{ cm}$ và $\\widehat{B} = 30^\\circ$.[[br]]"
                    "1) Tính số đo $\\widehat{C}$ và độ dài cạnh góc vuông $AC$.[[br]]"
                    "2) Tính độ dài cạnh góc vuông $AB$ (giữ nguyên căn thức).[[br]]"
                    "3) Khi kẻ thêm đường cao $AH$ ($H \\in BC$), trong hình xuất hiện tất cả mấy tam giác vuông?"
                ),
                "tikz": TIKZ_OPENER_KTBC,
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại kiến thức đã học (Lớp 8 $\\to$ Lớp 9):} Cho $\\triangle ABC$ vuông tại $A$, đường cao $AH$:[[br]]"
                    "$\\bullet$ \\textbf{Định lí Pythagore:} $BC^2 = AB^2 + AC^2$.[[br]]"
                    "$\\bullet$ \\textbf{Hai góc nhọn phụ nhau:} $\\widehat{B} + \\widehat{C} = 90^\\circ$; "
                    "$\\widehat{BAH} + \\widehat{CAH} = 90^\\circ$.[[br]]"
                    "$\\bullet$ \\textbf{Tam giác vuông đồng dạng (g.g):} Hai tam giác vuông có thêm \\textbf{một góc nhọn bằng nhau} thì đồng dạng với nhau."
                ),
                "figure": {
                    "tikz": TIKZ_NEN_DONG_DANG,
                    "caption": "Tam giác $ABC$ vuông tại $A$, đường cao $AH$",
                    "width": "0.30",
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
            "Giảng khoảng 15--18 phút. NHẤN MẠNH LUẬT THI: theo chương trình GDPT 2018, học sinh KHÔNG được học thuộc "
            "để dùng thẳng các hệ thức $AH^2 = BH \\cdot CH$, $AB^2 = BH \\cdot BC$, $AB \\cdot AC = AH \\cdot BC$. "
            "Mỗi lần sử dụng trong bài thi phải chứng minh qua cặp tam giác vuông đồng dạng (hoặc công thức diện tích) "
            "rồi mới suy ra tỉ số cạnh và nhân chéo."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Ba cặp tam giác vuông đồng dạng khi kẻ đường cao $AH$",
                "text": (
                    "Cho $\\triangle ABC$ vuông tại $A$, đường cao $AH$ ($H \\in BC$). Ta luôn có ba cặp tam giác vuông đồng dạng (g.g):[[br]]"
                    "$\\bullet$ $\\triangle ABH \\backsim \\triangle CBA$ (vì $\\widehat{AHB} = \\widehat{CAB} = 90^\\circ$ và $\\widehat{B}$ chung).[[br]]"
                    "$\\bullet$ $\\triangle CAH \\backsim \\triangle CBA$ (vì $\\widehat{AHC} = \\widehat{CAB} = 90^\\circ$ và $\\widehat{C}$ chung).[[br]]"
                    "$\\bullet$ $\\triangle ABH \\backsim \\triangle CAH$ (vì $\\widehat{AHB} = \\widehat{CHA} = 90^\\circ$ và $\\widehat{ABH} = \\widehat{CAH}$ cùng phụ với $\\widehat{BAH}$)."
                ),
                "figure": {
                    "tikz": TIKZ_LT_BA_TAM_GIAC,
                    "caption": "Các cặp góc nhọn bằng nhau khi kẻ đường cao $AH$",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Tự chứng minh các hệ thức cạnh và đường cao",
                "text": (
                    "Từ ba cặp tam giác đồng dạng trên, lập tỉ số cạnh tương ứng rồi nhân chéo (\\textbf{phải chứng minh trước khi dùng}):[[br]]"
                    "$\\bullet$ $\\triangle ABH \\backsim \\triangle CBA \\Rightarrow \\dfrac{AB}{CB} = \\dfrac{BH}{BA} \\Rightarrow AB^2 = BH \\cdot BC$ (tương tự $AC^2 = CH \\cdot BC$).[[br]]"
                    "$\\bullet$ $\\triangle ABH \\backsim \\triangle CAH \\Rightarrow \\dfrac{AH}{CH} = \\dfrac{BH}{AH} \\Rightarrow AH^2 = BH \\cdot CH$.[[br]]"
                    "$\\bullet$ $\\triangle ABH \\backsim \\triangle CBA \\Rightarrow \\dfrac{AH}{CA} = \\dfrac{AB}{CB} \\Rightarrow AB \\cdot AC = AH \\cdot BC$ "
                    "(hoặc từ $2S_{\\triangle ABC} = AB \\cdot AC = AH \\cdot BC$)."
                ),
                "figure": {
                    "tikz": TIKZ_LT_HE_THUC,
                    "caption": "Cạnh góc vuông $b, c$, đường cao $h$ và hình chiếu $b', c'$",
                },
            },
            {
                "type": "noted",
                "variant": "trap",
                "title": "Bẫy mất điểm cần tránh",
                "text": (
                    "$\\bullet$ \\textbf{Không dùng thẳng hệ thức} ($AH^2 = BH \\cdot CH$, $AB^2 = BH \\cdot BC$, ...) mà không chứng minh tam giác đồng dạng — sẽ bị trừ điểm trình bày.[[br]]"
                    "$\\bullet$ Viết sai thứ tự đỉnh tương ứng khi chứng minh đồng dạng (luôn ghép đỉnh góc vuông với đỉnh góc vuông, góc bằng nhau với góc bằng nhau).[[br]]"
                    "$\\bullet$ Làm tròn kết quả ở bước trung gian gây sai lệch số cuối; quên đơn vị đo và câu kết luận ``Vậy \\ldots''."
                ),
            },
        ],
    }

    # ── Chặng 3: Luyện tập 1 (Toàn bộ NB: Bài 1 – Bài 6) ────────────────────
    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1",
        "teacher_note": (
            "Khoảng 18--20 phút cho 6 bài Nhận biết (Bài 1--Bài 6). "
            "Bài 1--3 là trắc nghiệm/Đúng--Sai làm nhanh miệng; Bài 4 luyện đọc hình và chọn đúng tỉ số lượng giác trên 4 hình nhỏ; "
            "Bài 5--6 là ý a của đề giữa kì I chuẩn (Pythagore + TSLG), yêu cầu trình bày gọn và đủ căn cứ."
        ),
        "blocks": [
            {
                "type": "problem",
                "label": "Bài 1.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB2",
                "figure_given": True,
                "statement": (
                    "[NB] Trong tam giác $MNP$ vuông tại $M$ (Hình 1), $\\sin\\widehat{MNP}$ bằng "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài tập cuối chương IV, Bài 4.22]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI2_H433,
                    "caption": "Hình 1",
                    "pos": "ben",
                },
                "options": [
                    "$\\dfrac{PN}{NM}$.",
                    "$\\dfrac{MP}{PN}$.",
                    "$\\dfrac{MN}{PN}$.",
                    "$\\dfrac{MN}{MP}$.",
                ],
                "answer": "B. $\\dfrac{MP}{PN}$.",
                "solution": (
                    "Xét $\\triangle MNP$ vuông tại $M$, ta có: $\\sin\\widehat{MNP} = \\dfrac{MP}{PN}$.[[br]]"
                    "Vậy chọn đáp án \\textbf{B}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 2.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB3",
                "figure_given": True,
                "statement": (
                    "[NB] Trong tam giác $ABC$ vuông tại $A$ (Hình 2), $\\tan B$ bằng "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài tập cuối chương IV, Bài 4.23]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI3_H434,
                    "caption": "Hình 2",
                    "pos": "ben",
                },
                "options": [
                    "$\\dfrac{AB}{AC}$.",
                    "$\\dfrac{AC}{AB}$.",
                    "$\\dfrac{AB}{BC}$.",
                    "$\\dfrac{BC}{AC}$.",
                ],
                "answer": "B. $\\dfrac{AC}{AB}$.",
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có: $\\tan B = \\dfrac{AC}{AB}$.[[br]]"
                    "Vậy chọn đáp án \\textbf{B}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 3.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB1",
                "figure_given": True,
                "statement": (
                    "[NB] Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Biết $AB = 3\\text{ cm}$ và $AC = 2\\text{ cm}$ (Hình 3). "
                    "Khẳng định ``Độ dài $BC = \\sqrt{13}\\text{ cm}$'' là \\textbf{Đúng} hay \\textbf{Sai}? Giải thích. "
                    "[[nguon:Đề thi tham khảo vào lớp 10 THCS\\&THPT Nguyễn Tất Thành 2025--2026 (Mã đề 101), Phần I - Câu 2a]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI1_ABC,
                    "caption": "Hình 3",
                    "pos": "ben",
                },
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$BC^2 = AB^2 + AC^2 = 3^2 + 2^2 = 13$[[br]]"
                    "$\\Rightarrow BC = \\sqrt{13}\\text{ cm}$ (vì $BC > 0$).[[br]]"
                    "Vậy khẳng định đã cho là \\textbf{Đúng}."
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
                    "[NB] Tính các số liệu còn thiếu (dấu ``?'') ở Hình 4, với góc làm tròn đến độ, "
                    "với độ dài làm tròn đến chữ số thập phân thứ nhất. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Luyện tập chung Chương IV, Bài 4.17]]"
                ),
                "figure": {
                    "tikz": TIKZ_BAI4_H428,
                    "caption": "Hình 4",
                },
                "solution": (
                    "a) Gọi độ dài cần tìm là $x$: $x = 3 \\cdot \\tan 40^\\circ \\approx 2{,}5$.[[br]]"
                    "b) Gọi góc cần tìm là $\\alpha$: $\\sin\\alpha = \\dfrac{7}{10} = 0{,}7 \\Rightarrow \\alpha \\approx 44^\\circ$.[[br]]"
                    "c) Gọi góc cần tìm là $\\beta$: $\\tan\\beta = \\dfrac{7}{5} = 1{,}4 \\Rightarrow \\beta \\approx 54^\\circ$.[[br]]"
                    "d) Độ dài hai đoạn thẳng đứng lần lượt là: "
                    "$y_1 = 3 \\cdot \\sin 35^\\circ \\approx 1{,}7$ và $y_2 = (3 + 2) \\cdot \\sin 35^\\circ = 5 \\cdot \\sin 35^\\circ \\approx 2{,}9$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 5.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB5",
                "statement": (
                    "Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$, biết $AB = 4\\text{ cm}$, $AC = 4\\sqrt{3}\\text{ cm}$. "
                    "[[nguon:Đề giữa kì I THCS Thạch Bàn (Hà Nội) 2024--2025 (Mã đề 901), Bài IV.1a]][[br]]"
                    + two_col([
                        ("a) [NB] Tính độ dài cạnh $BC$.", "b) [NB] Tính $\\sin B$ và $\\tan C$."),
                    ])
                ),
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$BC^2 = AB^2 + AC^2 = 4^2 + (4\\sqrt{3})^2 = 16 + 48 = 64$[[br]]"
                    "$\\Rightarrow BC = 8\\text{ cm}$ (vì $BC > 0$).[[br]]"
                    "b) Xét $\\triangle ABC$ vuông tại $A$, ta có:[[br]]"
                    "$\\sin B = \\dfrac{AC}{BC} = \\dfrac{4\\sqrt{3}}{8} = \\dfrac{\\sqrt{3}}{2}$ ; "
                    "$\\tan C = \\dfrac{AB}{AC} = \\dfrac{4}{4\\sqrt{3}} = \\dfrac{\\sqrt{3}}{3}$.[[br]]"
                    "Vậy $BC = 8\\text{ cm}$, $\\sin B = \\dfrac{\\sqrt{3}}{2}$ và $\\tan C = \\dfrac{\\sqrt{3}}{3}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 6.",
                "tier": "onclass",
                "level": 1,
                "dang_id": "NB6",
                "statement": (
                    "Cho tam giác $ABC$ vuông tại $A$ có $AB < AC$, đường cao $AH$, biết $AB = 3\\text{ cm}$, $BC = 5\\text{ cm}$. "
                    "[[nguon:Đề minh họa số 03 giữa kì I THCS Nghĩa Tân (Hà Nội) 2026--2027, Bài III.2a]][[br]]"
                    + two_col([
                        ("a) [NB] Tính độ dài cạnh $AC$.", "b) [NB] Tính số đo $\\widehat{B}$ (làm tròn đến độ)."),
                    ])
                ),
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$AC^2 = BC^2 - AB^2 = 5^2 - 3^2 = 16$[[br]]"
                    "$\\Rightarrow AC = 4\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "b) Xét $\\triangle ABC$ vuông tại $A$, ta có: $\\cos B = \\dfrac{AB}{BC} = \\dfrac{3}{5} = 0{,}6$[[br]]"
                    "$\\Rightarrow \\widehat{B} \\approx 53^\\circ$.[[br]]"
                    "Vậy $AC = 4\\text{ cm}$ và $\\widehat{B} \\approx 53^\\circ$."
                ),
            },
        ],
    }

    # ── Chặng 4: Luyện tập 2 (TH: Ví dụ 1 -> Bài 7, Ví dụ 2 -> Bài 8; VD: Ví dụ 3 -> Bài 9)
    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2",
        "teacher_note": (
            "Khoảng 42--45 phút cho 3 Ví dụ mẫu (GV vẽ hình và giải mẫu trên bảng) và 3 bài tự luận tương ứng "
            "(Bài 7--Bài 9). HS tự vẽ hình vào vở ở Bài 7, 8, 9. Chấm chặt yêu cầu: PHẢI chứng minh tam giác "
            "đồng dạng trước khi viết các hệ thức $AB^2 = BH \\cdot BC$, $AH^2 = BH \\cdot CH$, $AM \\cdot AB = AH^2$."
        ),
        "blocks": [
            # ── Ví dụ 1 -> Bài 7 (TH1) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 1",
                "text": (
                    "\\textbf{Ví dụ 1.} Xét tam giác $ABC$ vuông tại $A$ ($AB < AC$) với đường cao $AH$ hạ từ đỉnh góc vuông xuống cạnh huyền $BC$. "
                    "Hãy chứng tỏ hai tam giác vuông $ABH$ và $CAH$ đồng dạng, từ đó thiết lập đẳng thức $AH^2 = BH \\cdot HC$. "
                    "[[nguon:Đề giữa kì I THCS Nghĩa Tân (Hà Nội) 2024--2025, Bài IV.1]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Ta có $\\widehat{ABH} + \\widehat{BAH} = 90^\\circ$ (vì $\\triangle ABH$ vuông tại $H$)[[br]]"
                    "\\hspace*{1.4em}và $\\widehat{CAH} + \\widehat{BAH} = \\widehat{BAC} = 90^\\circ$[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\widehat{ABH} = [[fill:\\widehat{CAH}]]$ (cùng phụ với $\\widehat{BAH}$).[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABH$ và $\\triangle CAH$ có:[[br]]"
                    "\\hspace*{1.4em}$\\widehat{AHB} = \\widehat{CHA} = [[fill:90^\\circ]]$ và $\\widehat{ABH} = \\widehat{CAH}$ (chứng minh trên)[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\triangle ABH \\backsim [[fill:\\triangle CAH]]$ (g.g).[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\dfrac{AH}{CH} = \\dfrac{[[fill:BH]]}{AH}$ (tỉ số các cạnh tương ứng)[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow AH^2 = BH \\cdot HC$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\triangle ABH \\backsim [[fill:\\triangle CAH]]$ và $[[fill:AH^2 = BH \\cdot HC]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD1_AH,
                    "caption": "Hình 5",
                    "width": "0.52",
                },
            },
            {
                "type": "problem",
                "label": "Bài 7.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH1",
                "draw": True,
                "statement": (
                    "[TH] Cho $\\triangle ABC$ vuông tại $A$, kẻ đường cao $AH$. "
                    "Chứng minh $\\triangle ABH \\backsim \\triangle CBA$, từ đó suy ra $AB^2 = BH \\cdot BC$, "
                    "và chứng minh $AH^2 = HB \\cdot HC$. "
                    "[[nguon:Đề giữa kì I THCS Ngọc Thụy (Hà Nội) 2025--2026, Đề 01, Bài IV.2b]]"
                ),
                "solution": (
                    "Xét $\\triangle ABH$ và $\\triangle CBA$ có:[[br]]"
                    "$\\widehat{AHB} = \\widehat{CAB} = 90^\\circ$ và $\\widehat{B}$ là góc chung[[br]]"
                    "$\\Rightarrow \\triangle ABH \\backsim \\triangle CBA$ (g.g).[[br]]"
                    "$\\Rightarrow \\dfrac{AB}{CB} = \\dfrac{BH}{BA} \\Rightarrow AB^2 = BH \\cdot BC$.[[br]]"
                    "Ta có $\\widehat{ABH} = \\widehat{CAH}$ (cùng phụ với $\\widehat{BAH}$).[[br]]"
                    "Xét $\\triangle ABH$ và $\\triangle CAH$ có $\\widehat{AHB} = \\widehat{CHA} = 90^\\circ$ và $\\widehat{ABH} = \\widehat{CAH}$[[br]]"
                    "$\\Rightarrow \\triangle ABH \\backsim \\triangle CAH$ (g.g).[[br]]"
                    "$\\Rightarrow \\dfrac{AH}{CH} = \\dfrac{BH}{AH} \\Rightarrow AH^2 = HB \\cdot HC$.[[br]]"
                    "Vậy $\\triangle ABH \\backsim \\triangle CBA$, $AB^2 = BH \\cdot BC$ và $AH^2 = HB \\cdot HC$."
                ),
            },
            # ── Ví dụ 2 -> Bài 8 (TH2) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 2",
                "text": (
                    "\\textbf{Ví dụ 2.} Xét tam giác $ABC$ vuông tại $A$ có hai cạnh góc vuông $AB = 6\\text{ cm}$, $AC = 8\\text{ cm}$ "
                    "và đường cao $AH$ kẻ xuống cạnh huyền. Hãy tìm độ dài cạnh huyền $BC$, hình chiếu $HB$ và đường cao $AH$ "
                    "(làm tròn kết quả đến hàng phần mười). "
                    "[[nguon:Đề giữa kì I THCS Chu Văn An (Hà Nội) 2024--2025, Bài 4.2a]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "\\hspace*{1.4em}$BC^2 = AB^2 + AC^2 = 6^2 + 8^2 = 100 \\Rightarrow BC = [[fill:10]]\\text{ cm}$ (vì $BC > 0$).[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ABH$ và $\\triangle CBA$ có $\\widehat{AHB} = \\widehat{CAB} = 90^\\circ$ và $\\widehat{B}$ chung[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\triangle ABH \\backsim \\triangle CBA$ (g.g) $\\Rightarrow \\dfrac{AB}{CB} = \\dfrac{BH}{BA} = \\dfrac{AH}{CA}$.[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow BH = \\dfrac{AB^2}{BC} = \\dfrac{6^2}{10} = [[fill:3{,}6]]\\text{ cm}$ "
                    "và $AH = \\dfrac{AB \\cdot AC}{BC} = \\dfrac{6 \\cdot 8}{10} = [[fill:4{,}8]]\\text{ cm}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $BC = [[fill:10\\text{ cm}]]$, $HB = [[fill:3{,}6\\text{ cm}]]$, $AH = [[fill:4{,}8\\text{ cm}]]$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 8.",
                "tier": "onclass",
                "level": 2,
                "dang_id": "TH2",
                "draw": True,
                "statement": (
                    "[TH] Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$, biết $BC = 8\\text{ cm}$, $BH = 2\\text{ cm}$. "
                    "Tính độ dài các đoạn thẳng $AB$, $AC$, $AH$. "
                    "[[nguon:Đề giữa kì I (Toán 9A5) THCS Ngô Sỹ Liên (Hà Nội) 2024--2025, Bài 3.2a]]"
                ),
                "solution": (
                    "Xét $\\triangle ABH$ và $\\triangle CBA$ có $\\widehat{AHB} = \\widehat{CAB} = 90^\\circ$ và $\\widehat{B}$ chung[[br]]"
                    "$\\Rightarrow \\triangle ABH \\backsim \\triangle CBA$ (g.g) $\\Rightarrow \\dfrac{AB}{CB} = \\dfrac{BH}{BA}$[[br]]"
                    "$\\Rightarrow AB^2 = BH \\cdot BC = 2 \\cdot 8 = 16 \\Rightarrow AB = 4\\text{ cm}$ (vì $AB > 0$).[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$AC^2 = BC^2 - AB^2 = 8^2 - 4^2 = 48 \\Rightarrow AC = 4\\sqrt{3}\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "Xét $\\triangle ABH$ vuông tại $H$, theo định lí Pythagore:[[br]]"
                    "$AH^2 = AB^2 - BH^2 = 4^2 - 2^2 = 12 \\Rightarrow AH = 2\\sqrt{3}\\text{ cm}$ (vì $AH > 0$).[[br]]"
                    "Vậy $AB = 4\\text{ cm}$, $AC = 4\\sqrt{3}\\text{ cm}$, $AH = 2\\sqrt{3}\\text{ cm}$."
                ),
            },
            # ── Ví dụ 3 -> Bài 9 (VD1) ──
            {
                "type": "noted",
                "variant": "example",
                "title": "Ví dụ 3",
                "text": (
                    "\\textbf{Ví dụ 3.} Cho $\\triangle ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. "
                    "Gọi $M$ và $N$ lần lượt là chân các đường vuông góc kẻ từ điểm $H$ đến các đường thẳng $AB$ và $AC$. "
                    "Chứng minh $AM \\cdot AB = AN \\cdot AC$. "
                    "[[nguon:Đề giữa kì I THCS Phan Đình Giót (Hà Nội) 2024--2025, Bài 4b]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle AMH$ và $\\triangle AHB$ có $\\widehat{AMH} = \\widehat{AHB} = 90^\\circ$ và $\\widehat{BAH}$ chung[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\triangle AMH \\backsim [[fill:\\triangle AHB]]$ (g.g) $\\Rightarrow \\dfrac{AM}{AH} = \\dfrac{AH}{AB}$[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow AM \\cdot AB = [[fill:AH^2]]$ \\quad (1).[[br]]"
                    "\\hspace*{1.4em}Xét $\\triangle ANH$ và $\\triangle AHC$ có $\\widehat{ANH} = \\widehat{AHC} = 90^\\circ$ và $\\widehat{CAH}$ chung[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow \\triangle ANH \\backsim [[fill:\\triangle AHC]]$ (g.g) $\\Rightarrow \\dfrac{AN}{AH} = \\dfrac{[[fill:AH]]}{AC}$[[br]]"
                    "\\hspace*{1.4em}$\\Rightarrow AN \\cdot AC = [[fill:AH^2]]$ \\quad (2).[[br]]"
                    "\\hspace*{1.4em}Từ (1) và (2) $\\Rightarrow [[fill:AM \\cdot AB = AN \\cdot AC]]$.[[br]]"
                    "\\hspace*{1.4em}Vậy $[[fill:AM \\cdot AB = AN \\cdot AC]]$."
                ),
                "figure": {
                    "tikz": TIKZ_VD3_MN,
                    "caption": "Hình 6",
                    "width": "0.48",
                },
            },
            {
                "type": "problem",
                "label": "Bài 9.",
                "tier": "onclass",
                "level": 3,
                "dang_id": "VD1",
                "draw": True,
                "statement": (
                    "[VD] Cho tam giác $MNP$ vuông tại $M$, đường cao $MH$. Gọi $E, F$ theo thứ tự là hình chiếu "
                    "của $H$ trên $MN$ và $MP$. Chứng minh $ME \\cdot MN = MF \\cdot MP$ và $\\widehat{MEF} = \\widehat{MPN}$. "
                    "[[nguon:Đề giữa kì I THCS Cổ Nhuế 2 (Hà Nội) 2025--2026, Bài III.2b]]"
                ),
                "solution": (
                    "Xét $\\triangle MEH$ và $\\triangle MHN$ có $\\widehat{MEH} = \\widehat{MHN} = 90^\\circ$ và $\\widehat{HMN}$ chung[[br]]"
                    "$\\Rightarrow \\triangle MEH \\backsim \\triangle MHN$ (g.g) $\\Rightarrow \\dfrac{ME}{MH} = \\dfrac{MH}{MN} \\Rightarrow ME \\cdot MN = MH^2$ \\quad (1).[[br]]"
                    "Xét $\\triangle MFH$ và $\\triangle MHP$ có $\\widehat{MFH} = \\widehat{MHP} = 90^\\circ$ và $\\widehat{HMP}$ chung[[br]]"
                    "$\\Rightarrow \\triangle MFH \\backsim \\triangle MHP$ (g.g) $\\Rightarrow \\dfrac{MF}{MH} = \\dfrac{MH}{MP} \\Rightarrow MF \\cdot MP = MH^2$ \\quad (2).[[br]]"
                    "Từ (1) và (2) $\\Rightarrow ME \\cdot MN = MF \\cdot MP \\Rightarrow \\dfrac{ME}{MP} = \\dfrac{MF}{MN}$.[[br]]"
                    "Xét $\\triangle MEF$ và $\\triangle MPN$ có $\\widehat{M}$ chung và $\\dfrac{ME}{MP} = \\dfrac{MF}{MN}$[[br]]"
                    "$\\Rightarrow \\triangle MEF \\backsim \\triangle MPN$ (c.g.c) $\\Rightarrow \\widehat{MEF} = \\widehat{MPN}$ (hai góc tương ứng).[[br]]"
                    "Vậy $ME \\cdot MN = MF \\cdot MP$ và $\\widehat{MEF} = \\widehat{MPN}$."
                ),
            },
        ],
    }

    # ── Chặng 5: Tổng kết & Bài tập về nhà (3 bài NB + 2 bài TH + 1 bài VD) ──
    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "teacher_note": (
            "Nhắc HS nắm vững 3 cặp tam giác vuông đồng dạng khi kẻ đường cao $AH$ và thói quen luôn chứng minh "
            "đồng dạng trước khi viết hệ thức tích. Phần BTVN in tách thành Phiếu BTVN riêng (6 bài: 3 bài NB, "
            "2 bài TH, 1 bài VD; các bài tự luận TH/VD HS tự vẽ hình vào vở)."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "note",
                "title": "Ghi nhớ cuối buổi",
                "text": (
                    "$\\bullet$ \\textbf{Ba cặp tam giác vuông đồng dạng:} $\\triangle ABH \\backsim \\triangle CBA$, "
                    "$\\triangle CAH \\backsim \\triangle CBA$, $\\triangle ABH \\backsim \\triangle CAH$.[[br]]"
                    "$\\bullet$ \\textbf{Kỉ luật bài thi:} Luôn chứng minh tam giác đồng dạng (hoặc dùng diện tích) "
                    "rồi mới suy ra $AB^2 = BH \\cdot BC$, $AH^2 = BH \\cdot CH$, $AB \\cdot AC = AH \\cdot BC$.[[br]]"
                    "$\\bullet$ \\textbf{Kĩ thuật hình chiếu:} Từ $AE \\cdot AB = AH^2 = AF \\cdot AC$ suy ra cặp tam giác đồng dạng theo trường hợp c.g.c."
                ),
            },
            # ── BTVN: NB (Bài 10 – Bài 12) ──
            {
                "type": "problem",
                "label": "Bài 10.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB8",
                "figure_given": True,
                "statement": (
                    "[NB] Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$ và $\\widehat{B} = \\alpha$ (Hình 1). "
                    "Tỉ số $\\dfrac{HA}{HC}$ bằng "
                    "[[nguon:SGK Cánh Diều 9 tập 1, Bài tập cuối chương IV, Bài 1b tr.92]]"
                ),
                "figure": {
                    "tikz": TIKZ_BTVN_H40,
                    "caption": "Hình 1",
                    "pos": "ben",
                },
                "options": [
                    "$\\sin\\alpha$.",
                    "$\\cos\\alpha$.",
                    "$\\tan\\alpha$.",
                    "$\\cot\\alpha$.",
                ],
                "answer": "D. $\\cot\\alpha$.",
                "solution": (
                    "Ta có $\\widehat{HAC} = \\widehat{B} = \\alpha$ (cùng phụ với $\\widehat{C}$).[[br]]"
                    "Xét $\\triangle AHC$ vuông tại $H$, ta có: $\\dfrac{HA}{HC} = \\cot\\widehat{HAC} = \\cot\\alpha$.[[br]]"
                    "Vậy chọn đáp án \\textbf{D}."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 11.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB7",
                "statement": (
                    "Cho tam giác $ABC$ vuông tại $A$ ($AB > AC$), biết $AB = 10\\sqrt{3}\\text{ cm}$, $BC = 20\\text{ cm}$. "
                    "[[nguon:Đề giữa kì I THCS Giảng Võ (Hà Nội) 2024--2025, Bài IVa]][[br]]"
                    + two_col([
                        ("a) [NB] Tính độ dài cạnh $AC$.", "b) [NB] Tính số đo góc $ABC$."),
                    ])
                ),
                "solution": (
                    "a) Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$AC^2 = BC^2 - AB^2 = 20^2 - (10\\sqrt{3})^2 = 400 - 300 = 100$[[br]]"
                    "$\\Rightarrow AC = 10\\text{ cm}$ (vì $AC > 0$).[[br]]"
                    "b) Xét $\\triangle ABC$ vuông tại $A$, ta có: $\\cos\\widehat{ABC} = \\dfrac{AB}{BC} = \\dfrac{10\\sqrt{3}}{20} = \\dfrac{\\sqrt{3}}{2}$[[br]]"
                    "$\\Rightarrow \\widehat{ABC} = 30^\\circ$.[[br]]"
                    "Vậy $AC = 10\\text{ cm}$ và $\\widehat{ABC} = 30^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 12.",
                "tier": "btvn",
                "level": 1,
                "dang_id": "NB9",
                "statement": (
                    "Cho tam giác $ABC$ vuông tại $A$ ($AB > AC$) có $AB = 5\\text{ cm}$ và đường cao $AH = 3\\text{ cm}$. "
                    "[[nguon:Đề giữa kì I THCS Ái Mộ (Hà Nội) 2025--2026 (Đề số 1), Bài IV.1a]][[br]]"
                    + two_col([
                        ("a) [NB] Tính số đo góc $B$ (làm tròn đến phút).",
                         "b) [NB] Tính độ dài cạnh $BC$ (làm tròn đến hàng đơn vị)."),
                    ])
                ),
                "solution": (
                    "a) Xét $\\triangle ABH$ vuông tại $H$, ta có: $\\sin B = \\dfrac{AH}{AB} = \\dfrac{3}{5} = 0{,}6$[[br]]"
                    "$\\Rightarrow \\widehat{B} \\approx 36^\\circ 52'$.[[br]]"
                    "b) Xét $\\triangle ABH$ vuông tại $H$, theo định lí Pythagore:[[br]]"
                    "$BH^2 = AB^2 - AH^2 = 5^2 - 3^2 = 16 \\Rightarrow BH = 4\\text{ cm}$ (vì $BH > 0$).[[br]]"
                    "$\\Rightarrow \\cos B = \\dfrac{BH}{AB} = \\dfrac{4}{5}$.[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có: $BC = \\dfrac{AB}{\\cos B} = \\dfrac{5}{\\frac{4}{5}} = 6{,}25 \\approx 6\\text{ cm}$.[[br]]"
                    "Vậy $\\widehat{B} \\approx 36^\\circ 52'$ và $BC \\approx 6\\text{ cm}$."
                ),
            },
            # ── BTVN: TH (Bài 13 – Bài 14) ──
            {
                "type": "problem",
                "label": "Bài 13.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH3",
                "draw": True,
                "statement": (
                    "[TH] Cho $\\triangle ABC$ vuông tại $A$, đường cao $AH$, biết $AB = 6\\text{ cm}$, $AC = 8\\text{ cm}$. "
                    "Tính $BC$, $AH$ và số đo góc $B$ (làm tròn kết quả đến độ). "
                    "[[nguon:Đề giữa kì I (Toán 9A1,2,3,4) THCS Ngô Sỹ Liên (Hà Nội) 2024--2025, Bài III.1a]]"
                ),
                "solution": (
                    "Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore:[[br]]"
                    "$BC^2 = AB^2 + AC^2 = 6^2 + 8^2 = 100 \\Rightarrow BC = 10\\text{ cm}$ (vì $BC > 0$).[[br]]"
                    "Ta có $2S_{\\triangle ABC} = AB \\cdot AC = AH \\cdot BC$[[br]]"
                    "$\\Rightarrow AH = \\dfrac{AB \\cdot AC}{BC} = \\dfrac{6 \\cdot 8}{10} = 4{,}8\\text{ cm}$.[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, ta có: $\\tan B = \\dfrac{AC}{AB} = \\dfrac{8}{6} = \\dfrac{4}{3}$[[br]]"
                    "$\\Rightarrow \\widehat{B} \\approx 53^\\circ$.[[br]]"
                    "Vậy $BC = 10\\text{ cm}$, $AH = 4{,}8\\text{ cm}$ và $\\widehat{B} \\approx 53^\\circ$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 14.",
                "tier": "btvn",
                "level": 2,
                "dang_id": "TH4",
                "draw": True,
                "statement": (
                    "[TH] Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), kẻ đường cao $AH$ ($H \\in BC$). "
                    "Chứng minh: $BC = AB \\cdot \\cos\\widehat{ABC} + AC \\cdot \\cos\\widehat{ACB}$. "
                    "[[nguon:Đề giữa kì I THCS Bát Tràng (Hà Nội) 2025--2026 (Đề 1), Bài 3.2b]]"
                ),
                "solution": (
                    "Xét $\\triangle ABH$ vuông tại $H$, ta có: $BH = AB \\cdot \\cos\\widehat{ABC}$.[[br]]"
                    "Xét $\\triangle ACH$ vuông tại $H$, ta có: $CH = AC \\cdot \\cos\\widehat{ACB}$.[[br]]"
                    "Vì $\\triangle ABC$ vuông tại $A$ nên $\\widehat{B}, \\widehat{C}$ nhọn, $H$ nằm giữa $B$ và $C$.[[br]]"
                    "$\\Rightarrow BC = BH + CH = AB \\cdot \\cos\\widehat{ABC} + AC \\cdot \\cos\\widehat{ACB}$.[[br]]"
                    "Vậy $BC = AB \\cdot \\cos\\widehat{ABC} + AC \\cdot \\cos\\widehat{ACB}$."
                ),
            },
            # ── BTVN: VD (Bài 15) ──
            {
                "type": "problem",
                "label": "Bài 15.",
                "tier": "btvn",
                "level": 3,
                "dang_id": "VD2",
                "draw": True,
                "statement": (
                    "[VD] Cho $\\triangle ABC$ vuông tại $A$ ($AB < AC$). Gọi $M$ là trung điểm của $AC$, "
                    "$I$ là hình chiếu của $A$ trên $BM$. Chứng minh $\\triangle AMB \\backsim \\triangle IMA$. "
                    "Từ đó suy ra $\\sin^2\\widehat{ABM} = \\dfrac{IM}{BM}$. "
                    "[[nguon:Đề giữa kì I THCS Nguyễn Công Trứ (Hà Nội) 2024--2025, Bài 3.2b]]"
                ),
                "solution": (
                    "Xét $\\triangle AMB$ và $\\triangle IMA$ có:[[br]]"
                    "$\\widehat{MAB} = \\widehat{MIA} = 90^\\circ$ (vì $\\triangle ABC$ vuông tại $A$ và $AI \\perp BM$ tại $I$) và $\\widehat{AMB}$ là góc chung[[br]]"
                    "$\\Rightarrow \\triangle AMB \\backsim \\triangle IMA$ (g.g).[[br]]"
                    "$\\Rightarrow \\dfrac{AM}{IM} = \\dfrac{BM}{AM}$ (tỉ số các cạnh tương ứng) $\\Rightarrow AM^2 = IM \\cdot BM$.[[br]]"
                    "Xét $\\triangle ABM$ vuông tại $A$, ta có: $\\sin\\widehat{ABM} = \\dfrac{AM}{BM}$[[br]]"
                    "$\\Rightarrow \\sin^2\\widehat{ABM} = \\dfrac{AM^2}{BM^2} = \\dfrac{IM \\cdot BM}{BM^2} = \\dfrac{IM}{BM}$.[[br]]"
                    "Vậy $\\triangle AMB \\backsim \\triangle IMA$ và $\\sin^2\\widehat{ABM} = \\dfrac{IM}{BM}$."
                ),
            },
        ],
    }

    return {
        "slug": "phieu-3-he-thuc-duong-cao",
        "title": "Hệ thức về cạnh và đường cao trong tam giác vuông",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IV · PHIẾU 3",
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
