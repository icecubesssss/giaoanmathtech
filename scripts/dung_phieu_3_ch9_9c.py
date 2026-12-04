#!/usr/bin/env python3
"""Dựng phiếu 3 chương IX 9C (Chứng minh bốn điểm cùng thuộc một đường tròn) theo luật 30/11.

Khung: thuyết minh chương IX (scripts/tm_ch9_9c_luat_30_11.py, phiếu "3", 16 dòng).
- Trên lớp: NB Bài 1–8 (SGK Thử thách nhỏ 2 + 7 câu tự soạn nb-cau.json), TH Bài 9–10 với Ví dụ 1 (Mê Linh ý a),
  VD Bài 11 (đích Chương Mỹ lần 5 ý a) với Ví dụ 2 (ôn HK1 Nghĩa Tân đề 7 ý b phần đầu).
- BTVN: NB Bài 12–14 (2 câu tự soạn trắc nghiệm, rồi SGK HĐ1), TH Bài 15 (SGK 9.41, tứ giác ANOP), VD Bài 16 (GK2 Trưng Vương ý a).
Tái dùng từ phiếu B cũ (thùng rác 01/12): hình Thử thách nhỏ 2, hình HĐ1, thẻ lý thuyết, lời giải Chương Mỹ, Trưng Vương.
Chữ mới (câu NB trắc nghiệm, lời giải 2 ví dụ, 3 bài TH, KTBC): Gemini việc dung-0112-p3-ch9-9c
(scripts/gemini/viec_0112_p3_ch9_9c.py), Claude soát. Toạ độ hình tính bằng storage/preview/ch9-p3-0112/toado.py.

    .venv/bin/python scripts/dung_phieu_3_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_3_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/phieu-b-bon-diem-cung-thuoc-duong-tron-truoc-hk1.json")
GEM_P = Path("storage/gemini/xong/dung-0112-p3-ch9-9c.json")
OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
           "phieu-3-chung-minh-bon-diem-cung-thuoc-mot-duong-tron.json")

cu = json.loads(CU.read_text(encoding="utf-8"))
st = {s["kind"]: s for s in cu["stages"]}
_g = json.loads(GEM_P.read_text(encoding="utf-8"))
GEM = {x["label"]: x for x in (_g.get("ket_qua") or _g.get("json") or _g)["sua"]}
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731
RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"


def tikz(s):
    return re.search(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", s, re.S).group(0)


# ---------------- Hình học: toạ độ tính, không ước lượng ----------------
def P(a, R=1.5):
    return (R * math.cos(math.radians(a)), R * math.sin(math.radians(a)))


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def unit(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n)


def inter(p1, p2, p3, p4):
    d1, d2, r = sub(p2, p1), sub(p4, p3), sub(p3, p1)
    den = d1[0] * (-d2[1]) + d2[0] * d1[1]
    t = (r[0] * (-d2[1]) + d2[0] * r[1]) / den
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])


def foot(p, a, b):
    d = sub(b, a)
    t = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + t * d[0], a[1] + t * d[1])


def ang(v, p, q):
    a, b = sub(p, v), sub(q, v)
    return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / math.hypot(*a) / math.hypot(*b)))


def c(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def vuong(v, p, q, s=0.17):
    """Ô góc vuông tại v giữa hai tia v→p, v→q (kiểm 90° trước khi vẽ)."""
    assert abs(ang(v, p, q) - 90) < 1e-6, ang(v, p, q)
    u1, u2 = unit(sub(p, v)), unit(sub(q, v))
    a = (v[0] + s * u1[0], v[1] + s * u1[1])
    b = (a[0] + s * u2[0], a[1] + s * u2[1])
    d = (v[0] + s * u2[0], v[1] + s * u2[1])
    return f"\\draw[ink, line width=0.55pt] {c(a)} -- {c(b)} -- {c(d)};"


def coords(**k):
    return "".join(f"\\coordinate ({n}) at {c(p)};" for n, p in k.items())


# KTBC: tứ giác ABCD nội tiếp, cung BD không chứa A bằng 140° ⇒ ∠BAD = 70°.
R0 = 1.25
kA, kB, kC, kD = P(125, R0), P(220, R0), P(295, R0), P(0, R0)
assert abs(ang(kA, kB, kD) - 70) < 1e-6
bis = unit((unit(sub(kB, kA))[0] + unit(sub(kD, kA))[0], unit(sub(kB, kA))[1] + unit(sub(kD, kA))[1]))
k70 = (kA[0] + 0.55 * bis[0], kA[1] + 0.55 * bis[1])
HINH_KTBC = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
    f"\\draw[ink] (0,0) circle ({R0});\\coordinate (O) at (0,0);" + coords(A=kA, B=kB, C=kC, D=kD) +
    "\\draw[ink] (A)--(B)--(C)--(D)--cycle;"
    "\\draw[brand] (A) ++(" + f"{math.degrees(math.atan2(*reversed(sub(kB, kA)))):.1f}" + ":0.3) arc[start angle="
    f"{math.degrees(math.atan2(*reversed(sub(kB, kA)))):.1f}, end angle={math.degrees(math.atan2(*reversed(sub(kD, kA)))):.1f}, radius=0.3];"
    f"\\node[brand, font=\\scriptsize] at {c(k70)} {{$70^\\circ$}};"
    "\\foreach \\p in {O,A,B,C,D}{\\fill[ink] (\\p) circle (1.2pt);}"
    "\\node[below=2pt] at (O) {$O$};\\node[above left=1pt] at (A) {$A$};\\node[below left=1pt] at (B) {$B$};"
    "\\node[below right=1pt] at (C) {$C$};\\node[right=1pt] at (D) {$D$};"
    "\\end{tikzpicture}")

# Ví dụ 1 (Mê Linh): tam giác đều ABC nội tiếp (O), D trên cung nhỏ BC (BD < DC), E = AD ∩ BC, AI đường cao, CH ⊥ AD.
A1, B1, C1, D1 = P(90), P(210), P(330), P(245)
E1 = inter(A1, D1, B1, C1)
I1 = ((B1[0] + C1[0]) / 2, (B1[1] + C1[1]) / 2)
H1 = foot(C1, A1, D1)
assert math.dist(B1, D1) < math.dist(D1, C1)
HINH_VD1 = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
    "\\draw[ink] (0,0) circle (1.5);\\coordinate (O) at (0,0);" + coords(A=A1, B=B1, C=C1, D=D1, E=E1, I=I1, H=H1) +
    "\\draw[ink] (A)--(B)--(C)--cycle (A)--(D) (A)--(I);\\draw[brand] (C)--(H);"
    + vuong(I1, A1, C1) + vuong(H1, A1, C1) +
    "\\foreach \\p in {O,A,B,C,D,E,I,H}{\\fill[ink] (\\p) circle (1.2pt);}"
    "\\node[right=1pt] at (O) {$O$};\\node[above=1pt] at (A) {$A$};\\node[below left=1pt] at (B) {$B$};"
    "\\node[below right=1pt] at (C) {$C$};\\node[below left=1pt] at (D) {$D$};\\node[below left=0pt] at (E) {$E$};"
    "\\node[below right=0pt] at (I) {$I$};\\node[left=2pt] at (H) {$H$};"
    "\\end{tikzpicture}")

# Ví dụ 2 (Nghĩa Tân đề 7): nửa đường tròn đường kính AB, C (AC > BC), OH ⊥ AC, tia OH cắt tiếp tuyến Ax tại D, E = BD ∩ nửa đường tròn.
A2, B2, C2, O2 = P(180), P(0), P(76), (0.0, 0.0)
H2 = foot(O2, A2, C2)
D2 = inter(O2, H2, A2, (A2[0], A2[1] + 1))
_d = sub(D2, B2)
_t = -2 * (B2[0] * _d[0] + B2[1] * _d[1]) / (_d[0] ** 2 + _d[1] ** 2)
E2 = (B2[0] + _t * _d[0], B2[1] + _t * _d[1])
assert math.dist(A2, C2) > math.dist(B2, C2) and abs(math.hypot(*E2) - 1.5) < 1e-9 and E2[1] > 0
HINH_VD2 = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
    "\\draw[ink] (1.5,0) arc[start angle=0, end angle=180, radius=1.5];" + coords(O=O2, A=A2, B=B2, C=C2, H=H2, D=D2, E=E2) +
    f"\\draw[ink] (A)--(B) (A)--(C) (O)--(D) (B)--(D) (-1.5,-0.25)--(-1.5,{D2[1] + 0.35:.3f});\\draw[brand] (A)--(E);"
    + vuong(H2, A2, D2) + vuong(E2, A2, D2) +
    "\\foreach \\p in {O,A,B,C,H,D,E}{\\fill[ink] (\\p) circle (1.2pt);}"
    "\\node[below=2pt] at (O) {$O$};\\node[below left=1pt] at (A) {$A$};\\node[below right=1pt] at (B) {$B$};"
    "\\node[above right=1pt] at (C) {$C$};\\node at " + c((H2[0] + 0.3 * math.cos(math.radians(-5)), H2[1] + 0.3 * math.sin(math.radians(-5)))) + " {$H$};\\node[left=2pt] at (D) {$D$};"
    f"\\node[above right=1pt] at (E) {{$E$}};\\node[above=0pt] at (-1.5,{D2[1] + 0.35:.3f}) {{$x$}};"
    "\\end{tikzpicture}")

# Hình tái dùng từ phiếu B cũ
_B = {b.get("label"): b for s in cu["stages"] for b in s["blocks"]}
_vd = [b["text"] for b in st["practice1"]["blocks"] if b.get("variant") == "example"]
HINH_HD1 = tikz(_vd[0]).replace("font=\\scriptsize", "font=\\small").replace("\\node[above right=2pt] at (O)", "\\node[below=2pt] at (O)")
HINH_TT2 = tikz(_B["Bài 1."]["statement"]).replace("font=\\scriptsize", "font=\\small")

VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.58\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.39\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.95\\linewidth,max totalheight=%s}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"


# Claude soát đầu ra Gemini: dòng đầu Ví dụ 2 có 3 ô bị giãn chữ ⇒ tách dòng; phương án Bài 5 rút gọn cho vừa hai cột.
_v2 = GEM["Ví dụ 2"]["solution"]
_a = "$E$ thuộc nửa đường tròn đường kính $[[fill:AB]] \\Rightarrow \\widehat{AEB}"
assert _a in _v2, _v2[:120]
GEM["Ví dụ 2"]["solution"] = _v2.replace(_a, "$E$ thuộc nửa đường tròn đường kính $[[fill:AB]]$[[br]]$\\Rightarrow \\widehat{AEB}")
assert GEM["Bài 5."]["answer"] == "A"
GEM["Bài 5."]["options"] = ["Vuông góc với bán kính đó", "Song song với bán kính đó", "Bằng bán kính đó",
                            "Đi qua trung điểm bán kính đó"]


def vidu(so, de, hinh, hso, cao="4.6cm"):
    return {"type": "noted", "variant": "example",
            "text": VD_MO + f"\\textbf{{Ví dụ {so}.}} " + de + VD_HINH % (cao, hinh, hso) + MLG + GEM[f"Ví dụ {so}"]["solution"]}


def bai(n, level, tier, dang, statement, solution, **kw):
    b = {"type": "problem", "label": f"Bài {n}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": statement, "solution": solution}
    b.update(kw)
    return b


def nb(n, tier, dang, nguon=""):
    """Câu NB tự soạn (Gemini viết trắc nghiệm / Đúng-Sai)."""
    g = GEM[f"Bài {n}."]
    st_ = g["statement"] + (" " + NGUON(nguon) if nguon else "")
    if g["answer"] in ("Đúng", "Sai"):
        return bai(n, 1, tier, dang, st_, g["solution"], dung_sai=g["options"], answer=g["answer"])
    return bai(n, 1, tier, dang, st_, g["solution"], options=g["options"], answer=g["answer"])


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


def hinh(t, so, w="0.36"):
    return {"tikz": t, "caption": f"Hình {so}", "width": w, "pos": "ben"}


# ---------------- Khám phá ----------------
review = {"kind": "review", "number": 1, "title": "Khám phá", "solution": "",
          "teacher_note": GEM["KTBC"]["solution"],
          "blocks": [
              {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": GEM["KTBC"]["statement"], "tikz": HINH_KTBC},
              {"type": "noted", "variant": "note", "text":
               "\\textbf{Nhắc lại các cách có góc $90^\\circ$ thường gặp.}[[br]]"
               "$\\bullet$\\; \\textbf{Tiếp tuyến:} $AB$ là tiếp tuyến của $(O)$ tại $B \\Rightarrow AB \\perp OB$.[[br]]"
               "$\\bullet$\\; \\textbf{Đường cao, hình chiếu:} $BE \\perp AC$ tại $E \\Rightarrow \\widehat{BEC}=90^\\circ$.[[br]]"
               "$\\bullet$\\; \\textbf{Góc nội tiếp chắn nửa đường tròn:} $AB$ là đường kính, $D \\in (O) \\Rightarrow \\widehat{ADB}=90^\\circ$.[[br]]"
               "$\\bullet$\\; \\textbf{Trung điểm của dây:} $\\triangle OAB$ cân tại $O$ ($OA=OB$), $M$ là trung điểm $AB$ "
               "$\\Rightarrow OM$ vừa là trung tuyến vừa là đường cao $\\Rightarrow OM \\perp AB$."}]}

# ---------------- Kiến thức cần nhớ ----------------
c1, c2 = st["concept"]["blocks"]
concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ",
           "teacher_note": "Khoảng 7 phút: chốt cách trình bày hai dòng cho mỗi tam giác vuông (đỉnh góc vuông thuộc đường tròn "
                           "đường kính là cạnh huyền), nêu rõ căn cứ của góc $90^\\circ$; tứ giác có bốn đỉnh cùng thuộc một đường tròn "
                           "là tứ giác nội tiếp.",
           "blocks": [
               {"type": "noted", "variant": "theory", "title": "1. Hai tam giác vuông chung cạnh huyền",
                "figure": {**c1["figure"], "tikz": c1["figure"]["tikz"].replace("font=\\scriptsize", "font=\\small")
                           .replace("\\node[above right=2pt] at (O)", "\\node[below=2pt] at (O)")},
                "text": "\\nhanly{Ghi nhớ.} Tam giác vuông thì đỉnh góc vuông thuộc đường tròn đường kính là cạnh huyền.[[br]]"
                        "Hai tam giác vuông $ABD$ (vuông tại $A$) và $CBD$ (vuông tại $C$) có chung cạnh huyền $BD$ thì bốn điểm "
                        "$A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $BD$ (tâm là trung điểm $O$ của $BD$).[[br]]"
                        "\\nhanly{Trình bày.}[[br]]$\\triangle ABD$ vuông tại $A \\Rightarrow A, B, D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
                        "$\\triangle CBD$ vuông tại $C \\Rightarrow C, B, D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
                        "Vậy bốn điểm $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
                        "\\nhanly{Tứ giác nội tiếp.} Tứ giác có bốn đỉnh cùng thuộc một đường tròn là tứ giác nội tiếp đường tròn đó.[[br]]"
                        "\\textit{(SGK Toán 9 tập hai, Bài 29, tr.80)}"},
               {"type": "noted", "variant": "theory", "title": "2. Tam giác có hai đường cao",
                "figure": {**c2["figure"], "tikz": c2["figure"]["tikz"].replace("font=\\scriptsize", "font=\\small")},
                "text": "Tam giác $ABC$ có hai đường cao $BE$, $CF$:[[br]]"
                        "$\\triangle BEC$ vuông tại $E \\Rightarrow B, E, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                        "$\\triangle BFC$ vuông tại $F \\Rightarrow B, F, C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                        "Vậy bốn điểm $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính $BC$, tâm là trung điểm $M$ của $BC$.[[br]]"
                        "\\textit{(SGK Toán 9 tập hai, Bài 29, Luyện tập 1)}"}]}

# ---------------- Luyện tập 1 — Nhận biết ----------------
p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 11 — chứng minh tứ giác $OCMF$ nội tiếp bằng hai góc vuông "
                             "cùng nhìn đoạn $CF$."},
    H("Nhận biết"),
    bai(1, 1, "onclass", "NB1",
        "[NB] Xét tính Đúng/Sai của khẳng định sau (Hình 1): " + NGUON("SGK Toán 9 tập hai, Bài 29, Thử thách nhỏ 2"),
        "Hai tam giác $ABC$, $ADC$, $AEC$, $AFC$ đều vuông (tại $B$, $D$, $E$, $F$) và có chung cạnh huyền $AC$.[[br]]"
        "Vậy khẳng định \\textbf{Đúng}; sáu đỉnh cùng thuộc đường tròn đường kính $AC$.",
        dung_sai=["Hai hình chữ nhật $ABCD$ và $AECF$ có chung đường chéo $AC$ thì sáu đỉnh $A$, $B$, $C$, $D$, $E$, $F$ "
                  "cùng nằm trên đường tròn đường kính $AC$."],
        answer="Đúng", figure=hinh(HINH_TT2, 1, "0.30")),
] + [nb(n, "onclass", f"NB{n}") for n in range(2, 9)]

# ---------------- Luyện tập 2 — Thông hiểu, vận dụng ----------------
DE_VD1 = ("Cho đường tròn $(O; R)$. Tam giác đều $ABC$ nội tiếp đường tròn $(O)$. Trên cung nhỏ $BC$ lấy điểm $D$ sao cho "
          "$BD < DC$. Gọi $E$ là giao điểm của $AD$ và $BC$. Vẽ đường cao $AI$ của tam giác $ABC$. Kẻ $CH$ vuông góc với $AD$ "
          "tại $H$ (Hình 2). Chứng minh bốn điểm $A$, $C$, $I$, $H$ cùng thuộc một đường tròn. "
          + NGUON("Khảo sát lớp 9 huyện Mê Linh, 2025, Bài 20a"))
DE_VD2 = ("Cho nửa đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ trên nửa đường tròn sao cho $AC > BC$. Kẻ $OH \\perp AC$ "
          "tại $H$. Tia $OH$ cắt tiếp tuyến $Ax$ của nửa đường tròn tại điểm $D$. Gọi $E$ là giao điểm của $BD$ với nửa đường "
          "tròn (Hình 3). Chứng minh bốn điểm $A$, $D$, $E$, $H$ cùng thuộc một đường tròn. "
          + NGUON("Đề ôn tập HK1 THCS Nghĩa Tân, 2024--2025, Đề số 7, Bài 3.2b"))
p2 = [
    H("Thông hiểu"),
    vidu(1, DE_VD1, HINH_VD1, 2),
    bai(9, 2, "onclass", "TH1",
        "[TH] Cho đường tròn $(O)$ và điểm $A$ nằm ngoài đường tròn. Từ điểm $A$ kẻ tiếp tuyến $AB$ với đường tròn $(O)$ "
        "($B$ là tiếp điểm) và kẻ đường kính $BC$. Trên đoạn thẳng $CO$ lấy điểm $I$ ($I$ khác $O$, $I$ khác $C$). Đường thẳng "
        "$IA$ cắt $(O)$ tại hai điểm $D$ và $E$ ($D$ nằm giữa $A$ và $E$). Cho $H$ là trung điểm của đoạn thẳng $DE$. "
        "Chứng minh tứ giác $ABOH$ là tứ giác nội tiếp. " + NGUON("GK2 THCS Nam Từ Liêm, 2025--2026, Bài IV.2a"),
        GEM["Bài 9."]["solution"], draw=True),
    bai(10, 2, "onclass", "TH2",
        "[TH] Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Cho $M$ là trung điểm của $AC$, kẻ $AD \\perp BM$ "
        "($D \\in BM$). Chứng minh bốn điểm $A$, $B$, $H$, $D$ cùng thuộc một đường tròn. "
        + NGUON("GK1 THCS Đền Lừ, 2025--2026, Bài IV.2b"),
        GEM["Bài 10."]["solution"], draw=True),
    H("Vận dụng"),
    vidu(2, DE_VD2, HINH_VD2, 3, "5.2cm"),
    bai(11, 3, "onclass", "VD1",
        "[VD] Cho đường tròn $(O; R)$, hai đường kính $AB$ và $CD$ vuông góc với nhau. Điểm $M$ bất kì trên cung nhỏ $BC$ "
        "($M$ khác $B$ và $C$). Đoạn thẳng $MD$ cắt $AB$ ở $F$. Chứng minh tứ giác $OCMF$ nội tiếp. "
        + NGUON("Thi thử vào 10 lần 5 Phòng GD\\&ĐT Chương Mỹ, 2025--2026, Bài IV.2a"),
        "[[br]]".join([
            "$CD$ là đường kính của $(O)$, $M \\in (O) \\Rightarrow \\widehat{CMD} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn).",
            "$F \\in MD \\Rightarrow \\widehat{CMF} = 90^\\circ \\Rightarrow \\triangle CMF$ vuông tại $M$.",
            "$\\Rightarrow C, M, F$ cùng thuộc đường tròn đường kính $CF$.",
            "$AB \\perp CD$ tại $O$, $F \\in AB \\Rightarrow \\widehat{COF} = 90^\\circ \\Rightarrow \\triangle COF$ vuông tại $O$.",
            "$\\Rightarrow C, O, F$ cùng thuộc đường tròn đường kính $CF$.",
            "Vậy bốn điểm $O$, $C$, $M$, $F$ cùng thuộc đường tròn đường kính $CF$, tức tứ giác $OCMF$ nội tiếp."]),
        draw=True),
]

# ---------------- Tổng kết + BTVN ----------------
mm = json.loads(json.dumps([b for b in st["reflection"]["blocks"] if b["type"] == "mindmap"][0]))
mm["root"] = "Bốn điểm cùng thuộc một đường tròn"
mm["branches"] = [
    {"label": "Nguồn góc $90^\\circ$", "children": [{"label": "Tiếp tuyến $\\perp$ [[blank:1.5cm]]"},
                                                   {"label": "Đường cao, hình chiếu"},
                                                   {"label": "Góc chắn [[blank:1.8cm]]"}]},
    {"label": "Cách chứng minh", "children": [{"label": "2 $\\triangle$ vuông chung [[blank:1.8cm]]"},
                                             {"label": "Đường kính là [[blank:1.8cm]]"}]}]
btvn = [
    nb(13, "btvn", "NB10"),
    nb(14, "btvn", "NB11"),
    bai(12, 1, "btvn", "NB9",
        "[NB] Cho tứ giác $ABCD$ có $\\widehat{A}=\\widehat{C}=90^\\circ$ (Hình 4). Hãy giải thích vì sao bốn đỉnh của tứ giác "
        "$ABCD$ cùng nằm trên một đường tròn có tâm là trung điểm $O$ của đoạn thẳng $BD$. " + NGUON("SGK Toán 9 tập hai, Bài 29, HĐ1"),
        "$\\triangle ABD$ vuông tại $A \\Rightarrow A, B, D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
        "$\\triangle CBD$ vuông tại $C \\Rightarrow C, B, D$ cùng thuộc đường tròn đường kính $BD$.[[br]]"
        "Vậy bốn đỉnh $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $BD$, tâm là trung điểm $O$ của $BD$.",
        figure=hinh(HINH_HD1, 4)),
    bai(15, 2, "btvn", "TH3",
        "[TH] Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ (tâm $O$ không nằm trên cạnh nào của tam giác). Gọi $N$, $P$ lần lượt "
        "là trung điểm của các cạnh $CA$, $AB$. Chứng minh tứ giác $ANOP$ là tứ giác nội tiếp. "
        + NGUON("SGK Toán 9 tập hai, Bài tập cuối chương IX, Bài 9.41"),
        GEM["Bài 15."]["solution"], draw=True),
    bai(16, 3, "btvn", "VD2",
        "[VD] Cho nửa đường tròn $(O; R)$, đường kính $AB$ và điểm $M$ là trung điểm của đoạn $OA$. Đường thẳng qua $M$ và vuông "
        "góc với $AB$ cắt nửa đường tròn $(O)$ tại $C$. Lấy điểm $I$ bất kì thuộc đoạn $MC$. Tia $AI$ cắt nửa đường tròn $(O)$ "
        "tại điểm thứ hai $D$. Chứng minh bốn điểm $B$, $D$, $I$, $M$ cùng thuộc một đường tròn. "
        + NGUON("GK2 THCS Trưng Vương, 2024--2025, Bài IV.2a"),
        "[[br]]".join([
            "$MC \\perp AB$ tại $M$, $I \\in MC \\Rightarrow \\widehat{IMB} = 90^\\circ \\Rightarrow \\triangle IMB$ vuông tại $M$.",
            "$\\Rightarrow B, M, I$ cùng thuộc đường tròn đường kính $IB$.",
            "$D$ thuộc nửa đường tròn đường kính $AB \\Rightarrow \\widehat{ADB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn).",
            "$I \\in AD \\Rightarrow \\widehat{IDB} = 90^\\circ \\Rightarrow \\triangle IDB$ vuông tại $D$.",
            "$\\Rightarrow B, D, I$ cùng thuộc đường tròn đường kính $IB$.",
            "Vậy bốn điểm $B$, $D$, $I$, $M$ cùng thuộc đường tròn đường kính $IB$."]),
        draw=True),
]
for _n, _b in enumerate(btvn, 12):  # nhãn theo thứ tự in (trắc nghiệm trước, tự trình bày sau)
    _b["label"] = f"Bài {_n}."
refl = {"kind": "reflection", "number": 5, "title": "Tổng kết",
        "solution": "Đáp án sơ đồ tư duy: bán kính · nửa đường tròn · cạnh huyền · cạnh huyền chung.",
        "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--16) in thành phiếu riêng, khoảng 40 phút; "
                        "Bài 15, 16 HS tự vẽ hình vào vở.",
        "blocks": [mm, {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}] + btvn}

st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1,
       "teacher_note": "Khoảng 16 phút: HS làm nhanh Bài 1--8 (chọn đáp án, Đúng/Sai), GV chữa miệng, nhấn căn cứ của từng góc vuông."}
st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "blocks": p2,
       "teacher_note": "Ví dụ 1 mẫu cho Bài 9--10 (HS tự vẽ hình, tự làm, không gợi ý); Ví dụ 2 mẫu dùng góc nội tiếp chắn nửa "
                       "đường tròn tạo góc vuông, rồi HS tự giải Bài 11 như đi thi."}

seed = {
    "slug": OUT.stem,
    "title": "Chứng minh bốn điểm cùng thuộc một đường tròn",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 3",
    "grade_label": cu["grade_label"], "class_tier": "C", "chuong": cu["chuong"],
    "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True,
    "stages": [review, concept, st1, st2, refl],
}

if __name__ == "__main__":
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} fig={'figure' in b} draw={b.get('draw', False)} "
                      f"{b['statement'][:60]}")
            elif b.get("variant") == "example":
                print("   ", re.search(r"Ví dụ \d+", b["text"]).group(0), "ô:", b["text"].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
