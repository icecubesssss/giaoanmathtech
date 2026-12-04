#!/usr/bin/env python3
"""Dựng phiếu 1 chương IX 9C (Góc nội tiếp. Đường tròn ngoại tiếp tam giác vuông) theo luật 30/11.

Khung: thuyết minh chương IX (scripts/tm_ch9_9c_luat_30_11.py, phiếu "1", 19 dòng).
Nội dung tái dùng từ phiếu A đã dạy (sao lưu thùng rác 01/12): hình TikZ, lời giải đã kiểm.
Câu NB tự soạn lấy nguyên văn storage/gemini/ch9-9c-0112/nb-cau.json (Gemini viết, Claude soát).
Script chỉ XẾP LẠI: hết NB → hết TH → VD, mỗi bài một mức, bài TH/VD chỉ đề (bỏ ý a dẫn bước, bỏ gợi ý).

    .venv/bin/python scripts/dung_phieu_1_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_1_ch9_9c.py --ghi    # ghi seed
"""
import json
import re
import sys
from pathlib import Path

SCALE_LT = "1.35"
CU = Path("storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/phieu-a-goc-noi-tiep.json")
NB = Path("storage/gemini/ch9-9c-0112/nb-cau.json")
OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-1-goc-noi-tiep.json")

cu = json.loads(CU.read_text(encoding="utf-8"))
nb = next(p for p in json.loads(NB.read_text(encoding="utf-8"))["phieu"] if p["code"] == "1")
st = {s["kind"]: s for s in cu["stages"]}
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b.get("text", "")) if b.get("variant") == "example" else None
        if m:
            VIDU[m.group(1)] = b["text"]


def tikz(s):
    return re.search(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", s, re.S).group(0)


def hinh(t, so, w="0.36"):
    return {"type": "figure", "tikz": t, "caption": f"Hình {so}", "width": w, "pos": "ben"}


def doi_hinh(text, cu_so, moi_so):
    return text.replace(f"Hình {cu_so}", f"Hình {moi_so}")


FILL = {  # câu "Vậy" là chỗ HS điền (vi_du_gate)
    "Ví dụ 4": [
                ("[[br]]Vậy bán kính đường tròn ngoại tiếp tam giác $ABC$ là $2{,}5$ cm.",
                 "[[br]]Vậy bán kính đường tròn ngoại tiếp tam giác $ABC$ là $[[fill:2{,}5]]$ cm.")],
    "Ví dụ 1": [("max totalheight=2.7cm", "max totalheight=3.6cm"), ("font=\\scriptsize", "font=\\small"),("Vậy chỉ có góc $A$ ở Hình a) là góc nội tiếp.", "Vậy chỉ có góc $[[fill:A]]$ ở Hình [[fill:a)]] là góc nội tiếp.")],
    "Ví dụ 2": [("Vậy $\\widehat{BOC} = 120^\\circ$ và $\\widehat{BDC} = 60^\\circ$.",
                 "Vậy $\\widehat{BOC} = [[fill:120^\\circ]]$ và $\\widehat{BDC} = [[fill:60^\\circ]]$."),
                ("\\node[below left=1pt] at (B) {$B$};", "\\node[left=4pt] at (B) {$B$};"),
                ("\\node[brand, font=\\scriptsize] at (-0.65,0.68) {$60^\\circ$};", "\\node[brand, font=\\scriptsize] at (-0.581,0.347) {$60^\\circ$};")],
    "Ví dụ 3": [("Vậy $\\widehat{BAC}=40^\\circ$, $\\widehat{ABC}=80^\\circ$, $\\widehat{ACB}=60^\\circ$.",
                 "Vậy $\\widehat{BAC}=[[fill:40^\\circ]]$, $\\widehat{ABC}=[[fill:80^\\circ]]$, $\\widehat{ACB}=[[fill:60^\\circ]]$.")],
}


HINH_B28 = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
    "\\draw[ink] (0,0) circle (1.25);"
    "\\coordinate (O) at (0,0); \\coordinate (B) at (-1.25,0); \\coordinate (C) at (1.25,0); \\coordinate (A) at (0.35,1.2);"
    "\\draw[ink] (A)--(B)--(C)--cycle;"
    "\\foreach \\p in {O,A,B,C}{\\fill[ink] (\\p) circle (1.2pt);}"
    "\\node[above=1pt] at (A) {$A$}; \\node[left=1pt] at (B) {$B$}; \\node[right=1pt] at (C) {$C$};"
    "\\node[below=3pt] at (O) {$O$};"
    "\\node[brand, font=\\scriptsize] at (-0.62,0.83) {$4$};"
    "\\node[brand, font=\\scriptsize] at (1.12,0.86) {$3$};"
    "\\node[brand, font=\\scriptsize] at (-0.62,-0.22) {$5$};"
    "\\end{tikzpicture}")
VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.60\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.37\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.9\\linewidth,max totalheight=4.3cm}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")


def vidu(cu_ten, moi_so, hinh_cu=None, hinh_moi=None):
    t = VIDU[cu_ten]
    if cu_ten == "Ví dụ 4":
        de, lg = t.split("[[br]]{\\sffamily\\bfseries\\color{brand}Lời giải}", 1)
        t = (VD_MO + de.replace("tam giác $ABC$ có", "tam giác $ABC$ (Hình 3) có") + VD_HINH % (HINH_B28, 3)
             + "{\\sffamily\\bfseries\\color{brand}Lời giải}" + lg)
    if cu_ten in ("Ví dụ 2", "Ví dụ 3", "Ví dụ 5"):  # hình to (luật 01/12)
        t = re.sub(r"\\adjustbox\{max width=\\linewidth,max totalheight=[0-9.]+cm\}",
                   r"\\adjustbox{width=0.9\\linewidth,max totalheight=4.3cm}", t)
        t = t.replace("font=\\scriptsize", "font=\\small").replace("\\node[brand]", "\\node[brand, font=\\scriptsize]")
    for a, b in FILL.get(cu_ten, []):
        assert a in t, (cu_ten, a)
        t = t.replace(a, b).replace(f"\\textbf{{{cu_ten}.}}", f"\\textbf{{Ví dụ {moi_so}.}}")
    if hinh_cu is not None:
        t = doi_hinh(t, hinh_cu, hinh_moi)
    if cu_ten == "Ví dụ 3":  # đề 3 dòng: hình thấp lại cho khung gọn (căn trang 01/12)
        t = t.replace("max totalheight=4.3cm", "max totalheight=3.2cm")
    return {"type": "noted", "variant": "example", "text": t}


def bai(n, level, tier, dang, statement, solution, **kw):
    b = {"type": "problem", "label": f"Bài {n}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": statement, "solution": solution}
    b.update(kw)
    return b


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731
GEM_P = Path("storage/gemini/xong/sua-0112-p1-ch9-9c.json")
GEM = {}
if GEM_P.exists():
    _g = json.loads(GEM_P.read_text(encoding="utf-8"))
    GEM = {x["label"]: x for x in (_g.get("ket_qua") or _g.get("json") or _g)["sua"]}
TN = nb["tren_lop"]
TB = nb["btvn"]
RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"

# ---------------- Khám phá ----------------
OPENER_TIKZ = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]\n"
    "  \\draw[ink] (0,0) circle (1.5);\n"
    "  \\coordinate (O) at (0,0); \\coordinate (B) at (-1.149,-0.964); \\coordinate (C) at (1.149,-0.964);\n"
    "  \\coordinate (A) at (-0.513,1.410);\n"
    "  \\draw[ink] (B)--(C); \\draw[ink] (O)--(B) (O)--(C);\n"
    "  \\draw[brand, dashed] (A)--(B) (A)--(C);\n"
    "  \\draw[brand] (-0.30,-0.25) arc[start angle=220, end angle=320, radius=0.39];\n"
    "  \\node[font=\\scriptsize] at (0,-0.62) {$80^\\circ$};\n"
    "  \\node[brand] at (-0.42,0.90) {?};\n"
    "  \\foreach \\p in {O,A,B,C}{\\fill[ink] (\\p) circle (1.3pt);}\n"
    "  \\node[above=2pt] at (O) {$O$}; \\node[above left=1pt] at (A) {$A$};\n"
    "  \\node[below left=1pt] at (B) {$B$}; \\node[below right=1pt] at (C) {$C$};\n"
    "\\end{tikzpicture}")
