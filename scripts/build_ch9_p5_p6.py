#!/usr/bin/env python3
"""Sinh Phiếu 5 (phieu-e) và Phiếu 6 (phieu-f) Chương IX lớp 9C theo Luật 16/11 + Checklist 23/11.

Chạy: .venv/bin/python scripts/build_ch9_p5_p6.py
"""
import json
import math
from pathlib import Path

OUT_DIR = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep")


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
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def sec_inter(p_on, p_dir):
    dx, dy = p_dir[0] - p_on[0], p_dir[1] - p_on[1]
    t = -2 * (p_on[0] * dx + p_on[1] * dy) / (dx * dx + dy * dy)
    return (p_on[0] + t * dx, p_on[1] + t * dy)


def right_angle_mark(v, p1, p2, size=0.15):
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


def build_phieu_e():
    # Theory 1: Hệ thức tích IA·IB = IC·ID (hai dây cắt nhau tại I)
    A1 = ptv(1.15, 140); B1 = ptv(1.15, -25); C1 = ptv(1.15, 55); D1 = ptv(1.15, 225)
    I1 = inter(A1, B1, C1, D1)
    tikz_ly1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        f"\\coordinate (A) at ({A1[0]:.3f},{A1[1]:.3f});"
        f"\\coordinate (B) at ({B1[0]:.3f},{B1[1]:.3f});"
        f"\\coordinate (C) at ({C1[0]:.3f},{C1[1]:.3f});"
        f"\\coordinate (D) at ({D1[0]:.3f},{D1[1]:.3f});"
        f"\\coordinate (I) at ({I1[0]:.3f},{I1[1]:.3f});"
        r"\draw[ink] (A)--(B) (C)--(D);"
        r"\draw[brand, dashed] (A)--(C) (B)--(D);"
        r"\foreach \p in {A,B,C,D,I}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[above left=1pt] at (A) {$A$}; \node[below right=1pt] at (B) {$B$};"
        r"\node[above right=1pt] at (C) {$C$}; \node[below left=1pt] at (D) {$D$}; \node[above=3pt] at (I) {$I$};"
        r"\end{tikzpicture}"
    )

    # Theory 2: OA ⊥ EF qua đường kính phụ AK (AK ⊥ EF vì ∠AEF = ∠ACB và ∠KAC + ∠ACB = 90°)
    A2 = ptv(1.2, 112); B2 = ptv(1.2, 208); C2 = ptv(1.2, -28)
    K2 = (-A2[0], -A2[1])
    E2 = proj(B2, A2, C2); F2 = proj(C2, A2, B2)
    M2 = inter(A2, K2, E2, F2)
    tikz_ly2 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.2);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A2[0]:.3f},{A2[1]:.3f});"
        f"\\coordinate (B) at ({B2[0]:.3f},{B2[1]:.3f});"
        f"\\coordinate (C) at ({C2[0]:.3f},{C2[1]:.3f});"
        f"\\coordinate (K) at ({K2[0]:.3f},{K2[1]:.3f});"
        f"\\coordinate (E) at ({E2[0]:.3f},{E2[1]:.3f});"
        f"\\coordinate (F) at ({F2[0]:.3f},{F2[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (B)--(E) (C)--(F) (C)--(K);"
        r"\draw[brand, line width=0.95pt] (A)--(K) (E)--(F);"
        + right_angle_mark(M2, A2, E2, 0.12)
        + right_angle_mark(C2, A2, K2, 0.13)
        + r"\foreach \p in {O,A,B,C,K,E,F}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below left=3pt] at (O) {$O$}; \node[above left=1pt] at (A) {$A$};"
        r"\node[below left=1pt] at (B) {$B$}; \node[below right=1pt] at (C) {$C$};"
        r"\node[below right=1pt] at (K) {$K$}; \node[right=1pt] at (E) {$E$}; \node[left=1pt] at (F) {$F$};"
        r"\end{tikzpicture}"
    )

    # Bài 1 (sgk-9.5, H.9.10): S ngoài (O) đk AB, SA cắt (O) tại M, SB cắt (O) tại N, P = AN ∩ BM => SP ⊥ AB
    A5, B5 = (-1.15, 0.0), (1.15, 0.0)
    S5 = (0.35, 1.85)
    M5 = proj(B5, A5, S5); N5 = proj(A5, B5, S5)
    P5 = inter(A5, N5, B5, M5)
    tikz_b1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0); \coordinate (A) at (-1.15,0); \coordinate (B) at (1.15,0);"
        f"\\coordinate (S) at ({S5[0]:.3f},{S5[1]:.3f});"
        f"\\coordinate (M) at ({M5[0]:.3f},{M5[1]:.3f});"
        f"\\coordinate (N) at ({N5[0]:.3f},{N5[1]:.3f});"
        f"\\coordinate (P) at ({P5[0]:.3f},{P5[1]:.3f});"
        r"\draw[ink] (A)--(B) (S)--(A) (S)--(B) (B)--(M) (A)--(N);"
        r"\draw[brand, dashed] (S)--(P);"
        + right_angle_mark(M5, B5, A5, 0.13)
        + right_angle_mark(N5, A5, B5, 0.13)
        + r"\foreach \p in {O,A,B,S,M,N,P}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (O) {$O$}; \node[left=1pt] at (A) {$A$}; \node[right=1pt] at (B) {$B$};"
        r"\node[above=1pt] at (S) {$S$}; \node[above left=1pt] at (M) {$M$}; \node[above right=1pt] at (N) {$N$};"
        r"\node[below=3pt] at (P) {$P$};"
        r"\end{tikzpicture}"
    )

    # VD4 (ck2-hoai-duc-2024-IV2): (O) đk AB ⊥ CD tại I (I giữa A, O), E trên cung nhỏ BC, AE cắt CD tại K -> AK·AE = AI·AB
    A4, B4 = (-1.15, 0.0), (1.15, 0.0)
    I4 = (-0.5, 0.0)
    yc = math.sqrt(1.15**2 - 0.5**2)
    C4, D4 = (-0.5, yc), (-0.5, -yc)
    E4 = ptv(1.15, 35)
    K4 = inter(A4, E4, C4, D4)
    tikz_vd4 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0); \coordinate (A) at (-1.15,0); \coordinate (B) at (1.15,0);"
        f"\\coordinate (I) at ({I4[0]:.3f},{I4[1]:.3f});"
        f"\\coordinate (C) at ({C4[0]:.3f},{C4[1]:.3f});"
        f"\\coordinate (D) at ({D4[0]:.3f},{D4[1]:.3f});"
        f"\\coordinate (E) at ({E4[0]:.3f},{E4[1]:.3f});"
        f"\\coordinate (K) at ({K4[0]:.3f},{K4[1]:.3f});"
        r"\draw[ink] (A)--(B) (C)--(D) (A)--(E) (B)--(E);"
        + right_angle_mark(I4, B4, C4, 0.13)
        + right_angle_mark(E4, A4, B4, 0.13)
        + r"\foreach \p in {O,A,B,I,C,D,E,K}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below=2pt] at (O) {$O$}; \node[left=1pt] at (A) {$A$}; \node[right=1pt] at (B) {$B$};"
        r"\node[below left=1pt] at (I) {$I$}; \node[above left=1pt] at (C) {$C$}; \node[below left=1pt] at (D) {$D$};"
        r"\node[above right=1pt] at (E) {$E$}; \node[above left=1pt] at (K) {$K$};"
        r"\end{tikzpicture}"
    )

    return {
        "slug": "phieu-e-khuon-cau-iv-2-y-b-he-thuc-tich-va-goc-bang-nhau",
        "title": "Khuôn Câu IV.2 ý b. Hệ thức tích \\& Chứng minh vuông góc / trực tâm",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 5",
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
                            "Trả lời nhanh 3 câu khởi động:[[br]]"
                            "1) Muốn chứng minh hệ thức tích $IA\\cdot IB = IC\\cdot ID$, ta cần viết lại thành tỉ lệ thức nào rồi ghép cặp tam giác nào đồng dạng?[[br]]"
                            "2) Trong $\\triangle ABC$ có hai đường cao $BE$, $CF$ cắt nhau tại $H$, đường thẳng $AH$ có quan hệ thế nào với $BC$?[[br]]"
                            "3) Muốn chứng minh $AK \\perp EF$ (với $M = AK \\cap EF$), ta cần chỉ ra tổng hai góc nhọn nào trong $\\triangle AME$ bằng $90^\\circ$?"
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "note",
                        "text": (
                            "\\textbf{Nhắc lại hai chìa khóa của Câu IV.2 ý b.}[[br]]"
                            "$\\bullet$\\; \\textbf{Chứng minh tích $AB\\cdot AC = AD\\cdot AT$:} Đổi tích thành tỉ lệ thức $\\frac{AB}{AD} = \\frac{AT}{AC}$ $\\rightarrow$ ghép hàng ngang (hoặc cột dọc) ra cặp tam giác $\\triangle ABD \\backsim \\triangle ATC$ (g-g).[[br]]"
                            "$\\bullet$\\; \\textbf{Chứng minh vuông góc:} Dùng trực tâm tam giác, hoặc kẻ đường kính phụ $AK$ rồi cộng hai góc phụ nhau bằng $90^\\circ$ (chuẩn SGK KNTT, không dùng góc tạo bởi tiếp tuyến và dây cung)."
                        ),
                    },
                ],
                "solution": "1) $\\frac{IA}{IC}=\\frac{ID}{IB} \\rightarrow \\triangle IAC \\backsim \\triangle IDB$. 2) $AH \\perp BC$ ($H$ là trực tâm). 3) $\\widehat{EAM} + \\widehat{AEM} = 90^\\circ$.",
                "teacher_note": "Kiểm tra bài cũ 3--5 phút: kiểm tra phản xạ đổi tích sang tỉ số và nhận trực tâm.",
            },
            {
                "kind": "concept",
                "number": 2,
                "title": "Kiến thức cần nhớ",
                "blocks": [
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "1. Quy trình 3 bước chứng minh hệ thức tích",
                        "text": (
                            "\\nhanly{Bước 1 (Nháp ngược).} Đổi tích $IA\\cdot IB = IC\\cdot ID$ thành tỉ lệ thức $\\frac{IA}{IC} = \\frac{ID}{IB}$ để chọn cặp tam giác $\\triangle IAC$ và $\\triangle IDB$.[[br]]"
                            "\\nhanly{Bước 2 (Chứng minh).} Chứng minh $\\triangle IAC \\backsim \\triangle IDB$ (g-g) nhờ góc đối đỉnh / góc chung / góc $90^\\circ$ và góc nội tiếp cùng chắn cung.[[br]]"
                            "\\nhanly{Bước 3 (Kết luận).} Rút đúng tỉ số cạnh tương ứng rồi nhân chéo ra hệ thức tích cần chứng minh."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly1, "caption": "", "pos": "right"},
                    },
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "2. Kĩ thuật chứng minh $OA \\perp EF$ bằng đường kính phụ $AK$",
                        "text": (
                            "\\nhanly{Bước 1 (Kẻ đường kính phụ).} Kẻ đường kính $AK$ của $(O) \\Rightarrow \\widehat{ACK} = 90^\\circ \\Rightarrow \\widehat{KAC} + \\widehat{AKC} = 90^\\circ$.[[br]]"
                            "\\nhanly{Bước 2 (Chuyển góc).} $\\widehat{AKC} = \\widehat{ABC}$ (cùng chắn $\\overset{\\frown}{AC}$); tứ giác $BFEC$ nội tiếp $\\Rightarrow \\widehat{AEF} = \\widehat{ABC}$.[[br]]"
                            "\\nhanly{Bước 3 (Cộng góc $90^\\circ$).} $\\widehat{KAC} + \\widehat{AEF} = 90^\\circ \\Rightarrow AK \\perp EF$, hay $OA \\perp EF$."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly2, "caption": "", "pos": "right"},
                    },
                ],
                "teacher_note": "5 phút: chốt rõ đường kính phụ $AK$ giúp chứng minh $OA \\perp EF$ hoàn toàn theo SGK KNTT (không cần góc tạo bởi tiếp tuyến và dây cung).",
            },
            {
                "kind": "practice1",
                "number": 3,
                "title": "Luyện tập 1 — Nhận biết",
                "blocks": [
                    {
                        "type": "para",
                        "text": (
                            "\\textbf{Đích của buổi học:} Bài 6 — giải trọn vẹn khuôn Câu IV.2 ý a--b gồm chứng minh tứ giác nội tiếp, hệ thức tích bằng đồng dạng (g-g) và suy tia phân giác.[[br]]"
                            "Mạch 1 luyện tách bước cực nhanh cho cả hai mảng (đổi tích sang tỉ số, trực tâm, bổ đề góc phụ); Mạch 2--3 luyện trình bày hoàn chỉnh."
                        ),
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 1. Tách bước hệ thức tích, trực tâm và bổ đề góc phụ"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            r"\textbf{Ví dụ 1.} Cho nửa đường tròn $(O)$ đường kính $AB$, tiếp tuyến $Ax$, lấy $C \in Ax$, $D = BC \cap (O)$, $M \in AD$, $MH \perp AB$ tại $H$. "
                            r"Điền hai bước nhanh để định hướng chứng minh $AD\cdot AM = AH\cdot AB$. [[nguon:Thi thử vào 10 lần 2 Phòng GD\&ĐT Quốc Oai, 2024--2025, Câu 4a2]][[br]]"
                            r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                            r"$\bullet$\; Đổi tích thành tỉ lệ thức: $AD\cdot AM = AH\cdot AB \Rightarrow \dfrac{AD}{AB} = [[fill:\dfrac{AH}{AM}]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            r"$\bullet$\; Chọn cặp tam giác đồng dạng (g-g): $\triangle AHM$ và $[[fill:\triangle ADB]]$ (có $\widehat{DAB}$ chung và $\widehat{AHM} = \widehat{ADB} = [[fill:90^\circ]]$).[[br]]"
                            r"Vậy ta chứng minh $\triangle AHM \backsim \triangle ADB$ (g-g) rồi suy ra $AD\cdot AM = AH\cdot AB$."
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 1.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            side_by_side(
                                r"Cho đường tròn $(O)$ đường kính $AB$ và điểm $S$ nằm ngoài $(O)$. Hai đường thẳng $SA$, $SB$ lần lượt cắt $(O)$ tại $M$ ($M \neq A$) và $N$ ($N \neq B$); gọi $P = BM \cap AN$ (Hình 1). [[nguon:SGK Toán 9 tập hai, Bài 27, Bài tập 9.5]]",
                                r"a) [NB] Khẳng định nào đúng về hai góc $\widehat{AMB}$ và $\widehat{ANB}$?[[br]]"
                                r"A. Đều bằng $60^\circ$.\quad B. Đều bằng $90^\circ$.\quad C. Phụ nhau.\quad D. Bù nhau.[[br]]"
                                r"b) [NB] Từ đó $P$ là điểm đặc biệt nào của $\triangle SAB$ để suy ngay $SP \perp AB$?[[br]]"
                                r"A. Trọng tâm.\quad B. Tâm ngoại tiếp.\quad C. Trực tâm.\quad D. Tâm nội tiếp.",
                                tikz_b1, "Hình 1", max_h="3.5cm"
                            )
                        ),
                        "solution": (
                            "a) $\\widehat{AMB} = \\widehat{ANB} = 90^\\circ$ (hai góc nội tiếp chắn nửa đường tròn đường kính $AB$) $\\Rightarrow$ chọn B.[[br]]"
                            "b) $BM \\perp SA$ và $AN \\perp SB$ nên $P = BM \\cap AN$ là trực tâm $\\triangle SAB \\Rightarrow SP \\perp AB \\Rightarrow$ chọn C.[[br]]"
                            "Vậy a) B, b) C."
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
                            "Từ điểm $S$ nằm ngoài $(O)$, kẻ hai tiếp tuyến $SA$, $SB$ ($A, B$ là tiếp điểm), $H = SO \\cap AB$. Cát tuyến $SCD$ cắt $(O)$ tại $C$, $D$ ($C$ nằm giữa $S$, $D$). [[nguon:GK2 THCS Trưng Vương, 2025--2026, Bài IV.2b]][[br]]"
                            "a) [NB] Đổi hệ thức $SH\\cdot SO = SA^2$ thành tỉ lệ thức và gọi tên hai tam giác vuông đồng dạng (g-g) cần xét.[[br]]"
                            "b) [NB] Tương tự, đổi hệ thức $SA^2 = SC\\cdot SD$ thành tỉ lệ thức và gọi tên cặp tam giác đồng dạng cần xét."
                        ),
                        "solution": (
                            "a) $\\dfrac{SH}{SA} = \\dfrac{SA}{SO} \\rightarrow$ xét $\\triangle SHA$ và $\\triangle SAO$ (vuông tại $H, A$, chung $\\widehat{ASO}$).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "b) $\\dfrac{SA}{SC} = \\dfrac{SD}{SA} \\rightarrow$ xét $\\triangle SAC$ và $\\triangle SDA$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy cần hai cặp tam giác $\\triangle SHA \\backsim \\triangle SAO$ và $\\triangle SAC \\backsim \\triangle SDA$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 3.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            "Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, trực tâm $H$ ($AH \\perp BC$ tại $D$). Kẻ đường kính $AK$ của $(O)$. [[nguon:SGK Toán 9 tập hai, Bài 28, Bài tập 9.9]][[br]]"
                            "a) [NB] Nêu tên hai góc lần lượt phụ với $\\widehat{ABC}$ (trong $\\triangle ABD$ vuông tại $D$) và phụ với $\\widehat{AKC}$ (trong $\\triangle ACK$ vuông tại $C$).[[br]]"
                            "b) [NB] Vì $\\widehat{ABC} = \\widehat{AKC}$ (cùng chắn cung $AC$), suy ra hệ thức giữa $\\widehat{BAH}$ và $\\widehat{OAC}$."
                        ),
                        "solution": (
                            "a) $\\widehat{BAH}$ phụ với $\\widehat{ABC}$; $\\widehat{KAC}$ (tức $\\widehat{OAC}$) phụ với $\\widehat{AKC}$.[[br]]"
                            "b) $\\widehat{ABC} = \\widehat{AKC} \\Rightarrow \\widehat{BAH} = \\widehat{OAC}$ (cùng phụ hai góc bằng nhau).[[br]]"
                            "Vậy $\\widehat{BAH} = \\widehat{OAC}$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 22 phút: Ví dụ 1 làm mẫu; Bài 1 trắc nghiệm 2 ý; Bài 2--3 trả lời ngắn mở đường thẳng cho Luyện tập 2.",
            },
            {
                "kind": "practice2",
                "number": 4,
                "title": "Luyện tập 2 — Thông hiểu, vận dụng",
                "blocks": [
                    {"type": "para", "variant": "heading", "text": "Mạch 2. Chứng minh hệ thức tích hai đoạn thẳng"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 2.} Cho đường tròn $(O)$ và hai dây cung $AB$, $CD$ cắt nhau tại điểm $I$ nằm trong $(O)$ (Hình 2). Chứng minh rằng $IA \cdot IB = IC \cdot ID$. [[nguon:SGK Toán 9 tập hai, Bài 27, Bài tập 9.4b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Xét $\triangle IAC$ và $\triangle IDB$:[[br]]"
                                r"$\bullet$\; $\widehat{AIC} = [[fill:\widehat{DIB}]]$ (hai góc đối đỉnh);[[br]]"
                                r"$\bullet$\; $\widehat{ICA} = [[fill:\widehat{IBD}]]$ (góc nội tiếp cùng chắn cung $AD$).[[br]]"
                                r"$\Rightarrow \triangle IAC \backsim [[fill:\triangle IDB]]$ (g-g) $\Rightarrow \dfrac{IA}{ID} = [[fill:\dfrac{IC}{IB}]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"Vậy $IA\cdot IB = IC\cdot ID$.",
                                tikz_ly1, "Hình 2", max_h="3.3cm"
                            )
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 3.} Cho đường tròn $(O; R)$ đường kính $AB$ vuông góc với dây $CD$ tại điểm $I$ ($I$ giữa $A$ và $O$). Lấy $E$ trên cung nhỏ $BC$ ($E \neq B, C$), $AE$ cắt $CD$ tại $K$ (Hình 3). Chứng minh $AK\cdot AE = AI\cdot AB$. [[nguon:HK2 Phòng GD\&ĐT Hoài Đức, 2024--2025, Bài IV.2b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"$E \in (O)$ đk $AB \Rightarrow \widehat{AEB} = [[fill:90^\circ]]$ (góc chắn nửa ĐT).[[br]]"
                                r"Xét $\triangle AIK$ và $\triangle AEB$: $\widehat{EAB}$ chung và $\widehat{AIK} = \widehat{AEB} = [[fill:90^\circ]]$.[[br]]"
                                r"$\Rightarrow \triangle AIK \backsim [[fill:\triangle AEB]]$ (g-g) $\Rightarrow \dfrac{AI}{AE} = [[fill:\dfrac{AK}{AB}]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"Vậy $AK\cdot AE = AI\cdot AB$.",
                                tikz_vd4, "Hình 3", max_h="3.3cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 4.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Các đường cao $AD$, $BE$, $CF$ của tam giác $ABC$ cắt nhau tại $H$; kẻ đường kính $AT$ của đường tròn $(O)$. [[nguon:HK2 THCS Đại Áng, 2025--2026, Bài IV.2a--b1]][[br]]"
                            "a) [NB] Chứng minh tứ giác $ABDE$ nội tiếp.[[br]]"
                            "b) [TH] Chứng minh đẳng thức $AB\\cdot AC = AD\\cdot AT$."
                        ),
                        "solution": (
                            "a) $\\triangle ADB$ vuông tại $D$, $\\triangle AEB$ vuông tại $E \\Rightarrow A, B, D, E$ cùng thuộc đường tròn đường kính $AB$.[[br]]"
                            "b) $AT$ là đường kính của $(O)$, $C \\in (O) \\Rightarrow \\widehat{ACT} = 90^\\circ$ (góc chắn nửa ĐT).[[br]]"
                            "Xét $\\triangle ABD$ và $\\triangle ATC$: $\\widehat{ADB} = \\widehat{ACT} = 90^\\circ$ và $\\widehat{ABD} = \\widehat{ATC}$ (cùng chắn cung $AC$).[[br]]"
                            "$\\Rightarrow \\triangle ABD \\backsim \\triangle ATC$ (g-g) $\\Rightarrow \\dfrac{AB}{AT} = \\dfrac{AD}{AC}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $ABDE$ nội tiếp và $AB\\cdot AC = AD\\cdot AT$."
                        ),
                        "hints": [
                            "Ghép $\\triangle ABD \\backsim \\triangle ATC$ (g-g) rồi rút tỉ số cạnh tương ứng.",
                        ],
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 3. Chứng minh vuông góc và vận dụng trọn khuôn Câu IV.2a--b"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 4.} Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp $(O)$, hai đường cao $BE$, $CF$ cắt nhau tại $H$; biết tứ giác $BFEC$ nội tiếp (Hình 4). Chứng minh $OA \perp EF$. [[nguon:GK2 THCS Phan Đình Giót, 2024--2025, Bài 4.2b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"Kẻ đường kính $AK$ của $(O) \Rightarrow \widehat{ACK} = [[fill:90^\circ]] \Rightarrow \widehat{KAC} + \widehat{AKC} = [[fill:90^\circ]]$.[[br]]"
                                r"Trong $(O)$: $\widehat{AKC} = [[fill:\widehat{ABC}]]$ (cùng chắn cung $AC$).[[br]]"
                                r"Tứ giác $BFEC$ nội tiếp $\Rightarrow \widehat{AEF} = [[fill:\widehat{ABC}]]$ (góc ngoài bằng góc đối trong).[[br]]"
                                r"$\Rightarrow \widehat{KAC} + \widehat{AEF} = 90^\circ \Rightarrow AK \perp EF$.[[br]]"
                                r"Vậy $OA \perp EF$.",
                                tikz_ly2, "Hình 4", max_h="3.4cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 5.",
                        "level": 2,
                        "tier": "onclass",
                        "dang_id": "NB5+TH2",
                        "draw": True,
                        "statement": (
                            "Cho đường tròn $(O; R)$ ngoại tiếp tam giác nhọn $ABC$ ($AB < AC$). Ba đường cao $BE$ ($E \\in AC$), $CF$ ($F \\in AB$) và $AD$ ($D \\in BC$) đồng quy tại trực tâm $H$. Vẽ đường kính $AK$ của đường tròn $(O; R)$. [[nguon:HK2 THCS\\&THPT M.V. Lô-mô-nô-xốp, 2025--2026, Bài IV.2a--b2]][[br]]"
                            "a) [NB] Chứng minh bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một đường tròn.[[br]]"
                            "b) [TH] Chứng minh đường kính $AK$ vuông góc với đường thẳng $EF$."
                        ),
                        "solution": (
                            "a) $\\triangle BEC$ vuông tại $E$, $\\triangle BFC$ vuông tại $F \\Rightarrow B, F, E, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                            "b) Tứ giác $BFEC$ nội tiếp $\\Rightarrow \\widehat{AEF} = \\widehat{ABC}$ (góc ngoài tại $E$ bằng góc đối trong $\\widehat{FBC}$).[[br]]"
                            "$AK$ là đường kính $(O)$, $C \\in (O) \\Rightarrow \\widehat{ACK} = 90^\\circ \\Rightarrow \\widehat{KAC} + \\widehat{AKC} = 90^\\circ$.[[br]]"
                            "Trong $(O)$, $\\widehat{AKC} = \\widehat{ABC}$ (cùng chắn cung $AC$) $\\Rightarrow \\widehat{KAC} + \\widehat{AEF} = 90^\\circ$.[[br]]"
                            "Gọi $M = AK \\cap EF$; trong $\\triangle AME$ có $\\widehat{AME} = 180^\\circ - 90^\\circ = 90^\\circ$.[[br]]"
                            "Vậy $B$, $F$, $E$, $C$ cùng thuộc một đường tròn và $AK \\perp EF$."
                        ),
                        "hints": [
                            "Chỉ ra $\\widehat{AEF} = \\widehat{ABC} = \\widehat{AKC}$, rồi cộng với $\\widehat{KAC}$ bằng $90^\\circ$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 6.",
                        "level": 3,
                        "tier": "onclass",
                        "dang_id": "NB4+VD1",
                        "draw": True,
                        "statement": (
                            "Cho tứ giác $ABCD$ nội tiếp $(O)$ đường kính $AD$ (điểm $B$ thuộc cung nhỏ $AC$). Gọi $H$ là giao điểm của $AC$ và $BD$; kẻ $HK \\perp AD$ tại $K$. [[nguon:Thi thử vào 10 lần 1 Phòng GD\\&ĐT Quốc Oai, 2024--2025, Câu 4a--b]][[br]]"
                            "a) [NB] Chứng minh tứ giác $ABHK$ nội tiếp.[[br]]"
                            "b) [VD] Chứng minh $AH\\cdot AC = AK\\cdot AD$ và $BD$ là tia phân giác của góc $\\widehat{CBK}$."
                        ),
                        "solution": (
                            "a) $AD$ là đường kính $(O)$, $B \\in (O) \\Rightarrow \\widehat{ABD} = 90^\\circ \\Rightarrow \\triangle ABH$ vuông tại $B$.[[br]]"
                            "$HK \\perp AD \\Rightarrow \\triangle AKH$ vuông tại $K \\Rightarrow A, B, H, K$ cùng thuộc đường tròn đường kính $AH$.[[br]]"
                            "b) $C \\in (O)$ đk $AD \\Rightarrow \\widehat{ACD} = 90^\\circ$. Xét $\\triangle AHK$ và $\\triangle ADC$: $\\widehat{DAC}$ chung, $\\widehat{AKH} = \\widehat{ACD} = 90^\\circ$.[[br]]"
                            "$\\Rightarrow \\triangle AHK \\backsim \\triangle ADC$ (g-g) $\\Rightarrow \\dfrac{AH}{AD} = \\dfrac{AK}{AC} \\Rightarrow AH\\cdot AC = AK\\cdot AD$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Tứ giác $ABHK$ nội tiếp $\\Rightarrow \\widehat{HBK} = \\widehat{HAK}$ (cùng chắn cung $HK$), tức $\\widehat{DBK} = \\widehat{CAD}$.[[br]]"
                            "Trong $(O)$, $\\widehat{CAD} = \\widehat{CBD}$ (cùng chắn cung $CD$) $\\Rightarrow \\widehat{DBK} = \\widehat{CBD}$.[[br]]"
                            "Vậy $ABHK$ nội tiếp, $AH\\cdot AC = AK\\cdot AD$ và $BD$ là tia phân giác của $\\widehat{CBK}$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 48 phút: Ví dụ 2--3 dẫn sang Bài 4; Ví dụ 4 dẫn sang Bài 5; Bài 6 làm độc lập trọn khuôn Câu IV.2a--b.",
            },
            {
                "kind": "reflection",
                "number": 5,
                "title": "Tổng kết",
                "blocks": [
                    {
                        "type": "mindmap",
                        "caption": "Điền các ô trống để tự tóm tắt buổi học",
                        "root": "Hệ thức tích \\& Vuông góc",
                        "branches": [
                            {
                                "label": "Hệ thức tích",
                                "children": [
                                    {"label": "Đổi tích $\\rightarrow$ [[blank:1.6cm]]"},
                                    {"label": "Ghép 2 $\\triangle$ đồng dạng [[blank:1.2cm]]"},
                                ],
                            },
                            {
                                "label": "Chứng minh vuông góc",
                                "children": [
                                    {"label": "Giao 2 đường cao là [[blank:1.5cm]]"},
                                    {"label": "Kẻ đường kính phụ $\\Rightarrow$ tổng 2 góc $= [[blank:1.2cm]]$"},
                                ],
                            },
                        ],
                    },
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                    {
                        "type": "problem",
                        "label": "Bài 7.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB3",
                        "statement": (
                            "Cho tam giác $ABC$ có các đường cao $BE$, $CF$ cắt nhau tại $H$. Gọi $M$ là trung điểm $BC$ và $I$ là trung điểm $AH$. [[nguon:SGK Toán 9 tập hai, Bài tập cuối chương IX, Bài 9.40]][[br]]"
                            "a) [NB] Nêu vị trí tâm và đường kính của đường tròn ngoại tiếp tứ giác $AEHF$.[[br]]"
                            "b) [NB] Chỉ ra hai tam giác cân $IEH$ và $MEB$ (cân tại $I$, $M$) để giải thích vì sao $\\widehat{MEI} = 90^\\circ$ (tức $ME \\perp IE$)."
                        ),
                        "solution": (
                            "a) $\\triangle AEH$ vuông tại $E$, $\\triangle AFH$ vuông tại $F \\Rightarrow AEHF$ nội tiếp đường tròn đường kính $AH$, tâm $I$.[[br]]"
                            "b) $\\triangle IEH$ cân tại $I \\Rightarrow \\widehat{IEH} = \\widehat{IHE}$; $\\triangle MEB$ cân tại $M$ ($ME=MB=\\frac{BC}{2}$) $\\Rightarrow \\widehat{MEB} = \\widehat{MBE}$.[[br]]"
                            "Mà $\\widehat{IHE} = \\widehat{BHD}$ (đối đỉnh) và $\\widehat{BHD} + \\widehat{HBD} = 90^\\circ \\Rightarrow \\widehat{IEH} + \\widehat{MEB} = 90^\\circ \\Rightarrow \\widehat{MEI} = 90^\\circ$.[[br]]"
                            "Vậy tâm là $I$, đường kính $AH$ và $ME \\perp IE$."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 8.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB4+TH1",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ vuông tại $A$. Lấy điểm $M$ bất kì trên đoạn $AC$; đường tròn đường kính $CM$ cắt hai đường thẳng $BM$, $BC$ lần lượt tại $D$, $N$. [[nguon:HK2 THCS Hát Môn, 2025--2026, Bài IV.2b]][[br]]"
                            "a) [NB] Nêu số đo hai góc $\\widehat{MDC}$ và $\\widehat{MNC}$ (kèm lí do).[[br]]"
                            "b) [TH] Chứng minh $BM\\cdot BD = BN\\cdot BC$."
                        ),
                        "solution": (
                            "a) $\\widehat{MDC} = \\widehat{MNC} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn đường kính $CM$).[[br]]"
                            "b) Xét $\\triangle BNM$ và $\\triangle BDC$: $\\widehat{CBD}$ chung và $\\widehat{BNM} = \\widehat{BDC} = 90^\\circ$.[[br]]"
                            "$\\Rightarrow \\triangle BNM \\backsim \\triangle BDC$ (g-g) $\\Rightarrow \\dfrac{BN}{BD} = \\dfrac{BM}{BC}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $BM\\cdot BD = BN\\cdot BC$."
                        ),
                        "hints": [
                            "Ghép cặp tam giác vuông đồng dạng $\\triangle BNM \\backsim \\triangle BDC$ (g-g).",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 9.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB5+TH2",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ nhọn. Đường tròn $(O)$ đường kính $BC$ cắt $AB$, $AC$ lần lượt tại $E$ và $D$; $BD$ cắt $CE$ tại $H$. [[nguon:HK2 Phòng GD\\&ĐT Gia Lâm, 2024--2025, Bài IV.2b2]][[br]]"
                            "a) [NB] Giải thích vì sao $BD \\perp AC$ và $CE \\perp AB$.[[br]]"
                            "b) [TH] Chứng minh $AH \\perp BC$."
                        ),
                        "solution": (
                            "a) $D, E \\in (O)$ đường kính $BC \\Rightarrow \\widehat{BDC} = \\widehat{BEC} = 90^\\circ$ (góc chắn nửa ĐT) $\\Rightarrow BD \\perp AC$ và $CE \\perp AB$.[[br]]"
                            "b) Trong $\\triangle ABC$, hai đường cao $BD$ và $CE$ cắt nhau tại $H \\Rightarrow H$ là trực tâm của $\\triangle ABC$.[[br]]"
                            "$\\Rightarrow AH$ là đường cao thứ ba, tức $AH \\perp BC$.[[br]]"
                            "Vậy $AH \\perp BC$."
                        ),
                        "hints": [
                            "Chỉ ra $H$ là giao điểm hai đường cao của $\\triangle ABC$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 10.",
                        "level": 3,
                        "tier": "btvn",
                        "dang_id": "VD2",
                        "draw": True,
                        "statement": (
                            "[VD] Cho nửa đường tròn tâm $O$ đường kính $AB$. Lấy điểm $C$ thuộc nửa đường tròn ($CA < CB$) và điểm $D$ thuộc đoạn $OA$ ($D \\neq O, A$). "
                            "Đường thẳng qua $C$ vuông góc với $CD$ cắt các tiếp tuyến của nửa đường tròn $(O)$ tại $A$ và $B$ lần lượt tại $E$ và $F$. "
                            "Chứng minh bốn điểm $A$, $C$, $D$, $E$ cùng thuộc một đường tròn, $\\widehat{CFD} = \\widehat{CBA}$ và tam giác $DEF$ là tam giác vuông. [[nguon:HK2 Phòng GD\\&ĐT Hà Đông, 2024--2025, Câu IV.2a--b]]"
                        ),
                        "solution": (
                            "$EA$ là tiếp tuyến tại $A \\Rightarrow \\widehat{EAD} = 90^\\circ$; $CE \\perp CD \\Rightarrow \\widehat{ECD} = 90^\\circ$.[[br]]"
                            "$\\triangle EAD$ vuông tại $A$, $\\triangle ECD$ vuông tại $C \\Rightarrow A, C, D, E$ cùng thuộc đường tròn đường kính $ED$.[[br]]"
                            "Tương tự $\\widehat{FBD} = \\widehat{FCD} = 90^\\circ \\Rightarrow B, C, D, F$ cùng thuộc đường tròn đường kính $FD$.[[br]]"
                            "$\\Rightarrow \\widehat{CFD} = \\widehat{CBD} = \\widehat{CBA}$ (cùng chắn cung $CD$ trong đường tròn đk $FD$).[[br]]"
                            "Trong đường tròn đk $ED$: $\\widehat{CED} = \\widehat{CAD} = \\widehat{CAB}$ (cùng chắn cung $CD$).[[br]]"
                            "$C \\in (O)$ đk $AB \\Rightarrow \\widehat{ACB} = 90^\\circ \\Rightarrow \\widehat{CAB} + \\widehat{CBA} = 90^\\circ \\Rightarrow \\widehat{CED} + \\widehat{CFD} = 90^\\circ$.[[br]]"
                            "Trong $\\triangle DEF$: $\\widehat{EDF} = 180^\\circ - (\\widehat{CED} + \\widehat{CFD}) = 90^\\circ$.[[br]]"
                            "Vậy $A$, $C$, $D$, $E$ cùng thuộc một đường tròn, $\\widehat{CFD} = \\widehat{CBA}$ và $\\triangle DEF$ vuông tại $D$."
                        ),
                        "hints": [],
                    },
                ],
                "solution": "Đáp án sơ đồ tư duy: tỉ lệ thức · g-g · trực tâm · $90^\\circ$.",
                "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. BTVN Bài 7--10 in thành phiếu riêng, khoảng 40 phút.",
            },
        ],
    }


def build_phieu_f():
    # Theory 1: Sơ đồ 2 chặng Câu IV.2 (a: 4 điểm thuộc ĐT -> b: bắc cầu góc / hệ thức tích / vuông góc)
    A1 = ptv(1.15, 115); B1 = ptv(1.15, 205); C1 = ptv(1.15, -25)
    D1 = proj(A1, B1, C1)
    E1 = sec_inter(A1, D1)
    K1 = proj(E1, A1, B1)
    tikz_ly1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.15);"
        r"\coordinate (O) at (0,0);"
        f"\\coordinate (A) at ({A1[0]:.3f},{A1[1]:.3f});"
        f"\\coordinate (B) at ({B1[0]:.3f},{B1[1]:.3f});"
        f"\\coordinate (C) at ({C1[0]:.3f},{C1[1]:.3f});"
        f"\\coordinate (D) at ({D1[0]:.3f},{D1[1]:.3f});"
        f"\\coordinate (E) at ({E1[0]:.3f},{E1[1]:.3f});"
        f"\\coordinate (K) at ({K1[0]:.3f},{K1[1]:.3f});"
        r"\draw[ink] (A)--(B)--(C)--cycle (A)--(E) (E)--(K) (E)--(C) (E)--(B);"
        + right_angle_mark(D1, A1, C1, 0.13)
        + right_angle_mark(K1, E1, A1, 0.13)
        + r"\foreach \p in {O,A,B,C,D,E,K}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[right=2pt] at (O) {$O$}; \node[above left=1pt] at (A) {$A$};"
        r"\node[left=1pt] at (B) {$B$}; \node[right=1pt] at (C) {$C$};"
        r"\node[above right=1pt] at (D) {$D$}; \node[below=1pt] at (E) {$E$}; \node[left=1pt] at (K) {$K$};"
        r"\end{tikzpicture}"
    )

    # VD1 (so-hn-minhhoa-IV2): (O) 2 đk AB ⊥ MN, C trên tia đối tia MA, MH ⊥ BC, E = MB ∩ OH
    A_mh, B_mh = (-1.1, 0.0), (1.1, 0.0)
    M_mh, N_mh = (0.0, 1.1), (0.0, -1.1)
    # Tia đối tia MA: vector A-M = (-1.1, -1.1), opposite is (+1.1, +1.1) -> C = M + 0.6*(1.1, 1.1) = (0.66, 1.76)
    C_mh = (0.66, 1.76)
    H_mh = proj(M_mh, B_mh, C_mh)
    E_mh = inter(M_mh, B_mh, (0.0, 0.0), H_mh)
    tikz_vd1 = (
        r"\begin{tikzpicture}[line width=0.8pt, font=\scriptsize]"
        r"\draw[ink] (0,0) circle (1.1);"
        r"\coordinate (O) at (0,0); \coordinate (A) at (-1.1,0); \coordinate (B) at (1.1,0);"
        r"\coordinate (M) at (0,1.1); \coordinate (N) at (0,-1.1);"
        f"\\coordinate (C) at ({C_mh[0]:.3f},{C_mh[1]:.3f});"
        f"\\coordinate (H) at ({H_mh[0]:.3f},{H_mh[1]:.3f});"
        f"\\coordinate (E) at ({E_mh[0]:.3f},{E_mh[1]:.3f});"
        r"\draw[ink] (A)--(B) (M)--(N) (A)--(C) (B)--(C) (M)--(H) (O)--(H) (M)--(B) (N)--(A);"
        + right_angle_mark((0.0, 0.0), (1.1, 0.0), (0.0, 1.1), 0.13)
        + right_angle_mark(H_mh, M_mh, B_mh, 0.13)
        + r"\foreach \p in {O,A,B,M,N,C,H,E}{\fill[ink] (\p) circle (1.2pt);}"
        r"\node[below left=1pt] at (O) {$O$}; \node[left=1pt] at (A) {$A$}; \node[below right=1pt] at (B) {$B$};"
        r"\node[above left=1pt] at (M) {$M$}; \node[below=1pt] at (N) {$N$}; \node[above=1pt] at (C) {$C$};"
        r"\node[right=1pt] at (H) {$H$}; \node[above right=2pt] at (E) {$E$};"
        r"\end{tikzpicture}"
    )

    return {
        "slug": "phieu-f-tong-duyet-cau-iv-2-vao-10-va-kiem-tra-chuong-ix",
        "title": "Tổng duyệt Câu IV.2 Vào 10 (45 phút) \\& Kiểm tra chương IX (45 phút)",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 6",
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
                            "Khởi động trước tổng duyệt và kiểm tra chương IX:[[br]]"
                            "1) Khi chứng minh bốn điểm $E$, $D$, $B$, $K$ cùng thuộc một đường tròn, ta cần ghi tối thiểu hai ý nào để đạt trọn điểm?[[br]]"
                            "2) Từ hệ thức tích $AB\\cdot AC = AE\\cdot AS$, ghép nhanh cặp tam giác đồng dạng (g-g) nào?[[br]]"
                            "3) Nhắc lại 3 bước kiểm tra trước khi nộp bài hình: đúng tên đỉnh, đủ lí do góc $90^\\circ$, và có câu kết luận \"Vậy ...\"."
                        ),
                    },
                    {
                        "type": "noted",
                        "variant": "note",
                        "text": (
                            "\\textbf{Lịch buổi học 90 phút.}[[br]]"
                            "$\\bullet$\\; \\textbf{45 phút đầu:} Tổng duyệt trọn khuôn Câu IV.2 (Ví dụ mẫu điền khuyết + 3 câu khởi động nhanh + 1 đề thi chuẩn tự giải độc lập).[[br]]"
                            "$\\bullet$\\; \\textbf{45 phút sau:} Làm bài \\textbf{Kiểm tra Chương IX} (tờ đề phát riêng, thang điểm 10)."
                        ),
                    },
                ],
                "solution": "1) Hai tam giác vuông có chung cạnh huyền và kết luận đường kính. 2) $\\triangle ABS \\backsim \\triangle AEC$ (g-g).",
                "teacher_note": "3--5 phút khởi động cực gọn để giữ đủ 40 phút cho phần tổng duyệt trước khi phát đề kiểm tra 45 phút.",
            },
            {
                "kind": "concept",
                "number": 2,
                "title": "Kiến thức cần nhớ",
                "blocks": [
                    {
                        "type": "noted",
                        "variant": "theory",
                        "title": "Sơ đồ 2 chặng ăn chắc điểm Câu IV.2 (ý a và ý b)",
                        "text": (
                            "\\nhanly{Chặng 1 — Ý a (0,75--1,0đ):} Chỉ ra hai tam giác vuông chung cạnh huyền $\\Rightarrow$ kết luận 4 điểm cùng thuộc đường tròn đường kính đó.[[br]]"
                            "\\nhanly{Chặng 2 — Ý b1 (bắc cầu góc / phân giác):} Dùng ngay kết quả tứ giác nội tiếp ở ý a để bắc cầu góc sang đường tròn $(O)$.[[br]]"
                            "\\nhanly{Chặng 3 — Ý b2 (hệ thức tích / vuông góc):} Đổi tích thành tỉ lệ thức $\\rightarrow$ ghép tam giác đồng dạng (g-g); hoặc dùng trực tâm / đường kính phụ."
                        ),
                        "figure": {"type": "tikz", "tikz": tikz_ly1, "caption": "", "pos": "right"},
                    },
                ],
                "teacher_note": "2--3 phút: điểm lại sơ đồ 3 chặng ngay trên hình minh hoạ tổng hợp.",
            },
            {
                "kind": "practice1",
                "number": 3,
                "title": "Luyện tập 1 — Nhận biết",
                "blocks": [
                    {
                        "type": "para",
                        "text": (
                            "\\textbf{Đích của buổi học:} Bài 4 — giải trọn vẹn một bài hình chuẩn khuôn Câu IV.2 (gồm ý a chứng minh 4 điểm cùng thuộc đường tròn và ý b chứng minh tia phân giác cùng hệ thức tích) trước khi làm bài kiểm tra 45 phút.[[br]]"
                            "Bài 1--3 khởi động nhanh các bước nhận diện cốt lõi; Ví dụ 1 và Bài 4 tổng duyệt nguyên dạng."
                        ),
                    },
                    {"type": "para", "variant": "heading", "text": "Mạch 1. Ba câu khởi động nhanh góc nội tiếp và bốn điểm thuộc đường tròn"},
                    {
                        "type": "problem",
                        "label": "Bài 1.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB3",
                        "statement": (
                            "[NB] Cho đường tròn $(O)$ và dây cung $AB$ khác đường kính. Trên tia đối của tia $AB$ lấy điểm $C$. "
                            "Từ điểm chính giữa $P$ của cung lớn $AB$ kẻ đường kính $PQ$ cắt $AB$ tại $D$ ($PQ \\perp AB$); tia $CP$ cắt $(O)$ tại $I$ ($I \\neq P$), dây $QI$ cắt $AB$ tại $K$. "
                            "Tứ giác $PDKI$ nội tiếp đường tròn có đường kính là đoạn thẳng nào? [[nguon:Thi thử vào 10 Cụm THCS công lập, 2026--2027, Bài IV.2a]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.22\\linewidth][l]{A. $DI$.}"
                            "\\makebox[0.22\\linewidth][l]{B. $PK$.}"
                            "\\makebox[0.22\\linewidth][l]{C. $PQ$.}"
                            "\\makebox[0.22\\linewidth][l]{D. $DK$.}"
                        ),
                        "solution": (
                            "$\\widehat{PDK} = 90^\\circ$ ($PQ \\perp AB$) và $\\widehat{PIK} = 90^\\circ$ (chắn nửa ĐT đk $PQ$) $\\Rightarrow \\triangle PDK, \\triangle PIK$ chung cạnh huyền $PK$.[[br]]"
                            "Vậy chọn B."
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
                            "[NB] Cho tam giác $ABC$ nhọn nội tiếp $(O)$ có ba đường cao $AD$, $BE$, $CF$ đồng quy tại $H$. "
                            "Tứ giác $AEHF$ nội tiếp đường tròn có đường kính là đoạn thẳng nào? [[nguon:Thi thử vào 10 lần 3 THCS Thọ Lộc, 2026--2027, Bài IV.2a]][[br]]"
                            "\\hspace*{1.4em}\\makebox[0.22\\linewidth][l]{A. $EF$.}"
                            "\\makebox[0.22\\linewidth][l]{B. $BC$.}"
                            "\\makebox[0.22\\linewidth][l]{C. $AH$.}"
                            "\\makebox[0.22\\linewidth][l]{D. $AD$.}"
                        ),
                        "solution": "$\\widehat{AEH} = \\widehat{AFH} = 90^\\circ \\Rightarrow \\triangle AEH, \\triangle AFH$ chung cạnh huyền $AH$.[[br]]Vậy chọn C.",
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 3.",
                        "level": 1,
                        "tier": "onclass",
                        "dang_id": "NB2",
                        "statement": (
                            "[NB] Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ (các đỉnh theo thứ tự ngược chiều kim đồng hồ) có $\\widehat{AOB} = 120^\\circ$, $\\widehat{BOC} = 40^\\circ$, $\\widehat{COD} = 80^\\circ$. "
                            "Tính số đo góc $\\widehat{ADC}$ (dựa vào góc ở tâm $\\widehat{AOC}$). [[nguon:SGK Toán 9 tập hai, Luyện tập chung, Ví dụ 1]]"
                        ),
                        "solution": (
                            "$\\text{sđ}\\overset{\\frown}{ABC} = 120^\\circ + 40^\\circ = 160^\\circ \\Rightarrow \\widehat{ADC} = \\dfrac{160^\\circ}{2} = 80^\\circ$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $\\widehat{ADC} = 80^\\circ$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 8 phút: chữa miệng Bài 1--3 cực nhanh để bước ngay vào Tổng duyệt.",
            },
            {
                "kind": "practice2",
                "number": 4,
                "title": "Luyện tập 2 — Tổng duyệt khuôn Câu IV.2",
                "blocks": [
                    {"type": "para", "variant": "heading", "text": "Mạch 2. Tổng duyệt nguyên khuôn Câu IV.2 (ý a và ý b)"},
                    {
                        "type": "noted",
                        "variant": "example",
                        "text": (
                            side_by_side(
                                r"\textbf{Ví dụ 1.} Cho đường tròn $(O)$ có hai đường kính $AB$ và $MN$ vuông góc với nhau. Trên tia đối của tia $MA$ lấy điểm $C$ ($C \neq M$). Gọi $H$ là chân đường vuông góc kẻ từ $M$ đến $BC$; hai đường thẳng $MB$ và $OH$ cắt nhau tại $E$ (Hình 1).[[br]]a) Chứng minh bốn điểm $O$, $M$, $H$, $B$ cùng thuộc một đường tròn.[[br]]b) Chứng minh $\widehat{MHO} = \widehat{MNA}$ và $ME\cdot MH = BE\cdot HC$. [[nguon:Đề minh hoạ tuyển sinh lớp 10 Hà Nội (GDPT 2018), Bài IV.2a--b]]",
                                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
                                r"a) $AB \perp MN \Rightarrow \triangle MOB$ vuông tại $O$; $MH \perp BC \Rightarrow \triangle MHB$ vuông tại $H$.[[br]]"
                                r"$\Rightarrow O, M, H, B$ cùng thuộc đường tròn đường kính $[[fill:MB]]$.[[br]]"
                                r"b) Tứ giác $OMHB$ nội tiếp $\Rightarrow \widehat{MHO} = [[fill:\widehat{MBO}]]$ (cùng chắn cung $MO$).[[br]]"
                                r"Trong $(O)$, $\widehat{MNA} = \widehat{MBA}$ (cùng chắn cung $MA$) $\Rightarrow \widehat{MHO} = [[fill:\widehat{MNA}]]$.[[br]]"
                                r"$\triangle OMB$ vuông cân tại $O \Rightarrow \widehat{MHO} = \widehat{MBO} = 45^\circ$ và $\widehat{BHO} = \widehat{BMO} = 45^\circ \Rightarrow HE$ là phân giác $\widehat{MHB}$.[[br]]"
                                r"Theo tính chất đường phân giác trong $\triangle MHB$: $\dfrac{ME}{BE} = [[fill:\dfrac{MH}{HB}]]$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"Lại có $\widehat{AMB} = 90^\circ$ (chắn nửa ĐT) $\Rightarrow \widehat{BMC} = 90^\circ$; $MH \perp BC \Rightarrow \triangle HMB \backsim \triangle HCM$ (g-g).[[br]]"
                                r"$\Rightarrow \dfrac{MH}{HB} = [[fill:\dfrac{HC}{MH}]] \Rightarrow \dfrac{ME}{BE} = \dfrac{HC}{MH}$.\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                                r"Vậy $O, M, H, B$ cùng thuộc đường tròn đường kính $[[fill:MB]]$, $\widehat{MHO} = \widehat{MNA}$ và $[[fill:ME\cdot MH = BE\cdot HC]]$.",
                                tikz_vd1, "Hình 1", max_h="3.5cm"
                            )
                        ),
                    },
                    {
                        "type": "problem",
                        "label": "Bài 4.",
                        "level": 3,
                        "tier": "onclass",
                        "dang_id": "NB4+VD1",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Đường cao $AD$ của tam giác $ABC$ cắt đường tròn $(O)$ tại điểm $E$ ($E \\neq A$). "
                            "Gọi $K$ là chân đường vuông góc kẻ từ $E$ đến đường thẳng $AB$, đường thẳng $AO$ cắt đường thẳng $BC$ tại điểm $S$. [[nguon:Đề chính thức tuyển sinh lớp 10 Hà Nội, 2025--2026, Câu IV.2]][[br]]"
                            "a) [NB] Chứng minh bốn điểm $E$, $D$, $B$, $K$ cùng thuộc một đường tròn.[[br]]"
                            "b) [NB] Chứng minh $EA$ là tia phân giác của góc $\\widehat{CEK}$.[[br]]"
                            "c) [VD] Chứng minh $AB\\cdot AC = AE\\cdot AS$."
                        ),
                        "solution": (
                            "a) $AD \\perp BC \\Rightarrow \\triangle EDB$ vuông tại $D$; $EK \\perp AB \\Rightarrow \\triangle EKB$ vuông tại $K$.[[br]]"
                            "$\\Rightarrow E, D, B, K$ cùng thuộc đường tròn đường kính $EB$.[[br]]"
                            "b) Tứ giác $EDBK$ nội tiếp $\\Rightarrow \\widehat{DEK} = \\widehat{DBK}$ (cùng chắn cung $DK$), tức $\\widehat{AEK} = \\widehat{ABC}$.[[br]]"
                            "Trong $(O)$, $\\widehat{AEC} = \\widehat{ABC}$ (cùng chắn cung $AC$) $\\Rightarrow \\widehat{AEK} = \\widehat{AEC}$.[[br]]"
                            "Vậy $EA$ là tia phân giác của $\\widehat{CEK}$.[[br]]"
                            "c) Kẻ đường kính $AF$ của $(O) \\Rightarrow \\widehat{ACF} = 90^\\circ$ và $\\widehat{AFB} = \\widehat{ACB}$ (cùng chắn $AB$).[[br]]"
                            "Trong $\\triangle ADC$ vuông tại $D$: $\\widehat{DAC} = 90^\\circ - \\widehat{ACB}$. Trong $\\triangle ABF$ vuông tại $B$: $\\widehat{BAF} = 90^\\circ - \\widehat{AFB} = 90^\\circ - \\widehat{ACB}$.[[br]]"
                            "$\\Rightarrow \\widehat{BAS} = \\widehat{EAC}$.[[br]]"
                            "Xét $\\triangle ABS$ và $\\triangle AEC$: $\\widehat{BAS} = \\widehat{EAC}$ và $\\widehat{ABS} = \\widehat{AEC}$ (cùng chắn cung $AC$).[[br]]"
                            "$\\Rightarrow \\triangle ABS \\backsim \\triangle AEC$ (g-g) $\\Rightarrow \\dfrac{AB}{AE} = \\dfrac{AS}{AC}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "Vậy $E, D, B, K$ cùng thuộc đường tròn đường kính $EB$, $EA$ là tia phân giác $\\widehat{CEK}$ và $AB\\cdot AC = AE\\cdot AS$."
                        ),
                        "hints": [],
                    },
                ],
                "teacher_note": "Khoảng 32 phút: Ví dụ 1 chữa mẫu 12 phút; Bài 4 HS làm cá nhân 20 phút rồi chốt nhanh, sau đó phát đề kiểm tra Chương IX (45 phút).",
            },
            {
                "kind": "reflection",
                "number": 5,
                "title": "Tổng kết",
                "blocks": [
                    {
                        "type": "mindmap",
                        "caption": "Điền các ô trống để tự tóm tắt trọn Chương IX",
                        "root": "Trọn bộ Câu IV.2 (Chương IX)",
                        "branches": [
                            {
                                "label": "Ý a (4 điểm)",
                                "children": [
                                    {"label": "2 $\\triangle$ vuông chung [[blank:1.6cm]]"},
                                ],
                            },
                            {
                                "label": "Ý b (góc \\& tích)",
                                "children": [
                                    {"label": "Bắc cầu góc qua [[blank:1.6cm]]"},
                                    {"label": "Đổi tích $\\rightarrow$ đồng dạng [[blank:1.2cm]]"},
                                ],
                            },
                        ],
                    },
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                    {
                        "type": "problem",
                        "label": "Bài 5.",
                        "level": 1,
                        "tier": "btvn",
                        "dang_id": "NB3",
                        "statement": (
                            "Cho đường tròn $(O)$ và dây $BC$ không đi qua $O$; điểm $A$ trên cung lớn $BC$ ($AB < AC$). Kẻ đường kính $AK$, $CE \\perp AK$ tại $E$, $AD \\perp BC$ tại $D$; gọi $M$ là trung điểm $BC$. [[nguon:Thi thử vào 10 lần 5 THCS Thọ Lộc, 2025--2026, Bài IV.2a--b1]][[br]]"
                            "a) [NB] Giải thích vì sao $OM \\perp BC$ và nêu đường kính của đường tròn đi qua bốn điểm $C$, $E$, $M$, $O$.[[br]]"
                            "b) [NB] Chỉ ra hai cặp góc bằng nhau để chứng minh $\\triangle ABD \\backsim \\triangle AKC$ (g-g), từ đó suy ra $AD\\cdot AK = AB\\cdot AC$."
                        ),
                        "solution": (
                            "a) $\\triangle OBC$ cân tại $O$ có trung tuyến $OM \\Rightarrow OM \\perp BC \\Rightarrow \\widehat{OMC} = 90^\\circ$; $\\widehat{OEC} = 90^\\circ \\Rightarrow$ đường kính là $OC$.[[br]]"
                            "b) $\\widehat{ADB} = \\widehat{ACK} = 90^\\circ$ và $\\widehat{ABD} = \\widehat{AKC}$ (cùng chắn cung $AC$).[[br]]"
                            "Vậy đường kính là $OC$ và $\\triangle ABD \\backsim \\triangle AKC$ (g-g)."
                        ),
                        "hints": [],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 6.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB5+TH1",
                        "draw": True,
                        "statement": (
                            "Cho tam giác $ABC$ có ba góc nhọn, các đường cao $AF$, $BD$, $CE$ cắt nhau tại $H$. Gọi $O$, $I$ lần lượt là trung điểm của $BC$, $AH$. [[nguon:Thi thử vào 10 lần 2 Phòng GD\\&ĐT Chương Mỹ, 2025--2026, Bài IV.2b1]][[br]]"
                            "a) [NB] Giải thích vì sao $\\triangle IAE$ cân tại $I$ và $\\triangle OEC$ cân tại $O$.[[br]]"
                            "b) [TH] Chứng minh $\\widehat{AEI} = \\widehat{OCE}$."
                        ),
                        "solution": (
                            "a) $\\triangle AEH$ vuông tại $E$ nội tiếp đường tròn đường kính $AH$ tâm $I \\Rightarrow IA = IE \\Rightarrow \\triangle IAE$ cân tại $I$.[[br]]"
                            "$\\triangle BEC$ vuông tại $E$ nội tiếp đường tròn đường kính $BC$ tâm $O \\Rightarrow OE = OC \\Rightarrow \\triangle OEC$ cân tại $O$.[[br]]"
                            "b) Vì $E \\in AB$ ($CE \\perp AB$) và $I \\in AF$ nên $\\triangle IAE$ cân tại $I \\Rightarrow \\widehat{AEI} = \\widehat{EAI} = \\widehat{FAB}$.[[br]]"
                            "Trong $\\triangle AFB$ vuông tại $F$: $\\widehat{FAB} = 90^\\circ - \\widehat{ABC}$.[[br]]"
                            "Trong $\\triangle BEC$ vuông tại $E$: $\\widehat{BCE} = 90^\\circ - \\widehat{ABC}$, mà $O \\in BC$ nên $\\widehat{OCE} = \\widehat{BCE}$.[[br]]"
                            "$\\Rightarrow \\widehat{AEI} = \\widehat{OCE}$.[[br]]"
                            "Vậy $\\widehat{AEI} = \\widehat{OCE}$."
                        ),
                        "hints": [
                            "Chú ý $E \\in AB$ (vì $CE \\perp AB$), dùng $\\triangle IAE$ cân tại $I$ rồi so $\\widehat{FAB}$ và $\\widehat{BCE}$ cùng phụ $\\widehat{ABC}$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 7.",
                        "level": 2,
                        "tier": "btvn",
                        "dang_id": "NB6+TH2",
                        "draw": True,
                        "statement": (
                            "Cho nửa đường tròn $(O)$ đường kính $AB$, điểm $C$ trên nửa đường tròn ($AC < BC$). Trên đoạn $BC$ lấy điểm $H$, kẻ $HK \\perp AB$ tại $K$; "
                            "$AC$ cắt $HK$ tại $D$; gọi $I$ là trung điểm $DH$. [[nguon:HK2 Phòng GD\\&ĐT Hai Bà Trưng, 2024--2025, Bài IV.2b2]][[br]]"
                            "a) [NB] Giải thích vì sao $\\triangle ICD$ cân tại $I$ và $\\triangle OCB$ cân tại $O$.[[br]]"
                            "b) [TH] Chứng minh $IC$ là tiếp tuyến của đường tròn $(O)$."
                        ),
                        "solution": (
                            "a) $\\widehat{ACB} = 90^\\circ$ (chắn nửa ĐT) $\\Rightarrow \\triangle DCH$ vuông tại $C$ có $I$ là trung điểm cạnh huyền $DH \\Rightarrow IC = ID \\Rightarrow \\triangle ICD$ cân tại $I$. "
                            "Và $OC = OB = R \\Rightarrow \\triangle OCB$ cân tại $O$.[[br]]"
                            "b) $\\triangle ICD$ cân tại $I \\Rightarrow \\widehat{ICD} = \\widehat{IDC}$; mà $\\widehat{IDC} = \\widehat{KDA} = 90^\\circ - \\widehat{CAB}$ (trong $\\triangle AKD$ vuông tại $K$).[[br]]"
                            "Trong $\\triangle OAC$ cân tại $O$: $\\widehat{OCA} = \\widehat{CAB}$.[[br]]"
                            "$\\Rightarrow \\widehat{ICO} = \\widehat{ICD} + \\widehat{OCA} = (90^\\circ - \\widehat{CAB}) + \\widehat{CAB} = 90^\\circ \\Rightarrow IC \\perp OC$ tại $C \\in (O)$.[[br]]"
                            "Vậy $IC$ là tiếp tuyến của đường tròn $(O)$."
                        ),
                        "hints": [
                            "Tính $\\widehat{ICO} = \\widehat{ICD} + \\widehat{OCA}$ nhờ hai tam giác cân $\\triangle ICD$ và $\\triangle OAC$.",
                        ],
                    },
                    {
                        "type": "problem",
                        "label": "Bài 8.",
                        "level": 3,
                        "tier": "btvn",
                        "dang_id": "VD1",
                        "draw": True,
                        "statement": (
                            "[VD] Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$) nội tiếp đường tròn tâm $O$ đường kính $BC$. Lấy điểm $H$ thuộc đoạn thẳng $AB$ sao cho $HB > HA$ ($H \\neq A$). "
                            "Kẻ đường thẳng qua $H$ vuông góc với đường thẳng $BC$ tại điểm $D$ và cắt đường thẳng $AC$ tại điểm $E$. "
                            "Đường thẳng $CH$ cắt đường tròn $(O)$ tại điểm thứ hai $F$; đường thẳng qua $A$ vuông góc với đường thẳng $ED$ cắt đường thẳng $DF$ tại điểm $M$. "
                            "Chứng minh bốn điểm $A$, $H$, $D$, $C$ cùng thuộc một đường tròn, $AE\\cdot BC = EH\\cdot AB$ và $\\widehat{EMH} = 90^\\circ$. [[nguon:Đề chính thức tuyển sinh lớp 10 Hà Nội, 2026--2027, Câu IV.2]]"
                        ),
                        "solution": (
                            "a) $\\triangle HAC$ vuông tại $A$ ($\\widehat{BAC}=90^\\circ$) và $\\triangle HDC$ vuông tại $D$ ($HD \\perp BC$) $\\Rightarrow A, H, D, C$ cùng thuộc đường tròn đường kính $HC$.[[br]]"
                            "b) Xét $\\triangle EAH$ và $\\triangle BAC$: $\\widehat{EAH} = \\widehat{BAC} = 90^\\circ$ và $\\widehat{AEH} = \\widehat{ABC}$ (cùng phụ $\\widehat{ACB}$).[[br]]"
                            "$\\Rightarrow \\triangle EAH \\backsim \\triangle BAC$ (g-g) $\\Rightarrow \\dfrac{AE}{AB} = \\dfrac{EH}{BC} \\Rightarrow AE\\cdot BC = EH\\cdot AB$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                            "c) Trong $\\triangle EBC$, hai đường cao $BA$ và $ED$ cắt nhau tại $H \\Rightarrow H$ là trực tâm $\\triangle EBC \\Rightarrow CH \\perp EB$.[[br]]"
                            "Lại có $F \\in (O)$ đường kính $BC \\Rightarrow \\widehat{BFC} = 90^\\circ \\Rightarrow BF \\perp CH \\Rightarrow E, F, B$ thẳng hàng.[[br]]"
                            "Khi đó $\\widehat{EAH} = \\widehat{EFH} = 90^\\circ \\Rightarrow E, A, F, H$ cùng thuộc đường tròn đường kính $EH$ $\\Rightarrow \\widehat{AEF} + \\widehat{AHF} = 180^\\circ$.[[br]]"
                            "Tương tự $\\widehat{BFH} = \\widehat{BDH} = 90^\\circ \\Rightarrow B, F, D, H$ nội tiếp $\\Rightarrow \\widehat{FDB} = \\widehat{BHF}$ (cùng chắn cung $BF$).[[br]]"
                            "Mà $\\widehat{BHF} + \\widehat{AHF} = 180^\\circ$ (kề bù) $\\Rightarrow \\widehat{FDB} = \\widehat{AEF}$.[[br]]"
                            "Vì $AM \\perp ED$ và $BC \\perp ED \\Rightarrow AM \\parallel BC \\Rightarrow \\widehat{AMF} = \\widehat{FDB}$ (so le trong) $\\Rightarrow \\widehat{AMF} = \\widehat{AEF}$.[[br]]"
                            "Suy ra $M$ thuộc đường tròn ngoại tiếp $\\triangle AEF$ (chính là đường tròn đường kính $EH$) $\\Rightarrow \\widehat{EMH} = 90^\\circ$.[[br]]"
                            "Vậy $A, H, D, C$ cùng thuộc một đường tròn, $AE\\cdot BC = EH\\cdot AB$ và $\\widehat{EMH} = 90^\\circ$."
                        ),
                        "hints": [],
                    },
                ],
                "solution": "Đáp án sơ đồ tư duy: cạnh huyền · tứ giác nội tiếp · g-g.",
                "teacher_note": "Sơ đồ tư duy 2 phút. BTVN Bài 5--8 in thành phiếu riêng (chứa trọn đề chính thức Sở HN 2026 để HS tự luyện thêm sau kiểm tra chương).",
            },
        ],
    }


def main():
    pe = build_phieu_e()
    pf = build_phieu_f()
    (OUT_DIR / "phieu-e-khuon-cau-iv-2-y-b-he-thuc-tich-va-goc-bang-nhau.json").write_text(json.dumps(pe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "phieu-f-tong-duyet-cau-iv-2-vao-10-va-kiem-tra-chuong-ix.json").write_text(json.dumps(pf, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Wrote phieu-e and phieu-f successfully.")


if __name__ == "__main__":
    main()
