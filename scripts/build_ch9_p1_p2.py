#!/usr/bin/env python3
"""Sinh Phiếu 1 (phieu-a) và Phiếu 2 (phieu-b) Chương IX lớp 9C theo Luật 16/11 + Checklist 23/11.

Chạy: .venv/bin/python scripts/build_ch9_p1_p2.py
"""
import json
import math
from pathlib import Path

OUT_DIR = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep")


def pt(r, deg):
    rad = math.radians(deg)
    return f"({r*math.cos(rad):.3f},{r*math.sin(rad):.3f})"


def inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    return px, py


def side_by_side(intro, body, tikz_code, fig_label, max_h="4.0cm"):
    if "Lời giải" in body:
        return (
            r"\interlinepenalty=10000\clubpenalty=10000\widowpenalty=10000 "
            r"\noindent\begin{minipage}[t]{0.62\linewidth}\vspace{0pt}"
            + intro
            + r"\end{minipage}\hfill"
            r"\begin{minipage}[t]{0.35\linewidth}\vspace{0pt}\centering"
            r"\adjustbox{max width=\linewidth,max totalheight=" + max_h + r"}{"
            + tikz_code
            + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}"
            + fig_label
            + r"}\end{minipage}\par\smallskip "
            r"\interlinepenalty=0\clubpenalty=150\widowpenalty=150 "
            + body
        )
    return (
        r"\interlinepenalty=10000\clubpenalty=10000\widowpenalty=10000 "
        + intro
        + r"\par\nopagebreak\smallskip\noindent"
        r"\begin{minipage}[t]{0.62\linewidth}\vspace{0pt}"
        + body
        + r"\end{minipage}\hfill"
        r"\begin{minipage}[t]{0.35\linewidth}\vspace{0pt}\centering"
        r"\adjustbox{max width=\linewidth,max totalheight=" + max_h + r"}{"
        + tikz_code
        + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}"
        + fig_label
        + r"}\end{minipage}\par\smallskip "
        r"\interlinepenalty=0\clubpenalty=150\widowpenalty=150 "
    )


def centered_fig(intro, tikz_code, fig_label, max_h="3.6cm", max_w=r"0.85\linewidth"):
    return (
        r"\interlinepenalty=10000\clubpenalty=10000\widowpenalty=10000 "
        + intro
        + r"\par\nopagebreak\smallskip\nopagebreak"
        r"{\centering\adjustbox{max totalheight=" + max_h + r",max width=" + max_w + r"}{"
        + tikz_code
        + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}"
        + fig_label
        + r"}\par}\smallskip "
        r"\interlinepenalty=0\clubpenalty=150\widowpenalty=150 "
    )


def right_angle_mark(v, p1, p2, size=0.17):
    def norm(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy)
        return dx / d * size, dy / d * size
    u = norm(v, p1)
    w = norm(v, p2)
    a = (v[0] + u[0], v[1] + u[1])
    b = (v[0] + u[0] + w[0], v[1] + u[1] + w[1])
    c = (v[0] + w[0], v[1] + w[1])
    return (
        f"\\draw[ink, line width=0.55pt] ({a[0]:.3f},{a[1]:.3f}) -- "
        f"({b[0]:.3f},{b[1]:.3f}) -- ({c[0]:.3f},{c[1]:.3f});"
    )


