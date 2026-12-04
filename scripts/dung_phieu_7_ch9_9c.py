#!/usr/bin/env python3
"""Dựng phiếu 7 chương IX 9C (ôn tập bài hình đề vào 10 45′ + kiểm tra chương IX 45′) theo luật 30/11.

Khung: thuyết minh chương IX (scripts/tm_ch9_9c_luat_30_11.py, phiếu "7", 9 dòng) + khung đề KT
(outputs/.../ke-hoach-refactor-chuong-ix/khung-f.md mục 2b; ba câu NB tự soạn đổi sang câu CÓ NGUỒN chưa dùng ở phiếu 1–7).
Chữ do Gemini viết (scripts/gemini/viec_0112_p7_ch9_9c.py), Claude soát + vẽ TikZ (toạ độ tính, kiểm số
storage/preview/ch9-p7-0112/kiem_so.py).

Ghi 4 file:
  phieu-7-on-tap-bai-hinh-de-vao-10-va-kiem-tra-chuong-ix.json   (phiếu ôn 45′, kiem_tra_phut 45)
  de-kiem-tra.json                                              (thuyết minh / ma trận đề, DeSpec)
  kiem-tra-chuong/de-kiem-tra-chuong-ix.json                    (tờ đề HS, theme de_thi)
  kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-ix.json     (ma trận + đáp án GV, theme de_thi)

    .venv/bin/python scripts/dung_phieu_7_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_7_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import sys
from pathlib import Path

DIR = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep")
OUT = DIR / "phieu-7-on-tap-bai-hinh-de-vao-10-va-kiem-tra-chuong-ix.json"
OUT_DE = DIR / "de-kiem-tra.json"
OUT_KT = DIR / "kiem-tra-chuong/de-kiem-tra-chuong-ix.json"
OUT_MT = DIR / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-ix.json"


def gem(i):
    g = json.loads(Path(f"storage/gemini/xong/{i}.json").read_text(encoding="utf-8"))["ket_qua"]
    return {m["label"]: m for m in g["muc"]}


G = gem("dung-0112-p7-ch9-9c")
GK = gem("dung-0112-kt-ch9-9c")


def sua(s, cap):
    """Sửa nhỏ chữ Gemini — mỗi cặp phải khớp đúng một lần."""
    for a, b in cap:
        assert s.count(a) == 1, (a, s.count(a))
        s = s.replace(a, b)
    return s


# ---------------- TikZ (toạ độ tính bằng storage/preview/ch9-p7-0112/hinh.py) ----------------
def _goc(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def cung_goc(v, a, b, r=0.38, nhan=None, rn=0.72):
    """Cung đánh dấu góc tại v (từ tia va đến tia vb, theo chiều nhỏ) + nhãn scriptsize trên phân giác."""
    t1, t2 = _goc(v, a), _goc(v, b)
    d = (t2 - t1) % 360
    if d > 180:
        t1, t2, d = t2, t1, 360 - d
    s = (f"\\draw[brand, line width=0.65pt] ({v[0] + r * math.cos(math.radians(t1)):.3f},{v[1] + r * math.sin(math.radians(t1)):.3f}) "
         f"arc[start angle={t1:.1f}, end angle={t1 + d:.1f}, radius={r}];")
    if nhan:
        m = math.radians(t1 + d / 2)
        s += f"\\node[brand, font=\\scriptsize] at ({v[0] + rn * math.cos(m):.3f},{v[1] + rn * math.sin(m):.3f}) {{{nhan}}};"
    return s


def vuong(v, a, b, s=0.16):
    """Ô kí hiệu góc vuông tại v."""
    def u(p):
        dx, dy = p[0] - v[0], p[1] - v[1]
        n = math.hypot(dx, dy)
        return dx / n * s, dy / n * s
    (ax, ay), (bx, by) = u(a), u(b)
    return (f"\\draw[ink, line width=0.55pt] ({v[0] + ax:.3f},{v[1] + ay:.3f}) -- ({v[0] + ax + bx:.3f},{v[1] + ay + by:.3f}) "
            f"-- ({v[0] + bx:.3f},{v[1] + by:.3f});")


def toado(**p):
    return "".join(f"\\coordinate ({k}) at ({x:.3f},{y:.3f});" for k, (x, y) in p.items())


def cham(*ten):
    return "\\foreach \\p in {" + ",".join(ten) + "}{\\fill[ink] (\\p) circle (1.3pt);}"


def tikz(body, opt="line width=0.8pt, font=\\small"):
    return f"\\begin{{tikzpicture}}[{opt}]{body}\\end{{tikzpicture}}"


Q = dict(A=(-1.410, 0.513), B=(0.413, -1.442), C=(1.042, 1.079), D=(-0.260, 1.477))  # tứ giác nội tiếp B=57°, C=93°
HINH_TGNT = tikz("\\draw[ink] (0,0) circle (1.5);" + toado(O=(0, 0), **Q) + "\\draw[ink] (A)--(B)--(C)--(D)--cycle;"
                 + cham("O", "A", "B", "C", "D") + "\\node[below=2pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};"
                 "\\node[below right=1pt] at (B) {$B$};\\node[right=1pt] at (C) {$C$};\\node[above=1pt] at (D) {$D$};")
HINH_BAI1 = tikz("\\draw[ink] (0,0) circle (1.5);" + toado(**Q) + "\\draw[ink] (A)--(B)--(C)--(D)--cycle;"
                 + cung_goc(Q["B"], Q["A"], Q["C"], 0.36, "$57^\\circ$", 0.66) + cung_goc(Q["C"], Q["B"], Q["D"], 0.32, "$93^\\circ$", 0.62)
                 + cham("A", "B", "C", "D") + "\\node[left=1pt] at (A) {$A$};\\node[below=1pt] at (B) {$B$};"
                 "\\node[right=1pt] at (C) {$C$};\\node[above=1pt] at (D) {$D$};")
KB = dict(A=(-1.5, 0), B=(-0.513, -1.410), C=(1.5, 0), D=(0.513, 1.410))
HINH_KTBC = tikz("\\path (-4.6,0) (4.6,0);\\draw[ink] (0,0) circle (1.5);" + toado(O=(0, 0), **KB) + "\\draw[ink] (A)--(B)--(C)--(D)--cycle (A)--(C);"
                 "\\draw[ink, dashed] (B)--(D);" + cham("O", "A", "B", "C", "D") + "\\node[above=2pt] at (O) {$O$};"
                 "\\node[left=1pt] at (A) {$A$};\\node[below=1pt] at (B) {$B$};\\node[right=1pt] at (C) {$C$};\\node[above=1pt] at (D) {$D$};",
                 "line width=0.8pt, font=\\small, scale=0.8")
V = dict(A=(-0.518, 1.932), B=(-1.970, -0.347), C=(1.813, -0.845), D=(-0.837, -0.496), E=(-1.000, -1.732), K=(-2.317, -0.893))
HINH_VD = tikz("\\draw[ink] (0,0) circle (2);" + toado(O=(0, 0), **V)
               + "\\draw[ink] (A)--(B)--(C)--cycle (A)--(E) (B)--(K) (E)--(K) (E)--(C);\\draw[ink, dashed] (E)--(B);"
               + vuong(V["D"], V["A"], V["C"]) + vuong(V["K"], V["E"], V["A"]) + cham("O", "A", "B", "C", "D", "E", "K")
               + "\\node[right=2pt] at (O) {$O$};\\node[above=1pt] at (A) {$A$};\\node[above left=0pt] at (B) {$B$};"
                 "\\node[right=1pt] at (C) {$C$};\\node[below left=1pt] at (D) {$D$};\\node[below=1pt] at (E) {$E$};\\node[left=1pt] at (K) {$K$};")
HINH_KT1 = tikz("\\draw[ink] (0,0) circle (1.4);" + toado(O=(0, 0), A=(-1.4, 0), B=(1.4, 0), C=(0.700, 1.212))
                + "\\draw[ink] (A)--(B) (A)--(C)--(B);" + cham("O", "A", "B", "C")
                + "\\node[below=1pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};\\node[right=1pt] at (B) {$B$};\\node[above right=0pt] at (C) {$C$};")
HINH_KT2 = tikz("\\draw[ink] (0,0) circle (1.6);" + toado(M=(-0.800, -1.386), N=(0.800, -1.386), X=(-1.311, 0.918), Y=(-0.139, 1.594), Z=(1.131, 1.131))
                + "\\draw[ink, line width=1.6pt] (M)--(N);\\draw[ink, line width=0.6pt] (X)--(M) (X)--(N) (Y)--(M) (Y)--(N) (Z)--(M) (Z)--(N);"
                + cham("M", "N", "X", "Y", "Z")
                + "\\node[below left=0pt] at (M) {$M$};\\node[below right=0pt] at (N) {$N$};\\node[left=1pt] at (X) {$X$};"
                  "\\node[above=1pt] at (Y) {$Y$};\\node[above right=0pt] at (Z) {$Z$};")
HINH_KT5 = tikz("\\draw[ink] (0,0) circle (1.166);" + toado(A=(-0.6, 1), D=(0.6, 1), B=(-0.6, -1), C=(0.6, -1))
                + "\\fill[brand!12] (A)--(B)--(C)--(D)--cycle;\\draw[ink] (A)--(B)--(C)--(D)--cycle;" + cham("A", "B", "C", "D")
                + "\\node[above left=0pt] at (A) {$A$};\\node[above right=0pt] at (D) {$D$};\\node[below left=0pt] at (B) {$B$};"
                  "\\node[below right=0pt] at (C) {$C$};", "line width=0.8pt, font=\\small, scale=1.25")
HINH_KT7 = tikz("\\draw[ink] (0,0) circle (1.5);" + toado(O=(0, 0), A=(-1.5, 0), B=(1.5, 0), C=(-0.750, 1.299))
                + "\\draw[ink] (A)--(B) (A)--(C)--(B);\\draw[ink, dashed] (O)--(C);" + vuong((-0.750, 1.299), (-1.5, 0), (1.5, 0))
                + cham("O", "A", "B", "C") + "\\node[below=1pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};"
                  "\\node[right=1pt] at (B) {$B$};\\node[above left=0pt] at (C) {$C$};")
K8 = dict(A=(-0.347, 1.970), B=(-1.813, -0.845), C=(1.813, -0.845), D=(-0.347, -0.845), E=(0.469, 0.906), F=(-1.040, 0.640),
          H=(-0.347, 0.279), K=(0.347, -1.970), I=(0.0, -0.845))
HINH_KT8 = tikz("\\draw[ink] (0,0) circle (2);" + toado(O=(0, 0), **K8)
                + "\\draw[ink] (A)--(B)--(C)--cycle (A)--(D) (B)--(E) (C)--(F);\\draw[brand] (A)--(K) (B)--(K)--(C) (H)--(K);"
                + vuong(K8["D"], K8["A"], K8["C"]) + vuong(K8["E"], K8["B"], K8["C"]) + vuong(K8["F"], K8["C"], K8["B"])
                + cham("O", "A", "B", "C", "D", "E", "F", "H", "K", "I")
                + "\\node[above=1pt] at (A) {$A$};\\node[left=1pt] at (B) {$B$};\\node[right=1pt] at (C) {$C$};"
                  "\\node[below=1pt] at (D) {$D$};\\node[above right=0pt] at (E) {$E$};\\node[left=1pt] at (F) {$F$};"
                  "\\node[above left=0pt, xshift=3pt] at (H) {$H$};\\node[below=1pt] at (K) {$K$};\\node[above right=0pt] at (I) {$I$};"
                  "\\node[above right=0pt] at (O) {$O$};")

NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731
RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"
VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.58\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.39\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.95\\linewidth,max totalheight=4.6cm}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"


def bai(n, level, tier, dang, statement, solution, **kw):
    b = {"type": "problem", "label": f"Bài {n}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": statement, "solution": solution}
    b.update(kw)
    return b


def nb(n, key, dang, nguon="", **kw):
    g = G[key]
    return bai(n, 1, "onclass", dang, "[NB] " + g["statement"] + (" " + NGUON(nguon) if nguon else ""), g["solution"],
               options=[o.rstrip(".") + "." for o in g["options"]], answer=g["answer"], **kw)


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


# ================= PHIẾU 7 =================
review = {"kind": "review", "number": 1, "title": "Khám phá", "blocks": [
    {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": sua(G["KTBC"]["statement"], [("? (gợi: cùng chắn một cung)", "?")]), "tikz": HINH_KTBC},
], "solution": G["KTBC"]["solution"],
    "teacher_note": "Buổi 90 phút: 45 phút ôn (Bài 1--5, Ví dụ 1) rồi 45 phút kiểm tra chương IX (đề phát riêng). 3 phút đầu: HS trả lời miệng ba câu, GV chốt ba công cụ dùng cả buổi: góc chắn nửa đường tròn, góc cùng chắn một cung, "
                    "tổng hai góc đối của tứ giác nội tiếp."}

_LT = G["LT"]["solution"].replace(" (chỉ định lí thuận)", "").replace(
         "tam giác vuông nội tiếp đường tròn đường kính là cạnh huyền $\\Rightarrow$ hai", "hai").replace(
         "; góc nội tiếp chắn nửa", ".[[br]]Góc nội tiếp chắn nửa")
_i = _LT.index("[[br]]\\nhanly{Tứ giác nội tiếp.}")
assert _i > 0
concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "blocks": [
    {"type": "noted", "variant": "theory", "title": "Góc nội tiếp, bốn điểm cùng thuộc đường tròn", "text": _LT[:_i]},
    {"type": "noted", "variant": "theory", "title": "Tứ giác nội tiếp, hệ thức tích", "text": _LT[_i + len("[[br]]"):],
     "figure": {"type": "tikz", "tikz": HINH_TGNT.replace("font=\\small]", "font=\\small, scale=0.7]"), "caption": "", "pos": "right", "width": "0.26"}},
], "teacher_note": "3 phút: đọc nhanh thẻ ôn; nhấn mạnh tứ giác nội tiếp chỉ dùng chiều thuận (tổng hai góc đối bằng $180^\\circ$), "
                   "bốn điểm cùng thuộc đường tròn chứng minh bằng hai tam giác vuông chung cạnh huyền."}

p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 5 — chứng minh bốn điểm cùng thuộc một đường tròn và một hệ thức tích "
                             "trong đề thi vào 10 Hà Nội."},
    H("Nhận biết"),
    nb(1, "Bài 1.", "NB1", "Tài liệu Mathtech — Tứ giác nội tiếp, Dạng 1 Bài 1",
       figure={"tikz": HINH_BAI1, "caption": "Hình 1", "pos": "ben", "width": "0.30"}),
    nb(2, "Bài 2.", "NB2"),
    dict(nb(3, "Bài 3.", "NB3"), options=["Tam giác $PQM$ và tam giác $RSN$.", "Tam giác $PQR$ và tam giác $MNS$.",
                                          "Tam giác $PQN$ và tam giác $RSM$.", "Tam giác $PQS$ và tam giác $RMN$."]),
    nb(4, "Bài 4.", "NB4"),
]

g5 = dict(G["Bài 5."])
g5["solution"] = sua(g5["solution"], [
    ("($\\triangle ABC$ vuông tại $A$); $\\widehat{HDC}", "($\\triangle ABC$ vuông tại $A$).[[br]]$\\widehat{HDC}"),
    ("\\widehat{ACB}$; $\\triangle ABC$ vuông", "\\widehat{ACB}$.[[br]]$\\triangle ABC$ vuông"),
    ("\\widehat{ACB}$ $\\Rightarrow \\widehat{AEH} = \\widehat{ABC}$.", "\\widehat{ACB}$.[[br]]$\\Rightarrow \\widehat{AEH} = \\widehat{ABC}$."),
    ("(g.g) $\\Rightarrow \\dfrac{AE}{AB}", "(g.g).[[br]]$\\Rightarrow \\dfrac{AE}{AB}"),
])
G["Bài 6."]["solution"] = sua(G["Bài 6."]["solution"], [("$\\triangle OAB$ cân tại $O$ ($OA = OB$)", "Xét $\\triangle OAB$ cân tại $O$ ($OA = OB$)"),
                                                     ("$\\triangle OAC$ cân tại $O$ ($OA = OC$)", "Xét $\\triangle OAC$ cân tại $O$ ($OA = OC$)")])
G["Bài 7."]["solution"] = sua(G["Bài 7."]["solution"], [("Tứ giác $AFDC$ nội tiếp $\\Rightarrow", "Xét tứ giác $AFDC$ nội tiếp:[[br]]$"),
    ("$\\Rightarrow \\triangle BFC$, $\\triangle BEC$ vuông chung cạnh huyền", "$\\Rightarrow \\triangle BFC$ vuông tại $F$, $\\triangle BEC$ vuông tại $E$ chung cạnh huyền")])
vd_sol = sua(G["Ví dụ 1"]["solution"], [
    ("$AD \\perp BC \\Rightarrow [[fill:\\widehat{EDB}]] = 90^\\circ$; $EK", "$AD \\perp BC \\Rightarrow [[fill:\\widehat{EDB}]] = 90^\\circ$.[[br]]$EK"),
    ("(vì $A, D, E$ thẳng hàng)", "(vì $D$ thuộc đoạn $AE$)"),
])
VD1 = {"type": "noted", "variant": "example", "text": VD_MO + "\\textbf{Ví dụ 1.} " + G["Ví dụ 1"]["statement"].replace(
    "Chứng minh bốn", "(Hình 2) Chứng minh bốn") + " " + NGUON("Đề tuyển sinh lớp 10 Hà Nội 2025--2026, Câu IV.2")
    + VD_HINH % (HINH_VD, 2) + MLG + "[[br]]" + vd_sol}
p2 = [
    H("Thông hiểu"),
    bai(5, 2, "onclass", "TH1+TH2", "[TH] " + g5["statement"] + " " + NGUON("Đề tuyển sinh lớp 10 Hà Nội 2026--2027, Câu IV.2 (ý a, phần đầu ý b)"),
        g5["solution"], draw=True),
    H("Vận dụng"),
    VD1,
]


def btvn(n, key, level, dang, nguon):
    g = G[key]
    tag = {2: "[TH] ", 3: "[VD] "}[level]
    return bai(n, level, "btvn", dang, tag + g["statement"] + " " + NGUON(nguon), g["solution"], draw=True)


refl = {"kind": "reflection", "number": 5, "title": "Tổng kết", "blocks": [
    {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt chương IX", "root": "Bài hình chương IX",
     "branches": [
         {"label": "Bốn điểm", "children": [{"label": "Hai $\\triangle$ vuông chung [[blank:1.6cm]]"}]},
         {"label": "Góc bằng nhau", "children": [{"label": "Cùng chắn một [[blank:1.4cm]]"},
                                                 {"label": "Tổng hai góc đối $=$ [[blank:1.2cm]]"}]},
         {"label": "Hệ thức tích", "children": [{"label": "Hai tam giác [[blank:1.6cm]]"}]}]},
    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
    btvn(6, "Bài 6.", 2, "TH3", "SGK Toán 9 tập hai, Luyện tập chung sau Bài 28, Ví dụ 1"),
    btvn(7, "Bài 7.", 3, "VD1", "GK2 THCS Lê Ngọc Hân 2025--2026, Bài IV.2b"),
    btvn(8, "Bài 8.", 3, "VD2", "HK2 THCS Phan Đình Phùng (Đà Nẵng) 2025--2026, Câu 5b"),
], "teacher_note": "Sơ đồ tư duy 1 phút rồi phát đề kiểm tra chương. Bài tập về nhà (Bài 6--8) in thành phiếu riêng; "
                   "HS tự vẽ hình vào vở."}

seed = {
    "slug": OUT.stem,
    "title": "Ôn tập bài hình đề vào 10 (45 phút) \\& Kiểm tra chương IX (45 phút)",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 7",
    "grade_label": "Lớp 9 • Hình học", "class_tier": "C", "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
    "kiem_tra_phut": 45,
    "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True,
    "stages": [review, concept,
               {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1,
                "teacher_note": "Khoảng 8 phút: HS chọn đáp án Bài 1--4, GV chữa miệng, mỗi câu nhắc lại một công cụ."},
               {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "blocks": p2,
                "teacher_note": "Khoảng 28 phút: HS tự vẽ hình và làm Bài 5 (không gợi ý); GV chữa, rồi giảng Ví dụ 1 (HS điền ô). "
                                "Bài VD cùng cách nghĩ với Ví dụ 1 (tổng hai góc đối, góc kề bù) để ở nhà: Bài 7; Bài 8."},
               refl],
}

# ================= ĐỀ KIỂM TRA CHƯƠNG IX =================
CAU = [  # (mã, dạng cho ma trận, mức, điểm, phút, hình thức, đáp án rút gọn, nguồn hiển thị, mã nguồn)
    ("Câu 1", "Góc nội tiếp chắn nửa đường tròn là góc vuông", "NB", 0.5, 1.5, "trắc nghiệm", "A. Góc vuông",
     "Đề tham khảo HK1 Toán 9 MT203, Phần A Câu 11", "tl-tk3-11-tr2"),
    ("Câu 2", "Góc nội tiếp cùng chắn một cung thì bằng nhau (góc sút)", "NB", 0.5, 1.5, "trắc nghiệm",
     "C. ba góc bằng nhau", "Tài liệu Mathtech «Góc nội tiếp», Dạng 1 Bài 5", "tl-gnt-33-tr9"),
    ("Câu 3", "Bán kính đường tròn ngoại tiếp tam giác vuông cạnh góc vuông $5$ cm, $12$ cm", "NB", 0.5, 1.5, "trắc nghiệm",
     "B. $6{,}5$ cm", "Đề cương giữa HK1 THCS Vạn Phúc 2024--2025, Dạng 5 Bài 1", "tl-dc-gk1-van-phuc-43-tr7"),
    ("Câu 4", "Tứ giác nội tiếp $\\widehat A=83^\\circ$, $\\widehat B=74^\\circ$: số đo $\\widehat C$, $\\widehat D$", "NB", 0.5, 1.5, "trắc nghiệm",
     "B. $97^\\circ$ và $106^\\circ$", "Tài liệu Mathtech «Tứ giác nội tiếp», Dạng 1 Bài 2", "tl-tgnt-4-tr2"),
    ("Câu 5", "Diện tích hình tròn ngoại tiếp cửa hình chữ nhật $2\\times 1{,}2$ m", "NB", 0.5, 2, "điền khuyết", "$\\approx 4{,}27$ m$^2$",
     "GK2 THCS Chương Dương 2025--2026, Bài IV.1", "gk2-chuong-duong-2025-IV1"),
    ("Câu 6", "Tứ giác nội tiếp có $\\widehat A-\\widehat C=100^\\circ$: tính $\\widehat A$", "TH", 0.5, 2, "điền khuyết", "$\\widehat A=140^\\circ$",
     "SGK Toán 9 tập hai, Bài tập cuối chương IX, 9.38 (chuyển sang trả lời ngắn)", "sgk-9.38"),
    ("Câu 7a", "Đường kính $AB$, dây $AC=R$: tính $\\widehat{ACB}$", "NB", 1.0, 2, "tự luận", "$90^\\circ$",
     "Đề cương giữa HK1 THCS Vạn Phúc 2024--2025, Dạng 5 Bài 5", "tl-dc-gk1-van-phuc-47-tr7"),
    ("Câu 7b", "Tính $\\widehat{CAB}$, $\\widehat{ABC}$ ($\\triangle OAC$ đều)", "TH", 1.0, 3, "tự luận", "$60^\\circ$; $30^\\circ$", "", ""),
    ("Câu 8 hình", "Hình đúng đến ý a (ba đường cao)", "NB", 0.5, 3, "tự luận", "hình", "GK2 THCS Nguyễn Du (Hoàn Kiếm) 2024--2025, Bài 4",
     "gk2-nguyen-du-2024-4"),
    ("Câu 8a", "Bốn điểm $A$, $B$, $D$, $E$ cùng thuộc một đường tròn", "TH", 1.0, 5, "tự luận", "đường tròn đường kính $AB$", "", ""),
    ("Câu 8b", "$DB\\cdot DC = DH\\cdot DA$ qua $\\triangle DBH \\backsim \\triangle DAC$", "TH", 1.5, 8, "tự luận", "g.g", "", ""),
    ("Câu 8c", "$AK$ đường kính, $I = HK\\cap BC$: $I$ là trung điểm $BC$ ($BHCK$ hình bình hành)", "VD", 2.0, 12, "tự luận",
     "$BHCK$ hình bình hành", "", ""),
]
de_spec = {
    "slug": "thuyet-minh-de-lop-9c-chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
    "title": "Chương IX. Đường tròn ngoại tiếp và đường tròn nội tiếp • kiểm tra chương (phiếu 7)",
    "grade": "lop-9", "subject": "hinh-hoc", "tier": "C",
    "chuong": "Chương IX (Bài 27 – Bài 29 SGK)",
    "ghi_chu": [
        "Luật cứng (Thầy chốt 26/09/2026): cuối mỗi chương có bài kiểm tra 45 phút. Chương IX kiểm tra ở nửa sau buổi phiếu 7 "
        "(45 phút ôn tập bài hình đề vào 10 $+$ 45 phút kiểm tra).",
        "Phạm vi phiếu 1--6: góc nội tiếp, đường tròn ngoại tiếp tam giác vuông và hình chữ nhật, tứ giác nội tiếp (chỉ định lí thuận), "
        "bốn điểm cùng thuộc đường tròn, hệ thức tích bằng tam giác đồng dạng. Không thi tam giác đều ($R$, $r$), Bài 30, năm điểm, ý VDC.",
        "Ma trận tầng C: NB 4,0 -- TH 4,0 -- VD 2,0 điểm; đủ ba hình thức: trắc nghiệm 2,0đ, trả lời ngắn 1,0đ, tự luận 7,0đ.",
        "Mỗi câu một đề gốc khác các câu của phiếu 1--7 trong thuyết minh chương (Thầy chốt 01/12/2026). Ba câu NB lấy câu có nguồn "
        "chưa dùng (MT203 câu 11, Mathtech góc sút, Mathtech tứ giác nội tiếp Bài 2) thay câu tự soạn.",
        "Tờ đề HS không in đáp số, không in nguồn; ma trận $+$ đáp án chi tiết $+$ biểu điểm ở tài liệu riêng (\\texttt{kiem-tra-chuong/}).",
    ],
    "de": [{
        "ma": "KT-IX", "ten": "Đề kiểm tra Chương IX — Đường tròn ngoại tiếp và đường tròn nội tiếp (45 phút)",
        "tuan": 7, "phut": 45, "diem_toi_da": 10.0,
        "pham_vi": "Cả chương IX (phiếu 1--6): Bài 27, Bài 28 (tam giác vuông), Bài 29 SGK Toán 9 KNTT; Câu 8 theo khuôn Câu IV.2 đề vào 10 Hà Nội.",
        "cau": [{"ma": c[0], "dang": c[1], "band": c[2], "diem": c[3], "phut": c[4], "hinh_thuc": c[5], "dap_an": c[6]} for c in CAU],
    }],
}

# Đề xếp NB → TH (dan_dat_gate): câu tứ giác nội tiếp 83°/74° (NB) lên Phần I trắc nghiệm, SGK 9.38 (TH) xuống trả lời ngắn.
_c4, _c6 = GK["Câu 6."], GK["Câu 4."]
GK["Câu 4."] = {"label": "Câu 4.", "statement": "Cho tứ giác $ABCD$ nội tiếp đường tròn có $\\widehat{A} = 83^\\circ$, $\\widehat{B} = 74^\\circ$. "
                "Số đo hai góc $\\widehat{C}$, $\\widehat{D}$ lần lượt là",
                "options": ["$106^\\circ$ và $97^\\circ$", "$97^\\circ$ và $106^\\circ$", "$83^\\circ$ và $74^\\circ$", "$74^\\circ$ và $83^\\circ$"],
                "answer": "B", "solution": "$\\widehat{C} = 180^\\circ - 83^\\circ = 97^\\circ$, $\\widehat{D} = 180^\\circ - 74^\\circ = 106^\\circ$ "
                "(tổng hai góc đối của tứ giác nội tiếp bằng $180^\\circ$)"}
GK["Câu 6."] = {"label": "Câu 6.", "statement": "Cho tứ giác $ABCD$ nội tiếp một đường tròn có $\\widehat{A} - \\widehat{C} = 100^\\circ$. "
                "Tính số đo góc $\\widehat{A}$. Trả lời: $\\widehat{A} = $ [[blank:2cm]]",
                "options": [], "answer": "$\\widehat{A} = 140^\\circ$",
                "solution": _c6["solution"].replace("Vậy khẳng định đúng là $\\widehat{A} = 140^\\circ$.", "Vậy $\\widehat{A} = 140^\\circ$.")}
assert "Vậy $\\widehat{A} = 140^\\circ$." in GK["Câu 6."]["solution"]

PHAN_I = "\\textbf{PHẦN I. TRẮC NGHIỆM (2,0 điểm).} \\textit{Mỗi câu 0,5 điểm. Chọn phương án đúng.}"
PHAN_II = "\\textbf{PHẦN II. TRẢ LỜI NGẮN (1,0 điểm).} \\textit{Mỗi câu 0,5 điểm. Ghi kết quả vào chỗ trống.}"
PHAN_III = "\\textbf{PHẦN III. TỰ LUẬN (7,0 điểm).}"


def cau(n, level, dang, key, **kw):
    g = GK[key]
    b = {"type": "problem", "label": key, "level": level, "tier": "onclass", "dang_id": dang, "statement": g["statement"]}
    if g["options"]:
        b["options"], b["answer"] = [o.rstrip(".") + "." for o in g["options"]], g["answer"]
    b.update(kw)
    return b


def fig(t, so, w="0.30"):
    return {"tikz": t, "caption": f"Hình {so}", "pos": "ben", "width": w}


kt = {
    "slug": OUT_KT.stem + "-lop-9c" if False else "de-kiem-tra-chuong-ix-lop-9c",
    "title": "Đề kiểm tra Chương IX — Đường tròn ngoại tiếp và đường tròn nội tiếp (45 phút)",
    "eyebrow": "LỚP 9C • KIỂM TRA CHƯƠNG IX", "grade_label": "Lớp 9 • Hình học", "class_tier": "C", "theme": "de_thi", "ve_vao_vo": True,
    "stages": [
        {"kind": "review", "number": 1, "title": "", "blocks": [
            {"type": "para", "text": PHAN_I},
            cau(1, 1, "NB1", "Câu 1.", figure=fig(HINH_KT1, 1)),
            cau(2, 1, "NB2", "Câu 2.", figure=fig(HINH_KT2, 2)),
            cau(3, 1, "NB3", "Câu 3."),
            cau(4, 1, "NB4", "Câu 4."),
        ]},
        {"kind": "concept", "number": 2, "title": "", "blocks": [
            {"type": "para", "text": PHAN_II},
            cau(5, 1, "NB5", "Câu 5.", figure=fig(HINH_KT5, 3, "0.24")),
            cau(6, 2, "TH1", "Câu 6."),
        ]},
        {"kind": "practice1", "number": 3, "title": "", "blocks": [
            {"type": "para", "text": PHAN_III},
            cau(7, 2, "TH2", "Câu 7.", draw=True),
        ]},
        {"kind": "practice2", "number": 4, "title": "", "blocks": [cau(8, 3, "VD1", "Câu 8.", draw=True)]},
        {"kind": "reflection", "number": 5, "title": "", "blocks": [
            {"type": "para", "text": "\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}"}]},
    ],
}


def hinh_dap_an(t, cap, h="4.6cm"):
    return f"\\begin{{center}}\\adjustbox{{max totalheight={h}}}{{{t}}}\\par{{\\small\\textit{{{cap}}}}}\\end{{center}}"


def bang_ma_tran():
    dong = "".join(f"{c[0].replace('Câu ', '')} & {c[1]} & {c[2]} & ${str(c[3]).replace('.', '{,}')}$ & ${str(c[4]).replace('.0', '').replace('.', '{,}')}$ \\\\ \\hline\n"
                   for c in CAU)
    return ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.15}\n\\begin{tabular}{|c|p{9.4cm}|c|c|c|}\n\\hline\n"
            "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} \\\\ \\hline\n"
            + dong + "\\end{tabular}\\end{center}")


def tong(band):
    d = sum(c[3] for c in CAU if c[2] == band)
    p = sum(c[4] for c in CAU if c[2] == band)
    return d, p


tb = {b: tong(b) for b in ("NB", "TH", "VD")}
fmt = lambda x: str(x).replace(".0", "") if float(x).is_integer() else str(x).replace(".", "{,}")  # noqa: E731
BANG_TONG = ("\\begin{center}\\footnotesize\n\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n\\textbf{Mức} & \\textbf{NB} & \\textbf{TH} & "
             "\\textbf{VD} & \\textbf{Tổng} \\\\ \\hline\n"
             f"Điểm & ${fmt(tb['NB'][0])}$ & ${fmt(tb['TH'][0])}$ & ${fmt(tb['VD'][0])}$ & \\textbf{{10}} \\\\ \\hline\n"
             f"Phút & ${fmt(tb['NB'][1])}$ & ${fmt(tb['TH'][1])}$ & ${fmt(tb['VD'][1])}$ & "
             f"\\textbf{{{fmt(sum(v[1] for v in tb.values()))}}} \\\\ \\hline\n\\end{{tabular}}\\end{{center}}")

dap_I = "[[br]]".join(f"\\textbf{{{k.replace('Câu ', '').rstrip('.')} -- {GK[k]['answer']}}} ({GK[k]['solution'].split('[[br]]')[0]})"
                      for k in ("Câu 1.", "Câu 2.", "Câu 3.", "Câu 4."))
DS_II = {5: "$\\approx 4{,}27$ m$^2$", 6: GK["Câu 6."]["answer"]}
dap_II = "[[br]]".join("\\textbf{Câu %d:} %s. " % (n, DS_II[n]) + GK["Câu %d." % n]["solution"] for n in (5, 6))
mt = {
    "slug": "ma-tran-va-dap-an-kiem-tra-chuong-ix-lop-9c",
    "title": "Ma trận và đáp án — Kiểm tra Chương IX",
    "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CHƯƠNG IX", "grade_label": "Lớp 9 • Hình học", "class_tier": "C", "theme": "de_thi",
    "stages": [
        {"kind": "review", "number": 1, "title": "Ma trận đề", "blocks": [
            {"type": "para", "text": "\\textbf{ĐỀ KIỂM TRA CHƯƠNG IX — ĐƯỜNG TRÒN NGOẠI TIẾP VÀ ĐƯỜNG TRÒN NỘI TIẾP (LỚP 9C)} ($45$ phút, "
             "thang điểm $10$, nửa sau buổi phiếu 7).[[br]]\\textbf{Phạm vi:} phiếu 1--6 chương IX (góc nội tiếp, tam giác vuông và hình chữ nhật "
             "nội tiếp đường tròn, tứ giác nội tiếp, bốn điểm cùng thuộc đường tròn, hệ thức tích). Không thi tam giác đều ($R$, $r$), Bài 30, ý VDC.[[br]]"
             "\\textbf{Hình thức:} trắc nghiệm $2{,}0$đ, trả lời ngắn $1{,}0$đ, tự luận $7{,}0$đ; xếp NB $\\to$ TH $\\to$ VD."},
            {"type": "para", "text": bang_ma_tran()},
            {"type": "para", "text": BANG_TONG},
        ]},
        {"kind": "concept", "number": 2, "title": "Đáp án Phần I, Phần II và Câu 7", "blocks": [
            {"type": "para", "text": "\\textbf{PHẦN I (2,0 điểm).} Mỗi câu đúng $0{,}5$ điểm.[[br]]" + dap_I},
            {"type": "para", "text": "\\textbf{PHẦN II (1,0 điểm).} Mỗi câu đúng $0{,}5$ điểm.[[br]]" + dap_II},
            {"type": "para", "text": "\\textbf{Câu 7 (2,0 điểm).}" + hinh_dap_an(HINH_KT7, "Hình vẽ Câu 7", "3.4cm") + GK["Câu 7."]["solution"]},
        ]},
        {"kind": "practice1", "number": 3, "title": "Đáp án Câu 8", "blocks": [
            {"type": "para", "text": "\\textbf{Câu 8 (5,0 điểm).}" + hinh_dap_an(HINH_KT8, "Hình vẽ Câu 8", "5.4cm") + GK["Câu 8."]["solution"]},
        ]},
        {"kind": "practice2", "number": 4, "title": "Biểu điểm tổng hợp", "blocks": [
            {"type": "para", "text": "\\textbf{Phần I (2,0đ):} $4$ câu $\\times$ $0{,}5$đ. \\quad \\textbf{Phần II (1,0đ):} $2$ câu $\\times$ $0{,}5$đ.[[br]]"
             "\\textbf{Câu 7 (2,0đ):} a) $1{,}0$đ $-$ b) $1{,}0$đ.[[br]]\\textbf{Câu 8 (5,0đ):} vẽ hình $0{,}5$đ $-$ a) $1{,}0$đ $-$ b) $1{,}5$đ $-$ c) $2{,}0$đ."},
        ]},
        {"kind": "reflection", "number": 5, "title": "Lưu ý chấm và nguồn đề", "blocks": [
            {"type": "para", "text": "\\textbf{Tổng: $10{,}0$ điểm.}[[br]]" + GK["LUU-Y"]["solution"]},
            {"type": "para", "text": "\\textbf{Nguồn đề} (tab Phân dạng chương IX; không trùng đề gốc với câu nào của phiếu 1--7 trong thuyết minh chương):[[br]]"
             + "[[br]]".join(f"\\textbf{{{c[0]}:}} {c[7]} (\\texttt{{{c[8]}}})." for c in CAU if c[8])},
        ]},
    ],
}

if __name__ == "__main__":
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:8} fig={'figure' in b} draw={b.get('draw', False)} {b['statement'][:60]}")
            elif b.get("variant") == "example":
                print("    Ví dụ, số ô:", b["text"].count("[[fill:"))
    print("KT:", {b: tb[b] for b in tb}, "tổng điểm", sum(c[3] for c in CAU), "phút", sum(c[4] for c in CAU))
    if "--ghi" in sys.argv:
        OUT_KT.parent.mkdir(exist_ok=True)
        for p, d in ((OUT, seed), (OUT_DE, de_spec), (OUT_KT, kt), (OUT_MT, mt)):
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("Đã ghi", p)