review = json.loads(json.dumps(st["review"]))
for b in review["blocks"]:
    if b["type"] == "opener":
        b["title"] = "KIỂM TRA BÀI CŨ (3--5 phút)"
        b["text"] = ("Trả lời nhanh (xem hình bên):[[br]]1) Góc ở tâm $\\widehat{BOC}$ chắn cung nhỏ $BC$ có số đo $80^\\circ$. "
                     "Cung nhỏ $BC$ có số đo bao nhiêu độ?[[br]]2) Tam giác $OBC$ là tam giác gì? Vì sao?[[br]]"
                     "3) Điểm $A$ nằm trên đường tròn. Góc $\\widehat{BAC}$ có phải góc ở tâm không? Đoán xem nó lớn hơn hay "
                     "nhỏ hơn $\\widehat{BOC}$.")
        b["tikz"] = OPENER_TIKZ
review["teacher_note"] = ("3--5 phút: HS trả lời miệng (cung nhỏ $BC$ bằng $80^\\circ$; $\\triangle OBC$ cân tại $O$ vì $OB=OC$; "
                          "$\\widehat{BAC}$ không phải góc ở tâm vì đỉnh không trùng tâm). Câu 3 để ngỏ, dẫn vào định lí góc nội tiếp.")

# ---------------- Kiến thức cần nhớ ----------------
concept = json.loads(json.dumps(st["concept"]))
for b in concept["blocks"]:  # hình to (luật 01/12): hình xuống dưới thẻ, lấp chỗ trống trang 2
    b["figure"]["pos"] = "below"
    b["figure"]["tikz"] = b["figure"]["tikz"].replace("[line width=0.8pt, font=\\scriptsize]",
                                                      f"[line width=0.8pt, font=\\small, scale={SCALE_LT}]")
concept["teacher_note"] = ("Khoảng 8 phút: chốt hai điều kiện của góc nội tiếp, định lí nửa số đo, hai hệ quả "
                           "(cùng chắn một cung thì bằng nhau, chắn nửa đường tròn bằng $90^\\circ$); "
                           "tam giác vuông thì tâm đường tròn ngoại tiếp là trung điểm cạnh huyền.")

# ---------------- Luyện tập 1 — Nhận biết (8 bài) ----------------
b6 = BAI["Bài 6."]
b7 = BAI["Bài 7."]
p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 11 — tính số đo góc nội tiếp $\\widehat{APB}$ qua góc ở tâm cùng chắn một cung."},
    H("Nhận biết"),
    vidu("Ví dụ 1", 1),
    bai(1, 1, "onclass", "NB1",
        "[NB] Xét tính Đúng/Sai của các khẳng định sau: " + NGUON("SGK Toán 9 tập hai, Bài 27, Bài tập 9.1") +
        "[[br]]a) Hai góc nội tiếp bằng nhau thì chắn cùng một cung.[[br]]"
        "b) Góc nội tiếp chắn cung nhỏ có số đo bằng số đo của góc ở tâm chắn cùng một cung.[[br]]"
        "c) Hai góc nội tiếp bằng nhau thì chắn hai cung bằng nhau.",
        "a) \\textbf{Sai} (hai góc nội tiếp bằng nhau có thể chắn hai cung khác nhau nhưng bằng nhau).[[br]]"
        "b) \\textbf{Sai} (góc nội tiếp có số đo bằng \\emph{nửa} số đo góc ở tâm chắn cùng một cung).[[br]]"
        "c) \\textbf{Đúng} (trong một đường tròn, hai góc nội tiếp bằng nhau chắn hai cung bằng nhau).[[br]]"
        "Vậy a) Sai, b) Sai, c) Đúng."),
    bai(2, 1, "onclass", "NB6", "[NB] " + TN[0]["cau"],
        "Góc nội tiếp (nhỏ hơn hoặc bằng $90^\\circ$) có số đo bằng \\textbf{nửa} số đo của góc ở tâm cùng chắn một cung.[[br]]"
        "Vậy từ cần điền là: nửa."),
    vidu("Ví dụ 2", 2),
    bai(3, 1, "onclass", "NB2", BAI["Bài 2."]["statement"], BAI["Bài 2."]["solution"]),
    bai(4, 1, "onclass", "NB7", "[NB] " + TN[1]["cau"],
        "Góc nội tiếp chắn nửa đường tròn là góc vuông.[[br]]Vậy góc đó có số đo bằng $90^\\circ$."),
    bai(5, 1, "onclass", "NB8", "[NB] " + TN[2]["cau"],
        "Tam giác vuông nội tiếp đường tròn có tâm là trung điểm của cạnh huyền.[[br]]"
        "Vậy $O$ là trung điểm của $BC$ và bán kính $R=\\dfrac{BC}{2}$." + RULE),
    vidu("Ví dụ 4", 3),
    bai(6, 1, "onclass", "NB5",
        "[NB] Cho tam giác $ABC$ vuông tại $A$ có cạnh huyền $BC = 5$ cm. Xác định tâm và bán kính đường tròn ngoại tiếp "
        "tam giác $ABC$. " + NGUON("GK1 THCS Ngọc Lâm, 2025--2026, mã T901, Bài 4.2b"),
        "$\\triangle ABC$ vuông tại $A$ nên tâm đường tròn ngoại tiếp là trung điểm của cạnh huyền $BC$.[[br]]"
        "Bán kính $R = \\dfrac{BC}{2} = \\dfrac{5}{2} = 2{,}5$ (cm)." + RULE + "[[br]]"
        "Vậy tâm là trung điểm của $BC$, bán kính bằng $2{,}5$ cm."),
    bai(7, 1, "onclass", "NB4", BAI["Bài 5."]["statement"], BAI["Bài 5."]["solution"]),
    bai(8, 1, "onclass", "NB3", BAI["Bài 4."]["statement"], BAI["Bài 4."]["solution"]),
]

