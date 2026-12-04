#!/usr/bin/env python3
"""Dựng phiếu 5 chương IX 9C (Chứng minh hệ thức tích bằng tam giác đồng dạng) theo luật 30/11.

Khung: thuyết minh chương IX, phiếu "5" (15 dòng: NB1–NB10, TH1–TH2, VD1–VD3).
- Đề gốc lấy từ tab phân dạng (inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09.json), chỉ giữ ý TM chọn.
- Đáp án, cặp tam giác, căn cứ từng góc: Claude chốt, kiểm tọa độ ở storage/preview/ch9-p5-0112/kiem_so.py.
- Chữ (phương án nhiễu, lời giải, ô điền ví dụ, sơ đồ tư duy, lời dặn GV): Gemini việc dung-0112-p5-ch9-9c
  (scripts/gemini/viec_0112_p5_ch9_9c.py), script này đọc lại storage/gemini/xong/dung-0112-p5-ch9-9c.json.
- Lý thuyết + KTBC tái dùng phiếu H cũ (thùng rác 01/12), TikZ Claude dựng bằng tọa độ tính.

    .venv/bin/python scripts/dung_phieu_5_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_5_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/"
          "phieu-h-chung-minh-he-thuc-tich-bang-tam-giac-dong-dang-dua-vao-goc-noi-tiep.json")
GEM_P = Path("storage/gemini/xong/dung-0112-p5-ch9-9c.json")
OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
           "phieu-5-chung-minh-he-thuc-tich-bang-tam-giac-dong-dang.json")

cu = json.loads(CU.read_text(encoding="utf-8"))
st = {s["kind"]: s for s in cu["stages"]}
_g = json.loads(GEM_P.read_text(encoding="utf-8"))
G = _g.get("ket_qua") or _g.get("json") or _g
GB = {x["label"]: x for x in G["bai"]}
GV = {x["label"]: x["solution"] for x in G["vidu"]}

# Claude soát đầu ra Gemini (01/12): vá trình bày, mỗi chỗ assert khớp đúng một lần.
def _va(s, cap):
    for a, b in cap:
        assert s.count(a) == 1, (a, s.count(a))
        s = s.replace(a, b)
    return s


GV["Ví dụ 2"] = _va(GV["Ví dụ 2"], [
    ("([[fill:cùng chắn cung PD]])", "(cùng chắn cung $[[fill:PD]]$)"),
    ("([[fill:cùng chắn cung PE]])", "(cùng chắn cung $[[fill:PE]]$)"),
    ("([[fill:cùng chắn cung PA]]), mà $[[fill:\\widehat{PCD}]] = \\widehat{PCA}$ nên $\\widehat{PED} = \\widehat{PBA}$ (1).",
     "(cùng chắn cung $[[fill:PA]]$).[[br]]Mà $[[fill:\\widehat{PCD}]] = \\widehat{PCA}$ ($D$ thuộc đoạn $AC$) nên "
     "$\\widehat{PED} = [[fill:\\widehat{PBA}]]$ (1)."),
    ("Xét $\\triangle PDE$ và $[[fill:\\triangle PAB]]$ có:[[br]]Từ (1), (2) $\\Rightarrow",
     "Xét $\\triangle PDE$ và $[[fill:\\triangle PAB]]$ có (1) và (2)[[br]]$\\Rightarrow"),
])
GB["Bài 15."]["solution"] = _va(GB["Bài 15."]["solution"], [
    ("$\\Rightarrow \\widehat{BAD} = 180^\\circ - 2\\widehat{ABC}$, $\\widehat{BED} = 90^\\circ - \\widehat{ABC}$.",
     "$\\Rightarrow \\widehat{BAD} = 180^\\circ - 2\\widehat{ABC}$[[br]]"
     "$\\Rightarrow \\widehat{BED} = \\dfrac{1}{2}\\widehat{BAD} = 90^\\circ - \\widehat{ABC}$." + "\\rule[-1.2ex]{0pt}{3.7ex}"),
])
for _br in G["mindmap"]["branches"]:
    for _ch in _br["children"]:
        if "$a \\cdot d" not in _ch["label"]:
            _ch["label"] = _ch["label"].replace("$[[blank:1.6cm]]$", "[[blank:1.6cm]]")
G["mindmap"]["dap_an"] = G["mindmap"]["dap_an"].replace("\\dfrac{a}{b}=\\dfrac{c}{d}", "$\\dfrac{a}{b}=\\dfrac{c}{d}$")
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731
RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"


def pt(a, r):
    return (round(r * math.cos(math.radians(a)), 3), round(r * math.sin(math.radians(a)), 3))


def c(name, p):
    return f"\\coordinate ({name}) at ({p[0]},{p[1]});"


# ---------------- TikZ (tọa độ tính, kiểm ở kiem_so.py) ----------------
HINH1 = ("\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
         "\\draw[ink] (0,0) circle (1.25);"
         + c("O", (0, 0)) + c("A", pt(100, 1.25)) + c("B", pt(210, 1.25)) + c("C", pt(330, 1.25)) +
         "\\draw[ink] (B)--(A)--(C);"
         "\\draw[brand, line width=1.6pt] (210:1.25) arc[start angle=210, end angle=330, radius=1.25];"
         "\\foreach \\p in {O,A,B,C}{\\fill[ink] (\\p) circle (1.2pt);}"
         "\\node[right=2pt] at (O) {$O$}; \\node[above=1pt] at (A) {$A$};"
         "\\node[below left=1pt] at (B) {$B$}; \\node[below right=1pt] at (C) {$C$};"
         "\\node[brand, font=\\scriptsize] at (270:1.47) {$120^\\circ$};"
         "\\end{tikzpicture}")

# Ví dụ 1 (Ban Mai): R = 1,5; AB: y = -0,75; M ở 185°.
HINH_VD1 = ("\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
            "\\draw[ink] (0,0) circle (1.5);"
            + c("O", (0, 0)) + c("I", (0, 1.5)) + c("K", (0, -1.5)) + c("N", (0, -0.75))
            + c("A", (-1.299, -0.75)) + c("B", (1.299, -0.75)) + c("M", (-1.494, -0.131))
            + c("C", (-2.062, -0.75)) + c("D", (-0.818, -0.75)) +
            "\\draw[ink] (C)--(B) (I)--(K) (I)--(C) (M)--(K);"
            "\\begin{scope}[brand]\\rightanglemark{N}{I}{B}\\rightanglemark{M}{I}{K}\\end{scope}"
            "\\foreach \\p in {O,I,K,N,A,B,M,C,D}{\\fill[ink] (\\p) circle (1.2pt);}"
            "\\node[right=2pt] at (O) {$O$}; \\node[above=1pt] at (I) {$I$}; \\node[below=1pt] at (K) {$K$};"
            "\\node[below right=1pt] at (N) {$N$}; \\node[below=2pt] at (A) {$A$}; \\node[below right=1pt] at (B) {$B$};"
            "\\node[above left=1pt] at (M) {$M$}; \\node[below=2pt] at (C) {$C$}; \\node[above right=1pt] at (D) {$D$};"
            "\\end{tikzpicture}")

# Ví dụ 2 (Mai Dịch): A 110°, B 215°, C 320°, P 10° (R = 1,5); D, E là chân đường vuông góc.
HINH_VD2 = ("\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
            "\\draw[ink] (0,0) circle (1.5);"
            + c("O", (0, 0)) + c("A", pt(110, 1.5)) + c("B", pt(215, 1.5)) + c("C", pt(320, 1.5))
            + c("P", pt(10, 1.5)) + c("D", (0.682, -0.297)) + c("E", (1.423, -0.976)) +
            "\\draw[ink] (A)--(B)--(C)--cycle; \\draw[ink, dashed] (C)--(E);"
            "\\draw[ink] (P)--(D) (P)--(E) (D)--(E) (P)--(A) (P)--(B); \\draw[ink, dashed] (P)--(C);"
            "\\begin{scope}[brand]\\rightanglemark{D}{P}{C}\\rightanglemark{E}{P}{C}\\end{scope}"
            "\\foreach \\p in {O,A,B,C,P,D,E}{\\fill[ink] (\\p) circle (1.2pt);}"
            "\\node[above=2pt] at (O) {$O$}; \\node[above left=1pt] at (A) {$A$}; \\node[below left=1pt] at (B) {$B$};"
            "\\node[below=2pt] at (C) {$C$}; \\node[right=2pt] at (P) {$P$}; \\node[below left=1pt] at (D) {$D$};"
            "\\node[below right=1pt] at (E) {$E$};"
            "\\end{tikzpicture}")


def _nhan_goc(v, p, q, d):
    """Điểm trên phân giác góc pVq, cách đỉnh d."""
    ux, uy = p[0] - v[0], p[1] - v[1]
    wx, wy = q[0] - v[0], q[1] - v[1]
    lu, lw = math.hypot(ux, uy), math.hypot(wx, wy)
    bx, by = ux / lu + wx / lw, uy / lu + wy / lw
    lb = math.hypot(bx, by)
    return (round(v[0] + d * bx / lb, 3), round(v[1] + d * by / lb, 3))


# Bài 12 (BTVN): A 100°, B 220°, C 280°, D 332° ⇒ ∠BAD = 56°, ∠BCD = 124°.
_A, _B, _C, _D = pt(100, 1.25), pt(220, 1.25), pt(280, 1.25), pt(332, 1.25)
HINH4 = ("\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
         "\\draw[ink] (0,0) circle (1.25);"
         + c("A", _A) + c("B", _B) + c("C", _C) + c("D", _D) +
         "\\draw[ink] (A)--(B)--(C)--(D)--cycle;"
         "\\foreach \\p in {A,B,C,D}{\\fill[ink] (\\p) circle (1.2pt);}"
         "\\node[above=1pt] at (A) {$A$}; \\node[below left=1pt] at (B) {$B$};"
         "\\node[below=1pt] at (C) {$C$}; \\node[right=1pt] at (D) {$D$};"
         f"\\node[brand, font=\\scriptsize] at {_nhan_goc(_A, _B, _D, 0.78)} {{$56^\\circ$}};"
         f"\\node[brand, font=\\scriptsize] at {_nhan_goc(_C, _B, _D, 0.3)} {{$\\alpha$}};"
         "\\end{tikzpicture}")

VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.58\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.39\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.95\\linewidth,max totalheight=%s}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"


def vidu(so, de, nguon, tikz, hinh, cao="4.6cm"):
    return {"type": "noted", "variant": "example",
            "text": VD_MO + f"\\textbf{{Ví dụ {so}.}} " + de + " " + NGUON(nguon) + VD_HINH % (cao, tikz, hinh)
            + MLG + "[[br]]" + GV[f"Ví dụ {so}"]}


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


def bai(n, level, tier, dang, nguon=None, figure=None, **kw):
    g = GB[f"Bài {n}."]
    stm = g["statement"].strip()
    if nguon:
        stm += " " + NGUON(nguon)
    b = {"type": "problem", "label": f"Bài {n}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": stm, "solution": g["solution"]}
    if g.get("options"):
        b["options"], b["answer"] = g["options"], g["answer"]
    if g.get("dung_sai"):
        b["dung_sai"], b["answer"] = g["dung_sai"], g["answer"]
    if figure:
        b["figure"] = figure
    b.update(kw)
    return b


def hinh(t, so, w="0.30"):
    return {"type": "figure", "tikz": t, "caption": f"Hình {so}", "width": w, "pos": "ben"}


# ---------------- Khám phá (KTBC) ----------------
KTBC_TIKZ = next(b for b in st["review"]["blocks"] if b.get("variant") == "note")["figure"]["tikz"]
review = {"kind": "review", "number": 1, "title": "Khám phá", "solution": "",
          "teacher_note": ("3--5 phút hỏi đáp miệng: $\\widehat{CAB}$ và $\\widehat{CDB}$ cùng chắn cung $CB$ nên bằng nhau; "
                           "$\\widehat{AXC}$ và $\\widehat{DXB}$ đối đỉnh; hai tam giác có hai cặp góc bằng nhau nên "
                           "$\\triangle AXC \\backsim \\triangle DXB$ (g.g). Câu 3 dẫn vào buổi học: từ đồng dạng viết tỉ số rồi nhân chéo."),
          "blocks": [{"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                      "text": ("Hai dây $AB$, $CD$ của đường tròn $(O)$ cắt nhau tại $X$ (xem hình bên). Trả lời nhanh:[[br]]"
                               "1) Hai góc nội tiếp $\\widehat{CAB}$ và $\\widehat{CDB}$ cùng chắn cung nào? Chúng có bằng nhau không?[[br]]"
                               "2) Hai góc $\\widehat{AXC}$ và $\\widehat{DXB}$ là hai góc gì?[[br]]"
                               "3) Hai tam giác $AXC$ và $DXB$ có đồng dạng không? Vì sao?"),
                      "tikz": KTBC_TIKZ},
                     {"type": "noted", "variant": "note",
                      "text": ("\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
                               "$\\bullet$\\; Hai góc đối đỉnh thì bằng nhau, hai góc kề bù có tổng bằng $180^\\circ$ (lớp 7).[[br]]"
                               "$\\bullet$\\; Trong một tam giác vuông, hai góc nhọn phụ nhau: tổng bằng $90^\\circ$ (lớp 7).[[br]]"
                               "$\\bullet$\\; Tỉ lệ thức: $\\dfrac{a}{b} = \\dfrac{c}{d}$ thì $a \\cdot d = b \\cdot c$ (lớp 7).\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                               "$\\bullet$\\; Tiếp tuyến của đường tròn vuông góc với bán kính đi qua tiếp điểm (Chương V).[[br]]"
                               "$\\bullet$\\; Đường cao của tam giác vuông góc với cạnh đối diện; hai tam giác vuông có chung một góc nhọn thì đồng dạng (lớp 8).")}]}

# ---------------- Kiến thức cần nhớ ----------------
concept = json.loads(json.dumps(st["concept"]))
for b in concept["blocks"]:
    if b.get("title") == "1. GÓC NỘI TIẾP":
        b["text"] = b["text"].replace(
            "[[br]](SGK Toán 9 tập hai, tr.68--69)",
            "[[br]]\\nhanly{Tứ giác nội tiếp.} Trong một tứ giác nội tiếp, tổng số đo hai góc đối nhau bằng $180^\\circ$."
            "[[br]](SGK Toán 9 tập hai, tr.68--69 và tr.81)")
        assert "tr.81" in b["text"]
# Căn trang 01/12: thẻ đồng dạng (thấp) lên trước để lấp trang 1, đánh số lại tiêu đề thẻ.
_bl = concept["blocks"]
_i1 = next(i for i, x in enumerate(_bl) if x.get("title") == "1. GÓC NỘI TIẾP")
_i2 = next(i for i, x in enumerate(_bl) if x.get("title") == "2. HAI TAM GIÁC ĐỒNG DẠNG")
_bl[_i1], _bl[_i2] = _bl[_i2], _bl[_i1]
_bl[_i1]["title"], _bl[_i2]["title"] = "1. HAI TAM GIÁC ĐỒNG DẠNG", "2. GÓC NỘI TIẾP"
concept["teacher_note"] = ("Khoảng 10 phút: nhắc góc nội tiếp (cùng chắn một cung, chắn nửa đường tròn), tổng hai góc đối của tứ giác "
                           "nội tiếp; trường hợp đồng dạng góc -- góc và tam giác vuông; ba bước chứng minh hệ thức tích (Bước 1 làm ở nháp).")

# ---------------- Luyện tập 1 — Nhận biết ----------------
p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 11 — chứng minh $AB \\cdot AC = AK \\cdot AD$ với $AK$ là đường kính, "
                             "$AD$ là đường cao, bằng hai tam giác đồng dạng."},
    H("Nhận biết"),
    bai(1, 1, "onclass", "NB1", "SGK Toán 9 tập hai, Bài 27, Câu hỏi tr.70", figure=hinh(HINH1, 1)),
    bai(2, 1, "onclass", "NB2"),
    bai(3, 1, "onclass", "NB3"),
    bai(4, 1, "onclass", "NB4"),
    bai(5, 1, "onclass", "NB5"),
    bai(6, 1, "onclass", "NB6"),
    bai(7, 1, "onclass", "NB7"),
    bai(8, 1, "onclass", "NB8"),
]

# ---------------- Luyện tập 2 — Thông hiểu, vận dụng ----------------
VD1_DE = ("Cho đường tròn $(O)$ có dây cung $AB$ cố định ($AB$ không phải là đường kính). Kẻ đường kính $IK$ vuông góc với $AB$ "
          "tại $N$ sao cho điểm $I$ thuộc cung lớn $AB$. Lấy điểm $M$ bất kì trên cung lớn $AB$, kẻ $MK$ cắt $AB$ tại $D$. "
          "Hai đường thẳng $IM$ và $AB$ cắt nhau tại $C$ (Hình 2). Chứng minh $IM \\cdot IC = IN \\cdot IK$.")
VD2_DE = ("Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$. Lấy điểm $P$ bất kì trên cung nhỏ $AC$ của đường tròn $(O)$. "
          "Gọi $D$ và $E$ theo thứ tự là chân đường vuông góc kẻ từ điểm $P$ đến các đường thẳng $AC$ và $BC$ (Hình 3). "
          "Biết tứ giác $PDEC$ nội tiếp. Chứng minh $PD \\cdot AB = PA \\cdot DE$.")
p2 = [
    H("Thông hiểu"),
    vidu(1, VD1_DE, "Đề giữa kì II Ban Mai School, 2024--2025, Bài 4", HINH_VD1, 2),
    bai(9, 2, "onclass", "TH1", "Kiểm tra cuối học kì I TH\\&THCS Ngôi Sao Hà Nội, 2024--2025, Bài 4.2", draw=True),
    bai(10, 2, "onclass", "TH2", "Thi thử vào 10 lần 2 Phòng GD\\&ĐT Quốc Oai, 2024--2025, Câu 4", draw=True),
    H("Vận dụng"),
    vidu(2, VD2_DE, "Đề giữa kì II THCS Mai Dịch, 2025--2026, Bài 4.2", HINH_VD2, 3),
    bai(11, 3, "onclass", "VD1", "Đề giữa kì II THCS Nguyễn Bỉnh Khiêm (Long Biên), 2024--2025, Bài IV.2", draw=True),
]

# ---------------- Tổng kết + BTVN ----------------
mm = G["mindmap"]
refl = {"kind": "reflection", "number": 5, "title": "Tổng kết",
        "solution": "Đáp án sơ đồ tư duy: " + mm["dap_an"],
        "teacher_note": G["ghi_chu_gv"]["tong_ket"],
        "blocks": [{"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": mm["root"],
                    "branches": mm["branches"]},
                   {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
                   bai(12, 1, "btvn", "NB9", "Tài liệu Mathtech «Tứ giác nội tiếp», Dạng 1, Ví dụ 1", figure=hinh(HINH4, 4)),
                   bai(13, 1, "btvn", "NB10"),
                   bai(14, 3, "btvn", "VD2", "Đề giữa kì II THCS Ngọc Lâm, 2025--2026, mã T901, Bài IV.2", draw=True),
                   bai(15, 3, "btvn", "VD3", "Tài liệu Mathtech «Góc ở tâm. Góc nội tiếp», Dạng 2, Bài 6", draw=True)]}

st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1,
       "teacher_note": G["ghi_chu_gv"]["luyen_tap_1"]}
st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "blocks": p2,
       "teacher_note": G["ghi_chu_gv"]["luyen_tap_2"]}

seed = {
    "slug": OUT.stem,
    "title": "Chứng minh hệ thức tích bằng tam giác đồng dạng",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 5",
    "grade_label": cu["grade_label"], "class_tier": "C", "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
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
                t = b["text"]
                print("   ", re.search(r"Ví dụ \d+", t).group(0), "ô:", t.split(MLG, 1)[1].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
