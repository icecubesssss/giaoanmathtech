#!/usr/bin/env python3
"""Sinh Phiếu 3 (phieu-c) và Phiếu 4 (phieu-d) Chương IX lớp 9C theo Luật 16/11 + Checklist 23/11.

Chạy: .venv/bin/python scripts/build_ch9_p3_p4.py
"""
import json
import math
from pathlib import Path

OUT_DIR = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep")


def pt(r, deg):
    rad = math.radians(deg)
    return f"({r*math.cos(rad):.3f},{r*math.sin(rad):.3f})"


def ptv(r, deg):
    rad = math.radians(deg)
    return (r * math.cos(rad), r * math.sin(rad))


def inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    return px, py


def proj(p, a, b):
    """Foot of perpendicular from p to line ab."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def right_angle_mark(v, p1, p2, size=0.16):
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


def build_phieu_c():
    # Theory 1: ΔADB ∽ ΔACK (g-g) với đường kính AK, đường cao AD
    A1 = ptv(1.2, 115)
    B1 = ptv(1.2, 210)
    C1 = ptv(1.2, -30)
    K1 = (-A1[0], -A1[1])
    D1 = proj(A1, B1, C1)
    tikz_ly1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.2);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A1[0]:.3f},{A1[1]:.3f});"
        f"\\coordinate (B) at ({B1[0]:.3f},{B1[1]:.3f});"
        f"\\coordinate (C) at ({C1[0]:.3f},{C1[1]:.3f});"
        f"\\coordinate (K) at ({K1[0]:.3f},{K1[1]:.3f});"
        f"\\coordinate (D) at ({D1[0]:.3f},{D1[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (A)--(D) (A)--(K) (C)--(K);"
        + right_angle_mark(D1, A1, C1, 0.14)
        + right_angle_mark(C1, A1, K1, 0.14)
        + r"\foreach \p in {O,A,B,C,K,D}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[right=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$}; \node[below left=1pt] at (B) {$B$};"
        r"\node[right=1pt] at (C) {$C$}; \node[below right=1pt] at (K) {$K$}; \node[below=1pt] at (D) {$D$};"
        r"\end{tikzpicture}"
    )

    # Theory 2: Đổi trung tỉ AE·AC = AF·AB => ΔAEF ∽ ΔABC (c-g-c)
    B2, C2 = (-1.15, 0.0), (1.15, 0.0)
    E2 = ptv(1.15, 52)
    F2 = ptv(1.15, 140)
    A2 = inter(B2, F2, C2, E2)
    tikz_ly2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\coordinate (B) at (-1.15,0); \coordinate (C) at (1.15,0);"
        f"\\coordinate (A) at ({A2[0]:.3f},{A2[1]:.3f});"
        f"\\coordinate (E) at ({E2[0]:.3f},{E2[1]:.3f});"
        f"\\coordinate (F) at ({F2[0]:.3f},{F2[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (B)--(E) (C)--(F);"
        r"\draw[brand, line width=0.95pt] (E)--(F);"
        + right_angle_mark(E2, B2, A2, 0.14)
        + right_angle_mark(F2, C2, A2, 0.14)
        + r"\foreach \p in {A,B,C,E,F}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[above=1pt] at (A) {$A$}; \node[below left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$}; \node[right=1pt] at (E) {$E$}; \node[left=1pt] at (F) {$F$};"
        r"\end{tikzpicture}"
    )

    # VD1 (tl-btthdt-20-tr6): ΔABC đều nội tiếp (O), D trên cung nhỏ BC, E = AD ∩ BC
    A_ml = ptv(1.15, 90)
    B_ml = ptv(1.15, 210)
    C_ml = ptv(1.15, -30)
    D_ml = ptv(1.15, -105)
    E_ml = inter(A_ml, D_ml, B_ml, C_ml)
    tikz_vd1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A_ml[0]:.3f},{A_ml[1]:.3f});"
        f"\\coordinate (B) at ({B_ml[0]:.3f},{B_ml[1]:.3f});"
        f"\\coordinate (C) at ({C_ml[0]:.3f},{C_ml[1]:.3f});"
        f"\\coordinate (D) at ({D_ml[0]:.3f},{D_ml[1]:.3f});"
        f"\\coordinate (E) at ({E_ml[0]:.3f},{E_ml[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (A)--(D) (C)--(D);"
        r"\foreach \p in {O,A,B,C,D,E}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[right=2pt] at (O) {$O$};"
        r"\node[above=1pt] at (A) {$A$}; \node[below left=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$}; \node[below=1pt] at (D) {$D$}; \node[below left=1pt] at (E) {$E$};"
        r"\end{tikzpicture}"
    )

    # VD4 (gk2-nguyen-truong-to-2025-4): ΔABC vuông tại A (AB>AC), M ∈ AC, ĐT đk MC cắt BC tại E, BM tại D
    A4, B4, C4 = (0.0, 0.0), (2.4, 0.0), (0.0, 1.55)
    M4 = (0.0, 0.55)
    O4 = (0.0, 1.05)  # center of MC, r=0.5
    E4 = proj(M4, B4, C4)
    D4 = proj(C4, B4, M4)
    tikz_vd4 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,1.05) circle (0.50);"
        r"\coordinate (A) at (0,0); \coordinate (B) at (2.4,0); \coordinate (C) at (0,1.55); \coordinate (M) at (0,0.55);"
        f"\\coordinate (E) at ({E4[0]:.3f},{E4[1]:.3f});"
        f"\\coordinate (D) at ({D4[0]:.3f},{D4[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (B)--(D) (C)--(D) (M)--(E);"
        + right_angle_mark(A4, B4, C4, 0.14)
        + right_angle_mark(E4, M4, C4, 0.12)
        + right_angle_mark(D4, C4, M4, 0.12)
        + r"\foreach \p in {A,B,C,M,E,D}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below left=1pt] at (A) {$A$}; \node[below right=1pt] at (B) {$B$};"
        r"\node[above left=1pt] at (C) {$C$}; \node[below left=1pt] at (M) {$M$};"
        r"\node[above right=1pt] at (E) {$E$}; \node[left=1pt] at (D) {$D$};"
        r"\end{tikzpicture}"
    )

    return {
        "slug": "phieu-c-luyen-tap-chung-chuong-ix",
        "title": "Sau HK1. Kết nối 4 điểm với Tam giác đồng dạng (g-g) \\& Đổi trung tỉ (c-g-c)",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 3",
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
                            "Khởi động đầu học kì II — trả lời nhanh 3 câu sau:[[br]]"
                            "1) Cho đường tròn $(O)$ đường kính $AK$, $C \\in (O)$ ($C \\neq A, K$). Góc $\\widehat{ACK}$ bằng bao nhiêu độ?[[br]]"
                            "2) Trên $(O)$, hai góc nội tiếp $\\widehat{ABD}$ và $\\widehat{AKC}$ cùng chắn cung nhỏ $AC$ thì quan hệ thế nào?[[br]]"
                            "3) Nếu $AE\\cdot AC = AF\\cdot AB$, viết lại thành tỉ lệ thức nào để ghép hai tam giác $\\triangle AEF$ và $\\triangle ABC$ đồng dạng (c-g-c)?"
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "note",
                        "text": (
                            "\\textbf{Nhắc lại hai trường hợp đồng dạng dùng nhiều nhất trong Câu IV.2.}[[br]]"
                            "$\\bullet$\\; \\textbf{Trường hợp g-g:} Hai tam giác có hai cặp góc tương ứng bằng nhau (thường là một cặp góc $90^\\circ$ và một cặp góc nội tiếp cùng chắn cung, hoặc một góc chung).[[br]]"
                            "$\\bullet$\\; \\textbf{Trường hợp c-g-c (đổi trung tỉ):} Từ $AE\\cdot AC = AF\\cdot AB$ chia hai vế lập tỉ số $\\frac{AE}{AB} = \\frac{AF}{AC}$ kết hợp góc xen giữa $\\widehat{A}$ chung $\\Rightarrow \\triangle AEF \\backsim \\triangle ABC$ (c-g-c)."
                        ),
                    },
                ],
                "solution": "1) $90^\\circ$. 2) $\\widehat{ABD} = \\widehat{AKC}$. 3) $\\frac{AE}{AB} = \\frac{AF}{AC}$ kết hợp $\\widehat{A}$ chung.",
                "teacher_note": "Kiểm tra bài cũ 3--5 phút: ôn lại nhanh góc chắn nửa đường tròn, góc cùng chắn cung và kỹ năng đổi tích thành tỉ lệ thức.",
            },
            {
                "kind": "concept",
                "number": 2,
                "title": "Kiến thức cần nhớ",
                "blocks": [
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "1. Ghép tam giác đồng dạng (g-g) bằng góc nội tiếp",
                        "text": (
                            "\\nhanly{Cặp góc số 1.} Góc vuông đường cao ($\\widehat{ADB}=90^\\circ$) bằng góc nội tiếp chắn nửa đường tròn ($\\widehat{ACK}=90^\\circ$), hoặc góc chung / góc đối đỉnh.[[br]]"
                            "\\nhanly{Cặp góc số 2.} Hai góc nội tiếp cùng chắn một cung trong $(O)$ bằng nhau ($\\widehat{ABD}=\\widehat{AKC}$ cùng chắn $\\overset{\\frown}{AC}$).[[br]]"
                            "\\nhanly{Chốt thứ tự đỉnh.} Viết đúng cặp đỉnh tương ứng $\\triangle ADB \\backsim \\triangle ACK$ (g-g) rồi mới rút tỉ số."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly1, "caption": "", "pos": "right"},
                    },
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "2. Đổi trung tỉ chứng minh tam giác đồng dạng (c-g-c)",
                        "text": (
                            "\\nhanly{Bước 1.} Từ hệ thức tích đã có $AE\\cdot AC = AF\\cdot AB$, chuyển vế lập tỉ số hai cạnh kề góc chung: $\\frac{AE}{AB} = \\frac{AF}{AC}$.[[br]]"
                            "\\nhanly{Bước 2.} Kết hợp góc xen giữa $\\widehat{BAC}$ chung $\\Rightarrow \\triangle AEF \\backsim \\triangle ABC$ (c-g-c).[[br]]"
                            "\\nhanly{Ứng dụng.} Suy ngay hai góc tương ứng bằng nhau: $\\widehat{AEF} = \\widehat{ABC}$."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly2, "caption": "", "pos": "right"},
                    },
                ],
                "teacher_note": "5 phút: nhấn mạnh quy tắc ghi đúng thứ tự đỉnh ở g-g và kỹ năng đổi trung tỉ ở c-g-c.",
            },
            {
                "kind": "practice1",
                "number": 3,
                "title": "Luyện tập 1 — Nhận biết",
                "blocks": [
                    {
                        "type": "para",
                        "text": (
                            "\\textbf{Đích của buổi học:} Bài 7 — tự vẽ hình, chứng minh bốn điểm cùng thuộc đường tròn rồi nối trực tiếp sang tam giác đồng dạng (g-g).[[br]]"
                            "Mạch 1 luyện nhìn cực nhanh hai cặp góc bằng nhau (g-g) và đổi trung tỉ (c-g-c); Mạch 2--3 luyện trình bày trọn vẹn từng khuôn."
                        ),
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 1. Đọc nhanh cặp góc g-g và đổi trung tỉ c-g-c"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 1.} Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$. Trên cung nhỏ $BC$ lấy điểm $D$ ($BD < DC$), gọi $E = AD \cap BC$ (Hình 1). Điền hai bước nhanh để ghép $\triangle ACE \backsim \triangle ADC$ (g-g). [[nguon:Khảo sát lớp 9 Huyện Mê Linh, 2025, Bài 20b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Trong $(O)$, hai góc nội tiếp cùng chắn cung nhỏ $AC$: $\widehat{ADC} = [[fill:\widehat{ABC}]] = 60^\circ$.[[br]]"
                                r"Vì $\triangle ABC$ đều nên $\widehat{ACB} = 60^\circ$, suy ra $\widehat{ACE} = [[fill:\widehat{ADC}]]$.[[br]]"
                                r"Xét $\triangle ACE$ và $\triangle ADC$: $\widehat{CAD}$ chung và $\widehat{ACE} = \widehat{ADC} \Rightarrow \triangle ACE \backsim [[fill:\triangle ADC]]$ (g-g).[[br]]"
                                r"Vậy $\triangle ACE \backsim \triangle ADC$ (g-g).",
                                tikz_vd1, "Hình 1", max_h="3.3cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 1.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho điểm $I$ nằm ngoài đường tròn $(O)$. Qua $I$ kẻ hai cát tuyến $IAB$ ($A$ nằm giữa $I$, $B$) và $ICD$ ($C$ nằm giữa $I$, $D$). "
                            "Để chứng minh $\\triangle IAC \\backsim \\triangle IDB$ (g-g), ta dùng góc $\\widehat{I}$ chung cùng cặp góc nào sau đây? [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.19]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.45\\linewidth][l]{A. $\\widehat{ICA} = \\widehat{IBD}$ (cùng chắn $\\overset{\\frown}{AD}$).}"
                            "\\makebox[0.45\\linewidth][l]{B. $\\widehat{IAC} = \\widehat{IBD}$.}[[br]]"
                            "\\hspace*{1.4em}\\makebox[0.45\\linewidth][l]{C. $\\widehat{ICA} = \\widehat{IDB}$.}"
                            "\\makebox[0.45\\linewidth][l]{D. $\\widehat{ACB} = \\widehat{ADB}$.}"
                        ),
                        "solution": (
                            "Hai góc nội tiếp $\\widehat{ICA}$ (tức $\\widehat{DCA}$) và $\\widehat{IBD}$ (tức $\\widehat{ABD}$) cùng chắn cung nhỏ $AD \\Rightarrow \\widehat{ICA} = \\widehat{IBD}$.[[br]]"
                            "Vậy chọn A."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 2.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB1",
                        "statement": (
                            "[NB] Cho tam giác $ABC$ vuông tại $A$ có $AB = 2$ cm, $AC = 4$ cm. Tính bán kính $R$ của đường tròn ngoại tiếp tam giác $ABC$. [[nguon:SGK Toán 9 tập hai, Bài 28, Ví dụ 1]]"
                        ),
                        "solution": (
                            "Theo định lí Pythagore trong $\\triangle ABC$ vuông tại $A$: $BC = \\sqrt{2^2 + 4^2} = \\sqrt{20} = 2\\sqrt{5}$ (cm).[[br]]"
                            "$R = \\dfrac{BC}{2} = \\sqrt{5}$ (cm).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $R = \\sqrt{5}$ cm."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 3.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O; R)$, đường cao $AD$ và đường kính $AK$. [[nguon:GK2 THCS Cầu Diễn, 2025--2026, Bài 4.2b]][[br]]"
                            "a) [NB] Nêu hai cặp góc bằng nhau để chứng minh $\\triangle ADB \\backsim \\triangle ACK$ (g-g).[[br]]"
                            "b) [NB] Từ $\\dfrac{AB}{AK} = \\dfrac{AD}{AC}$ và $AK = 2R$, viết hệ thức liên hệ giữa $AB$, $AC$, $AD$, $R$."
                        ),
                        "solution": (
                            "a) Hai cặp góc bằng nhau: $\\widehat{ADB} = \\widehat{ACK} = 90^\\circ$ và $\\widehat{ABD} = \\widehat{AKC}$ (cùng chắn cung nhỏ $AC$).[[br]]"
                            "b) $AB\\cdot AC = AD\\cdot AK = 2AD\\cdot R$.[[br]]"
                            "Vậy $AB\\cdot AC = 2AD\\cdot R$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 4.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            "Cho tam giác $ABC$ nhọn ($AB < AC$) có hai đường cao $BD$, $CE$ và đã chứng minh được $AE\\cdot AB = AD\\cdot AC$. [[nguon:HK1 Phòng GD\\&ĐT Hoài Đức, 2024--2025, Bài 4.2b]][[br]]"
                            "a) [NB] Từ $AE\\cdot AB = AD\\cdot AC$, viết tỉ lệ thức giữa hai cạnh của $\\triangle AED$ và $\\triangle ACB$.[[br]]"
                            "b) [NB] Kết hợp góc chung nào để kết luận $\\triangle AED \\backsim \\triangle ACB$ (c-g-c)?"
                        ),
                        "solution": (
                            "a) $\\dfrac{AE}{AC} = \\dfrac{AD}{AB}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "b) Kết hợp góc xen giữa $\\widehat{BAC}$ chung $\\Rightarrow \\triangle AED \\backsim \\triangle ACB$ (c-g-c).[[br]]"
                            "Vậy cần tỉ số $\\dfrac{AE}{AC} = \\dfrac{AD}{AB}$ và góc $\\widehat{BAC}$ chung."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 22 phút: Ví dụ 1 làm mẫu cùng lớp. Bài 1--4 luyện cực chắc phản xạ đọc cặp góc g-g và đổi trung tỉ c-g-c.",
            },
            {
                "kind": "practice2",
                "number": 4,
                "title": "Luyện tập 2 — Thông hiểu, vận dụng",
                "blocks": [
                    {"type": "para", "variant": "heading", "text": "Mạch 2. Chứng minh tam giác đồng dạng (g-g) từ đường tròn"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 2.} Cho đường tròn $(O)$, dây $BC$ không đi qua $O$, điểm $A$ trên cung lớn $BC$ ($AB < AC$). Kẻ đường cao $AD$ của $\triangle ABC$ và đường kính $AK$ của $(O)$ (Hình 2). Chứng minh $\triangle ADB \backsim \triangle ACK$. [[nguon:GK2 THCS Ba Đình, 2025--2026, Bài IV.2b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$AD \perp BC \Rightarrow \widehat{ADB} = 90^\circ$.[[br]]"
                                r"$AK$ là đường kính của $(O)$, $C \in (O) \Rightarrow \widehat{ACK} = [[fill:90^\circ]]$ (chắn nửa ĐT).[[br]]"
                                r"Xét $\triangle ADB$ và $\triangle ACK$:[[br]]"
                                r"$\bullet$\; $\widehat{ADB} = [[fill:\widehat{ACK}]] = 90^\circ$;[[br]]"
                                r"$\bullet$\; $\widehat{ABD} = [[fill:\widehat{AKC}]]$ (góc nội tiếp cùng chắn cung $AC$).[[br]]"
                                r"Vậy $\triangle ADB \backsim \triangle ACK$ (g-g).",
                                tikz_ly1, "Hình 2", max_h="3.4cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 5.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O; R)$ và điểm $M$ nằm ngoài $(O)$, từ $M$ vẽ các tiếp tuyến $MA$, $MB$ tới $(O)$ ($A$, $B$ là tiếp điểm). "
                            "Qua $M$ vẽ đường thẳng $d$ cắt $(O)$ tại hai điểm phân biệt $D$ và $E$ ($D$ thuộc cung nhỏ $AB$); gọi $I$ là giao điểm của $d$ với $AB$. [[nguon:GK2 THCS Phúc Đồng, 2024--2025, đề 902, Bài IV.2b]][[br]]"
                            "a) [NB] Chỉ ra hai cặp góc bằng nhau của $\\triangle IAD$ và $\\triangle IEB$ (một cặp đối đỉnh, một cặp nội tiếp cùng chắn cung).[[br]]"
                            "b) [TH] Chứng minh $\\triangle IAD \\backsim \\triangle IEB$."
                        ),
                        "solution": (
                            "a) $\\widehat{AID} = \\widehat{EIB}$ (hai góc đối đỉnh) và $\\widehat{IAD} = \\widehat{IEB}$ (hai góc nội tiếp cùng chắn cung nhỏ $BD$ của $(O)$).[[br]]"
                            "b) Xét $\\triangle IAD$ và $\\triangle IEB$:[[br]]"
                            "$\\widehat{AID} = \\widehat{EIB}$ (đối đỉnh) và $\\widehat{IAD} = \\widehat{IEB}$ (cùng chắn cung $BD$).[[br]]"
                            "Vậy $\\triangle IAD \\backsim \\triangle IEB$ (g-g)."
                        ),
                        "hints": [
                            "Vẽ hình, tìm cặp góc đối đỉnh tại $I$ và cặp góc nội tiếp cùng chắn cung nhỏ $BD$.",
                        ],
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 3. Đổi trung tỉ (c-g-c) và vận dụng khuôn Câu IV.2"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 3.} Cho tam giác $ABC$ nhọn ($AB < AC$) có hai đường cao $BE$, $CF$ cắt nhau tại $H$. Biết đã chứng minh $AE \cdot AC = AF \cdot AB$ (Hình 3). Chứng minh $\triangle AEF \backsim \triangle ABC$ và $\widehat{AEF} = \widehat{ABC}$. [[nguon:HK2 THCS\&THPT M.V. Lômônôxốp, 2024--2025, Bài IV.2b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$AE\cdot AC = AF\cdot AB \Rightarrow \dfrac{AE}{AB} = [[fill:\dfrac{AF}{AC}]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"Xét $\triangle AEF$ và $\triangle ABC$:[[br]]"
                                r"$\bullet$\; $\dfrac{AE}{AB} = \dfrac{AF}{AC}$ (chứng minh trên);[[br]]"
                                r"$\bullet$\; $\widehat{BAC}$ chung.[[br]]"
                                r"$\Rightarrow \triangle AEF \backsim [[fill:\triangle ABC]]$ (c-g-c) $\Rightarrow \widehat{AEF} = [[fill:\widehat{ABC}]]$.[[br]]"
                                r"Vậy $\triangle AEF \backsim \triangle ABC$ và $\widehat{AEF} = \widehat{ABC}$.",
                                tikz_ly2, "Hình 3", max_h="3.3cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 6.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB5+TH2",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$, kẻ đường cao $BE$ của $\\triangle ABC$. "
                            "Gọi $H$ và $K$ lần lượt là chân các đường vuông góc kẻ từ $E$ đến $AB$ và $BC$. [[nguon:GK2 THCS Lê Hồng Phong, 2025--2026, Bài 4.2b]][[br]]"
                            "a) [NB] Nêu cặp tam giác đồng dạng (g-g) để chứng minh $BH\\cdot BA = BE^2$ và cặp tam giác tương tự để chứng minh $BK\\cdot BC = BE^2$.[[br]]"
                            "b) [TH] Chứng minh $BH\\cdot BA = BE^2 = BK\\cdot BC$ và $\\triangle BAC \\backsim \\triangle BKH$."
                        ),
                        "solution": (
                            "a) $\\triangle BHE \\backsim \\triangle BEA$ (g-g) $\\Rightarrow BH\\cdot BA = BE^2$; $\\triangle BKE \\backsim \\triangle BEC$ (g-g) $\\Rightarrow BK\\cdot BC = BE^2$.[[br]]"
                            "b) $\\triangle BHE$ và $\\triangle BEA$ có $\\widehat{ABE}$ chung, $\\widehat{BHE}=\\widehat{BEA}=90^\\circ \\Rightarrow \\triangle BHE \\backsim \\triangle BEA$ (g-g) $\\Rightarrow BH\\cdot BA = BE^2$.[[br]]"
                            "Tương tự $\\triangle BKE \\backsim \\triangle BEC$ (g-g) $\\Rightarrow BK\\cdot BC = BE^2$.[[br]]"
                            "$\\Rightarrow BH\\cdot BA = BK\\cdot BC \\Rightarrow \\dfrac{BA}{BK} = \\dfrac{BC}{BH}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Xét $\\triangle BAC$ và $\\triangle BKH$ có $\\widehat{ABC}$ chung và $\\dfrac{BA}{BK} = \\dfrac{BC}{BH} \\Rightarrow \\triangle BAC \\backsim \\triangle BKH$ (c-g-c).[[br]]"
                            "Vậy $BH\\cdot BA = BE^2 = BK\\cdot BC$ và $\\triangle BAC \\backsim \\triangle BKH$."
                        ),
                        "hints": [
                            "Dùng hai cặp tam giác vuông đồng dạng (g-g) chung góc để có cùng $BE^2$, rồi đổi trung tỉ ghép c-g-c.",
                        ],
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 4.} Cho tam giác $ABC$ vuông tại $A$ ($AB > AC$). Trên cạnh $AC$ lấy điểm $M$ ($M \neq A, C$). Đường tròn đường kính $MC$ cắt $BC$ tại $E$ và cắt đường thẳng $BM$ tại $D$ ($E \neq C$, $D \neq M$) (Hình 4). Chứng minh $\triangle BDE \backsim \triangle BCM$. [[nguon:GK2 THCS Nguyễn Trường Tộ, 2025--2026, Bài 4.2a]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Trong đường tròn đường kính $MC$: $\widehat{MEC} = \widehat{MDC} = [[fill:90^\circ]]$ (chắn nửa ĐT).[[br]]"
                                r"Xét $\triangle BME$ và $\triangle BCD$: $\widehat{CBM}$ chung, $\widehat{MEB}=\widehat{CDB}=90^\circ \Rightarrow \triangle BME \backsim \triangle BCD$ (g-g).[[br]]"
                                r"$\Rightarrow \dfrac{BM}{BC} = \dfrac{BE}{BD} \Rightarrow \dfrac{BD}{BC} = [[fill:\dfrac{BE}{BM}]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"Xét $\triangle BDE$ và $\triangle BCM$: $\widehat{CBM}$ chung, $\dfrac{BD}{BC} = \dfrac{BE}{BM} \Rightarrow \triangle BDE \backsim [[fill:\triangle BCM]]$ (c-g-c).[[br]]"
                                r"Vậy $\triangle BDE \backsim \triangle BCM$.",
                                tikz_vd4, "Hình 4", max_h="3.4cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 7.",
                        "level": 3,
                        "tier": "onclass",
                        "dang_id": "NB4+VD1",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O)$ và dây $DE$ cố định khác đường kính. Lấy $F$ thuộc cung lớn $DE$ sao cho $\\triangle FDE$ nhọn và $FD < FE$. "
                            "Kẻ đường cao $FN$ của $\\triangle FDE$ ($N \\in DE$), kẻ đường kính $FP$ của $(O)$ và gọi $Q$ là hình chiếu vuông góc của $E$ trên $FP$. [[nguon:Thi thử vào 10 THCS Mỹ Đình 2, 2026--2027, Bài IV.2a--b1]][[br]]"
                            "a) [NB] Chứng minh bốn điểm $F$, $N$, $Q$, $E$ cùng thuộc một đường tròn.[[br]]"
                            "b) [VD] Chứng minh $\\triangle FDN \\backsim \\triangle FPE$."
                        ),
                        "solution": (
                            "a) $FN \\perp DE \\Rightarrow \\triangle FNE$ vuông tại $N \\Rightarrow F, N, E$ cùng thuộc đường tròn đường kính $FE$.[[br]]"
                            "$EQ \\perp FP \\Rightarrow \\triangle FQE$ vuông tại $Q \\Rightarrow F, Q, E$ cùng thuộc đường tròn đường kính $FE$.[[br]]"
                            "Vậy bốn điểm $F$, $N$, $Q$, $E$ cùng thuộc đường tròn đường kính $FE$.[[br]]"
                            "b) $FP$ là đường kính của $(O)$, $E \\in (O) \\Rightarrow \\widehat{FEP} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn).[[br]]"
                            "Xét $\\triangle FDN$ và $\\triangle FPE$:[[br]]"
                            "$\\widehat{FND} = \\widehat{FEP} = 90^\\circ$ và $\\widehat{FDN} = \\widehat{FPE}$ (cùng chắn cung nhỏ $FE$ của $(O)$).[[br]]"
                            "Vậy $\\triangle FDN \\backsim \\triangle FPE$ (g-g)."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 48 phút: Ví dụ 2 dẫn sang Bài 5; Ví dụ 3 dẫn sang Bài 6; Ví dụ 4 dẫn sang Bài 7 (HS tự vẽ hình ở cả 3 bài).",
            },
            {
                "kind": "reflection",
                "number": 5,
                "title": "Tổng kết",
                "blocks": [
                    {
                        "type": "mindmap",
                        "caption": "Điền các ô trống để tự tóm tắt buổi học",
                        "root": "Đồng dạng trong đường tròn",
                        "branches": [
                            {
                                "label": "Góc--góc (g-g)",
                                "children": [
                                    {"label": "Góc đường cao $=$ góc chắn [[blank:1.6cm]]"},
                                    {"label": "Hai góc nội tiếp cùng chắn [[blank:1.4cm]]"},
                                ],
                            },
                            {
                                "label": "Đổi trung tỉ (c-g-c)",
                                "children": [
                                    {"label": "$AE\\cdot AC = AF\\cdot AB \\Rightarrow [[blank:1.8cm]]$"},
                                    {"label": "Thêm góc xen giữa [[blank:1.3cm]]"},
                                ],
                            },
                        ],
                    },
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                    {
                        "type": "problem",
                        "label": "Bài 8.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB3",
                        "statement": (
                            "Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp đường tròn $(O)$, đường cao $AD$ và đường kính $AT$ của $(O)$. [[nguon:HK1 THCS Chu Văn An (Tây Hồ), 2025--2026, Bài IV.2b1]][[br]]"
                            "a) [NB] Góc $\\widehat{ACT}$ bằng bao nhiêu độ? Vì sao?[[br]]"
                            "b) [NB] Cặp góc nội tiếp nào cùng chắn cung nhỏ $AC$ để ghép $\\triangle ADB \\backsim \\triangle ACT$ (g-g)?"
                        ),
                        "solution": (
                            "a) $\\widehat{ACT} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn đường kính $AT$).[[br]]"
                            "b) $\\widehat{ABD} = \\widehat{ATC}$ (cùng chắn cung nhỏ $AC$).[[br]]"
                            "Vậy $\\widehat{ACT} = 90^\\circ$ và $\\widehat{ABD} = \\widehat{ATC}$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 9.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB5+TH2",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O; R)$ và điểm $M$ nằm ngoài $(O)$, kẻ hai tiếp tuyến $MA$, $MB$ tới $(O)$ ($A$, $B$ là tiếp điểm). "
                            "Kẻ đường kính $AD$ của $(O)$, đoạn thẳng $MD$ cắt $(O)$ tại $C$ ($C \\neq D$). Biết đã chứng minh được $MA^2 = MC\\cdot MD$. [[nguon:HK1 THCS Nhật Tân, 2024--2025, Bài IV.4.2 ý 3b]][[br]]"
                            "a) [NB] Thay $MA = MB$ vào $MA^2 = MC\\cdot MD$ và viết lại thành tỉ lệ thức.[[br]]"
                            "b) [TH] Chứng minh $\\triangle MBD \\backsim \\triangle MCB$."
                        ),
                        "solution": (
                            "a) $MA = MB$ (hai tiếp tuyến cắt nhau) $\\Rightarrow MB^2 = MC\\cdot MD \\Rightarrow \\dfrac{MB}{MC} = \\dfrac{MD}{MB}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "b) Xét $\\triangle MBD$ và $\\triangle MCB$:[[br]]"
                            "$\\widehat{BMD}$ chung và $\\dfrac{MB}{MC} = \\dfrac{MD}{MB}$.[[br]]"
                            "Vậy $\\triangle MBD \\backsim \\triangle MCB$ (c-g-c)."
                        ),
                        "hints": [
                            "Dùng tính chất hai tiếp tuyến cắt nhau $MA = MB$ rồi đổi tỉ lệ thức kết hợp góc $\\widehat{BMD}$ chung.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 10.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho nửa đường tròn tâm $O$, đường kính $AB = 2R$. Lấy điểm $C$ thuộc nửa đường tròn ($C \\neq A, B$). "
                            "Kẻ $CH \\perp AB$ ($H \\in AB$), $HM \\perp AC$ ($M \\in AC$), $HN \\perp BC$ ($N \\in BC$). [[nguon:HK2 THCS Chu Văn An (Tây Hồ), 2024--2025, Bài IV.2b1]][[br]]"
                            "a) [NB] Giải thích vì sao $CMHN$ là hình chữ nhật và $\\widehat{NMC} = \\widehat{MCH}$.[[br]]"
                            "b) [TH] Chứng minh $\\triangle NMC \\backsim \\triangle ABC$."
                        ),
                        "solution": (
                            "a) $\\widehat{ACB} = 90^\\circ$ (chắn nửa ĐT), $\\widehat{CMH} = \\widehat{CNH} = 90^\\circ \\Rightarrow CMHN$ là hình chữ nhật.[[br]]"
                            "Hai đường chéo $CH$, $MN$ cắt nhau tại trung điểm $O'$ $\\Rightarrow \\triangle O'MC$ cân tại $O' \\Rightarrow \\widehat{NMC} = \\widehat{MCH}$.[[br]]"
                            "b) Trong $\\triangle ABC$ vuông tại $C$ có đường cao $CH$: $\\widehat{MCH} = \\widehat{ABC}$ (cùng phụ $\\widehat{BAC}$) $\\Rightarrow \\widehat{NMC} = \\widehat{ABC}$.[[br]]"
                            "Xét $\\triangle NMC$ và $\\triangle ABC$: $\\widehat{MCN} = \\widehat{BCA} = 90^\\circ$ và $\\widehat{NMC} = \\widehat{ABC}$.[[br]]"
                            "Vậy $\\triangle NMC \\backsim \\triangle ABC$ (g-g)."
                        ),
                        "hints": [
                            "Từ hình chữ nhật $CMHN$ suy ra $\\widehat{NMC} = \\widehat{MCH}$, rồi so với $\\widehat{ABC}$ (cùng phụ $\\widehat{BAC}$).",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 11.",
                        "level": 3,
                        "tier": "btvn",
                        "dang_id": "VD1",
                        "draw": True,
                        "statement": (
                            "[VD] Cho đường tròn $(O; R)$ và ba điểm $A$, $B$, $C$ nằm trên $(O)$ sao cho tam giác $ABC$ nhọn ($AB < AC$). "
                            "Vẽ $AH \\perp BC$ tại $H$, vẽ đường kính $AD$ của $(O)$. Chứng minh $\\widehat{ACD} = 90^\\circ$ và $\\triangle AHB \\backsim \\triangle ACD$. [[nguon:HK2 THCS Chu Văn An (Đà Nẵng), 2025--2026, Câu 6a--b]]"
                        ),
                        "solution": (
                            "$AD$ là đường kính của $(O)$, $C \\in (O) \\Rightarrow \\widehat{ACD} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn).[[br]]"
                            "Xét $\\triangle AHB$ và $\\triangle ACD$:[[br]]"
                            "$\\widehat{AHB} = \\widehat{ACD} = 90^\\circ$ và $\\widehat{ABH} = \\widehat{ADC}$ (hai góc nội tiếp cùng chắn cung nhỏ $AC$).[[br]]"
                            "Vậy $\\widehat{ACD} = 90^\\circ$ và $\\triangle AHB \\backsim \\triangle ACD$ (g-g)."
                        ),
                        "hints": [],
                    },
                ],
                "solution": "Đáp án sơ đồ tư duy: nửa đường tròn · một cung · $\\frac{AE}{AB}=\\frac{AF}{AC}$ · chung.",
                "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. BTVN Bài 8--11 in thành phiếu riêng, khoảng 40 phút.",
            },
        ],
    }


def build_phieu_d():
    # Theory 1: Tứ giác nội tiếp ABCD: tổng 2 góc đối = 180°, góc ngoài = góc đối trong
    A1 = ptv(1.15, 130); B1 = ptv(1.15, 45); C1 = ptv(1.15, -35); D1 = ptv(1.15, 220)
    # Extend DC past C to X
    X1 = (C1[0] + 0.65 * (C1[0] - D1[0]), C1[1] + 0.65 * (C1[1] - D1[1]))
    tikz_ly1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A1[0]:.3f},{A1[1]:.3f});"
        f"\\coordinate (B) at ({B1[0]:.3f},{B1[1]:.3f});"
        f"\\coordinate (C) at ({C1[0]:.3f},{C1[1]:.3f});"
        f"\\coordinate (D) at ({D1[0]:.3f},{D1[1]:.3f});"
        f"\\coordinate (X) at ({X1[0]:.3f},{X1[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--(D)--cycle (C)--(X);"
        r"\foreach \p in {O,A,B,C,D}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$}; \node[above right=1pt] at (B) {$B$};"
        r"\node[below=2pt] at (C) {$C$}; \node[below left=1pt] at (D) {$D$}; \node[right=1pt] at (X) {$x$};"
        r"\end{tikzpicture}"
    )

    # Theory 2: Bắc cầu góc song song (BFEC nội tiếp + (O) => EF // PQ)
    A2 = ptv(1.2, 108); B2 = ptv(1.2, 205); C2 = ptv(1.2, -25)
    E2 = proj(B2, A2, C2); F2 = proj(C2, A2, B2)
    # Rays BE and CF meet (O) at P and Q: P is second intersection of line BE with circle r=1.2
    def sec_inter(p_on, p_dir, r=1.2):
        # p_on is on circle; line through p_on and p_dir: p_on + t*(p_dir - p_on)
        dx, dy = p_dir[0] - p_on[0], p_dir[1] - p_on[1]
        t = -2 * (p_on[0] * dx + p_on[1] * dy) / (dx * dx + dy * dy)
        return (p_on[0] + t * dx, p_on[1] + t * dy)
    P2 = sec_inter(B2, E2); Q2 = sec_inter(C2, F2)
    tikz_ly2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.2);"
        f"\\coordinate (A) at ({A2[0]:.3f},{A2[1]:.3f});"
        f"\\coordinate (B) at ({B2[0]:.3f},{B2[1]:.3f});"
        f"\\coordinate (C) at ({C2[0]:.3f},{C2[1]:.3f});"
        f"\\coordinate (E) at ({E2[0]:.3f},{E2[1]:.3f});"
        f"\\coordinate (F) at ({F2[0]:.3f},{F2[1]:.3f});"
        f"\\coordinate (P) at ({P2[0]:.3f},{P2[1]:.3f});"
        f"\\coordinate (Q) at ({Q2[0]:.3f},{Q2[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (B)--(P) (C)--(Q);"
        r"\draw[brand, line width=0.95pt] (E)--(F) (P)--(Q);"
        + right_angle_mark(E2, B2, C2, 0.13)
        + right_angle_mark(F2, C2, B2, 0.13)
        + r"\foreach \p in {A,B,C,E,F,P,Q}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[above=1pt] at (A) {$A$}; \node[below left=1pt] at (B) {$B$}; \node[below right=1pt] at (C) {$C$};"
        r"\node[right=1pt] at (E) {$E$}; \node[below left=2pt] at (F) {$F$};"
        r"\node[above right=1pt] at (P) {$P$}; \node[above left=1pt] at (Q) {$Q$};"
        r"\end{tikzpicture}"
    )

    # VD1 (sgk-b29-vd1, H.9.30): 3 hình a, b, c (hình a: 4 đỉnh trên ĐT; hình b: 1 đỉnh trong ĐT; hình c: 1 đỉnh ngoài ĐT)
    tikz_vd1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\begin{scope}[xshift=0cm]"
        r"\draw[ink] (0,0) circle (0.95);"
        f"\\draw[ink] {pt(0.95,125)}--{pt(0.95,40)}--{pt(0.95,-35)}--{pt(0.95,215)}--cycle;"
        r"\node[below=2pt] at (0,-1.05) {a)};"
        r"\end{scope}"
        r"\begin{scope}[xshift=2.6cm]"
        r"\draw[ink] (0,0) circle (0.95);"
        f"\\draw[ink] {pt(0.95,130)}--(0.35,0.35)--{pt(0.95,-40)}--{pt(0.95,215)}--cycle;"
        r"\node[below=2pt] at (0,-1.05) {b)};"
        r"\end{scope}"
        r"\begin{scope}[xshift=5.2cm]"
        r"\draw[ink] (0,0) circle (0.95);"
        f"\\draw[ink] {pt(0.95,130)}--(1.15,0.65)--{pt(0.95,-40)}--{pt(0.95,215)}--cycle;"
        r"\node[below=2pt] at (0,-1.05) {c)};"
        r"\end{scope}"
        r"\end{tikzpicture}"
    )

    # VD2 (sgk-b29-vd2, H.9.32): ∠DAB = 70°, ∠ABC = 130° -> AB, DC cắt tại X
    # Exact angles: A at 105°, B at 25°, C at -35°, D at 235°? Check:
    # Let's place A,B,C,D so ∠DAB = 70° (arc BCD = 140°) and ∠ABC = 130° (arc ADC = 260°, so arc ABC = 100°).
    # Choose B = 50°, C = -10° (arc BC = 60°), A = 130° (arc AB = 80° => arc ABC = 140° no, want arc ABC = 100°!).
    # So A = 100°, B = 40° (arc AB = 60°), C = 0° (arc BC = 40° => arc ABC = 100° => ∠ADC = 50°, ∠ABC = 130°!).
    # Need arc BCD = 140° => D = 40° - 140° = -100° = 260°!
    # Check: arc DAB = 160° => ∠BCD = 80°? Wait: arc BCD = 140° => ∠DAB = 70°! Arc BAD = 220° => ∠BCD = 110°!
    # Check sum: ∠DAB=70°, ∠BCD=110° (sum 180°); ∠ABC=130°, ∠ADC=50° (sum 180°)!
    Av2 = ptv(1.2, 100); Bv2 = ptv(1.2, 40); Cv2 = ptv(1.2, 0); Dv2 = ptv(1.2, -100)
    Xv2 = inter(Av2, Bv2, Dv2, Cv2)
    tikz_vd2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.2);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({Av2[0]:.3f},{Av2[1]:.3f});"
        f"\\coordinate (B) at ({Bv2[0]:.3f},{Bv2[1]:.3f});"
        f"\\coordinate (C) at ({Cv2[0]:.3f},{Cv2[1]:.3f});"
        f"\\coordinate (D) at ({Dv2[0]:.3f},{Dv2[1]:.3f});"
        f"\\coordinate (X) at ({Xv2[0]:.3f},{Xv2[1]:.3f});"
        r"\draw[ink] (A)--(D)--(C)--(B)--cycle (B)--(X)--(C);"
        r"\foreach \p in {O,A,B,C,D,X}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[left=2pt] at (O) {$O$};"
        r"\node[above=1pt] at (A) {$A$}; \node[above right=1pt] at (B) {$B$};"
        r"\node[below right=1pt] at (C) {$C$}; \node[below=1pt] at (D) {$D$}; \node[right=1pt] at (X) {$X$};"
        r"\end{tikzpicture}"
    )

    # Bài 4 (ck2-ba-dinh-2024-IV): BC dây, A trên cung nhỏ BC (AB < AC), đk AK, AD ⊥ BC, BE ⊥ AK -> ABDE nội tiếp, DE // KC
    A4 = ptv(1.2, 120); B4 = ptv(1.2, 175); C4 = ptv(1.2, 20)
    K4 = (-A4[0], -A4[1])
    D4 = proj(A4, B4, C4); E4 = proj(B4, A4, K4)
    tikz_b4 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.2);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A4[0]:.3f},{A4[1]:.3f});"
        f"\\coordinate (B) at ({B4[0]:.3f},{B4[1]:.3f});"
        f"\\coordinate (C) at ({C4[0]:.3f},{C4[1]:.3f});"
        f"\\coordinate (K) at ({K4[0]:.3f},{K4[1]:.3f});"
        f"\\coordinate (D) at ({D4[0]:.3f},{D4[1]:.3f});"
        f"\\coordinate (E) at ({E4[0]:.3f},{E4[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (A)--(K) (A)--(D) (B)--(E) (K)--(C);"
        r"\draw[brand, line width=0.95pt] (D)--(E);"
        + right_angle_mark(D4, A4, C4, 0.13)
        + right_angle_mark(E4, B4, K4, 0.13)
        + r"\foreach \p in {O,A,B,C,K,D,E}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below left=2pt] at (O) {$O$};"
        r"\node[above left=1pt] at (A) {$A$}; \node[left=1pt] at (B) {$B$}; \node[right=1pt] at (C) {$C$};"
        r"\node[below right=1pt] at (K) {$K$}; \node[below=2pt] at (D) {$D$}; \node[right=1pt] at (E) {$E$};"
        r"\end{tikzpicture}"
    )

    return {
        "slug": "phieu-4-tu-giac-noi-tiep",
        "title": "Bài 29. Tứ giác nội tiếp, Bắc cầu góc \\& Chứng minh song song",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 4",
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
                            "Trả lời nhanh 3 câu ôn bài trước:[[br]]"
                            "1) Trong $\\triangle ABC$ có hai đường cao $BE$, $CF$, bốn điểm $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính nào?[[br]]"
                            "2) Trên đường tròn đi qua bốn điểm $B$, $F$, $E$, $C$, hai góc nội tiếp $\\widehat{BEF}$ và $\\widehat{BCF}$ có quan hệ gì?[[br]]"
                            "3) Để chứng minh hai đường thẳng $EF \\parallel PQ$, ta thường chứng minh cặp góc ở vị trí nào bằng nhau?"
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "note",
                        "text": (
                            "\\textbf{Nhắc lại dấu hiệu song song và tia phân giác (lớp 7).}[[br]]"
                            "$\\bullet$\\; Hai góc so le trong bằng nhau (hoặc hai góc đồng vị bằng nhau) $\\Rightarrow$ hai đường thẳng song song.[[br]]"
                            "$\\bullet$\\; Tia $EH$ nằm trong góc $\\widehat{DEF}$ và $\\widehat{DEH} = \\widehat{FEH} \\Rightarrow EH$ là tia phân giác của $\\widehat{DEF}$."
                        ),
                    },
                ],
                "solution": "1) Đường kính $BC$. 2) Bằng nhau (cùng chắn cung $BF$). 3) So le trong hoặc đồng vị.",
                "teacher_note": "Kiểm tra bài cũ 3--5 phút: kết nối ngay mô hình 4 điểm thuộc đường tròn sang tính chất tứ giác nội tiếp.",
            },
            {
                "kind": "concept",
                "number": 2,
                "title": "Kiến thức cần nhớ",
                "blocks": [
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "1. Tứ giác nội tiếp và định lí tổng hai góc đối",
                        "text": (
                            "\\nhanly{Định nghĩa.} Tứ giác có bốn đỉnh nằm trên một đường tròn gọi là tứ giác nội tiếp đường tròn đó.[[br]]"
                            "\\nhanly{Định lí.} Trong một tứ giác nội tiếp, tổng số đo hai góc đối nhau bằng $180^\\circ$: "
                            "$\\widehat{A}+\\widehat{C}=180^\\circ$ và $\\widehat{B}+\\widehat{D}=180^\\circ$.[[br]]"
                            "\\nhanly{Hệ quả.} Góc ngoài tại một đỉnh của tứ giác nội tiếp bằng góc trong tại đỉnh đối diện ($\\widehat{BCx} = \\widehat{A}$).[[br]]"
                            "\\textit{(SGK Toán 9 tập hai, Bài 29, tr.80--81)}"
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly1, "caption": "", "pos": "right"},
                    },
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "2. Kĩ thuật bắc cầu góc và chứng minh song song",
                        "text": (
                            "\\nhanly{Bắc cầu hai góc.} Dùng góc trung gian qua đường tròn của tứ giác nội tiếp và đường tròn $(O)$: "
                            "$\\widehat{1} = \\widehat{2}$ (cùng chắn cung trong TGN) và $\\widehat{2} = \\widehat{3}$ (cùng chắn cung trong $(O)$) $\\Rightarrow \\widehat{1} = \\widehat{3}$.[[br]]"
                            "\\nhanly{Suy song song.} Khi $\\widehat{1}$ và $\\widehat{3}$ ở vị trí đồng vị (hoặc so le trong), kết luận ngay hai đường thẳng song song (vd $EF \\parallel PQ$)."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly2, "caption": "", "pos": "right"},
                    },
                ],
                "teacher_note": "5 phút: nhấn mạnh cầu nối góc từ tứ giác nội tiếp sang $(O)$ để suy tia phân giác hoặc song song.",
            },
            {
                "kind": "practice1",
                "number": 3,
                "title": "Luyện tập 1 — Nhận biết",
                "blocks": [
                    {
                        "type": "para",
                        "text": (
                            "\\textbf{Đích của buổi học:} Bài 7 — vận dụng mô hình trực tâm với nhiều tứ giác nội tiếp để bắc cầu góc chứng minh tia phân giác $\\widehat{DEF}$.[[br]]"
                            "Mạch 1 luyện nhận diện tứ giác nội tiếp, tính góc đối bù nhau và nhìn nhanh cặp góc đồng vị; Mạch 2--3 luyện trình bày bắc cầu góc và song song."
                        ),
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 1. Nhận diện tứ giác nội tiếp và tính góc đối"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            centered_fig(
                                r"\textbf{Ví dụ 1.} Trong các hình sau (Hình 1), hình nào vẽ một tứ giác nội tiếp một đường tròn? [[nguon:SGK Toán 9 tập hai, Bài 29, Ví dụ 1]]",
                                tikz_vd1, "Hình 1", max_h="2.6cm", max_w=r"0.85\linewidth"
                            )
                            + r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                            r"$\bullet$\; Hình a): cả bốn đỉnh đều nằm trên đường tròn $\Rightarrow$ [[fill:là tứ giác nội tiếp]].[[br]]"
                            r"$\bullet$\; Hình b): có một đỉnh nằm bên trong đường tròn $\Rightarrow$ [[fill:không nội tiếp]].[[br]]"
                            r"$\bullet$\; Hình c): có một đỉnh nằm bên ngoài đường tròn $\Rightarrow$ [[fill:không nội tiếp]].[[br]]"
                            r"Vậy chỉ có Hình a) vẽ tứ giác nội tiếp đường tròn."
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 1.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            "[NB] Đa giác nào dưới đây không luôn nội tiếp một đường tròn? [[nguon:SGK Toán 9 tập hai, Bài tập cuối chương IX, Câu 9.39]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.24\\linewidth][l]{A. Đa giác đều.}"
                            "\\makebox[0.24\\linewidth][l]{B. Hình chữ nhật.}"
                            "\\makebox[0.24\\linewidth][l]{C. Hình bình hành.}"
                            "\\makebox[0.24\\linewidth][l]{D. Tam giác.}"
                        ),
                        "solution": "Hình bình hành nói chung không có tổng hai góc đối bằng $180^\\circ$ nên không nội tiếp đường tròn.[[br]]Vậy chọn C.",
                        "hints": [],
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 2.} Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ như Hình 2. Hai đường thẳng $AB$ và $DC$ cắt nhau tại $X$. Biết rằng $\widehat{DAB}=70^\circ$, $\widehat{ABC}=130^\circ$. Tính số đo của các góc $\widehat{BCD}$ và $\widehat{BXC}$. [[nguon:SGK Toán 9 tập hai, Bài 29, Ví dụ 2]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Tứ giác $ABCD$ nội tiếp $(O)$:[[br]]"
                                r"$\widehat{BCD} = 180^\circ - \widehat{DAB} = 180^\circ - 70^\circ = [[fill:110^\circ]]$.[[br]]"
                                r"$\widehat{ADC} = 180^\circ - \widehat{ABC} = 180^\circ - 130^\circ = [[fill:50^\circ]]$.[[br]]"
                                r"$\triangle XAD$ có $\widehat{BXC} = 180^\circ - (\widehat{DAB} + \widehat{ADC}) = 180^\circ - [[fill:120^\circ]] = [[fill:60^\circ]]$.[[br]]"
                                r"Vậy $\widehat{BCD}=110^\circ$ và $\widehat{BXC}=60^\circ$.",
                                tikz_vd2, "Hình 2", max_h="3.3cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 2.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho tứ giác $ABCD$ nội tiếp một đường tròn có $\\widehat{A} - \\widehat{C} = 100^\\circ$. Khẳng định nào sau đây là đúng? [[nguon:SGK Toán 9 tập hai, Bài tập cuối chương IX, Câu 9.38]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.24\\linewidth][l]{A. $\\widehat{A}=80^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{B. $\\widehat{C}=80^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{C. $\\widehat{B}+\\widehat{D}=100^\\circ$.}"
                            "\\makebox[0.24\\linewidth][l]{D. $\\widehat{A}=140^\\circ$.}"
                        ),
                        "solution": (
                            "$\\widehat{A} + \\widehat{C} = 180^\\circ$ và $\\widehat{A} - \\widehat{C} = 100^\\circ \\Rightarrow 2\\widehat{A} = 280^\\circ \\Rightarrow \\widehat{A} = 140^\\circ$.[[br]]"
                            "Vậy chọn D."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 3.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "Cho $ABCD$ là tứ giác nội tiếp. Tính số đo hai góc còn lại của tứ giác trong mỗi trường hợp sau: [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.18a--b]][[br]]"
                            "a) [NB] $\\widehat{A} = 60^\\circ$, $\\widehat{B} = 80^\\circ$;[[br]]"
                            "b) [NB] $\\widehat{B} = 70^\\circ$, $\\widehat{C} = 90^\\circ$."
                        ),
                        "solution": (
                            "a) $\\widehat{C} = 180^\\circ - 60^\\circ = 120^\\circ$; $\\widehat{D} = 180^\\circ - 80^\\circ = 100^\\circ$.[[br]]"
                            "b) $\\widehat{D} = 180^\\circ - 70^\\circ = 110^\\circ$; $\\widehat{A} = 180^\\circ - 90^\\circ = 90^\\circ$.[[br]]"
                            "Vậy a) $\\widehat{C}=120^\\circ, \\widehat{D}=100^\\circ$; b) $\\widehat{A}=90^\\circ, \\widehat{D}=110^\\circ$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 4.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB1",
                        "statement": (
                            side_by_side(
                                r"Cho đường tròn $(O)$, dây $BC$, điểm $A$ trên cung nhỏ $BC$ ($AB < AC$), đường kính $AK$, $AD \perp BC$ tại $D$ và $BE \perp AK$ tại $E$ (Hình 3). Biết tứ giác $ABDE$ nội tiếp. [[nguon:HK2 Phòng GD\&ĐT Ba Đình, 2024--2025, Bài IVb]]",
                                r"a) [NB] Trong tứ giác nội tiếp $ABDE$, góc $\widehat{KED}$ (góc ngoài tại $E$) bằng góc nào của tam giác $ABC$?[[br]]"
                                r"b) [NB] Trong $(O)$, góc $\widehat{AKC}$ bằng góc nào cùng chắn cung $AC$? Từ đó nêu cặp góc đồng vị cần suy $DE \parallel KC$.",
                                tikz_b4, "Hình 3", max_h="3.4cm"
                            )
                        ),
                        "solution": (
                            "a) Tứ giác $ABDE$ nội tiếp $\\Rightarrow \\widehat{KED} = \\widehat{ABD} = \\widehat{ABC}$ (góc ngoài bằng góc đối trong).[[br]]"
                            "b) Trong $(O)$, $\\widehat{AKC} = \\widehat{ABC}$ (cùng chắn cung $AC$) $\\Rightarrow \\widehat{KED} = \\widehat{AKC}$ (hai góc đồng vị) $\\Rightarrow DE \\parallel KC$.[[br]]"
                            "Vậy cặp góc đồng vị cần bắc cầu là $\\widehat{KED}$ và $\\widehat{AKC}$ (qua góc trung gian $\\widehat{ABC}$)."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 22 phút: Ví dụ 1 dẫn sang Bài 1; Ví dụ 2 dẫn sang Bài 2--4 (Bài 4 mở đường trực tiếp cho dạng song song ở Luyện tập 2).",
            },
            {
                "kind": "practice2",
                "number": 4,
                "title": "Luyện tập 2 — Thông hiểu, vận dụng",
                "blocks": [
                    {"type": "para", "variant": "heading", "text": "Mạch 2. Bắc cầu góc từ tứ giác nội tiếp"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            r"\textbf{Ví dụ 3.} Cho hình thang $ABCD$ ($AB \parallel CD$) nội tiếp đường tròn $(O)$. Chứng minh rằng $ABCD$ là hình thang cân. [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.21]][[br]]"
                            r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                            r"Vì $AB \parallel CD \Rightarrow \widehat{A} + \widehat{D} = [[fill:180^\circ]]$ (hai góc trong cùng phía).[[br]]"
                            r"Vì $ABCD$ nội tiếp $(O) \Rightarrow \widehat{B} + \widehat{D} = [[fill:180^\circ]]$ (tổng hai góc đối).[[br]]"
                            r"$\Rightarrow \widehat{A} = [[fill:\widehat{B}]]$ (cùng bù với $\widehat{D}$).[[br]]"
                            r"Vậy hình thang $ABCD$ có hai góc kề một đáy bằng nhau nên là hình thang cân."
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 5.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho nửa đường tròn $(O)$ đường kính $AB$. Lấy điểm $D$ thuộc nửa đường tròn, điểm $C$ thuộc cung $AD$; $AC$ cắt $BD$ tại $E$, $AD$ cắt $BC$ tại $H$. [[nguon:HK2 THCS Ngô Gia Tự, 2025--2026, đề 01, Bài 4.2a--b]][[br]]"
                            "a) [NB] Chứng minh tứ giác $CHDE$ nội tiếp.[[br]]"
                            "b) [TH] Chứng minh $\\widehat{DAB} = \\widehat{DEH}$."
                        ),
                        "solution": (
                            "a) $C, D \\in (O)$ đk $AB \\Rightarrow \\widehat{ACB} = \\widehat{ADB} = 90^\\circ \\Rightarrow \\widehat{HCE} = \\widehat{HDE} = 90^\\circ$.[[br]]"
                            "$\\triangle HCE$ vuông tại $C$, $\\triangle HDE$ vuông tại $D \\Rightarrow C, H, D, E$ cùng thuộc đường tròn đường kính $HE$.[[br]]"
                            "b) Tứ giác $CHDE$ nội tiếp $\\Rightarrow \\widehat{DEH} = \\widehat{DCH}$ (cùng chắn cung $DH$, tức $\\widehat{DCB}$).[[br]]"
                            "Trong $(O)$, $\\widehat{DAB} = \\widehat{DCB}$ (cùng chắn cung $BD$).[[br]]"
                            "Vậy tứ giác $CHDE$ nội tiếp và $\\widehat{DAB} = \\widehat{DEH}$."
                        ),
                        "hints": [
                            "Dùng góc nội tiếp chắn nửa đường tròn tại $C$ và $D$ cho ý a; ý b bắc cầu qua góc trung gian $\\widehat{DCB}$.",
                        ],
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 3. Chứng minh hai đường thẳng song song và vận dụng tia phân giác"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            r"\textbf{Ví dụ 4.} Cho tam giác nhọn $ABC$ ($AB < AC$) có đường cao $AD$. Gọi $N$, $T$ lần lượt là chân đường vuông góc kẻ từ $D$ đến $AB$, $AC$; biết tứ giác $ANDT$ nội tiếp. Chứng minh $\widehat{DNT} = \widehat{DAT}$. [[nguon:HK2 Phòng GD\&ĐT Cầu Giấy, 2024--2025, Câu IV.2b1]][[br]]"
                            r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                            r"Tứ giác $ANDT$ nội tiếp đường tròn đường kính $[[fill:AD]]$.[[br]]"
                            r"Trong đường tròn đó, hai góc nội tiếp $\widehat{DNT}$ và $\widehat{DAT}$ cùng chắn cung $[[fill:DT]]$.[[br]]"
                            r"$\Rightarrow \widehat{DNT} = [[fill:\widehat{DAT}]]$.[[br]]"
                            r"Vậy $\widehat{DNT} = \widehat{DAT}$."
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 5.} Cho $\triangle ABC$ nhọn ($AB < AC$) nội tiếp $(O)$, hai đường cao $BE$, $CF$ cắt nhau tại $H$; biết $BFEC$ nội tiếp. Tia $BE$, $CF$ cắt $(O)$ lần lượt tại $P$, $Q$ (Hình 4). Chứng minh $EF \parallel PQ$. [[nguon:GK2 THCS Phúc Lợi, 2024--2025, mã 901, Bài 4.2b2]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Tứ giác $BFEC$ nội tiếp $\Rightarrow \widehat{BEF} = [[fill:\widehat{BCF}]]$ (cùng chắn cung $BF$).[[br]]"
                                r"Trong $(O)$, $\widehat{BCQ} = [[fill:\widehat{BPQ}]]$ (cùng chắn cung $BQ$), hay $\widehat{BCF} = \widehat{EPQ}$.[[br]]"
                                r"$\Rightarrow \widehat{BEF} = [[fill:\widehat{EPQ}]]$, mà hai góc này ở vị trí đồng vị.[[br]]"
                                r"Vậy $EF \parallel PQ$.",
                                tikz_ly2, "Hình 4", max_h="3.4cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 6.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB5+TH2",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Kẻ đường cao $AH$ của $\\triangle ABC$ và đường kính $AK$ của $(O)$. "
                            "Gọi $M$ là hình chiếu của $C$ trên $AK$. [[nguon:HK2 THCS Nghĩa Tân, 2025--2026, Bài IV.2a--b1]][[br]]"
                            "a) [NB] Chứng minh tứ giác $AHMC$ nội tiếp.[[br]]"
                            "b) [TH] Chứng minh $HM \\parallel BK$."
                        ),
                        "solution": (
                            "a) $\\triangle AHC$ vuông tại $H$ và $\\triangle AMC$ vuông tại $M \\Rightarrow A, H, M, C$ cùng thuộc đường tròn đường kính $AC$.[[br]]"
                            "b) Tứ giác $AHMC$ nội tiếp $\\Rightarrow \\widehat{AMH} = \\widehat{ACH}$ (cùng chắn cung $AH$), tức $\\widehat{AMH} = \\widehat{ACB}$.[[br]]"
                            "Trong $(O)$, $\\widehat{AKB} = \\widehat{ACB}$ (cùng chắn cung $AB$).[[br]]"
                            "$\\Rightarrow \\widehat{AMH} = \\widehat{AKB}$, mà hai góc ở vị trí đồng vị (cát tuyến $AK$).[[br]]"
                            "Vậy $AHMC$ nội tiếp và $HM \\parallel BK$."
                        ),
                        "hints": [
                            "Từ tứ giác $AHMC$ nội tiếp bắc cầu góc $\\widehat{AMH}$ với $\\widehat{AKB}$ qua góc trung gian $\\widehat{ACB}$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 7.",
                        "level": 3,
                        "tier": "onclass",
                        "dang_id": "NB4+VD1",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O; R)$. Các đường cao $BE$, $CF$ của $\\triangle ABC$ cắt nhau tại $H$; tia $AH$ cắt $BC$ tại $D$. [[nguon:HK2 THCS Đoàn Thị Điểm, 2025--2026, Bài 7a--b1]][[br]]"
                            "a) [NB] Chứng minh $BFEC$ là tứ giác nội tiếp và $AD \\perp BC$.[[br]]"
                            "b) [VD] Chứng minh $EH$ là tia phân giác của góc $\\widehat{DEF}$."
                        ),
                        "solution": (
                            "a) $\\triangle BEC$ vuông tại $E$, $\\triangle BFC$ vuông tại $F \\Rightarrow B, F, E, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                            "$H$ là giao điểm hai đường cao $BE$, $CF$ nên $H$ là trực tâm $\\triangle ABC \\Rightarrow AH \\perp BC$, hay $AD \\perp BC$.[[br]]"
                            "b) Tương tự câu a), $\\triangle HEC$ vuông tại $E$ và $\\triangle HDC$ vuông tại $D \\Rightarrow CEHD$ nội tiếp đường tròn đường kính $HC$.[[br]]"
                            "$\\Rightarrow \\widehat{DEH} = \\widehat{DCH}$ (cùng chắn cung $DH$), tức $\\widehat{DEH} = \\widehat{BCF}$.[[br]]"
                            "Mặt khác $BFEC$ nội tiếp $\\Rightarrow \\widehat{FEH} = \\widehat{FEB} = \\widehat{FCB}$ (cùng chắn cung $BF$).[[br]]"
                            "$\\Rightarrow \\widehat{DEH} = \\widehat{FEH}$.[[br]]"
                            "Vậy $EH$ là tia phân giác của góc $\\widehat{DEF}$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 48 phút: Ví dụ 3 dẫn sang Bài 5; Ví dụ 4--5 dẫn sang Bài 6; Bài 7 làm độc lập như đi thi (cả 3 bài HS tự vẽ hình).",
            },
            {
                "kind": "reflection",
                "number": 5,
                "title": "Tổng kết",
                "blocks": [
                    {
                        "type": "mindmap",
                        "caption": "Điền các ô trống để tự tóm tắt buổi học",
                        "root": "Tứ giác nội tiếp \\& Bắc cầu góc",
                        "branches": [
                            {
                                "label": "Tính chất TGN",
                                "children": [
                                    {"label": "Tổng hai góc đối bằng [[blank:1.3cm]]"},
                                    {"label": "Góc ngoài $=$ góc [[blank:1.6cm]]"},
                                ],
                            },
                            {
                                "label": "Bắc cầu góc",
                                "children": [
                                    {"label": "Hai góc bằng nhau $\\Rightarrow$ tia [[blank:1.5cm]]"},
                                    {"label": "Đồng vị / so le trong $\\Rightarrow$ [[blank:1.5cm]]"},
                                ],
                            },
                        ],
                    },
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                    {
                        "type": "problem",
                        "label": "Bài 8.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB2",
                        "statement": (
                            "[NB] Khẳng định sau Đúng hay Sai? Trên đường tròn $(O)$, lấy bốn điểm $A$, $B$, $C$, $D$ sao cho $ABCD$ là tứ giác lồi. "
                            "Khi đó các đường trung trực của bốn cạnh $AB$, $BC$, $CD$, $DA$ cùng đi qua điểm $O$. [[nguon:SGK Toán 9 tập hai, Bài 29, HĐ2]]"
                        ),
                        "solution": "$OA = OB = OC = OD \\Rightarrow O$ nằm trên đường trung trực của cả bốn cạnh $AB, BC, CD, DA$.[[br]]Vậy khẳng định \\textbf{Đúng}.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 9.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB2",
                        "statement": (
                            "[NB] Cho hình bình hành $ABCD$ nội tiếp đường tròn $(O)$. Tính số đo góc $\\widehat{A}$ để suy ra $ABCD$ là hình chữ nhật. [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.20]]"
                        ),
                        "solution": (
                            "$ABCD$ là hình bình hành $\\Rightarrow \\widehat{A} = \\widehat{C}$; $ABCD$ nội tiếp $\\Rightarrow \\widehat{A} + \\widehat{C} = 180^\\circ$.[[br]]"
                            "$\\Rightarrow 2\\widehat{A} = 180^\\circ \\Rightarrow \\widehat{A} = 90^\\circ$.[[br]]"
                            "Vậy $\\widehat{A} = 90^\\circ$ nên hình bình hành $ABCD$ là hình chữ nhật."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 10.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB5+TH2",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ ($C \\neq A, B$) thuộc $(O)$, lấy điểm $D$ trên cung nhỏ $BC$; "
                            "$AC$ cắt $BD$ tại $E$; hạ $EH \\perp AB$ tại $H$; tia $DH$ cắt $(O)$ tại điểm thứ hai $F$. [[nguon:Thi thử vào 10 lần 2 Phòng GD\\&ĐT Thanh Oai, 2025--2026, Bài IV.2a--b1]][[br]]"
                            "a) [NB] Chứng minh tứ giác $AHDE$ nội tiếp.[[br]]"
                            "b) [TH] Chứng minh $EH \\parallel CF$."
                        ),
                        "solution": (
                            "a) $\\triangle AHE$ vuông tại $H$ và $\\triangle ADE$ vuông tại $D$ ($\\widehat{ADB}=90^\\circ$ chắn nửa ĐT) $\\Rightarrow A, H, D, E$ cùng thuộc đường tròn đường kính $AE$.[[br]]"
                            "b) Tứ giác $AHDE$ nội tiếp $\\Rightarrow \\widehat{EHD} = \\widehat{EAD}$ (cùng chắn cung $ED$), tức $\\widehat{EHF} = \\widehat{CAD}$.[[br]]"
                            "Trong $(O)$, $\\widehat{CAD} = \\widehat{CFD}$ (cùng chắn cung $CD$).[[br]]"
                            "$\\Rightarrow \\widehat{EHF} = \\widehat{CFD}$, mà hai góc ở vị trí so le trong (cát tuyến $DF$).[[br]]"
                            "Vậy $AHDE$ nội tiếp và $EH \\parallel CF$."
                        ),
                        "hints": [
                            "Bắc cầu $\\widehat{EHF}$ và $\\widehat{CFD}$ (so le trong) qua góc trung gian $\\widehat{CAD}$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 11.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O)$ có hai đường kính $AB$ và $CD$ vuông góc với nhau tại $O$. Trên tia đối của tia $CA$ lấy điểm $M$ ($M \\neq C$). "
                            "Kẻ $CH \\perp BM$ tại $H$. Biết đã chứng minh tứ giác $BOCH$ nội tiếp. [[nguon:HK2 THCS Cầu Diễn, 2025--2026, Bài IV.2b1]][[br]]"
                            "a) [NB] Tính số đo góc $\\widehat{OBC}$ và góc $\\widehat{OCB}$ của tam giác vuông cân $OBC$.[[br]]"
                            "b) [TH] Chứng minh $HO$ là tia phân giác của góc $\\widehat{BHC}$."
                        ),
                        "solution": (
                            "a) $\\triangle OBC$ vuông cân tại $O$ ($OB = OC = R$, $AB \\perp CD$) $\\Rightarrow \\widehat{OBC} = \\widehat{OCB} = 45^\\circ$.[[br]]"
                            "b) Tứ giác $BOCH$ nội tiếp $\\Rightarrow \\widehat{BHO} = \\widehat{BCO} = 45^\\circ$ (cùng chắn cung $BO$) và $\\widehat{CHO} = \\widehat{CBO} = 45^\\circ$ (cùng chắn cung $CO$).[[br]]"
                            "$\\Rightarrow \\widehat{BHO} = \\widehat{CHO} = 45^\\circ$.[[br]]"
                            "Vậy $HO$ là tia phân giác của góc $\\widehat{BHC}$."
                        ),
                        "hints": [
                            "Từ tứ giác $BOCH$ nội tiếp, chỉ ra $\\widehat{BHO} = \\widehat{BCO}$ và $\\widehat{CHO} = \\widehat{CBO}$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 12.",
                        "level": 3,
                        "tier": "btvn",
                        "dang_id": "VD1",
                        "draw": True,
                        "statement": (
                            "[VD] Cho tam giác $ABC$ ($AB > AC$) nội tiếp đường tròn tâm $O$. Gọi $M$ là trung điểm của đoạn thẳng $BC$; $E$, $F$ lần lượt là chân đường vuông góc kẻ từ $M$ đến các đường thẳng $AB$, $AC$. "
                            "Đường thẳng $AM$ cắt đường tròn $(O)$ tại điểm thứ hai là $K$. Chứng minh tứ giác $AEMF$ nội tiếp và $\\widehat{KBC} = \\widehat{MEF}$. [[nguon:Thi thử vào 10 lần 1 THPT Sơn Tây, 2024--2025, Bài IV ý 1--2a]]"
                        ),
                        "solution": (
                            "Xét $\\triangle AEM$ vuông tại $E$ và $\\triangle AFM$ vuông tại $F$: $A, E, M, F$ cùng thuộc đường tròn đường kính $AM$, nên tứ giác $AEMF$ nội tiếp.[[br]]"
                            "Trong đường tròn ngoại tiếp $AEMF$: $\\widehat{MEF} = \\widehat{MAF}$ (cùng chắn cung $MF$), tức $\\widehat{MEF} = \\widehat{KAC}$.[[br]]"
                            "Trong $(O)$, $\\widehat{KAC} = \\widehat{KBC}$ (hai góc nội tiếp cùng chắn cung $KC$).[[br]]"
                            "$\\Rightarrow \\widehat{KBC} = \\widehat{MEF}$.[[br]]"
                            "Vậy tứ giác $AEMF$ nội tiếp và $\\widehat{KBC} = \\widehat{MEF}$."
                        ),
                        "hints": [],
                    },
                ],
                "solution": "Đáp án sơ đồ tư duy: $180^\\circ$ · đối trong · phân giác · song song.",
                "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. BTVN Bài 8--12 in thành phiếu riêng, khoảng 40 phút.",
            },
        ],
    }


def main():
    pc = build_phieu_c()
    pd = build_phieu_d()
    (OUT_DIR / "phieu-c-luyen-tap-chung-chuong-ix.json").write_text(json.dumps(pc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "phieu-4-tu-giac-noi-tiep.json").write_text(json.dumps(pd, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Wrote phieu-c and phieu-d successfully.")


if __name__ == "__main__":
    main()