# ---------------- Luyện tập 2 — Thông hiểu, vận dụng ----------------
# Ví dụ 5 (Thầy 01/12: Thanh Trì ý a là NB, không được đứng ở nhóm VD) ⇒ SGK Bài 27, Vận dụng:
# cùng cách nghĩ với Bài 11 (tìm góc ở tâm qua tam giác đặc biệt rồi lấy một nửa). OB²+OC²=8=BC² ⇒ ∠BOC=90° ⇒ ∠BAC=45°.
HINH_VD5 = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
    "\\draw[ink] (0,0) circle (1.5);"
    "\\coordinate (O) at (0,0); \\coordinate (B) at (-1.061,-1.061); \\coordinate (C) at (1.061,-1.061);"
    "\\coordinate (A) at (-0.513,1.410);"
    "\\draw[ink] (A)--(B)--(C)--cycle; \\draw[ink, dashed] (O)--(B) (O)--(C);"
    "\\foreach \\p in {O,A,B,C}{\\fill[ink] (\\p) circle (1.2pt);}"
    "\\node[above=2pt] at (O) {$O$}; \\node[above left=1pt] at (A) {$A$};"
    "\\node[below left=1pt] at (B) {$B$}; \\node[below right=1pt] at (C) {$C$};"
    "\\end{tikzpicture}")
VD5_DE = ("\\textbf{Ví dụ 5.} Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có bán kính $2$ cm, tâm $O$ nằm trong tam giác "
          "(Hình 5). Biết dây $BC = 2\\sqrt{2}$ cm, tính số đo góc $\\widehat{BAC}$. "
          + NGUON("SGK Toán 9 tập hai, Bài 27, Vận dụng"))
VD5 = {"type": "noted", "variant": "example",
       "text": VD_MO + VD5_DE + VD_HINH.replace("max totalheight=4.3cm", "max totalheight=3.3cm") % (HINH_VD5, 5) + "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
       + GEM.get("Ví dụ 5", {}).get("solution", "(chờ Gemini)").replace("= (2\\sqrt{2})^2 = 8$", "= (2\\sqrt{2})^2 = [[fill:8]]$")}

