#!/usr/bin/env python3
"""Dựng phiếu 6 chương IX 9C (Hệ thức tích có tiếp tuyến) theo luật 30/11 + góp ý Thầy 01/12 (phiếu 1).

Khung: thuyết minh chương IX, phiếu "6" (14 dòng: NB1–NB9, TH1–TH2, VD1–VD3).
Chữ (câu NB trắc nghiệm, lời giải, ví dụ điền khuyết, KTBC, thẻ lý thuyết, sơ đồ) do Gemini viết:
scripts/gemini/viec_0112_p6_ch9_9c.py → storage/gemini/xong/dung-0112-p6-ch9-9c.json. Claude chốt cách giải + đáp số
(kiểm toạ độ: storage/preview/ch9-p6-0112/kiem_so.py), tự viết TikZ (toạ độ tính) và ghép seed.
Không dùng góc tạo bởi tiếp tuyến và dây cung (không có trong SGK KNTT).

    .venv/bin/python scripts/dung_phieu_6_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_6_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
           "phieu-6-he-thuc-tich-co-tiep-tuyen.json")
GEM_P = Path("storage/gemini/xong/dung-0112-p6-ch9-9c.json")
_g = json.loads(GEM_P.read_text(encoding="utf-8"))
G = _g.get("ket_qua") or _g.get("json") or _g
NB = {x["label"]: x for x in G["nb"]}
BAI = {x["label"]: x for x in G["bai"]}
VD = {x["label"].rstrip("."): x["solution"].replace(":\\[[br]]", ":[[br]]")
      .replace("$, mà $MA = MB$", "$.[[br]]$MA = MB$") for x in G["vidu"]}  # Gemini để lạc "\\" trước [[br]]

# ---------------- Hình (toạ độ tính) ----------------
f = lambda v: f"{v:.3f}"  # noqa: E731


def co(ten, p):
    return f"\\coordinate ({ten}) at ({f(p[0])},{f(p[1])});"


def cham(*ten):
    return "\\foreach \\p in {%s}{\\fill[ink] (\\p) circle (1.2pt);}" % ",".join(ten)


def nhan(ds):
    return "".join(f"\\node[{v}] at ({k}) {{${k}$}};" for k, v in ds)


def vuong(v, p, q):
    return f"\\rightanglemark{{{v}}}{{{p}}}{{{q}}}"


def tikz(body, font="\\small"):
    return f"\\begin{{tikzpicture}}[line width=0.8pt, font={font}]{body}\\end{{tikzpicture}}"


def tiep_diem(R, M):
    """Hai tiếp điểm từ M (tâm O gốc toạ độ)."""
    d = math.hypot(*M)
    ux, uy = M[0] / d, M[1] / d
    a, h = R * R / d, R * math.sqrt(d * d - R * R) / d
    return (a * ux - h * uy, a * uy + h * ux), (a * ux + h * uy, a * uy - h * ux)


def giao_thu_hai(R, P, Q):
    """Giao điểm thứ hai (khác Q) của đường thẳng PQ với đường tròn (O;R), Q nằm trên đường tròn."""
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    a = dx * dx + dy * dy
    b = 2 * (P[0] * dx + P[1] * dy)
    c = P[0] ** 2 + P[1] ** 2 - R * R
    t1 = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return (P[0] + t1 * dx, P[1] + t1 * dy)


# KTBC: OA = 3, MA = 4 (tỉ lệ), tiếp tuyến tại A nằm ngang
H_KTBC = tikz("\\draw[ink] (0,0) circle (1.2);" + co("O", (0, 0)) + co("A", (0, 1.2)) + co("M", (1.6, 1.2))
              + "\\draw[ink] (-0.9,1.2)--(2.2,1.2); \\draw[ink] (O)--(A); \\draw[ink, dashed] (O)--(M);"
              + vuong("A", "O", "M") + cham("O", "A", "M") + nhan([("O", "below=2pt"), ("A", "above=2pt"), ("M", "above=2pt")])
              + "\\node[brand, font=\\scriptsize] at (-0.18,0.6) {$3$};\\node[brand, font=\\scriptsize] at (0.8,1.38) {$4$};")

# Thẻ 1: tiếp tuyến a tại H
H_LT1 = tikz("\\draw[ink] (0,0) circle (1);" + co("O", (0, 0)) + co("H", (0, -1)) + co("Q", (1.7, -1))
             + "\\draw[ink] (-1.7,-1)--(Q); \\draw[ink] (O)--(H);" + vuong("H", "O", "Q")
             + cham("O", "H") + nhan([("O", "above=2pt"), ("H", "below=2pt")])
             + "\\node at (1.85,-0.82) {$a$};")

# Thẻ 2 + chung hình hai tiếp tuyến
_M2 = (2.6, 0.0)
_A2, _B2 = tiep_diem(1.0, _M2)
H_LT2 = tikz("\\draw[ink] (0,0) circle (1);" + co("O", (0, 0)) + co("M", _M2) + co("A", _A2) + co("B", _B2)
             + co("H", (_A2[0], 0)) + "\\draw[ink] (M)--(A) (M)--(B) (O)--(M) (A)--(B); \\draw[ink, dashed] (O)--(A) (O)--(B);"
             + vuong("A", "O", "M") + vuong("B", "O", "M") + vuong("H", "A", "M")
             + cham("O", "M", "A", "B", "H") + nhan([("O", "left=2pt"), ("M", "right=2pt"), ("A", "above=2pt"),
                                                     ("B", "below=2pt"), ("H", "below right=1pt")]))

# Thẻ 3: hai tam giác vuông chung góc nhọn P: △PQR ∽ △PRS
_R3 = (1.08 * 1.1, 1.44 * 1.1)
H_LT3 = tikz(co("P", (0, 0)) + co("S", (3.3, 0)) + co("R", _R3) + co("Q", (_R3[0], 0))
             + "\\draw[ink] (P)--(S)--(R)--cycle; \\draw[ink] (R)--(Q);" + vuong("Q", "R", "S") + vuong("R", "P", "S")
             + cham("P", "Q", "R", "S") + nhan([("P", "left=2pt"), ("Q", "below=2pt"), ("R", "above=2pt"), ("S", "right=2pt")]))

# Bài 4: KT tiếp tuyến tại T, TH ⊥ KO
_K4 = (-2.4, 0.0)
_T4 = tiep_diem(1.0, _K4)[1]
if _T4[1] < 0:
    _T4 = tiep_diem(1.0, _K4)[0]
H_B4 = tikz("\\draw[ink] (0,0) circle (1);" + co("O", (0, 0)) + co("K", _K4) + co("T", _T4) + co("H", (_T4[0], 0))
            + "\\draw[ink] (K)--(T) (K)--(O) (T)--(H); \\draw[ink, dashed] (O)--(T);"
            + vuong("T", "K", "O") + vuong("H", "T", "O") + cham("O", "K", "T", "H")
            + nhan([("O", "right=2pt"), ("K", "left=2pt"), ("T", "above=2pt"), ("H", "below=2pt")]))

# Ví dụ 1: nửa đường tròn đường kính BC, tiếp tuyến Bx, A trên nửa đường tròn, tia CA cắt Bx tại E
_R1 = 1.3
_A1 = (_R1 * math.cos(math.radians(118)), _R1 * math.sin(math.radians(118)))
_t = (-_R1 - _R1) / (_A1[0] - _R1)
_E1 = (-_R1, _t * _A1[1])
H_VD1 = tikz(co("O", (0, 0)) + co("B", (-_R1, 0)) + co("C", (_R1, 0)) + co("A", _A1) + co("E", _E1)
             + f"\\draw[ink] ({f(_R1)},0) arc[start angle=0, end angle=180, radius={f(_R1)}];"
             + f"\\draw[ink] (B)--(C) (C)--(E) (A)--(B); \\draw[ink] (B)--(-{f(_R1)},{f(_E1[1] + 0.35)});"
             + vuong("A", "B", "C") + vuong("B", "C", "E") + cham("O", "B", "C", "A", "E")
             + nhan([("O", "below=2pt"), ("B", "below left=1pt"), ("C", "below right=1pt"), ("A", "above right=1pt"),
                     ("E", "left=2pt")]) + f"\\node at (-{f(_R1 - 0.2)},{f(_E1[1] + 0.3)}) {{$x$}};")

# Ví dụ 2: hai tiếp tuyến MA, MB, đường kính AD, MD cắt (O) tại C
_R2 = 1.2
_MV = (-3.0, 0.0)
_AV, _BV = tiep_diem(_R2, _MV)
if _AV[1] < 0:
    _AV, _BV = _BV, _AV
_DV = (-_AV[0], -_AV[1])
_CV = giao_thu_hai(_R2, _MV, _DV)
H_VD2 = tikz(f"\\draw[ink] (0,0) circle ({f(_R2)});" + co("O", (0, 0)) + co("M", _MV) + co("A", _AV) + co("B", _BV)
             + co("D", _DV) + co("C", _CV)
             + "\\draw[ink] (M)--(A) (M)--(B) (A)--(D) (M)--(D); \\draw[ink, dashed] (A)--(C) (B)--(C) (B)--(D);"
             + vuong("A", "M", "D") + vuong("C", "A", "D") + cham("O", "M", "A", "B", "C", "D")
             + nhan([("O", "right=2pt"), ("M", "left=2pt"), ("A", "above=2pt"), ("B", "below=2pt"),
                     ("C", "above left=1pt"), ("D", "below right=1pt")]))


def _kiem_hinh():
    d = lambda p, q: math.dist(p, q)  # noqa: E731
    O = (0, 0)
    assert abs(d(O, _T4) - 1) < 1e-9 and abs((_T4[0] - _K4[0]) * _T4[0] + (_T4[1] - _K4[1]) * _T4[1]) < 1e-9
    assert abs(d(_CV, O) - _R2) < 1e-9 and abs(d(_MV, _AV) ** 2 - d(_MV, _CV) * d(_MV, _DV)) < 1e-9
    assert abs(d(_E1, (_R1, 0)) * d(_A1, (_R1, 0)) - 4 * _R1 ** 2) < 1e-9
    v1, v2 = (_R3[0], _R3[1]), (_R3[0] - 3.3, _R3[1])
    assert abs(v1[0] * v2[0] + v1[1] * v2[1]) < 1e-9


_kiem_hinh()

# ---------------- Khung ví dụ (minipage đề + hình) ----------------
VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.60\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.37\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.9\\linewidth,max totalheight=%s}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731

VD1_DE = ("\\textbf{Ví dụ 1.} Cho nửa đường tròn $(O;R)$ đường kính $BC$ và tiếp tuyến $Bx$ của nửa đường tròn (Hình 2). "
          "Lấy điểm $A$ trên nửa đường tròn ($A$ khác $B$, $C$). Tia $CA$ cắt $Bx$ tại $E$. Chứng minh $CA\\cdot CE=4R^2$. "
          + NGUON("Đề kiểm tra học kì I THCS Nguyễn Bỉnh Khiêm (Phúc Lợi, Hà Nội), 2025--2026, mã 901, Câu 4.2b"))
VD2_DE = ("\\textbf{Ví dụ 2.} Cho đường tròn $(O;R)$ và điểm $M$ nằm ngoài đường tròn. Kẻ hai tiếp tuyến $MA$, $MB$ "
          "($A$, $B$ là tiếp điểm) và đường kính $AD$ (Hình 3). Đoạn $MD$ cắt $(O)$ tại $C$ khác $D$. Chứng minh "
          "$MA^2=MC\\cdot MD$ và $\\triangle MBD\\backsim\\triangle MCB$. "
          + NGUON("Đề kiểm tra học kì I THCS Nhật Tân (Hà Nội), 2024--2025, Bài IV.4.2, ý 3"))


def vidu(de, hinh, so, cao, lg):
    return {"type": "noted", "variant": "example",
            "text": VD_MO + de + VD_HINH % (cao, hinh, so) + MLG + "[[br]]" + lg}


def bai(label, level, tier, dang, g, **kw):
    b = {"type": "problem", "label": label, "level": level, "tier": tier, "dang_id": dang,
         "statement": g["statement"], "solution": g["solution"]}
    if g.get("options"):
        b["options"], b["answer"] = g["options"], g["answer"]
    if g.get("dung_sai"):
        b["dung_sai"], b["answer"] = g["dung_sai"], g["answer"]
    b.update(kw)
    return b


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


# ---------------- Khám phá ----------------
review = {"kind": "review", "number": 1, "title": "Khám phá", "blocks": [
    {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": G["ktbc"], "tikz": H_KTBC},
    {"type": "noted", "variant": "note", "text": G["nhac_lai"]},
], "solution": "", "teacher_note": "3--5 phút: " + G["ktbc_gv"]}

# ---------------- Kiến thức cần nhớ ----------------
SC = "[line width=0.8pt, font=\\small, scale=1.2]"
concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "blocks": [
    {"type": "noted", "variant": "theory", "title": t["title"], "text": t["text"],
     "figure": {"type": "tikz", "tikz": h.replace("[line width=0.8pt, font=\\small]", SC), "caption": "", "pos": "below"}}
    for t, h in zip(G["the"], (H_LT1, H_LT2, H_LT3))],
    "teacher_note": "Khoảng 8 phút: tiếp tuyến vuông góc với bán kính tại tiếp điểm; tính chất hai tiếp tuyến cắt nhau "
                    "và $MO\\perp AB$; cách chứng minh hệ thức tích: viết thành tỉ lệ thức, tìm góc vuông (tiếp tuyến, góc chắn "
                    "nửa đường tròn), chọn hai tam giác chứa các cạnh. Nhắc: không dùng hệ thức lượng trực tiếp."}

# ---------------- Luyện tập 1 — Nhận biết ----------------
HINH_B4 = {"type": "figure", "tikz": H_B4, "caption": "Hình 1", "width": "0.34", "pos": "below"}  # đứng bên thì 4 phương án bị bóp hẹp
p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 11 — chứng minh $\\triangle OIA\\backsim\\triangle OAM$ và "
                             "$OH\\cdot OK=R^2$ bằng hai cặp tam giác vuông đồng dạng."},
    H("Nhận biết"),
] + [bai(f"Bài {i}.", 1, "onclass", f"NB{i}", NB[f"Bài {i}."], **({"figure": HINH_B4} if i == 4 else {}))
     for i in range(1, 9)]
# Bài 4: 4 cột thì phương án "△KHT ∽ △KOT" xuống dòng ⇒ đệm \phantom để mcq_cols chọn 2 cột (không đụng renderer)
p1[5]["options"] = [o + "\\phantom{wwwwww}" for o in p1[5]["options"]]
assert p1[5]["label"] == "Bài 4."

# ---------------- Luyện tập 2 — Thông hiểu, vận dụng ----------------
p2 = [
    H("Thông hiểu"),
    vidu(VD1_DE, H_VD1, 2, "3.6cm", VD["Ví dụ 1"]),
    bai("Bài 9.", 2, "onclass", "TH1", BAI["Bài 9."], draw=True),
    bai("Bài 10.", 2, "onclass", "TH2", BAI["Bài 10."], draw=True),
    H("Vận dụng"),
    vidu(VD2_DE, H_VD2, 3, "4.0cm", VD["Ví dụ 2"]),
    bai("Bài 11.", 3, "onclass", "VD1", BAI["Bài 11."], draw=True),
]

# ---------------- Tổng kết + BTVN ----------------
mm = G["mindmap"]
refl = {"kind": "reflection", "number": 5, "title": "Tổng kết", "blocks": [
    {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": mm["root"], "branches": mm["branches"]},
    {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
    bai("Bài 12.", 1, "btvn", "NB9", NB["Bài 12."]),
    bai("Bài 13.", 3, "btvn", "VD2", BAI["Bài 13."], draw=True),
    bai("Bài 14.", 3, "btvn", "VD3", BAI["Bài 14."], draw=True),
], "solution": "", "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--14) in thành phiếu riêng, khoảng 40 phút; "
                                   "Bài 13, 14 HS tự vẽ hình vào vở."}

st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1,
       "teacher_note": "Khoảng 20 phút: HS làm nhanh Bài 1--8 (trắc nghiệm, Đúng/Sai), GV chốt từng kiến thức: tiếp tuyến, "
                       "hai tiếp tuyến cắt nhau, đọc hệ thức tích từ cặp tam giác đồng dạng và ngược lại."}
st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "blocks": p2,
       "teacher_note": "Khoảng 35 phút: Ví dụ 1 mẫu cho Bài 9--10 (HS tự vẽ, tự làm, không gợi ý); "
                       "Ví dụ 2 mẫu bắc cầu qua một hệ thức chung, rồi HS tự giải Bài 11 như đi thi."}

seed = {
    "slug": OUT.stem,
    "title": "Hệ thức tích có tiếp tuyến",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 6",
    "grade_label": "Lớp 9 • Hình học", "class_tier": "C", "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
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
                n = re.search(r"Ví dụ \d+", b["text"]).group(0)
                print("   ", n, "ô:", b["text"].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
