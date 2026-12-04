#!/usr/bin/env python3
"""Dựng phiếu 4 chương IX 9C (Chứng minh hai góc bằng nhau, tia phân giác) theo luật 30/11 (01/12/2026).

Khung: thuyết minh chương IX (scripts/tm_ch9_9c_luat_30_11.py, phiếu "4", 16 dòng).
- NB: câu tự soạn storage/gemini/ch9-9c-0112/nb-cau.json (phiếu 4) → trắc nghiệm / Đúng-Sai; BTVN thêm SGK 9.19.
- TH: Ví dụ 1 (Mỹ Đình 2) mẫu cho Bài 9 (khảo sát Hoàn Kiếm), Bài 10 (Cầu Diễn); BTVN Bài 15 (Cầu Giấy).
- VD: Ví dụ 2 (Nguyễn Trường Tộ) mẫu bắc cầu cho Bài 11 (đích, Quốc Oai lần 1); BTVN Bài 16 (Lê Hồng Phong).
Đề chép từ tab phân dạng (inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09.json), ý thấp đưa vào "Biết …".
Chữ (trắc nghiệm, lời giải, ví dụ điền khuyết, thẻ lý thuyết) do Gemini viết: việc dung-0112-p4-ch9-9c
(scripts/gemini/viec_0112_p4_ch9_9c.py). Hình TikZ tính toạ độ ở đây. Số đo kiểm: storage/preview/ch9-p4-0112/kiem_so.py.

    .venv/bin/python scripts/dung_phieu_4_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_4_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
           "phieu-4-chung-minh-hai-goc-bang-nhau-tia-phan-giac.json")
CU_G = Path("storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/"
            "phieu-g-chung-minh-hai-goc-bang-nhau-bang-goc-noi-tiep.json")
GEM_P = Path("storage/gemini/xong/dung-0112-p4-ch9-9c.json")
SUA_P = Path("storage/gemini/xong/sua-0112-p4-ch9-9c.json")  # lần sửa sau (nếu có)

_g = json.loads(GEM_P.read_text(encoding="utf-8"))
_g = _g.get("ket_qua") or _g.get("json") or _g
GEM = {x["label"]: x for x in _g["sua"]}
KHOI = {x["ten"]: x["text"] for x in _g["khoi"]}
if SUA_P.exists():
    _s = json.loads(SUA_P.read_text(encoding="utf-8"))
    _s = _s.get("ket_qua") or _s.get("json") or _s
    for x in _s["sua"]:
        GEM.setdefault(x["label"], {}).update({k: v for k, v in x.items() if v not in ("", [])})
    for x in _s.get("khoi", []):
        KHOI[x["ten"]] = x["text"]

# Soát đầu ra Gemini (Claude, 01/12): bỏ dòng "⇒" lặp lại câu "Vậy", tách dòng có hai kết luận.
SOAT = {
    "Ví dụ 1": [("Vậy $[[fill:\\widehat{EAD}]] = [[fill:\\widehat{EBD}]]$.",
                 "Vậy $\\widehat{EAD} = [[fill:\\widehat{EBD}]]$ ([[fill:hai góc nội tiếp cùng chắn một cung]]).")],
    "Ví dụ 2": [("Hai góc nằm ở [[fill:hai đường tròn]] khác nhau nên chọn góc trung gian là $[[fill:\\widehat{ACD}]]$.[[br]]", ""),
                ("tia $CM$ trùng tia $[[fill:CA]]$, $\\Rightarrow \\widehat{MCD}",
                 "tia $CM$ trùng tia $[[fill:CA]]$[[br]]$\\Rightarrow \\widehat{MCD}")],
    "Bài 9.": [("[[br]]$\\Rightarrow \\widehat{FCB} = \\widehat{FDB}$ (hai góc nội tiếp cùng chắn cung $FB$).[[br]]Vậy $\\widehat{FCB} = \\widehat{FDB}$.",
                "[[br]]Vậy $\\widehat{FCB} = \\widehat{FDB}$ (hai góc nội tiếp cùng chắn cung $FB$).")],
    "Bài 15.": [("[[br]]$\\Rightarrow \\widehat{DNT} = \\widehat{DAT}$ (hai góc nội tiếp cùng chắn một cung).[[br]]Vậy $\\widehat{DNT} = \\widehat{DAT}$.",
                 "[[br]]Vậy $\\widehat{DNT} = \\widehat{DAT}$ (hai góc nội tiếp cùng chắn một cung)."),
                ("[[br]]$\\widehat{DNT}$ và $\\widehat{DAT}$ là hai góc nội tiếp cùng chắn cung $DT$.",
                 "[[br]]$\\widehat{DNT}$ và $\\widehat{DAT}$ có đỉnh $N$, $A$ thuộc đường tròn nên là hai góc nội tiếp cùng chắn cung $DT$.")],
}
for _lab, _ds in SOAT.items():
    for _a, _b in _ds:
        assert _a in GEM[_lab]["solution"], (_lab, _a)
        GEM[_lab]["solution"] = GEM[_lab]["solution"].replace(_a, _b)
# Ví dụ 1 là bài TH một bước: bản Gemini giảng định nghĩa góc nội tiếp (dài, trái nhịp đi thi) và làm ví dụ gãy trang.
GEM["Ví dụ 1"]["solution"] = (
    "Xét đường tròn đường kính $[[fill:AB]]$ đi qua bốn điểm $A$, $B$, $D$, $E$ ([[fill:giả thiết]]).[[br]]"
    "$\\widehat{EAD}$ và $\\widehat{EBD}$ là hai [[fill:góc nội tiếp]] cùng chắn cung $[[fill:ED]]$.[[br]]"
    "Vậy $\\widehat{EAD} = [[fill:\\widehat{EBD}]]$ ([[fill:hai góc nội tiếp cùng chắn một cung]]).")

cu = json.loads(CU_G.read_text(encoding="utf-8"))
FIG_CU = {b["title"]: b["figure"] for s in cu["stages"] for b in s["blocks"] if b.get("figure") and b.get("title")}


# ---------------- hình học toạ độ ----------------
def foot(P, A, B):
    t = ((P[0] - A[0]) * (B[0] - A[0]) + (P[1] - A[1]) * (B[1] - A[1])) / ((B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2)
    return (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]))


def onc(deg, R, c=(0, 0)):
    return (c[0] + R * math.cos(math.radians(deg)), c[1] + R * math.sin(math.radians(deg)))


def line_circle(P, d, R):
    """Giao đường thẳng P + t·d với đường tròn tâm gốc bán kính R: trả về (gần P, xa P)."""
    a = d[0] ** 2 + d[1] ** 2
    b = 2 * (P[0] * d[0] + P[1] * d[1])
    c = P[0] ** 2 + P[1] ** 2 - R * R
    s = math.sqrt(b * b - 4 * a * c)
    t1, t2 = sorted(((-b - s) / (2 * a), (-b + s) / (2 * a)))
    return (P[0] + t1 * d[0], P[1] + t1 * d[1]), (P[0] + t2 * d[0], P[1] + t2 * d[1])


def f(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def vuong(V, P, Q, s=0.16):
    """Ô ký hiệu góc vuông tại V (tia VP, VQ)."""
    def u(X):
        L = math.hypot(X[0] - V[0], X[1] - V[1])
        return ((X[0] - V[0]) / L * s, (X[1] - V[1]) / L * s)
    a, b = u(P), u(Q)
    return (f"\\draw[ink, line width=0.6pt] {f((V[0]+a[0], V[1]+a[1]))} -- {f((V[0]+a[0]+b[0], V[1]+a[1]+b[1]))}"
            f" -- {f((V[0]+b[0], V[1]+b[1]))};")


def nhan(P, ten, dx, dy):
    return f"\\fill[ink] {f(P)} circle (1.3pt); \\node at {f((P[0]+dx, P[1]+dy))} {{${ten}$}};"


TZ = "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
TZE = "\\end{tikzpicture}"

# KTBC: tam giác nhọn, hai đường cao BE, CF, đường tròn đường kính BC.
A0, B0, C0 = (1.0, 2.6), (0.0, 0.0), (3.4, 0.0)
E0, F0 = foot(B0, A0, C0), foot(C0, A0, B0)
HINH_KTBC = (TZ + f"\\draw[brand, dashed] (1.7,0) circle (1.7);"
             f"\\draw[ink] {f(A0)}--{f(B0)}--{f(C0)}--cycle; \\draw[ink] {f(B0)}--{f(E0)} {f(C0)}--{f(F0)};"
             + vuong(E0, B0, C0) + vuong(F0, C0, B0)
             + nhan(A0, "A", 0, 0.25) + nhan(B0, "B", -0.25, -0.1) + nhan(C0, "C", 0.25, -0.1)
             + nhan(E0, "E", 0.22, 0.1) + nhan(F0, "F", -0.25, 0.08) + TZE)

# Hình 1 (Bài 2): tứ giác ABCD nội tiếp (O), hai đường chéo.
R1 = 1.5
A1, B1, C1, D1 = onc(150, R1), onc(215, R1), onc(320, R1), onc(40, R1)
HINH_1 = (TZ + f"\\draw[ink] (0,0) circle ({R1});"
          f"\\draw[ink] {f(A1)}--{f(B1)}--{f(C1)}--{f(D1)}--cycle; \\draw[ink] {f(A1)}--{f(C1)} {f(B1)}--{f(D1)};"
          + nhan((0, 0), "O", 0.4, -0.02)
          + nhan(A1, "A", -0.22, 0.15) + nhan(B1, "B", -0.25, -0.12) + nhan(C1, "C", 0.22, -0.15) + nhan(D1, "D", 0.22, 0.15)
          + TZE)

# Hình 2 (Ví dụ 1 — Mỹ Đình 2): △ABC vuông tại A, (O) đường kính AC, D trên BC, AE ⊥ OB.
A2, B2, C2, O2 = (0.0, 0.0), (0.0, 3.2), (3.2, 0.0), (1.6, 0.0)
D2, E2 = foot(A2, B2, C2), foot(A2, O2, B2)
HINH_2 = (TZ + "\\draw[ink] (1.6,0) circle (1.6); \\draw[brand, dashed] (0,1.6) circle (1.6);"
          f"\\draw[ink] {f(A2)}--{f(B2)}--{f(C2)}--cycle; \\draw[ink] {f(O2)}--{f(B2)} {f(A2)}--{f(E2)} {f(A2)}--{f(D2)};"
          + vuong(A2, B2, C2) + vuong(E2, A2, B2) + vuong(D2, A2, B2)
          + nhan(A2, "A", -0.25, -0.12) + nhan(B2, "B", 0.0, 0.27) + nhan(C2, "C", 0.25, -0.1)
          + nhan(O2, "O", 0.05, -0.25) + nhan(D2, "D", 0.22, 0.22) + nhan(E2, "E", 0.28, -0.12) + TZE)

# Hình 3 (Ví dụ 2 — Nguyễn Trường Tộ): △ABC vuông tại A, M trên AC, đường tròn đường kính MC cắt BC tại E, BM tại D.
A3, B3, C3, M3 = (0.0, 0.0), (3.4, 0.0), (0.0, 2.4), (0.0, 0.7)
D3, E3 = foot(C3, B3, M3), foot(M3, B3, C3)
HINH_3 = (TZ + "\\draw[ink] (0,1.55) circle (0.85); \\draw[brand, dashed] (1.7,1.2) circle (2.081);"
          f"\\draw[ink] {f(A3)}--{f(B3)}--{f(C3)}--cycle; \\draw[ink] {f(B3)}--{f(D3)} {f(C3)}--{f(D3)};"
          f"\\draw[ink] {f(M3)}--{f(E3)}--{f(D3)};"
          + vuong(A3, B3, C3) + vuong(D3, C3, B3)
          + nhan(A3, "A", -0.2, -0.2) + nhan(B3, "B", 0.25, -0.1) + nhan(C3, "C", 0.0, 0.27)
          + nhan(M3, "M", 0.22, -0.25) + nhan(D3, "D", -0.32, -0.12) + nhan(E3, "E", 0.2, 0.15) + TZE)

# Hình 4 (Bài 12 — SGK 9.19): I ngoài (O), hai cát tuyến IAB, ICD.
R4, I4 = 1.3, (-3.0, 0.0)
A4, B4 = line_circle(I4, (1.0, 0.33), R4)
C4, D4 = line_circle(I4, (1.0, -0.30), R4)
HINH_4 = (TZ + f"\\draw[ink] (0,0) circle ({R4});"
          f"\\draw[ink] {f(I4)}--{f(B4)} {f(I4)}--{f(D4)} {f(C4)}--{f(B4)} {f(A4)}--{f(D4)} {f(B4)}--{f(D4)};"
          + nhan((0, 0), "O", 0.0, 0.25) + nhan(I4, "I", -0.25, 0.0)
          + nhan(A4, "A", -0.12, 0.25) + nhan(B4, "B", 0.2, 0.2) + nhan(C4, "C", -0.12, -0.27) + nhan(D4, "D", 0.2, -0.2)
          + TZE)

# Thẻ phân giác: góc yOz và tia phân giác Ox.
HINH_PG = (TZ + "\\coordinate (O) at (0,0);"
           "\\draw[ink] (O)--(30:2.6) node[right] {$y$}; \\draw[ink] (O)--(-30:2.6) node[right] {$z$};"
           "\\draw[brand] (O)--(0:2.8) node[right] {$x$};"
           "\\draw[brand] (12:0.8) arc (12:18:0.8); \\draw[brand] (0.75,0) arc (0:30:0.75);"
           "\\draw[brand] (0.75,0) arc (0:-30:0.75); \\draw[brand] (-12:0.8) arc (-12:-18:0.8);"
           "\\fill[ink] (O) circle (1.3pt); \\node[left] at (O) {$O$};" + TZE)


# ---------------- khối ----------------
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731
LG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.58\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.39\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.95\\linewidth,max totalheight=%s}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")


def vidu(so, de, tikz, hinh_so, cao="4.3cm"):
    return {"type": "noted", "variant": "example",
            "text": VD_MO + f"\\textbf{{Ví dụ {so}.}} " + de + VD_HINH % (cao, tikz, hinh_so) + LG + "[[br]]"
            + GEM[f"Ví dụ {so}"]["solution"]}


def bai(n, level, tier, dang, statement, solution, **kw):
    b = {"type": "problem", "label": f"Bài {n}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": statement, "solution": solution}
    b.update(kw)
    return b


THEM_HINH = {}


def nb(n, tier, dang, fig=None, nguon=""):
    g = GEM[f"Bài {n}."]
    st = g["statement"]
    if n in THEM_HINH:
        assert THEM_HINH[n][0] in st, n
        st = st.replace(*THEM_HINH[n])
    if nguon and "[[nguon" not in st:
        st += " " + NGUON(nguon)
    b = bai(n, 1, tier, dang, st, g["solution"], options=g["options"], answer=g["answer"])
    if fig:
        b["figure"] = fig
    return b


def tl(n, level, tier, dang, statement):
    return bai(n, level, tier, dang, statement, GEM[f"Bài {n}."]["solution"], draw=True)


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


# ---------------- Khám phá ----------------
review = {"kind": "review", "number": 1, "title": "Khám phá", "solution": "",
          "teacher_note": KHOI["ktbc_gv"],
          "blocks": [
              {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": KHOI["ktbc"], "tikz": HINH_KTBC},
              {"type": "noted", "variant": "note", "text":
                  "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
                  "$\\bullet$\\; Hai góc đối đỉnh thì bằng nhau. Hai góc cùng phụ (hoặc cùng bù) với một góc thì bằng nhau (lớp 7).[[br]]"
                  "$\\bullet$\\; Đường thẳng cắt hai đường thẳng song song thì hai góc so le trong bằng nhau, hai góc đồng vị bằng nhau (lớp 7).[[br]]"
                  "$\\bullet$\\; Tam giác cân có hai góc ở đáy bằng nhau (lớp 7).[[br]]"
                  "$\\bullet$\\; Tứ giác nội tiếp có tổng hai góc đối bằng $180^\\circ$. Hai đỉnh góc vuông cùng nhìn một đoạn thẳng "
                  "thì thuộc đường tròn có đường kính là đoạn thẳng đó (Bài 28, Bài 29)."},
          ]}

# ---------------- Kiến thức cần nhớ ----------------
fig_gnt = dict(FIG_CU["1. GÓC NỘI TIẾP"], type="tikz", pos="right")
fig_vuong = dict(FIG_CU["2. ĐỈNH GÓC VUÔNG VÀ ĐƯỜNG TRÒN ĐƯỜNG KÍNH"], type="tikz", pos="right")
concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ",
           "teacher_note": "Khoảng 8 phút: chốt hệ quả hai góc nội tiếp cùng chắn một cung, ba cách tìm đường tròn chứa hai góc, "
                           "cách bắc cầu qua góc thứ ba và hai điều kiện của tia phân giác.",
           "blocks": [
               {"type": "noted", "variant": "theory", "title": "1. Hai góc nội tiếp cùng chắn một cung",
                "text": "\\nhanly{Hệ quả.} Trong một đường tròn, các góc nội tiếp cùng chắn một cung (hoặc chắn các cung bằng nhau) "
                        "thì bằng nhau.[[br]]Trên hình: $\\widehat{PMQ}$ và $\\widehat{PNQ}$ là hai góc nội tiếp của $(O)$ cùng chắn cung $PQ$ "
                        "nên $\\widehat{PMQ} = \\widehat{PNQ}$.[[br]]\\textit{(SGK Toán 9 tập hai, Bài 27, tr.69)}",
                "figure": fig_gnt},
               {"type": "noted", "variant": "theory", "title": "2. Chứng minh hai góc bằng nhau bằng góc nội tiếp",
                "text": KHOI["lt_phuong_phap"], "figure": fig_vuong},
               {"type": "noted", "variant": "theory", "title": "3. Chứng minh tia phân giác",
                "text": KHOI["lt_phan_giac"],
                "figure": {"type": "tikz", "tikz": HINH_PG, "caption": "", "pos": "right"}},
               {"type": "noted", "variant": "trap", "text": KHOI["bay"]},
           ]}

# ---------------- Luyện tập 1 — Nhận biết ----------------
HINH = lambda t, so, w="0.30": {"tikz": t, "caption": f"Hình {so}", "width": w, "pos": "ben"}  # noqa: E731
p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 11 — chứng minh $BD$ là tia phân giác của $\\widehat{CBK}$ "
                             "bằng cách bắc cầu qua hai góc nội tiếp cùng chắn một cung."},
    H("Nhận biết"),
    nb(1, "onclass", "NB1"),
    nb(2, "onclass", "NB2", HINH(HINH_1, 1)),
    bai(3, 1, "onclass", "NB3", "[NB] Xét tính Đúng/Sai của khẳng định sau:",
        "Hai góc cùng phụ với một góc thứ ba thì cùng bằng $90^\\circ$ trừ góc đó.[[br]]Vậy khẳng định \\textbf{Đúng}.",
        dung_sai=["Nếu hai góc cùng phụ với một góc thứ ba thì hai góc đó bằng nhau."], answer="Đúng"),
    nb(4, "onclass", "NB4"),
    nb(5, "onclass", "NB5"),
    nb(6, "onclass", "NB6"),
    nb(7, "onclass", "NB7"),
    nb(8, "onclass", "NB8"),
]

# ---------------- Luyện tập 2 — Thông hiểu, vận dụng ----------------
VD1_DE = ("Cho $\\triangle ABC$ vuông tại $A$. Đường tròn tâm $O$ đường kính $AC$ cắt cạnh $BC$ "
          "tại $D$ ($D$ khác $C$). Kẻ $AE$ vuông góc với $OB$ tại $E$ (Hình 2). Biết bốn điểm $A$, $B$, $D$, $E$ cùng thuộc đường tròn "
          "đường kính $AB$. Chứng minh $\\widehat{EAD} = \\widehat{EBD}$. " + NGUON("Giữa kì II THCS Mỹ Đình 2, 2025--2026, Bài 4.2b"))
VD2_DE = ("Cho tam giác $ABC$ vuông tại $A$ ($AB > AC$). Trên cạnh $AC$ lấy điểm $M$ (khác $A$ và $C$). Đường tròn đường kính $MC$ "
          "cắt $BC$ tại $E$ và cắt đường thẳng $BM$ tại $D$ ($E$ khác $C$, $D$ khác $M$) (Hình 3). Biết tứ giác $ABCD$ nội tiếp. "
          "Chứng minh $\\widehat{ABD} = \\widehat{MED}$. " + NGUON("Giữa kì II THCS Nguyễn Trường Tộ, 2025--2026, Bài 4.2"))
p2 = [
    H("Thông hiểu"),
    vidu(1, VD1_DE, HINH_2, 2, "4.0cm"),
    tl(9, 2, "onclass", "TH1",
       "[TH] Cho đường tròn tâm $O$, đường kính $AB$. Lấy điểm $C$ thuộc đường tròn $(O)$ sao cho $CA < CB$ và điểm $D$ thuộc đoạn $OA$ "
       "($D$ khác $O$, $A$). Đường thẳng qua $C$ vuông góc với $CD$ cắt tiếp tuyến của $(O)$ tại $B$ ở $F$. Biết bốn điểm $B$, $C$, "
       "$D$, $F$ cùng thuộc đường tròn đường kính $DF$. Chứng minh $\\widehat{FCB} = \\widehat{FDB}$. "
       + NGUON("Khảo sát Quận Hoàn Kiếm, 03/4/2025, Bài 1b")),
    tl(10, 2, "onclass", "TH2",
       "[TH] Cho đường tròn $(O)$ có hai đường kính $AB$ và $CD$ vuông góc với nhau tại $O$. Trên tia đối của tia $CA$ lấy điểm $M$ "
       "($M$ khác $C$). Kẻ $CH$ vuông góc với $BM$ tại $H$. Biết tứ giác $BOCH$ nội tiếp. Chứng minh $HO$ là tia phân giác của "
       "$\\widehat{BHC}$. " + NGUON("Cuối kì II THCS Cầu Diễn, 2025--2026, Bài IV.2b")),
    H("Vận dụng"),
    vidu(2, VD2_DE, HINH_3, 3, "3.8cm"),
    tl(11, 3, "onclass", "VD1",
       "[VD] Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ đường kính $AD$ (điểm $B$ thuộc cung nhỏ $AC$). Gọi $H$ là giao điểm của "
       "$AC$ và $BD$. Kẻ $HK$ vuông góc với $AD$ tại $K$. Biết tứ giác $ABHK$ nội tiếp. Chứng minh $BD$ là tia phân giác của "
       "$\\widehat{CBK}$. " + NGUON("Thi thử vào 10 lần 1 Phòng GD\\&ĐT Quốc Oai, 2024--2025, Câu 4b")),
]

# ---------------- Tổng kết + BTVN ----------------
mm = []
for dong in KHOI["mindmap"].strip().split("\n"):
    ph = [x.strip() for x in dong.split("|") if x.strip()]
    if len(ph) >= 2:
        mm.append({"label": ph[0], "children": [{"label": c} for c in ph[1:]]})
btvn = [
    nb(12, "btvn", "NB9", HINH(HINH_4, 4, "0.34"), "SGK Toán 9 tập hai, Bài 29, Bài tập 9.19"),
    nb(13, "btvn", "NB10"),
    nb(14, "btvn", "NB11"),
    tl(15, 2, "btvn", "TH3",
       "[TH] Cho tam giác nhọn $ABC$ ($AB < AC$) có đường cao $AD$. Gọi $N$, $T$ lần lượt là chân đường vuông góc kẻ từ $D$ đến $AB$, "
       "$AC$. Biết bốn điểm $A$, $N$, $D$, $T$ cùng thuộc một đường tròn. Chứng minh $\\widehat{DNT} = \\widehat{DAT}$. "
       + NGUON("Học kì II Phòng GD\\&ĐT Cầu Giấy, 2024--2025, Câu IV.2b")),
    tl(16, 3, "btvn", "VD2",
       "[VD] Cho tam giác $ABC$ nhọn, nội tiếp đường tròn $(O)$ và có đường cao $AD$. Tiếp tuyến tại điểm $A$ của đường tròn $(O)$ cắt "
       "đường thẳng $BC$ tại điểm $E$. Gọi $M$ là chân đường vuông góc hạ từ điểm $O$ đến đường thẳng $BC$. Kẻ đường cao $AH$ của "
       "tam giác $OAE$. Biết tứ giác $AOME$ nội tiếp. Chứng minh $\\widehat{OAM} = \\widehat{HAD}$. "
       + NGUON("Cuối kì II THCS Lê Hồng Phong (Hà Đông), 2025--2026, Bài V.2b")),
]
refl = {"kind": "reflection", "number": 5, "title": "Tổng kết",
        "solution": "Đáp án sơ đồ tư duy: " + KHOI["mindmap_dap_an"],
        "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--16) in thành phiếu riêng, khoảng 40 phút; "
                        "Bài 15, 16 HS tự vẽ hình vào vở.",
        "blocks": [{"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học",
                    "root": "Chứng minh hai góc bằng nhau, tia phân giác", "branches": mm},
                   {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}] + btvn}

st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1,
       "teacher_note": "Khoảng 16 phút: HS làm nhanh Bài 1--8 (trắc nghiệm, Đúng/Sai), GV chốt từng kiến thức sẽ dùng ở Bài 9--11: "
                       "hai góc nội tiếp cùng chắn một cung, góc cùng phụ, so le trong, đối đỉnh, tia phân giác."}
st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "blocks": p2,
       "teacher_note": "Ví dụ 1 mẫu cho Bài 9--10 (HS tự vẽ hình, tự làm, không gợi ý); Ví dụ 2 mẫu bắc cầu qua góc thứ ba, "
                       "rồi HS tự giải Bài 11 như đi thi."}

seed = {
    "slug": OUT.stem,
    "title": "Chứng minh hai góc bằng nhau, tia phân giác",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 4",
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
                print("   ", re.search(r"Ví dụ \d+", b["text"]).group(0), "ô:", b["text"].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