p2 = [
    H("Thông hiểu"),
    vidu("Ví dụ 3", 4, 3, 4),
    bai(9, 2, "onclass", "TH1",
        "[TH] Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, tâm $O$ nằm trong tam giác $ABC$. Biết rằng "
        "$\\widehat{BOC}=120^\\circ$ và $\\widehat{OCA}=20^\\circ$. Tính số đo các góc của tam giác $ABC$. "
        + NGUON("SGK Toán 9 tập hai, Luyện tập chung, Bài tập 9.13"),
        b6["solution"].replace("a) Trong $(O)$, góc nội tiếp", "Xét đường tròn $(O)$, góc nội tiếp")
        .replace("cùng chắn cung nhỏ $BC$:[[br]]$\\Rightarrow ", "cùng chắn cung nhỏ $BC$ nên theo định lí góc nội tiếp:[[br]]$").replace("[[br]]b) ", "[[br]]"),
        draw=True),
    bai(10, 2, "onclass", "TH2",
        "[TH] Cho đường tròn $(O)$ và hai dây cung $AC$, $BD$ cắt nhau tại $X$. Tính số đo góc $\\widehat{AXB}$, "
        "biết rằng $\\widehat{ADB}=30^\\circ$ và $\\widehat{DBC}=50^\\circ$. " + NGUON("SGK Toán 9 tập hai, Bài 27, Bài tập 9.3"),
        BAI["Bài 12."]["solution"].replace("a) Trong $(O)$, hai góc", "Xét đường tròn $(O)$, hai góc")
        .replace("cùng chắn cung nhỏ $AB \\Rightarrow", "cùng chắn cung nhỏ $AB$ nên $").replace("[[br]]b) ", "[[br]]")
        .replace("Vậy $\\widehat{ACB} = 30^\\circ$ và $\\widehat{AXB} = 80^\\circ$.", "Vậy $\\widehat{AXB} = 80^\\circ$."),
        draw=True),
    H("Vận dụng"),
    VD5,
    bai(11, 3, "onclass", "VD1",
        "[VD] Cho đường tròn $(O; R)$ đường kính $PQ$. Gọi $D$ là trung điểm của đoạn $OQ$. Từ $D$ kẻ dây $AB$ của "
        "đường tròn $(O)$ vuông góc với đường kính $PQ$. Tính số đo góc $\\widehat{APB}$. "
        + NGUON("Thi thử vào 10 lần 4 Phòng GD\\&ĐT Chương Mỹ, 2025--2026, Bài IV.2b"),
        BAI["Bài 8."]["solution"].replace("a) ", "").replace("[[br]]b) Tương tự, ", "[[br]]Tương tự, "),
        draw=True),
]