def build_phieu_a():
    # Theory 1: Góc nội tiếp — O label placed clearly in upper-right empty sector (no chord crossing!)
    tikz_ly1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.2);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at {pt(1.2, 125)};"
        f"\\coordinate (B) at {pt(1.2, 215)};"
        f"\\coordinate (C) at {pt(1.2, -30)};"
        r"\draw[ink] (A)--(B) (A)--(C);"
        r"\draw[ink, dashed] (O)--(B) (O)--(C);"
        r"\draw[brand, line width=1.1pt] (215:1.2) arc[start angle=215, end angle=330, radius=1.2];"
        r"\foreach \p in {O,A,B,C}{\fill[ink] (\p) circle (1.3pt);}"
        r"\node[below=3pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$};"
        r"\node[below left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$};"
        r"\end{tikzpicture}"
    )

    # Theory 2: Tam giác vuông nội tiếp ĐT đk BC
    A_t2 = (1.15 * math.cos(math.radians(125)), 1.15 * math.sin(math.radians(125)))
    tikz_ly2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A_t2[0]:.3f},{A_t2[1]:.3f});"
        r"\coordinate (B) at (-1.15,0); \coordinate (C) at (1.15,0);"
        r"\draw[ink] (A)--(B)--(C)--cycle;"
        r"\draw[ink, dashed] (O)--(A);"
        + right_angle_mark(A_t2, (-1.15, 0.0), (1.15, 0.0), 0.16)
        + r"\foreach \p in {O,A,B,C}{\fill[ink] (\p) circle (1.3pt);}"
        r"\node[below=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$};"
        r"\node[left=1pt] at (B) {$B$};"
        r"\node[right=1pt] at (C) {$C$};"
        r"\end{tikzpicture}"
    )

    # VD1 (sgk-b27-vd1, H.9.3): 4 hình a, b, c, d — label B above B, well clear of chords
    tikz_vd1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\begin{scope}[xshift=0cm]"
        r"\draw[ink] (0,0) circle (0.95); \fill[ink] (0,0) circle (1.1pt);"
        f"\\coordinate (A) at {pt(0.95, 115)};"
        f"\\coordinate (P1) at {pt(0.95, 215)};"
        f"\\coordinate (P2) at {pt(0.95, -25)};"
        r"\draw[ink] (P1)--(A)--(P2); \fill[ink] (A) circle (1.2pt);"
        r"\node[above left=1pt] at (A) {$A$};"
        r"\node[below=2pt] at (0,-1.05) {a)};"
        r"\end{scope}"
        r"\begin{scope}[xshift=2.55cm]"
        r"\draw[ink] (0,0) circle (0.95);"
        r"\coordinate (B) at (0,0.32);"
        f"\\coordinate (Q1) at {pt(0.95, 225)};"
        f"\\coordinate (Q2) at {pt(0.95, -45)};"
        r"\draw[ink] (Q1)--(B)--(Q2); \fill[ink] (B) circle (1.2pt);"
        r"\node[above=3pt] at (B) {$B$};"
        r"\node[below=2pt] at (0,-1.05) {b)};"
        r"\end{scope}"
        r"\begin{scope}[xshift=5.1cm]"
        r"\draw[ink] (0,0) circle (0.95); \fill[ink] (0,0) circle (1.1pt);"
        r"\coordinate (C) at (0,0.95);"
        f"\\coordinate (R1) at {pt(0.95, 235)};"
        r"\draw[ink] (R1)--(C)--(0.98,0.95); \fill[ink] (C) circle (1.2pt);"
        r"\node[above=1pt] at (C) {$C$};"
        r"\node[below=2pt] at (0,-1.05) {c)};"
        r"\end{scope}"
        r"\begin{scope}[xshift=7.75cm]"
        r"\draw[ink] (0,0) circle (0.95); \fill[ink] (0,0) circle (1.1pt);"
        r"\coordinate (D) at (-1.28,0.82);"
        f"\\coordinate (S1) at {pt(0.95, -55)};"
        f"\\coordinate (S2) at {pt(0.95, 18)};"
        r"\draw[ink] (S1)--(D)--(S2); \fill[ink] (D) circle (1.2pt);"
        r"\node[above left=1pt] at (D) {$D$};"
        r"\node[below=2pt] at (0,-1.05) {d)};"
        r"\end{scope}"
        r"\end{tikzpicture}"
    )

    # VD2 (sgk-b27-vd2, H.9.5): O label below O (inside empty sector BOC), 60° clearly inside ∠BAC
    tikz_vd2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.25);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at {pt(1.25, 130)};"
        f"\\coordinate (D) at {pt(1.25, 50)};"
        f"\\coordinate (B) at {pt(1.25, 210)};"
        f"\\coordinate (C) at {pt(1.25, -30)};"
        r"\draw[ink] (B)--(A)--(C) (B)--(D)--(C) (B)--(O)--(C);"
        r"\foreach \p in {O,A,B,C,D}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=3pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$};"
        r"\node[above right=1pt] at (D) {$D$};"
        r"\node[below left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$};"
        r"\node[brand] at (-0.65,0.68) {$60^\circ$};"
        r"\end{tikzpicture}"
    )

    # VD3 (sgk-9.2, H.9.7): A at 140°, B at 20°, C at -60°
    tikz_vd3 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.25);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at {pt(1.25, 140)};"
        f"\\coordinate (B) at {pt(1.25, 20)};"
        f"\\coordinate (C) at {pt(1.25, -60)};"
        r"\draw[ink] (A)--(B)--(C)--cycle;"
        r"\draw[ink, dashed] (O)--(A) (O)--(B) (O)--(C);"
        r"\foreach \p in {O,A,B,C}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below left=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$};"
        r"\node[right=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$};"
        r"\node[brand] at (80:0.46) {$120^\circ$};"
        r"\node[brand] at (-20:0.48) {$80^\circ$};"
        r"\end{tikzpicture}"
    )

    # VD5 (ck1-thanh-tri-2024-IV2 ý a): Nửa (O) đường kính AB, E trên nửa ĐT
    E_v5 = (1.25 * math.cos(math.radians(55)), 1.25 * math.sin(math.radians(55)))
    tikz_vd5 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (1.25,0) arc[start angle=0, end angle=180, radius=1.25];"
        r"\coordinate (O) at (0,0); \coordinate (A) at (-1.25,0); \coordinate (B) at (1.25,0);"
        f"\\coordinate (E) at ({E_v5[0]:.3f},{E_v5[1]:.3f});"
        r"\draw[ink] (A)--(B)--(E)--cycle;"
        + right_angle_mark(E_v5, (-1.25, 0.0), (1.25, 0.0), 0.16)
        + r"\foreach \p in {O,A,B,E}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=1pt] at (O) {$O$};"
        r"\node[below left=1pt] at (A) {$A$};"
        r"\node[below right=1pt] at (B) {$B$};"
        r"\node[above right=1pt] at (E) {$E$};"
        r"\end{tikzpicture}"
    )

    # Bài 6 (sgk-9.13): A at 110°, B at 210°, C at -30° — put O label to left of O (clear of OA, OB, OC)
    tikz_b6 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.25);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at {pt(1.25, 110)};"
        f"\\coordinate (B) at {pt(1.25, 210)};"
        f"\\coordinate (C) at {pt(1.25, -30)};"
        r"\draw[ink] (A)--(B)--(C)--cycle;"
        r"\draw[ink, dashed] (O)--(B) (O)--(C) (O)--(A);"
        r"\foreach \p in {O,A,B,C}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[left=3pt] at (O) {$O$};"
        r"\node[above=1pt] at (A) {$A$};"
        r"\node[below left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$};"
        r"\node[brand] at (-90:0.44) {$120^\circ$};"
        r"\end{tikzpicture}"
    )

    # Bài 8 (v10-chuong-my-l4-2025-IV2)
    tikz_b8 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.25);"
        r"\coordinate (O) at (0,0); \coordinate (P) at (-1.25,0); \coordinate (Q) at (1.25,0); \coordinate (D) at (0.625,0);"
        f"\\coordinate (A) at {pt(1.25, 60)};"
        f"\\coordinate (B) at {pt(1.25, -60)};"
        r"\draw[ink] (P)--(Q) (A)--(B) (P)--(A) (P)--(B);"
        r"\draw[ink, dashed] (O)--(A) (O)--(B);"
        + right_angle_mark((0.625, 0.0), (1.25, 0.0), (0.625, 1.0), 0.14)
        + r"\foreach \p in {O,P,Q,D,A,B}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below left=2pt] at (O) {$O$};"
        r"\node[left=1pt] at (P) {$P$}; \node[right=1pt] at (Q) {$Q$};"
        r"\node[below right=1pt] at (D) {$D$};"
        r"\node[above right=1pt] at (A) {$A$}; \node[below right=1pt] at (B) {$B$};"
        r"\end{tikzpicture}"
    )

    # BTVN Bài 12 (sgk-9.3, H.9.8)
    A3 = (1.25 * math.cos(math.radians(130)), 1.25 * math.sin(math.radians(130)))
    B3 = (1.25 * math.cos(math.radians(70)), 1.25 * math.sin(math.radians(70)))
    C3 = (1.25 * math.cos(math.radians(310)), 1.25 * math.sin(math.radians(310)))
    D3 = (1.25 * math.cos(math.radians(210)), 1.25 * math.sin(math.radians(210)))
    X3 = inter(A3, C3, B3, D3)
    tikz_bt12 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.25);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A3[0]:.3f},{A3[1]:.3f});"
        f"\\coordinate (B) at ({B3[0]:.3f},{B3[1]:.3f});"
        f"\\coordinate (C) at ({C3[0]:.3f},{C3[1]:.3f});"
        f"\\coordinate (D) at ({D3[0]:.3f},{D3[1]:.3f});"
        f"\\coordinate (X) at ({X3[0]:.3f},{X3[1]:.3f});"
        r"\draw[ink] (A)--(C) (B)--(D) (A)--(D) (B)--(C);"
        r"\foreach \p in {O,A,B,C,D,X}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$}; \node[above right=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$}; \node[below left=1pt] at (D) {$D$};"
        r"\node[above=2pt] at (X) {$X$};"
        r"\end{tikzpicture}"
    )

    return {
        "slug": "phieu-a-goc-noi-tiep",
        "title": "Bài 27. Góc nội tiếp \\& Cốt lõi Bài 28 (Tam giác vuông nội tiếp đường tròn)",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 1",
        "grade_label": "Lớp 9 • Hình học",
        "class_tier": "C",
        "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "stages": [
            {
                "kind": "review",
                "number": 1,
                "title": "Khám phá",
                "blocks": [
                    {
                        "type": "opener",
                        "title": "MỞ MÀN THỰC TẾ (3--5 phút)",
                        "text": (
                            "Ở Chương V, ta đã biết góc ở tâm có đỉnh trùng với tâm đường tròn và có số đo bằng số đo cung bị chắn; "
                            "còn ở lớp 8, đường trung tuyến ứng với cạnh huyền trong tam giác vuông luôn bằng nửa cạnh huyền.[[br]]"
                            "Khi một điểm $A$ nằm trên đường tròn nhìn dây $BC$ dưới góc $\\widehat{BAC}$ (như cầu thủ đứng trên vòng cung sân bóng nhìn khung thành), "
                            "góc đó liên hệ thế nào với góc ở tâm $\\widehat{BOC}$? Và ba đỉnh của một tam giác vuông nằm trên đường tròn nào?"
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "note",
                        "text": (
                            "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
                            "$\\bullet$\\; Số đo cung nhỏ bằng số đo của góc ở tâm chắn cung đó; số đo nửa đường tròn bằng $180^\\circ$ (Chương V).[[br]]"
                            "$\\bullet$\\; Trong tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền (lớp 8).[[br]]"
                            "$\\bullet$\\; Định lí Pythagore và định lí đảo: tam giác có $a^2+b^2=c^2$ là tam giác vuông tại đỉnh đối diện cạnh $c$ (lớp 8).[[br]]"
                            "$\\bullet$\\; Tổng ba góc trong một tam giác bằng $180^\\circ$; góc ngoài tam giác bằng tổng hai góc trong không kề với nó (lớp 7)."
                        ),
                    },
                ],
                "solution": "",
                "teacher_note": "Mở màn 3--5 phút: hỏi nhanh góc ở tâm chắn cung $80^\\circ$ bằng bao nhiêu, trung tuyến cạnh huyền tam giác vuông dài bao nhiêu rồi dẫn vào hai khái niệm của buổi học.",
            },
            {
                "kind": "concept",
                "number": 2,
                "title": "Kiến thức cần nhớ",
                "blocks": [
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "1. Góc nội tiếp và tính chất",
                        "text": (
                            "\\nhanly{Định nghĩa.} Góc nội tiếp là góc có đỉnh nằm trên đường tròn và hai cạnh chứa hai dây cung của đường tròn đó; "
                            "cung nằm bên trong góc gọi là cung bị chắn.[[br]]"
                            "\\nhanly{Định lí.} Trong một đường tròn, số đo của góc nội tiếp bằng nửa số đo của cung bị chắn: "
                            "$\\widehat{BAC}=\\frac{1}{2}\\text{sđ}\\overset{\\frown}{BC}=\\frac{1}{2}\\widehat{BOC}$.[[br]]"
                            "\\nhanly{Hệ quả quan trọng.} Các góc nội tiếp cùng chắn một cung (hoặc chắn hai cung bằng nhau) thì bằng nhau.[[br]]"
                            "Góc nội tiếp chắn nửa đường tròn là góc vuông ($90^\\circ$).[[br]]"
                            "\\textit{(SGK Toán 9 tập hai, Bài 27, tr.68--70)}"
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly1, "caption": "", "pos": "right"},
                    },
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "2. Đường tròn ngoại tiếp tam giác vuông và hình chữ nhật",
                        "text": (
                            "\\nhanly{Tam giác vuông.} Tam giác $ABC$ vuông tại $A$ thì ba đỉnh $A$, $B$, $C$ cùng thuộc đường tròn đường kính $BC$ "
                            "(tâm là trung điểm $O$ của cạnh huyền $BC$, bán kính $R = \\frac{BC}{2}$).[[br]]"
                            "\\nhanly{Hình chữ nhật, hình vuông.} Bốn đỉnh của hình chữ nhật (hoặc hình vuông) cùng thuộc một đường tròn có tâm là giao điểm hai đường chéo, "
                            "bán kính bằng nửa độ dài đường chéo.[[br]]"
                            "\\textit{(SGK Toán 9 tập hai, Bài 28, tr.73 \\& Bài 29, tr.82)}"
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly2, "caption": "", "pos": "right"},
                    },
                ],
                "teacher_note": "5 phút: chốt rõ 2 điều kiện góc nội tiếp, nhấn mạnh góc chắn nửa đường tròn = $90^\\circ$ và khuôn ngắn gọn: $\\triangle ABC$ vuông tại $A \\Rightarrow A, B, C$ thuộc đường tròn đường kính $BC$.",
            },
            {
                "kind": "practice1",
                "number": 3,
                "title": "Luyện tập 1 — Nhận biết",
                "blocks": [
                    {
                        "type": "para",
                        "text": (
                            "\\textbf{Đích của buổi học:} Bài 8 — vận dụng góc nội tiếp cùng chắn cung và góc chắn nửa đường tròn để tính góc $\\widehat{APB}$, "
                            "đồng thời trình bày chuẩn bài chứng minh ba đỉnh tam giác vuông cùng thuộc một đường tròn (Bài 7).[[br]]"
                            "Mạch 1--2 luyện nhận diện góc nội tiếp, góc $90^\\circ$ chắn nửa đường tròn và tính nhanh bán kính $R$; Mạch 3--4 luyện các bài tự luận dẫn tới Bài 8."
                        ),
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 1. Nhận dạng góc nội tiếp và tính góc một bước"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            centered_fig(
                                r"\textbf{Ví dụ 1.} Trong các góc $A$, $B$, $C$, $D$ ở Hình 1, góc nào là góc nội tiếp, góc nào không phải góc nội tiếp của đường tròn vẽ trong hình? Vì sao? [[nguon:SGK Toán 9 tập hai, Bài 27, Ví dụ 1]]",
                                tikz_vd1, "Hình 1", max_h="2.7cm", max_w=r"0.95\linewidth"
                            )
                            + r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                            r"$\bullet$\; Hình a): góc $A$ [[fill:là góc nội tiếp]] vì đỉnh $A$ nằm trên đường tròn và hai cạnh chứa hai dây cung.[[br]]"
                            r"$\bullet$\; Hình b): góc $B$ [[fill:không phải góc nội tiếp]] vì đỉnh $B$ nằm bên trong đường tròn.[[br]]"
                            r"$\bullet$\; Hình c): góc $C$ [[fill:không phải góc nội tiếp]] vì một cạnh không chứa dây cung của đường tròn.[[br]]"
                            r"$\bullet$\; Hình d): góc $D$ [[fill:không phải góc nội tiếp]] vì đỉnh $D$ nằm bên ngoài đường tròn.[[br]]"
                            r"Vậy chỉ có góc $A$ ở Hình a) là góc nội tiếp."
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 1.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            "Xét tính Đúng/Sai của hai khẳng định sau: [[nguon:SGK Toán 9 tập hai, Bài 27, Bài tập 9.1]][[br]]"
                            "a) [NB] Hai góc nội tiếp bằng nhau thì chắn cùng một cung.[[br]]"
                            "b) [NB] Góc nội tiếp nhỏ hơn $90^\\circ$ có số đo bằng nửa số đo của góc ở tâm chắn cùng một cung."
                        ),
                        "solution": (
                            "a) \\textbf{Sai} (hai góc nội tiếp bằng nhau có thể chắn hai cung khác nhau nhưng bằng nhau).[[br]]"
                            "b) \\textbf{Đúng} (theo định lí số đo góc nội tiếp).[[br]]"
                            "Vậy a) Sai, b) Đúng."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 2.} Cho đường tròn $(O)$ và các điểm $A$, $B$, $C$, $D$ trên $(O)$ như Hình 2. Biết rằng $\widehat{BAC}=60^\circ$, hãy tính số đo của các góc $\widehat{BOC}$ và $\widehat{BDC}$. [[nguon:SGK Toán 9 tập hai, Bài 27, Ví dụ 2]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Trong $(O)$, góc nội tiếp $\widehat{BAC}$ và góc ở tâm $\widehat{BOC}$ cùng chắn cung nhỏ $BC$:[[br]]"
                                r"$\Rightarrow \widehat{BOC} = 2\widehat{BAC} = 2\cdot [[fill:60^\circ]] = [[fill:120^\circ]]$.[[br]]"
                                r"Hai góc nội tiếp $\widehat{BDC}$ và $\widehat{BAC}$ cùng chắn cung nhỏ $BC$:[[br]]"
                                r"$\Rightarrow \widehat{BDC} = [[fill:\widehat{BAC}]] = [[fill:60^\circ]]$.[[br]]"
                                r"Vậy $\widehat{BOC} = 120^\circ$ và $\widehat{BDC} = 60^\circ$.",
                                tikz_vd2, "Hình 2", max_h="3.4cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 2.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB4",
                        "statement": (
                            "[NB] Khẳng định nào sau đây là đúng? [[nguon:SGK Toán 9 tập hai, Bài tập cuối chương IX, Câu 9.37]][[br]]"
                            "\\hspace*{1.4em}A. Góc nội tiếp có số đo bằng số đo cung bị chắn.[[br]]"
                            "\\hspace*{1.4em}B. Góc có hai cạnh chứa các dây cung của đường tròn là góc nội tiếp đường tròn đó.[[br]]"
                            "\\hspace*{1.4em}C. Góc nội tiếp có số đo bằng một nửa số đo cung bị chắn.[[br]]"
                            "\\hspace*{1.4em}D. Góc có đỉnh nằm trên đường tròn là góc nội tiếp đường tròn đó."
                        ),
                        "solution": "Theo định lí góc nội tiếp, số đo góc nội tiếp bằng nửa số đo cung bị chắn.[[br]]Vậy chọn C.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 3.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB4",
                        "statement": (
                            "[NB] Cho đường tròn $(O; R)$ có đường kính $CD$ và điểm $M$ nằm trên đường tròn $(O)$ ($M$ khác $C$, $D$). "
                            "Khẳng định nào sau đây đúng? [[nguon:HK1 phường Giảng Võ, 2025--2026, Bài IV.2b]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.24\\linewidth][l]{A. $\\widehat{CMD}=60^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{B. $\\widehat{CMD}=90^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{C. $\\widehat{CMD}=120^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{D. $\\widehat{MCD}=90^\\circ$.}"
                        ),
                        "solution": "$\\widehat{CMD}$ là góc nội tiếp chắn nửa đường tròn đường kính $CD \\Rightarrow \\widehat{CMD}=90^\\circ$.[[br]]Vậy chọn B.",
                        "hints": [],
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 2. Bán kính đường tròn ngoại tiếp tam giác vuông"},
                    {
                        "type": "problem",
                        "label": "Bài 4.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB1",
                        "statement": (
                            "[NB] Cho đường tròn $(O)$ ngoại tiếp tam giác $ABC$. Tính bán kính của $(O)$, biết rằng $ABC$ là tam giác vuông cân tại $A$ "
                            "và có độ dài cạnh bên bằng $2\\sqrt{2}$ cm. [[nguon:SGK Toán 9 tập hai, Bài 28, Bài tập 9.7]]"
                        ),
                        "solution": (
                            "$\\triangle ABC$ vuông cân tại $A \\Rightarrow AB = AC = 2\\sqrt{2}$ cm.[[br]]"
                            "Theo định lí Pythagore: $BC = \\sqrt{AB^2 + AC^2} = \\sqrt{8 + 8} = 4$ (cm).[[br]]"
                            "$R = \\dfrac{BC}{2} = 2$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy bán kính của $(O)$ là $2$ cm."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 5.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho tam giác $ABC$ vuông tại $A$ có $AB = 6$ cm và cạnh huyền $BC = 10$ cm. "
                            "Tính bán kính $R$ của đường tròn ngoại tiếp tam giác $ABC$. [[nguon:GK1 THCS Ngọc Lâm, 2024--2025, Mã T901, Bài 4.2]]"
                        ),
                        "solution": (
                            "$\\triangle ABC$ vuông tại $A$ có cạnh huyền $BC = 10$ cm $\\Rightarrow R = \\dfrac{BC}{2} = 5$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy bán kính đường tròn ngoại tiếp tam giác $ABC$ là $5$ cm."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 22 phút: Ví dụ 1 làm mẫu cho Bài 1; Ví dụ 2 dẫn sang Bài 2--5 (trả lời miệng / viết nhanh đáp số).",
            },
            {
                "kind": "practice2",
                "number": 4,
                "title": "Luyện tập 2 — Thông hiểu, vận dụng",
                "blocks": [
                    {"type": "para", "variant": "heading", "text": "Mạch 3. Tính góc trong tam giác nội tiếp đường tròn"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 3.} Cho các điểm $A$, $B$, $C$ thuộc đường tròn $(O)$ như Hình 3. Tính số đo các góc của tam giác $ABC$, biết rằng $\widehat{AOB}=120^\circ$, $\widehat{BOC}=80^\circ$. [[nguon:SGK Toán 9 tập hai, Bài 27, Bài tập 9.2]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Xét đường tròn $(O)$:[[br]]"
                                r"$\widehat{ACB} = \dfrac{1}{2}\widehat{AOB} = [[fill:60^\circ]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"$\widehat{BAC} = \dfrac{1}{2}\widehat{BOC} = [[fill:40^\circ]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"$\triangle ABC$ có $\widehat{ABC} = 180^\circ - (\widehat{BAC}+\widehat{ACB}) = [[fill:80^\circ]]$.[[br]]"
                                r"Vậy $\widehat{BAC}=40^\circ$, $\widehat{ABC}=80^\circ$, $\widehat{ACB}=60^\circ$.",
                                tikz_vd3, "Hình 3", max_h="3.5cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 6.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB5+TH1",
                        "statement": (
                            side_by_side(
                                r"Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ như Hình 4 (tâm $O$ nằm trong tam giác $ABC$). Biết rằng $\widehat{BOC}=120^\circ$ và $\widehat{OCA}=20^\circ$. [[nguon:SGK Toán 9 tập hai, Luyện tập chung, Bài tập 9.13]]",
                                r"a) [NB] Tính số đo góc $\widehat{BAC}$.[[br]]"
                                r"b) [TH] Tính số đo các góc $\widehat{ACB}$ và $\widehat{ABC}$ của tam giác $ABC$.",
                                tikz_b6, "Hình 4", max_h="3.5cm"
                            )
                        ),
                        "solution": (
                            "a) Trong $(O)$, góc nội tiếp $\\widehat{BAC}$ và góc ở tâm $\\widehat{BOC}$ cùng chắn cung nhỏ $BC$:[[br]]"
                            "$\\Rightarrow \\widehat{BAC} = \\dfrac{1}{2}\\widehat{BOC} = 60^\\circ$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "b) $\\triangle OBC$ cân tại $O$ ($OB=OC$), $\\widehat{BOC}=120^\\circ \\Rightarrow \\widehat{OCB} = \\dfrac{180^\\circ - 120^\\circ}{2} = 30^\\circ$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "$\\widehat{ACB} = \\widehat{OCA} + \\widehat{OCB} = 20^\\circ + 30^\\circ = 50^\\circ$.[[br]]"
                            "$\\triangle ABC$ có $\\widehat{ABC} = 180^\\circ - (60^\\circ + 50^\\circ) = 70^\\circ$.[[br]]"
                            "Vậy $\\widehat{BAC} = 60^\\circ$, $\\widehat{ACB} = 50^\\circ$, $\\widehat{ABC} = 70^\\circ$."
                        ),
                        "hints": [
                            "Tam giác $OBC$ là tam giác gì? Tính $\\widehat{OCB}$ từ $\\widehat{BOC} = 120^\\circ$.",
                            "Cộng $\\widehat{OCA}$ và $\\widehat{OCB}$ để tìm $\\widehat{ACB}$, rồi dùng tổng ba góc tam giác $ABC$.",
                        ],
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 4. Chứng minh tam giác vuông và ba điểm cùng thuộc đường tròn"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            r"\textbf{Ví dụ 4.} Cho tam giác $ABC$ có độ dài ba cạnh $AC = 3$ cm, $AB = 4$ cm và $BC = 5$ cm. Chứng tỏ tam giác $ABC$ vuông và xác định bán kính đường tròn ngoại tiếp tam giác đó. [[nguon:SGK Toán 9 tập hai, Bài 28, Luyện tập 1]][[br]]"
                            r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                            r"Ta có $AC^2 + AB^2 = 3^2 + 4^2 = [[fill:25]]$ và $BC^2 = [[fill:5^2]] = AC^2 + AB^2$.[[br]]"
                            r"Theo định lí Pythagore đảo $\Rightarrow \triangle ABC$ vuông tại $[[fill:A]]$.[[br]]"
                            r"$\Rightarrow$ Đường tròn ngoại tiếp $\triangle ABC$ nhận cạnh huyền $[[fill:BC]]$ làm đường kính, bán kính $R = \dfrac{BC}{2} = [[fill:2{,}5]]$ (cm).\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            r"Vậy bán kính đường tròn ngoại tiếp tam giác $ABC$ là $2{,}5$ cm."
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 7.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB6+TH2",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ vuông tại $A$ có cạnh huyền $BC = 5$ cm. [[nguon:GK1 THCS Ngọc Lâm, 2025--2026, mã T901, Bài 4.2b]][[br]]"
                            "a) [NB] Xác định tâm và bán kính đường tròn ngoại tiếp tam giác $ABC$.[[br]]"
                            "b) [TH] Chứng minh ba điểm $A$, $B$, $C$ cùng thuộc một đường tròn."
                        ),
                        "solution": (
                            "a) Tâm là trung điểm của cạnh huyền $BC$, bán kính $R = \\dfrac{BC}{2} = 2{,}5$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "b) $\\triangle ABC$ vuông tại $A \\Rightarrow A, B, C$ cùng thuộc đường tròn đường kính $BC$ (tâm là trung điểm cạnh $BC$, bán kính $R = 2{,}5$ cm).[[br]]"
                            "Vậy ba điểm $A$, $B$, $C$ cùng thuộc đường tròn đường kính $BC$, bán kính $2{,}5$ cm."
                        ),
                        "hints": [
                            "Vẽ tam giác $ABC$ vuông tại $A$ rồi áp dụng kết quả đường tròn ngoại tiếp tam giác vuông.",
                        ],
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 5.} Cho nửa đường tròn $(O)$ đường kính $AB$ và điểm $E$ nằm trên nửa đường tròn ($E$ khác $A$ và $B$) như Hình 5. Chứng minh tam giác $AEB$ vuông. [[nguon:HK1 Phòng GD\&ĐT Thanh Trì, 2024--2025, Bài IV.2a]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Xét nửa đường tròn $(O)$ đường kính $[[fill:AB]]$:[[br]]"
                                r"$E \in (O)$ ($E \neq A, B$) $\Rightarrow \widehat{AEB}$ là góc nội tiếp chắn [[fill:nửa đường tròn]].[[br]]"
                                r"$\Rightarrow \widehat{AEB} = [[fill:90^\circ]]$.[[br]]"
                                r"Vậy tam giác $AEB$ vuông tại $E$.",
                                tikz_vd5, "Hình 5", max_h="2.8cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 8.",
                        "level": 3,
                        "tier": "onclass",
                        "dang_id": "NB5+VD1",
                        "statement": (
                            side_by_side(
                                r"Cho đường tròn $(O; R)$ đường kính $PQ$. Gọi $D$ là trung điểm của đoạn $OQ$. Từ $D$ kẻ dây $AB$ của đường tròn $(O)$ vuông góc với đường kính $PQ$ (Hình 6). [[nguon:Thi thử vào 10 lần 4 Phòng GD\&ĐT Chương Mỹ, 2025--2026, Bài IV.2b]]",
                                r"a) [NB] Tính tỉ số $\dfrac{OD}{OA}$ và số đo góc $\widehat{AOD}$.[[br]]"
                                r"b) [VD] Tính số đo góc $\widehat{APB}$.",
                                tikz_b8, "Hình 6", max_h="3.5cm"
                            )
                        ),
                        "solution": (
                            "a) $D$ là trung điểm $OQ \\Rightarrow OD = \\dfrac{R}{2}$, còn $OA = R$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "$\\triangle ODA$ vuông tại $D$ có $\\cos\\widehat{AOD} = \\dfrac{OD}{OA} = \\dfrac{1}{2} \\Rightarrow \\widehat{AOD} = 60^\\circ$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "b) Tương tự, $\\triangle ODB$ vuông tại $D$ có $\\cos\\widehat{BOD} = \\dfrac{OD}{OB} = \\dfrac{1}{2} \\Rightarrow \\widehat{BOD} = 60^\\circ$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "$\\Rightarrow \\widehat{AOB} = \\widehat{AOD} + \\widehat{BOD} = 60^\\circ + 60^\\circ = 120^\\circ$.[[br]]"
                            "Trong $(O)$, góc nội tiếp $\\widehat{APB}$ và góc ở tâm $\\widehat{AOB}$ cùng chắn cung nhỏ $AB$:[[br]]"
                            "$\\Rightarrow \\widehat{APB} = \\dfrac{1}{2}\\widehat{AOB} = 60^\\circ$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $\\widehat{APB} = 60^\\circ$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 48 phút: Ví dụ 3 dẫn sang Bài 6; Ví dụ 4 dẫn sang Bài 7 (HS tự vẽ hình); Ví dụ 5 dẫn sang Bài 8 (HS tự giải như đi thi).",
            },
            {
                "kind": "reflection",
                "number": 5,
                "title": "Tổng kết",
                "blocks": [
                    {
                        "type": "mindmap",
                        "caption": "Điền các ô trống để tự tóm tắt buổi học",
                        "root": "Góc nội tiếp \\& ĐT ngoại tiếp $\\triangle$ vuông",
                        "branches": [
                            {
                                "label": "Góc nội tiếp",
                                "children": [
                                    {"label": "Đỉnh nằm trên [[blank:1.8cm]]"},
                                    {"label": "Số đo bằng [[blank:1.5cm]] số đo cung bị chắn"},
                                ],
                            },
                            {
                                "label": "Hệ quả",
                                "children": [
                                    {"label": "Cùng chắn 1 cung thì [[blank:1.6cm]]"},
                                    {"label": "Chắn nửa đường tròn bằng [[blank:1.2cm]]"},
                                ],
                            },
                            {
                                "label": "$\\triangle$ vuông / HCN",
                                "children": [
                                    {"label": "Tâm là [[blank:1.8cm]] cạnh huyền"},
                                    {"label": "Bán kính $R = [[blank:1.5cm]]$"},
                                ],
                            },
                        ],
                    },
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                    {
                        "type": "problem",
                        "label": "Bài 9.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB2",
                        "statement": (
                            "[NB] Góc nội tiếp nhỏ hơn hoặc bằng $90^\\circ$ có số đo [[nguon:Đề kiểm tra HK1 Toán 9, Đề 2, Câu 7]][[br]]"
                            "\\hspace*{1.4em}A. bằng số đo góc ở tâm.[[br]]"
                            "\\hspace*{1.4em}B. bằng nửa số đo góc ở tâm cùng chắn cung đó.[[br]]"
                            "\\hspace*{1.4em}C. bằng số đo cung bị chắn.[[br]]"
                            "\\hspace*{1.4em}D. bằng nửa số đo cung lớn."
                        ),
                        "solution": "Góc nội tiếp nhỏ hơn hoặc bằng $90^\\circ$ có số đo bằng nửa số đo góc ở tâm cùng chắn cung đó.[[br]]Vậy chọn B.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 10.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB4",
                        "statement": (
                            "[NB] Trong một đường tròn, cho góc $\\widehat{AMB}$ là góc nội tiếp chắn nửa đường tròn. Khẳng định nào sau đây đúng? [[nguon:Đề kiểm tra HK1 Toán 9, Đề 1, Câu 5]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.24\\linewidth][l]{A. $\\widehat{AMB}$ là góc nhọn.}"
                            "\\makebox[0.24\\linewidth][l]{B. $\\widehat{AMB}=90^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{C. $\\widehat{AMB}$ là góc tù.}"
                            "\\makebox[0.24\\linewidth][l]{D. $\\widehat{AMB}=180^\\circ$.}"
                        ),
                        "solution": "Góc nội tiếp chắn nửa đường tròn bằng $90^\\circ$.[[br]]Vậy chọn B.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 11.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho hình chữ nhật $ABCD$ có hai kích thước $AB = 3$ cm, $AD = 4$ cm. Tính bán kính $R$ của đường tròn ngoại tiếp hình chữ nhật $ABCD$. [[nguon:SGK Toán 9 tập hai, Bài 29, Ví dụ 3]]"
                        ),
                        "solution": (
                            "Theo định lí Pythagore trong $\\triangle ABD$ vuông tại $A$: $BD = \\sqrt{3^2 + 4^2} = 5$ (cm).[[br]]"
                            "Bán kính đường tròn ngoại tiếp là $R = \\dfrac{BD}{2} = 2{,}5$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $R = 2{,}5$ cm."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 12.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB5+TH1",
                        "statement": (
                            side_by_side(
                                r"Cho đường tròn $(O)$ và hai dây cung $AC$, $BD$ cắt nhau tại $X$ (Hình 7). Biết rằng $\widehat{ADB}=30^\circ$ và $\widehat{DBC}=50^\circ$. [[nguon:SGK Toán 9 tập hai, Bài 27, Bài tập 9.3]]",
                                r"a) [NB] Tính số đo góc $\widehat{ACB}$.[[br]]"
                                r"b) [TH] Tính số đo góc $\widehat{AXB}$.",
                                tikz_bt12, "Hình 7", max_h="3.4cm"
                            )
                        ),
                        "solution": (
                            "a) Trong $(O)$, hai góc nội tiếp $\\widehat{ACB}$ và $\\widehat{ADB}$ cùng chắn cung nhỏ $AB \\Rightarrow \\widehat{ACB} = \\widehat{ADB} = 30^\\circ$.[[br]]"
                            "b) $\\widehat{AXB}$ là góc ngoài tại đỉnh $X$ của $\\triangle XBC \\Rightarrow \\widehat{AXB} = \\widehat{DBC} + \\widehat{ACB} = 50^\\circ + 30^\\circ = 80^\\circ$.[[br]]"
                            "Vậy $\\widehat{ACB} = 30^\\circ$ và $\\widehat{AXB} = 80^\\circ$."
                        ),
                        "hints": [
                            "Góc $\\widehat{AXB}$ là góc ngoài tại đỉnh $X$ của tam giác nào?",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 13.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "TH2",
                        "statement": (
                            "[TH] Tính diện tích của một hình chữ nhật, biết rằng hình chữ nhật đó có chiều dài gấp hai lần chiều rộng "
                            "và bán kính đường tròn ngoại tiếp bằng $2{,}5$ cm. [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.22]]"
                        ),
                        "solution": (
                            "Gọi chiều rộng là $x$ (cm, $x > 0$) $\\Rightarrow$ chiều dài là $2x$ (cm).[[br]]"
                            "Đường chéo hình chữ nhật bằng đường kính đường tròn ngoại tiếp: $2R = 5$ (cm).[[br]]"
                            "Theo định lí Pythagore: $x^2 + (2x)^2 = 5^2 \\Rightarrow 5x^2 = 25 \\Rightarrow x^2 = 5$.[[br]]"
                            "Diện tích hình chữ nhật là $S = x\\cdot 2x = 2x^2 = 10$ (cm$^2$).[[br]]"
                            "Vậy diện tích hình chữ nhật là $10$ cm$^2$."
                        ),
                        "hints": [
                            "Độ dài đường chéo hình chữ nhật bằng bao nhiêu lần bán kính $R = 2{,}5$ cm?",
                            "Đặt chiều rộng là $x$, áp dụng định lí Pythagore tìm $x^2$ rồi suy ra diện tích $2x^2$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 14.",
                        "level": 3,
                        "tier": "btvn",
                        "dang_id": "VD2",
                        "draw": True,
                        "statement": (
                            "[VD] Cho hình thoi $ABCD$ có các cạnh bằng $3$ cm. Gọi $M$, $N$, $P$, $Q$ lần lượt là trung điểm của $AB$, $BC$, $CD$, $DA$. "
                            "Chứng tỏ rằng tứ giác $MNPQ$ là hình chữ nhật và tìm bán kính đường tròn ngoại tiếp của tứ giác đó. [[nguon:SGK Toán 9 tập hai, Bài 29, Luyện tập 2]]"
                        ),
                        "solution": (
                            "$MN$ là đường trung bình của $\\triangle ABC \\Rightarrow MN \\parallel AC$, $MN = \\dfrac{AC}{2}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "$QP$ là đường trung bình của $\\triangle ADC \\Rightarrow QP \\parallel AC$, $QP = \\dfrac{AC}{2}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "$\\Rightarrow MN \\parallel QP$ và $MN = QP \\Rightarrow MNPQ$ là hình bình hành.[[br]]"
                            "Tương tự $MQ \\parallel BD$; hình thoi $ABCD$ có $AC \\perp BD \\Rightarrow MN \\perp MQ \\Rightarrow MNPQ$ là hình chữ nhật.[[br]]"
                            "Gọi $O = AC \\cap BD$. Theo định lí Pythagore trong $\\triangle AOB$ vuông tại $O$: $OA^2 + OB^2 = AB^2 = 9$.[[br]]"
                            "Theo định lí Pythagore trong $\\triangle QMN$ vuông tại $M$: $QN^2 = MN^2 + MQ^2 = OA^2 + OB^2 = 9 \\Rightarrow QN = 3$ (cm).[[br]]"
                            "$R = \\dfrac{QN}{2} = 1{,}5$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $MNPQ$ là hình chữ nhật và bán kính đường tròn ngoại tiếp là $1{,}5$ cm."
                        ),
                        "hints": [],
                    },
                ],
                "solution": "Đáp án sơ đồ tư duy: đường tròn · nửa · bằng nhau · $90^\\circ$ · trung điểm · $\\frac{\\text{cạnh huyền}}{2}$.",
                "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. BTVN Bài 9--14 in thành phiếu riêng, khoảng 40 phút.",
            },
        ],
    }


def build_phieu_b():
    A_t1 = (1.15 * math.cos(math.radians(125)), 1.15 * math.sin(math.radians(125)))
    C_t1 = (1.15 * math.cos(math.radians(-65)), 1.15 * math.sin(math.radians(-65)))
    B_t1, D_t1 = (-1.15, 0.0), (1.15, 0.0)
    tikz_ly1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink, dashed] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0); \coordinate (B) at (-1.15,0); \coordinate (D) at (1.15,0);"
        f"\\coordinate (A) at ({A_t1[0]:.3f},{A_t1[1]:.3f});"
        f"\\coordinate (C) at ({C_t1[0]:.3f},{C_t1[1]:.3f});"
        r"\draw[ink] (B)--(A)--(D)--(C)--cycle (B)--(D);"
        + right_angle_mark(A_t1, B_t1, D_t1, 0.16)
        + right_angle_mark(C_t1, B_t1, D_t1, 0.16)
        + r"\foreach \p in {O,A,B,C,D}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[above right=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$}; \node[left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$}; \node[right=1pt] at (D) {$D$};"
        r"\end{tikzpicture}"
    )

    B2, C2 = (-1.2, 0.0), (1.2, 0.0)
    E2 = (1.2 * math.cos(math.radians(52)), 1.2 * math.sin(math.radians(52)))
    F2 = (1.2 * math.cos(math.radians(142)), 1.2 * math.sin(math.radians(142)))
    A2 = inter(B2, F2, C2, E2)
    tikz_ly2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink, dashed] (0,0) circle (1.2);"
        r"\coordinate (M) at (0,0); \coordinate (B) at (-1.2,0); \coordinate (C) at (1.2,0);"
        f"\\coordinate (A) at ({A2[0]:.3f},{A2[1]:.3f});"
        f"\\coordinate (E) at ({E2[0]:.3f},{E2[1]:.3f});"
        f"\\coordinate (F) at ({F2[0]:.3f},{F2[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (B)--(E) (C)--(F);"
        + right_angle_mark(E2, B2, C2, 0.15)
        + right_angle_mark(F2, C2, B2, 0.15)
        + r"\foreach \p in {M,A,B,C,E,F}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (M) {$M$};"
        r"\node[above=1pt] at (A) {$A$}; \node[below left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$}; \node[right=1pt] at (E) {$E$}; \node[left=1pt] at (F) {$F$};"
        r"\end{tikzpicture}"
    )

    ang_p = math.degrees(math.atan2(1.6, -1.0))
    ang_m = 2 * ang_p - 180.0
    M_dd = (1.0 * math.cos(math.radians(ang_m)), 1.0 * math.sin(math.radians(ang_m)))
    tikz_vd3 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.0);"
        r"\coordinate (O) at (0,0); \coordinate (A) at (-1,0); \coordinate (B) at (1,0); \coordinate (P) at (-1,1.6);"
        f"\\coordinate (M) at ({M_dd[0]:.3f},{M_dd[1]:.3f});"
        r"\draw[ink] (A)--(B) (-1,-0.3)--(-1,1.9) (P)--(M) (O)--(M) (O)--(P);"
        + right_angle_mark((-1.0, 0.0), (0.0, 0.0), (-1.0, 1.6), 0.15)
        + right_angle_mark(M_dd, (0.0, 0.0), (-1.0, 1.6), 0.15)
        + r"\foreach \p in {O,A,B,P,M}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (O) {$O$}; \node[below left=1pt] at (A) {$A$}; \node[below right=1pt] at (B) {$B$};"
        r"\node[above left=1pt] at (P) {$P$}; \node[above right=1pt] at (M) {$M$}; \node[left=1pt] at (-1,1.85) {$x$};"
        r"\end{tikzpicture}"
    )

    th_ai = math.atan2(0.55, 0.6)
    D_tv = (1.2 * math.cos(2 * th_ai), 1.2 * math.sin(2 * th_ai))
    tikz_vd4 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (1.2,0) arc[start angle=0, end angle=180, radius=1.2];"
        r"\coordinate (O) at (0,0); \coordinate (A) at (-1.2,0); \coordinate (B) at (1.2,0);"
        r"\coordinate (M) at (-0.6,0); \coordinate (C) at (-0.6,1.039); \coordinate (I) at (-0.6,0.55);"
        f"\\coordinate (D) at ({D_tv[0]:.3f},{D_tv[1]:.3f});"
        r"\draw[ink] (A)--(B) (M)--(C) (A)--(D) (B)--(D) (B)--(I);"
        + right_angle_mark((-0.6, 0.0), (1.2, 0.0), (-0.6, 1.039), 0.14)
        + right_angle_mark(D_tv, (-1.2, 0.0), (1.2, 0.0), 0.14)
        + r"\foreach \p in {O,A,B,M,C,I,D}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (O) {$O$}; \node[below left=1pt] at (A) {$A$}; \node[below right=1pt] at (B) {$B$};"
        r"\node[below=2pt] at (M) {$M$}; \node[above left=1pt] at (C) {$C$}; \node[left=1pt] at (I) {$I$}; \node[above right=1pt] at (D) {$D$};"
        r"\end{tikzpicture}"
    )

    tikz_b2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink, dashed] (0,0) circle (1.15);"
        r"\coordinate (A) at (-1.15,0); \coordinate (C) at (1.15,0);"
        f"\\coordinate (B) at {pt(1.15, 115)};"
        f"\\coordinate (D) at {pt(1.15, -65)};"
        f"\\coordinate (E) at {pt(1.15, 55)};"
        f"\\coordinate (F) at {pt(1.15, -125)};"
        r"\draw[ink] (A)--(B)--(C)--(D)--cycle;"
        r"\draw[brand] (A)--(E)--(C)--(F)--cycle;"
        r"\draw[ink, dashed] (A)--(C);"
        r"\foreach \p in {A,B,C,D,E,F}{\fill[ink] (\p) circle (1.1pt);}"
        r"\node[left=1pt] at (A) {$A$}; \node[right=1pt] at (C) {$C$};"
        r"\node[above left=1pt] at (B) {$B$}; \node[below right=1pt] at (D) {$D$};"
        r"\node[above right=1pt] at (E) {$E$}; \node[below left=1pt] at (F) {$F$};"
        r"\end{tikzpicture}"
    )

    return {
        "slug": "phieu-b-bon-diem-cung-thuoc-duong-tron-truoc-hk1",
        "title": "Luyện tập trước HK1. Bốn điểm cùng thuộc một đường tròn (Khuôn Câu IV.2a)",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 2",
        "grade_label": "Lớp 9 • Hình học",
        "class_tier": "C",
        "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "stages": [
            {
                "kind": "review",
                "number": 1,
                "title": "Khám phá",
                "blocks": [
                    {
                        "type": "opener",
                        "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                        "text": (
                            "Trả lời nhanh các câu hỏi ôn lại Bài 27 và Bài 28:[[br]]"
                            "1) Đường tròn $(O)$ đường kính $AB$, điểm $M \\in (O)$ ($M$ khác $A$, $B$). Số đo góc $\\widehat{AMB}$ bằng bao nhiêu?[[br]]"
                            "2) Tam giác $ABC$ vuông tại $A$ có $AB = 6$ cm, $AC = 8$ cm. Nêu vị trí tâm và bán kính đường tròn ngoại tiếp tam giác $ABC$.[[br]]"
                            "3) Nếu có hai tam giác vuông $\\triangle ABD$ (vuông tại $A$) và $\\triangle CBD$ (vuông tại $C$) có chung cạnh huyền $BD$, thì bốn điểm $A$, $B$, $C$, $D$ có cùng thuộc một đường tròn không?"
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "note",
                        "text": (
                            "\\textbf{Nhắc lại ba nguồn tạo góc $90^\\circ$ thường gặp trong đề thi HK1 và Vào 10.}[[br]]"
                            "$\\bullet$\\; \\textbf{Tiếp tuyến:} $AB$ là tiếp tuyến của $(O)$ tại $B \\Rightarrow AB \\perp OB \\Rightarrow \\widehat{ABO}=90^\\circ$.[[br]]"
                            "$\\bullet$\\; \\textbf{Đường cao / hình chiếu:} $BE \\perp AC$ tại $E \\Rightarrow \\widehat{BEC}=90^\\circ$.[[br]]"
                            "$\\bullet$\\; \\textbf{Góc nội tiếp chắn nửa đường tròn:} $AB$ là đường kính của $(O)$, $D \\in (O) \\Rightarrow \\widehat{ADB}=90^\\circ$."
                        ),
                    },
                ],
                "solution": "1) $\\widehat{AMB}=90^\\circ$. 2) Tâm là trung điểm $BC$, $R = 5$ cm. 3) Có, cùng thuộc đường tròn đường kính $BD$.",
                "teacher_note": "Kiểm tra bài cũ 3--5 phút: hỏi miệng 3 ý để chốt cầu nối từ tam giác vuông sang 4 điểm cùng thuộc đường tròn.",
            },
            {
                "kind": "concept",
                "number": 2,
                "title": "Kiến thức cần nhớ",
                "blocks": [
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "1. Khuôn chứng minh 4 điểm cùng thuộc một đường tròn (chung cạnh huyền)",
                        "text": (
                            "\\nhanly{Nguyên tắc.} Hai tam giác vuông có chung cạnh huyền $BD$ ($\\triangle ABD$ vuông tại $A$ và $\\triangle CBD$ vuông tại $C$) "
                            "thì bốn điểm $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $BD$ (tâm là trung điểm $O$ của $BD$, bán kính $R = \\frac{BD}{2}$).[[br]]"
                            "\\nhanly{Khuôn trình bày 3 dòng chuẩn đi thi.}[[br]]"
                            "$\\triangle ABD$ vuông tại $A \\Rightarrow A, B, D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
                            "$\\triangle CBD$ vuông tại $C \\Rightarrow C, B, D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
                            "Vậy bốn điểm $A, B, C, D$ cùng thuộc đường tròn đường kính $BD$."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly1, "caption": "", "pos": "right"},
                    },
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "2. Mô hình hai đường cao (hai đỉnh kề cùng nhìn cạnh đối dưới góc $90^\\circ$)",
                        "text": (
                            "\\nhanly{Mô hình.} Trong $\\triangle ABC$ có hai đường cao $BE$, $CF$:[[br]]"
                            "$\\triangle BEC$ vuông tại $E \\Rightarrow B, E, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                            "$\\triangle BFC$ vuông tại $F \\Rightarrow B, F, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                            "\\nhanly{Kết luận.} Bốn điểm $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính $BC$ (tâm là trung điểm $M$ của $BC$).[[br]]"
                            "\\textit{(SGK Toán 9 tập hai, Bài 29, tr.80--81)}"
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly2, "caption": "", "pos": "right"},
                    },
                ],
                "teacher_note": "5 phút: chốt khuôn 3 dòng cực gọn — chỉ rõ lí do góc $90^\\circ$, không cần viết dài dòng đường trung tuyến.",
            },
            {
                "kind": "practice1",
                "number": 3,
                "title": "Luyện tập 1 — Nhận biết",
                "blocks": [
                    {
                        "type": "para",
                        "text": (
                            "\\textbf{Đích của buổi học:} Bài 8 — tự vẽ hình và nhận ra hai góc vuông từ hai đường kính vuông góc cùng góc chắn nửa đường tròn để chứng minh trọn vẹn bốn điểm cùng thuộc một đường tròn.[[br]]"
                            "Mạch 1 luyện đọc nhanh hai góc $90^\\circ$ và cạnh huyền chung; Mạch 2--3 luyện trình bày hoàn chỉnh cả ba mô hình thi."
                        ),
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 1. Nhận diện hai góc vuông và đường kính chung"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 1.} Cho tứ giác $ABCD$ có $\widehat{A}=\widehat{C}=90^\circ$ (Hình 1). Hãy giải thích vì sao bốn đỉnh của tứ giác $ABCD$ cùng nằm trên một đường tròn có tâm là trung điểm $O$ của đoạn thẳng $BD$. [[nguon:SGK Toán 9 tập hai, Bài 29, HĐ1]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$\triangle ABD$ vuông tại $[[fill:A]] \Rightarrow A, B, D$ cùng thuộc đường tròn đường kính $[[fill:BD]]$.[[br]]"
                                r"$\triangle CBD$ vuông tại $[[fill:C]] \Rightarrow C, B, D$ cùng thuộc đường tròn đường kính $[[fill:BD]]$.[[br]]"
                                r"Vậy bốn đỉnh $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $BD$ (tâm là trung điểm $O$ của $BD$).",
                                tikz_ly1, "Hình 1", max_h="3.2cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 1.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            side_by_side(
                                r"[NB] Khẳng định sau Đúng hay Sai? Nếu hai hình chữ nhật $ABCD$ và $AECF$ có chung đường chéo $AC$ (Hình 2) thì sáu đỉnh $A$, $B$, $C$, $D$, $E$, $F$ cùng nằm trên một đường tròn đường kính $AC$. [[nguon:SGK Toán 9 tập hai, Bài 29, Thử thách nhỏ 2]]",
                                r"Trả lời Đúng hoặc Sai và nêu vị trí tâm đường tròn đó.",
                                tikz_b2, "Hình 2", max_h="3.1cm"
                            )
                        ),
                        "solution": (
                            "Cả hai hình chữ nhật $ABCD$ và $AECF$ đều nội tiếp đường tròn đường kính $AC$ (tâm là trung điểm $AC$).[[br]]"
                            "Vậy khẳng định \\textbf{Đúng}; tâm đường tròn là trung điểm $AC$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 2.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            "[NB] Từ điểm $A$ nằm ngoài đường tròn $(O)$, kẻ hai tiếp tuyến $AB$, $AC$ tới $(O)$ ($B$, $C$ là hai tiếp điểm). "
                            "Để chứng minh bốn điểm $A$, $B$, $O$, $C$ cùng thuộc một đường tròn, ta sử dụng hai góc vuông nào? [[nguon:HK1 TH\\&THCS Ngôi Sao Hà Nội, 2024--2025, Bài 4.2a]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.45\\linewidth][l]{A. $\\widehat{ABO}=90^\\circ$ và $\\widehat{ACO}=90^\\circ$.}"
                            "\\makebox[0.45\\linewidth][l]{B. $\\widehat{BAC}=90^\\circ$ và $\\widehat{BOC}=90^\\circ$.}[[br]]"
                            "\\hspace*{1.4em}\\makebox[0.45\\linewidth][l]{C. $\\widehat{BAO}=90^\\circ$ và $\\widehat{CAO}=90^\\circ$.}"
                            "\\makebox[0.45\\linewidth][l]{D. $\\widehat{OBC}=90^\\circ$ và $\\widehat{OCB}=90^\\circ$.}"
                        ),
                        "solution": "$AB, AC$ là tiếp tuyến của $(O)$ tại $B, C \\Rightarrow \\widehat{ABO} = \\widehat{ACO} = 90^\\circ$.[[br]]Vậy chọn A.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 3.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Từ điểm $A$ nằm ngoài đường tròn $(O; R)$ vẽ hai tiếp tuyến $AB$, $AC$ tới $(O)$ ($B$, $C$ là hai tiếp điểm). "
                            "Bốn điểm $A$, $B$, $C$, $O$ cùng thuộc đường tròn có đường kính là đoạn thẳng nào? [[nguon:HK1 THCS Phúc Đồng, 2025--2026, mã 901, Bài IV.2a]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.22\\linewidth][l]{A. $BC$.}"
                            "\\makebox[0.22\\linewidth][l]{B. $AB$.}"
                            "\\makebox[0.22\\linewidth][l]{C. $AO$.}"
                            "\\makebox[0.22\\linewidth][l]{D. $AC$.}"
                        ),
                        "solution": "$\\triangle ABO$ vuông tại $B$ và $\\triangle ACO$ vuông tại $C$ có chung cạnh huyền $AO$.[[br]]Vậy chọn C.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 4.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho đường tròn $(O)$ đường kính $AB$. Kẻ tiếp tuyến $Ax$ với $(O)$. Lấy điểm $C$ thuộc $(O)$ ($AC < CB$), kẻ tiếp tuyến tại $C$ cắt $Ax$ tại $M$. "
                            "Hãy viết tên hai góc vuông dùng để chứng minh bốn điểm $M$, $A$, $C$, $O$ cùng thuộc một đường tròn và nêu tên đường kính của đường tròn đó. [[nguon:HK1 THCS Lý Sơn, 2025--2026, Mã 901, Bài IV.2a]]"
                        ),
                        "solution": (
                            "Hai góc vuông là $\\widehat{MAO} = 90^\\circ$ ($MA$ là tiếp tuyến tại $A$) và $\\widehat{MCO} = 90^\\circ$ ($MC$ là tiếp tuyến tại $C$).[[br]]"
                            "Vậy đường kính của đường tròn đi qua bốn điểm $M$, $A$, $C$, $O$ là $MO$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 5.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB1",
                        "statement": (
                            "Cho hình vuông $ABCD$ có cạnh bằng $4$ cm. [[nguon:SGK Toán 9 tập hai, Luyện tập chung, Bài tập 9.33]][[br]]"
                            "a) [NB] Tính độ dài đường chéo $BD$ của hình vuông $ABCD$.[[br]]"
                            "b) [NB] Tính bán kính $R$ của đường tròn ngoại tiếp hình vuông $ABCD$."
                        ),
                        "solution": (
                            "a) Theo định lí Pythagore trong $\\triangle ABD$ vuông cân tại $A$: $BD = \\sqrt{4^2 + 4^2} = 4\\sqrt{2}$ (cm).[[br]]"
                            "b) $R = \\dfrac{BD}{2} = 2\\sqrt{2}$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $BD = 4\\sqrt{2}$ cm và $R = 2\\sqrt{2}$ cm."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 22 phút: Ví dụ 1 làm mẫu khuôn 3 dòng. Bài 1--3 chọn nhanh Đ/S và trắc nghiệm; Bài 4--5 trả lời ngắn.",
            },
            {
                "kind": "practice2",
                "number": 4,
                "title": "Luyện tập 2 — Thông hiểu, vận dụng",
                "blocks": [
                    {"type": "para", "variant": "heading", "text": "Mạch 2. Ba mô hình chuẩn chứng minh bốn điểm cùng thuộc một đường tròn"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 2 (Mô hình hai đường cao).} Cho tam giác $ABC$ có các đường cao $BE$, $CF$ (Hình 3). Chứng tỏ rằng bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một đường tròn có tâm là trung điểm của cạnh $BC$. [[nguon:SGK Toán 9 tập hai, Bài 29, Luyện tập 1a]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$BE \perp AC \Rightarrow \triangle BEC$ vuông tại $[[fill:E]] \Rightarrow B, E, C$ cùng thuộc đường tròn đường kính $[[fill:BC]]$.[[br]]"
                                r"$CF \perp AB \Rightarrow \triangle BFC$ vuông tại $[[fill:F]] \Rightarrow B, F, C$ cùng thuộc đường tròn đường kính $[[fill:BC]]$.[[br]]"
                                r"Vậy bốn điểm $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính $BC$ (tâm là trung điểm $BC$).",
                                tikz_ly2, "Hình 3", max_h="3.3cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 6.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ có các đường cao $AD$, $BE$, $CF$. [[nguon:SGK Toán 9 tập hai, Luyện tập chung, Bài tập 9.31]][[br]]"
                            "a) [NB] Chỉ ra hai góc vuông liên quan đến bốn điểm $B$, $F$, $E$, $C$ và nêu cạnh huyền chung.[[br]]"
                            "b) [TH] Chứng minh bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một đường tròn."
                        ),
                        "solution": (
                            "a) Hai góc vuông là $\\widehat{BFC} = 90^\\circ$ ($CF \\perp AB$) và $\\widehat{BEC} = 90^\\circ$ ($BE \\perp AC$); cạnh huyền chung là $BC$.[[br]]"
                            "b) $\\triangle BFC$ vuông tại $F \\Rightarrow B, F, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                            "$\\triangle BEC$ vuông tại $E \\Rightarrow B, E, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                            "Vậy bốn điểm $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính $BC$."
                        ),
                        "hints": [
                            "Vẽ hình, chỉ rõ hai tam giác vuông có chung cạnh huyền $BC$.",
                        ],
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 3 (Mô hình hai tiếp tuyến).} Cho đường tròn $(O; R)$ đường kính $AB$. Kẻ tiếp tuyến $Ax$, lấy $P$ trên $Ax$ ($AP > R$). Từ $P$ kẻ tiếp tuyến $PM$ với $(O)$ ($M$ là tiếp điểm) (Hình 4). Chứng minh bốn điểm $A$, $P$, $M$, $O$ cùng thuộc một đường tròn. [[nguon:HK1 THCS Đống Đa, 2025--2026, Bài IV.2a]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$PA$ là tiếp tuyến của $(O)$ tại $A \Rightarrow \widehat{PAO} = [[fill:90^\circ]] \Rightarrow \triangle PAO$ vuông tại $A$.[[br]]"
                                r"$\Rightarrow A, P, O$ cùng thuộc đường tròn đường kính $[[fill:PO]]$.[[br]]"
                                r"$PM$ là tiếp tuyến của $(O)$ tại $M \Rightarrow \widehat{PMO} = [[fill:90^\circ]] \Rightarrow \triangle PMO$ vuông tại $M$.[[br]]"
                                r"$\Rightarrow M, P, O$ cùng thuộc đường tròn đường kính $[[fill:PO]]$.[[br]]"
                                r"Vậy bốn điểm $A$, $P$, $M$, $O$ cùng thuộc đường tròn đường kính $PO$.",
                                tikz_vd3, "Hình 4", max_h="3.4cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 7.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Từ một điểm $M$ nằm ngoài đường tròn $(O; R)$ kẻ hai tiếp tuyến $MA$ và $MB$ ($A$ và $B$ là các tiếp điểm). [[nguon:HK1 THCS Ngô Sĩ Liên, 2025--2026, Bài 5a]][[br]]"
                            "a) [NB] Nêu số đo hai góc $\\widehat{MAO}$ và $\\widehat{MBO}$ kèm lí do.[[br]]"
                            "b) [TH] Chứng minh bốn điểm $M$, $B$, $O$, $A$ cùng thuộc một đường tròn."
                        ),
                        "solution": (
                            "a) $MA, MB$ là tiếp tuyến của $(O)$ tại $A, B \\Rightarrow \\widehat{MAO} = \\widehat{MBO} = 90^\\circ$.[[br]]"
                            "b) $\\triangle MAO$ vuông tại $A \\Rightarrow M, A, O$ cùng thuộc đường tròn đường kính $MO$.[[br]]"
                            "$\\triangle MBO$ vuông tại $B \\Rightarrow M, B, O$ cùng thuộc đường tròn đường kính $MO$.[[br]]"
                            "Vậy bốn điểm $M$, $B$, $O$, $A$ cùng thuộc đường tròn đường kính $MO$."
                        ),
                        "hints": [
                            "Vẽ hình và chỉ ra hai tam giác vuông có chung cạnh huyền $MO$.",
                        ],
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 3. Mô hình góc chắn nửa đường tròn và vận dụng"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 4 (Mô hình góc chắn nửa đường tròn).} Cho nửa đường tròn $(O; R)$ đường kính $AB$ và điểm $M$ là trung điểm của đoạn $OA$. Đường thẳng qua $M$ vuông góc với $AB$ cắt nửa đường tròn tại $C$. Lấy điểm $I$ thuộc đoạn $MC$, tia $AI$ cắt nửa đường tròn tại $D$ (Hình 5). Chứng minh bốn điểm $B$, $D$, $I$, $M$ cùng thuộc một đường tròn. [[nguon:GK2 THCS Trưng Vương, 2024--2025, Bài IV.2a]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$MC \perp AB$ tại $M$, $I \in MC \Rightarrow \widehat{IMB} = [[fill:90^\circ]] \Rightarrow B, M, I$ cùng thuộc đường tròn đường kính $[[fill:IB]]$.[[br]]"
                                r"$D \in (O)$ đường kính $AB \Rightarrow \widehat{ADB} = [[fill:90^\circ]]$ (góc nội tiếp chắn nửa đường tròn).[[br]]"
                                r"$\Rightarrow \triangle IDB$ vuông tại $D \Rightarrow B, D, I$ cùng thuộc đường tròn đường kính $[[fill:IB]]$.[[br]]"
                                r"Vậy bốn điểm $B$, $D$, $I$, $M$ cùng thuộc đường tròn đường kính $IB$.",
                                tikz_vd4, "Hình 5", max_h="3.1cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 8.",
                        "level": 3,
                        "tier": "onclass",
                        "dang_id": "NB4+VD1",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O; R)$, hai đường kính $AB$ và $CD$ vuông góc với nhau. Điểm $M$ bất kì trên cung nhỏ $BC$ ($M$ khác $B$ và $C$). "
                            "Đoạn thẳng $MD$ cắt $AB$ ở $F$. [[nguon:Thi thử vào 10 lần 5 Phòng GD\\&ĐT Chương Mỹ, 2025--2026, Bài IV.2a]][[br]]"
                            "a) [NB] Tính số đo góc $\\widehat{CMD}$ và góc $\\widehat{COF}$.[[br]]"
                            "b) [VD] Chứng minh bốn điểm $O$, $C$, $M$, $F$ cùng thuộc một đường tròn."
                        ),
                        "solution": (
                            "a) $CD$ là đường kính của $(O)$, $M \\in (O) \\Rightarrow \\widehat{CMD} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn).[[br]]"
                            "$AB \\perp CD$ tại $O$, $F \\in AB \\Rightarrow \\widehat{COF} = 90^\\circ$.[[br]]"
                            "b) $F \\in MD \\Rightarrow \\widehat{CMF} = 90^\\circ \\Rightarrow \\triangle CMF$ vuông tại $M \\Rightarrow C, M, F$ cùng thuộc đường tròn đường kính $CF$.[[br]]"
                            "$\\triangle COF$ vuông tại $O \\Rightarrow C, O, F$ cùng thuộc đường tròn đường kính $CF$.[[br]]"
                            "Vậy bốn điểm $O$, $C$, $M$, $F$ cùng thuộc đường tròn đường kính $CF$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 48 phút: Ví dụ 2 dẫn sang Bài 6; Ví dụ 3 dẫn sang Bài 7; Ví dụ 4 dẫn sang Bài 8 (cả 3 bài HS đều tự vẽ hình vào vở/phiếu theo luật cứng).",
            },
            {
                "kind": "reflection",
                "number": 5,
                "title": "Tổng kết",
                "blocks": [
                    {
                        "type": "mindmap",
                        "caption": "Điền các ô trống để tự tóm tắt buổi học",
                        "root": "4 điểm cùng thuộc một đường tròn",
                        "branches": [
                            {
                                "label": "3 nguồn góc $90^\\circ$",
                                "children": [
                                    {"label": "Tiếp tuyến $\\perp$ [[blank:1.5cm]]"},
                                    {"label": "Đường cao / hình chiếu [[blank:1.3cm]]"},
                                    {"label": "Góc chắn [[blank:1.8cm]]"},
                                ],
                            },
                            {
                                "label": "Cách chứng minh",
                                "children": [
                                    {"label": "2 $\\triangle$ vuông chung [[blank:1.8cm]]"},
                                    {"label": "Đường kính là [[blank:1.8cm]]"},
                                ],
                            },
                        ],
                    },
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                    {
                        "type": "problem",
                        "label": "Bài 9.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho tam giác $ABC$ nhọn, đường cao $AH$; kẻ $HD \\perp AB$ tại $D$ và $HE \\perp AC$ tại $E$. "
                            "Bốn điểm $A$, $E$, $H$, $D$ cùng thuộc đường tròn có đường kính là đoạn thẳng nào? [[nguon:HK1 Phòng GD\\&ĐT Chương Mỹ, 2024--2025, Bài 4.2a]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.22\\linewidth][l]{A. $DE$.}"
                            "\\makebox[0.22\\linewidth][l]{B. $AH$.}"
                            "\\makebox[0.22\\linewidth][l]{C. $BC$.}"
                            "\\makebox[0.22\\linewidth][l]{D. $AB$.}"
                        ),
                        "solution": "$\\widehat{ADH} = \\widehat{AEH} = 90^\\circ \\Rightarrow \\triangle ADH, \\triangle AEH$ chung cạnh huyền $AH$.[[br]]Vậy chọn B.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 10.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB2",
                        "statement": (
                            "Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $M$, $N$, $P$ lần lượt là trung điểm của các cạnh $BC$, $CA$, $AB$ (không có cạnh nào đi qua $O$). [[nguon:SGK Toán 9 tập hai, Bài tập cuối chương IX, Bài 9.41]][[br]]"
                            "a) [NB] Giải thích vì sao $ON \\perp AC$ và $OP \\perp AB$ (dùng tam giác cân $OAC$, $OAB$).[[br]]"
                            "b) [NB] Nêu tên đường kính của đường tròn đi qua bốn điểm $A$, $N$, $O$, $P$."
                        ),
                        "solution": (
                            "a) $\\triangle OAC$ cân tại $O$ có trung tuyến $ON \\Rightarrow ON \\perp AC$; tương tự $\\triangle OAB$ cân tại $O$ có trung tuyến $OP \\Rightarrow OP \\perp AB$.[[br]]"
                            "b) $\\triangle ONA$ vuông tại $N$ và $\\triangle OPA$ vuông tại $P$ chung cạnh huyền $AO$.[[br]]"
                            "Vậy đường kính của đường tròn đi qua bốn điểm $A$, $N$, $O$, $P$ là $AO$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 11.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn. Từ $A$ kẻ tiếp tuyến $AB$ với đường tròn $(O)$ ($B$ là tiếp điểm). "
                            "Kẻ đường kính $BC$ của đường tròn $(O)$, đoạn thẳng $AC$ cắt đường tròn $(O)$ tại điểm thứ hai $D$. Kẻ $OH \\perp CD$ ($H \\in CD$). [[nguon:HK1 Phòng GD\\&ĐT Cầu Giấy, 2024--2025, Câu IV.2a]][[br]]"
                            "a) [NB] Nêu tên hai góc vuông tại đỉnh $B$ và đỉnh $H$ của tứ giác $ABOH$.[[br]]"
                            "b) [TH] Chứng minh bốn điểm $A$, $B$, $O$, $H$ cùng thuộc một đường tròn."
                        ),
                        "solution": (
                            "a) Hai góc vuông là $\\widehat{ABO} = 90^\\circ$ ($AB$ là tiếp tuyến tại $B$) và $\\widehat{AHO} = 90^\\circ$ ($OH \\perp CD$, $H \\in AC$).[[br]]"
                            "b) $\\triangle ABO$ vuông tại $B \\Rightarrow A, B, O$ cùng thuộc đường tròn đường kính $AO$.[[br]]"
                            "$\\triangle AHO$ vuông tại $H \\Rightarrow A, H, O$ cùng thuộc đường tròn đường kính $AO$.[[br]]"
                            "Vậy bốn điểm $A$, $B$, $O$, $H$ cùng thuộc đường tròn đường kính $AO$."
                        ),
                        "hints": [
                            "Chỉ ra hai tam giác vuông $\\triangle ABO$ và $\\triangle AHO$ có chung cạnh huyền $AO$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 12.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "TH1",
                        "draw": True,
                        "statement": (
                            "[TH] Cho nửa đường tròn $(O; R)$ đường kính $AB$. Qua $A$ kẻ tia tiếp tuyến $Ax$ với nửa đường tròn (tia $Ax$ cùng phía với nửa đường tròn đối với $AB$). "
                            "Trên tia $Ax$ lấy điểm $D$, từ $D$ kẻ tiếp tuyến $DC$ với nửa đường tròn $(O)$ ($C$ là tiếp điểm, $C$ khác $A$). "
                            "Chứng minh bốn điểm $A$, $O$, $C$, $D$ cùng thuộc một đường tròn. [[nguon:Thi thử vào 10 THCS Thái Thịnh, 2026--2027, Câu IV.2a]]"
                        ),
                        "solution": (
                            "$DA$ là tiếp tuyến của $(O)$ tại $A \\Rightarrow \\widehat{DAO} = 90^\\circ \\Rightarrow A, O, D$ cùng thuộc đường tròn đường kính $OD$.[[br]]"
                            "$DC$ là tiếp tuyến của $(O)$ tại $C \\Rightarrow \\widehat{DCO} = 90^\\circ \\Rightarrow C, O, D$ cùng thuộc đường tròn đường kính $OD$.[[br]]"
                            "Vậy bốn điểm $A$, $O$, $C$, $D$ cùng thuộc đường tròn đường kính $OD$."
                        ),
                        "hints": [
                            "Xác định hai tam giác vuông từ hai tiếp tuyến $DA$, $DC$ có chung cạnh huyền $OD$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 13.",
                        "level": 3,
                        "tier": "btvn",
                        "dang_id": "VD1",
                        "draw": True,
                        "statement": (
                            "[VD] Cho nửa đường tròn $(O)$ đường kính $AB$. Trên nửa đường tròn $(O)$ lấy điểm $M$ ($M$ khác $A$, $B$), trên cung $MB$ lấy điểm $N$ ($N$ khác $M$, $B$). "
                            "Gọi $H$ là hình chiếu của điểm $M$ trên đoạn thẳng $AB$; $K$ là hình chiếu của điểm $M$ trên đoạn thẳng $AN$; $E$ là trung điểm của đoạn thẳng $AM$. "
                            "Vẽ hình và chứng minh bốn điểm $A$, $H$, $K$, $M$ cùng thuộc đường tròn tâm $E$. [[nguon:HK1 Phòng GD\\&ĐT Long Biên, 2024--2025, Câu IV.2a]]"
                        ),
                        "solution": (
                            "$MH \\perp AB$ tại $H \\Rightarrow \\triangle AHM$ vuông tại $H \\Rightarrow A, H, M$ cùng thuộc đường tròn đường kính $AM$.[[br]]"
                            "$MK \\perp AN$ tại $K \\Rightarrow \\triangle AKM$ vuông tại $K \\Rightarrow A, K, M$ cùng thuộc đường tròn đường kính $AM$.[[br]]"
                            "Vì $E$ là trung điểm $AM$ nên tâm đường tròn đường kính $AM$ là $E$.[[br]]"
                            "Vậy bốn điểm $A$, $H$, $K$, $M$ cùng thuộc đường tròn tâm $E$, đường kính $AM$."
                        ),
                        "hints": [],
                    },
                ],
                "solution": "Đáp án sơ đồ tư duy: bán kính · $90^\\circ$ · nửa đường tròn · cạnh huyền · cạnh huyền chung.",
                "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. BTVN Bài 9--13 in thành phiếu riêng, khoảng 40 phút.",
            },
        ],
    }


def main():
    pa = build_phieu_a()
    pb = build_phieu_b()
    (OUT_DIR / "phieu-a-goc-noi-tiep.json").write_text(json.dumps(pa, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "phieu-b-bon-diem-cung-thuoc-duong-tron-truoc-hk1.json").write_text(json.dumps(pb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Wrote phieu-a and phieu-b successfully.")


if __name__ == "__main__":
    main()