# ---------------- Tổng kết + BTVN ----------------
refl = json.loads(json.dumps(st["reflection"]))
keep = [b for b in refl["blocks"] if b["type"] in ("mindmap", "para")]
btvn = [
    bai(12, 1, "btvn", "NB9", BAI["Bài 9."]["statement"], BAI["Bài 9."]["solution"]),
    bai(13, 1, "btvn", "NB10", BAI["Bài 10."]["statement"], BAI["Bài 10."]["solution"]),
    bai(14, 1, "btvn", "NB12", "[NB] " + TB[0]["cau"].replace("Trắc nghiệm: ", "").replace(
        " A. phụ nhau; B. bù nhau; C. bằng nhau; D. có tổng bằng $90^\\circ$.", "") + "[[br]]"
        "\\hspace*{1.4em}\\makebox[0.24\\linewidth][l]{A. phụ nhau.}\\makebox[0.24\\linewidth][l]{B. bù nhau.}"
        "\\makebox[0.24\\linewidth][l]{C. bằng nhau.}\\makebox[0.24\\linewidth][l]{D. có tổng bằng $90^\\circ$.}",
        "Trong một đường tròn, các góc nội tiếp cùng chắn một cung thì bằng nhau.[[br]]Vậy chọn C."),
    bai(15, 1, "btvn", "NB11", BAI["Bài 11."]["statement"], BAI["Bài 11."]["solution"]),
    bai(16, 1, "btvn", "NB13", "[NB] " + TB[1]["cau"],
        "Hai đường chéo của hình chữ nhật bằng nhau và cắt nhau tại trung điểm mỗi đường, nên giao điểm cách đều bốn đỉnh.[[br]]"
        "Vậy khẳng định \\textbf{Đúng}."),
    bai(17, 1, "btvn", "NB14", "[NB] " + TB[2]["cau"],
        "$OA = OB$ (cùng bằng bán kính).[[br]]Vậy $\\triangle OAB$ cân tại $O$ và $\\widehat{OAB}=\\widehat{OBA}$."),
    bai(18, 2, "btvn", "TH3", BAI["Bài 13."]["statement"], BAI["Bài 13."]["solution"]),
    bai(19, 3, "btvn", "VD2", BAI["Bài 14."]["statement"], "[[br]]".join([
        "$MN$ là đường trung bình của $\\triangle ABC$ nên $MN \\parallel AC$ và $MN = \\dfrac{AC}{2}$." + RULE,
        "$QP$ là đường trung bình của $\\triangle ADC$ nên $QP \\parallel AC$ và $QP = \\dfrac{AC}{2}$." + RULE,
        "$\\Rightarrow MN \\parallel QP$ và $MN = QP$ nên tứ giác $MNPQ$ là hình bình hành.",
        "$MQ$ là đường trung bình của $\\triangle ABD$ nên $MQ \\parallel BD$ và $MQ = \\dfrac{BD}{2}$." + RULE,
        "Hình thoi $ABCD$ có $AC \\perp BD$, mà $MN \\parallel AC$, $MQ \\parallel BD$ nên $MN \\perp MQ$.",
        "Hình bình hành $MNPQ$ có $\\widehat{NMQ} = 90^\\circ$ nên $MNPQ$ là hình chữ nhật.",
        "Gọi $O$ là giao điểm của $AC$ và $BD$.",
        "Xét $\\triangle AOB$ vuông tại $O$, theo định lí Pythagore: $OA^2 + OB^2 = AB^2 = 9$.",
        "Ta có $MN = \\dfrac{AC}{2} = OA$ và $MQ = \\dfrac{BD}{2} = OB$." + RULE,
        "Xét $\\triangle QMN$ vuông tại $M$, theo định lí Pythagore: $QN^2 = MN^2 + MQ^2 = OA^2 + OB^2 = 9$.",
        "$\\Rightarrow QN = 3$ (cm).",
        "Đường tròn ngoại tiếp hình chữ nhật $MNPQ$ có đường kính là đường chéo $QN$ nên $R = \\dfrac{QN}{2} = 1{,}5$ (cm)." + RULE,
        "Vậy $MNPQ$ là hình chữ nhật và bán kính đường tròn ngoại tiếp của nó bằng $1{,}5$ cm."]), draw=True),
]
for b in btvn:
    b["statement"] = b["statement"].replace("\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 ", "")
refl["blocks"] = keep + btvn
# Thầy 01/12 (lần 2): ví dụ "mớm quá" ⇒ lời giải khoét thêm ô (Gemini việc sua-0112b-p1-ch9-9c)
GEM2_P = Path("storage/gemini/xong/sua-0112b-p1-ch9-9c.json")
if GEM2_P.exists():
    _g = json.loads(GEM2_P.read_text(encoding="utf-8"))
    GEM2 = {x["label"]: x["solution"].replace("$ :", "$:").replace("OB = OC = [[fill:2]]$", "OB = OC = 2$")
                .replace("$ và $BC^2 = ", "$,[[br]]$BC^2 = ").replace("làm [[fill:đường kính]], bán kính $R", "làm [[fill:đường kính]].[[br]]Bán kính $R")
                .replace("$\\Rightarrow$ Đường tròn ngoại tiếp $\\triangle ABC$ nhận", "Đường tròn ngoại tiếp nhận") for x in (_g.get("ket_qua") or _g.get("json") or _g)["sua"]}
    MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
    for b in p1 + p2:
        if b.get("variant") == "example":
            n = re.search(r"Ví dụ \d+", b["text"]).group(0)
            if n in GEM2:
                b["text"] = b["text"].split(MLG, 1)[0] + MLG + "[[br]]" + GEM2[n]
TN_CU = {  # câu trắc nghiệm cũ viết liền trong đề → trường options
    "Bài 3.": ("[NB] Khẳng định nào sau đây là đúng? " + NGUON("SGK Toán 9 tập hai, Bài tập cuối chương IX, Câu 9.37"),
               ["Góc nội tiếp có số đo bằng số đo cung bị chắn.", "Góc có hai cạnh chứa các dây cung của đường tròn là góc nội tiếp đường tròn đó.",
                "Góc nội tiếp có số đo bằng một nửa số đo cung bị chắn.", "Góc có đỉnh nằm trên đường tròn là góc nội tiếp đường tròn đó."], "C"),
    "Bài 12.": ("[NB] Góc nội tiếp nhỏ hơn hoặc bằng $90^\\circ$ có số đo " + NGUON("Đề kiểm tra HK1 Toán 9, Đề 2, Câu 7"),
                ["bằng số đo góc ở tâm.", "bằng nửa số đo góc ở tâm cùng chắn cung đó.", "bằng số đo cung bị chắn.", "bằng nửa số đo cung lớn."], "B"),
    "Bài 13.": ("[NB] Trong một đường tròn, cho góc $\\widehat{AMB}$ là góc nội tiếp chắn nửa đường tròn. Khẳng định nào sau đây đúng? "
                + NGUON("Đề kiểm tra HK1 Toán 9, Đề 1, Câu 5"),
                ["$\\widehat{AMB}$ là góc nhọn.", "$\\widehat{AMB}=90^\\circ$.", "$\\widehat{AMB}$ là góc tù.", "$\\widehat{AMB}=180^\\circ$."], "B"),
    "Bài 14.": ("[NB] Trong một đường tròn, hai góc nội tiếp cùng chắn một cung thì",
                ["phụ nhau.", "bù nhau.", "bằng nhau.", "có tổng bằng $90^\\circ$."], "C"),
}
for b in [x for x in p1 + btvn if x.get("type") == "problem"]:
    if b["label"] in TN_CU:
        b["statement"], b["options"], b["answer"] = TN_CU[b["label"]]
    if b["label"] == "Bài 16.":
        b["statement"] = "[NB] Xét tính Đúng/Sai của khẳng định sau:"
        b["dung_sai"] = ["Giao điểm hai đường chéo của hình chữ nhật là tâm đường tròn ngoại tiếp hình chữ nhật đó."]
        b["answer"] = "Đúng"
for b in p1 + btvn:  # Thầy 01/12: câu NB lẻ cho trắc nghiệm để HS làm nhanh
    g = GEM.get(b.get("label"))
    if g and b["level"] == 1:
        b["statement"], b["solution"] = g["statement"], g["solution"]
        b["options"], b["answer"] = g["options"], g["answer"]
refl["teacher_note"] = ("Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--19) in thành phiếu riêng, khoảng 40 phút; "
                        "Bài 19 HS tự vẽ hình vào vở.")

st1 = json.loads(json.dumps(st["practice1"]))
st1.update(title="Luyện tập 1 — Nhận biết", blocks=p1,
           teacher_note="Khoảng 20 phút: Ví dụ 1 làm mẫu cho Bài 1--2, Ví dụ 2 cho Bài 3--4; Bài 5 nhắc vị trí tâm, Ví dụ 3 làm mẫu "
                        "cho Bài 6--8 và Bài 18 ở nhà. HS trả lời miệng hoặc viết nhanh đáp số.")
st2 = json.loads(json.dumps(st["practice2"]))
st2.update(title="Luyện tập 2 — Thông hiểu, vận dụng", blocks=p2,
           teacher_note="Khoảng 36 phút: Ví dụ 4 mẫu cho Bài 9--10 (HS tự làm, không gợi ý); "
                        "Ví dụ 5 mẫu dùng góc nội tiếp, rồi HS tự giải Bài 11 như đi thi.")

seed = {
    "slug": OUT.stem,
    "title": "Bài 27. Góc nội tiếp \\& Bài 28. Đường tròn ngoại tiếp tam giác vuông",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 1",
    "grade_label": cu["grade_label"], "class_tier": "C", "chuong": cu["chuong"],
    "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True,
    "stages": [review, concept, st1, st2, refl],
}

if __name__ == "__main__":
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} fig={'figure' in b} {b['statement'][:70]}")
            elif b.get("variant") == "example":
                print("   ", re.search(r"Ví dụ \d+", b["text"]).group(0))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
