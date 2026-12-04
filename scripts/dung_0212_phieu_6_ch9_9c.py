#!/usr/bin/env python3
"""Cập nhật PHIẾU 6 ch.IX 9C theo chuẩn 02/12/2026 (khong-cho-trong-vo-ich + gọn lý thuyết + thêm 1 NB):
- Bật don_trang: true.
- Rút gọn Chặng 2 (Kiến thức cần nhớ) theo chuẩn Chủ đề 8 (2 thẻ lý thuyết hình bên phải + 1 thẻ Bẫy điểm)
  để Luyện tập 1 bắt đầu ngay trang 2.
- Chặng 3 (Luyện tập 1): đổi Bài 4 sang pos="ben" (hết trống hai bên hình, bỏ \\phantom); sửa lời giải Bài 3 sạch
  trinh_bay_gate; đổi Bài 8 sang trường hợp đồng dạng c.g.c (Ví dụ 2 cần); thêm Bài 9 (hai góc cùng phụ, Bài 14 cần)
  → 9 NB + 2 TH + 1 VD trên lớp (74′, NB 30%), dời số bài sau thành 10–15.
- Chặng 4 (Luyện tập 2): thu kích thước hình Ví dụ 1, 2 cho khít chiều cao đề; vẽ lại Hình 3 (Ví dụ 2 Nhật Tân)
  thoáng rõ ($A=90^\circ$, $MA$ ngang, $AD$ thẳng đứng); bỏ giả thiết thừa ở Bài 12 (Mai Dịch).

    .venv/bin/python scripts/dung_0212_phieu_6_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_0212_phieu_6_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / (
    "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
    "phieu-6-he-thuc-tich-co-tiep-tuyen.json"
)
GEM_P = REPO / "storage/gemini/xong/dung-0112-p6-ch9-9c.json"
RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"


def f(v):
    return f"{v:.3f}"


def pt(a, r):
    t = math.radians(a)
    return (r * math.cos(t), r * math.sin(t))


def co(ten, p):
    return f"\\coordinate ({ten}) at ({f(p[0])},{f(p[1])});"


def cham(*ten):
    return "\\foreach \\p in {%s}{\\fill[ink] (\\p) circle (1.2pt);}" % ",".join(ten)


def nhan(ds):
    return "".join(f"\\node[{v}] at ({k}) {{${k}$}};" for k, v in ds)


def gv(V, U, W, d=0.12):
    def don(P):
        l = math.dist(P, V)
        return ((P[0] - V[0]) / l * d, (P[1] - V[1]) / l * d)
    u, w = don(U), don(W)
    a = (V[0] + u[0], V[1] + u[1])
    b = (a[0] + w[0], a[1] + w[1])
    c = (V[0] + w[0], V[1] + w[1])
    return f"\\draw[ink, line width=0.6pt] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])}) -- ({f(c[0])},{f(c[1])});"


def vuong(v, p, q):
    return f"\\rightanglemark{{{v}}}{{{p}}}{{{q}}}"


def tikz(body, font="\\small"):
    return f"\\begin{{tikzpicture}}[line width=0.8pt, font={font}]{body}\\end{{tikzpicture}}"


def tiep_diem(R, M):
    d = math.hypot(*M)
    ux, uy = M[0] / d, M[1] / d
    a, h = R * R / d, R * math.sqrt(d * d - R * R) / d
    return (a * ux - h * uy, a * uy + h * ux), (a * ux + h * uy, a * uy - h * ux)


def giao_thu_hai(R, P, Q):
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    a = dx * dx + dy * dy
    b = 2 * (P[0] * dx + P[1] * dy)
    c = P[0] ** 2 + P[1] ** 2 - R * R
    t1 = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return (P[0] + t1 * dx, P[1] + t1 * dy)


# KTBC: OA = 3, MA = 4, tiếp tuyến tại A nằm ngang
H_KTBC = tikz(
    "\\draw[ink] (0,0) circle (1.2);"
    + co("O", (0, 0))
    + co("A", (0, 1.2))
    + co("M", (1.6, 1.2))
    + "\\draw[ink] (-0.9,1.2)--(2.2,1.2); \\draw[ink] (O)--(A); \\draw[ink, dashed] (O)--(M);"
    + vuong("A", "O", "M")
    + cham("O", "A", "M")
    + nhan([("O", "below=2pt"), ("A", "above=2pt"), ("M", "above=2pt")])
    + "\\node[brand, font=\\scriptsize] at (-0.18,0.6) {$3$};"
    + "\\node[brand, font=\\scriptsize] at (0.8,1.38) {$4$};"
)

# Thẻ 1 (pos: right): Hai tiếp tuyến cắt nhau (gồm tiếp tuyến ⊥ bán kính và MO ⊥ AB tại H)
_M2 = (2.4, 0.0)
_A2, _B2 = tiep_diem(0.95, _M2)
H_LT1 = tikz(
    "\\draw[ink] (0,0) circle (0.95);"
    + co("O", (0, 0))
    + co("M", _M2)
    + co("A", _A2)
    + co("B", _B2)
    + co("H", (_A2[0], 0))
    + "\\draw[ink] (M)--(A) (M)--(B) (O)--(M) (A)--(B); \\draw[ink, dashed] (O)--(A) (O)--(B);"
    + vuong("A", "O", "M")
    + vuong("B", "O", "M")
    + vuong("H", "A", "M")
    + cham("O", "M", "A", "B", "H")
    + nhan([("O", "left=2pt"), ("M", "right=2pt"), ("A", "above=2pt"), ("B", "below=2pt"), ("H", "below right=1pt")])
)

# Thẻ 2 (pos: right): Hai tam giác vuông chung góc nhọn P: △PQR ∽ △PRS
_R3 = (0.972, 1.296)
H_LT2 = tikz(
    co("P", (0, 0))
    + co("S", (2.7, 0))
    + co("R", _R3)
    + co("Q", (_R3[0], 0))
    + "\\draw[ink] (P)--(S)--(R)--cycle; \\draw[ink] (R)--(Q);"
    + vuong("Q", "R", "S")
    + vuong("R", "P", "S")
    + cham("P", "Q", "R", "S")
    + nhan([("P", "left=2pt"), ("Q", "below=2pt"), ("R", "above=2pt"), ("S", "right=2pt")])
)

# Bài 4 (Hình 1, pos: ben): KT tiếp tuyến tại T, TH ⊥ KO
_K4 = (-2.3, 0.0)
_T4 = tiep_diem(0.95, _K4)[1]
if _T4[1] < 0:
    _T4 = tiep_diem(0.95, _K4)[0]
H_B4 = tikz(
    "\\draw[ink] (0,0) circle (0.95);"
    + co("O", (0, 0))
    + co("K", _K4)
    + co("T", _T4)
    + co("H", (_T4[0], 0))
    + "\\draw[ink] (K)--(T) (K)--(O) (T)--(H); \\draw[ink, dashed] (O)--(T);"
    + vuong("T", "K", "O")
    + vuong("H", "T", "O")
    + cham("O", "K", "T", "H")
    + nhan([("O", "right=2pt"), ("K", "left=2pt"), ("T", "above=2pt"), ("H", "below=2pt")])
)

# Hình 2 (Ví dụ 1 Nguyễn Bỉnh Khiêm): nửa đường tròn đường kính BC, A ở 112°, gọn chiều cao khớp đề 5 dòng
_R1 = 1.25
_A1 = pt(112, _R1)
_t1 = (-_R1 - _R1) / (_A1[0] - _R1)
_E1 = (-_R1, _t1 * _A1[1])
H_VD1 = tikz(
    co("O", (0, 0))
    + co("B", (-_R1, 0))
    + co("C", (_R1, 0))
    + co("A", _A1)
    + co("E", _E1)
    + f"\\draw[ink] ({f(_R1)},0) arc[start angle=0, end angle=180, radius={f(_R1)}];"
    + f"\\draw[ink] (B)--(C) (C)--(E) (A)--(B); \\draw[ink] (B)--(-{f(_R1)},{f(_E1[1] + 0.30)});"
    + vuong("A", "B", "C")
    + vuong("B", "C", "E")
    + cham("O", "B", "C", "A", "E")
    + nhan([("O", "below=2pt"), ("B", "below left=1pt"), ("C", "below right=1pt"), ("A", "above right=1pt"), ("E", "left=2pt")])
    + f"\\node at (-{f(_R1 - 0.18)},{f(_E1[1] + 0.25)}) {{$x$}};"
)

# Hình 3 (Ví dụ 2 Nhật Tân): A ở 90°, D ở 270°, MA ngang sang trái ⇒ B, C, D tách thoáng rõ nét
_R2 = 1.35
_AV = (0.0, _R2)
_DV = (0.0, -_R2)
_MV = (-2.40, _R2)
_BV_a, _BV_b = tiep_diem(_R2, _MV)
_BV = _BV_a if _BV_a[1] < 0 else _BV_b
_CV = giao_thu_hai(_R2, _MV, _DV)
H_VD2 = tikz(
    f"\\draw[ink] (0,0) circle ({f(_R2)});"
    + co("O", (0, 0))
    + co("M", _MV)
    + co("A", _AV)
    + co("B", _BV)
    + co("D", _DV)
    + co("C", _CV)
    + "\\draw[ink] (M)--(A) (M)--(B) (A)--(D) (M)--(D); \\draw[ink, dashed] (A)--(C) (B)--(C) (B)--(D);"
    + gv(_AV, _MV, _DV, 0.13)
    + gv(_CV, _AV, _DV, 0.12)
    + cham("O", "M", "A", "B", "C", "D")
    + nhan([
        ("O", "right=2pt"),
        ("M", "left=2pt"),
        ("A", "above=2pt"),
        ("D", "below=2pt"),
        ("B", "below left=2pt"),
    ])
    + f"\\node[inner sep=0pt] at ({f(_CV[0] + 0.36)},{f(_CV[1] - 0.02)}) {{$C$}};"
)


def _kiem_hinh():
    d = math.dist
    assert abs(d((0, 0), _T4) - 0.95) < 1e-9
    assert abs((_T4[0] - _K4[0]) * _T4[0] + (_T4[1] - _K4[1]) * _T4[1]) < 1e-9
    assert abs(d(_CV, (0, 0)) - _R2) < 1e-9
    assert abs(d(_BV, (0, 0)) - _R2) < 1e-9
    assert abs(d(_MV, _AV) ** 2 - d(_MV, _CV) * d(_MV, _DV)) < 1e-9
    assert abs(d(_E1, (_R1, 0)) * d(_A1, (_R1, 0)) - 4 * _R1 ** 2) < 1e-9
    v1, v2 = (_R3[0], _R3[1]), (_R3[0] - 2.7, _R3[1])
    assert abs(v1[0] * v2[0] + v1[1] * v2[1]) < 1e-9


_kiem_hinh()

VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{%s\\linewidth}\\vspace{0pt}"
VD_HINH = (
    "\\end{minipage}\\hfill\\begin{minipage}[t]{%s\\linewidth}\\vspace{0pt}\\centering"
    "\\adjustbox{width=0.95\\linewidth,max totalheight=%s}{%s}\\par\\vspace{2pt}"
    "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
    "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 "
)
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731


def vidu(k_de, de, hinh, so, cao, lg):
    k_hinh = f"{0.97 - float(k_de):.2f}"
    return {
        "type": "noted",
        "variant": "example",
        "text": (VD_MO % k_de) + de + (VD_HINH % (k_hinh, cao, hinh, so)) + MLG + "[[br]]" + lg,
    }


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


def bai(label, level, tier, dang, g, **kw):
    b = {
        "type": "problem",
        "label": label,
        "level": level,
        "tier": tier,
        "dang_id": dang,
        "statement": g["statement"],
        "solution": g["solution"],
    }
    if g.get("options"):
        b["options"], b["answer"] = g["options"], g["answer"]
    if g.get("dung_sai"):
        b["dung_sai"], b["answer"] = g["dung_sai"], g["answer"]
    b.update(kw)
    return b


def build_seed():
    raw = json.loads(GEM_P.read_text(encoding="utf-8"))
    G = raw.get("ket_qua") or raw.get("json") or raw
    NB = {x["label"]: x for x in G["nb"]}
    BAI = {x["label"]: x for x in G["bai"]}
    VD = {
        x["label"].rstrip("."): x["solution"]
        .replace(":\\[[br]]", ":[[br]]")
        .replace("$, mà $MA = MB$", "$.[[br]]$MA = MB$")
        for x in G["vidu"]
    }

    # 1. Khám phá: thêm 1 gạch ngắn về c.g.c để nhắc đủ trước Ví dụ 2
    nhac_lai = (
        G["nhac_lai"]
        + "[[br]]$\\bullet$\\; Tam giác đồng dạng (c.g.c): hai cạnh kề tỉ lệ và góc xen giữa bằng nhau (Toán 8)."
    )
    review = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "blocks": [
            {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": G["ktbc"], "tikz": H_KTBC},
            {"type": "noted", "variant": "note", "text": nhac_lai},
        ],
        "solution": "",
        "teacher_note": "3--5 phút: " + G["ktbc_gv"],
    }

    # 2. Kiến thức cần nhớ: gọn theo chuẩn Chủ đề 8 + hình bên phải (để Bài 2 lên trang 2, Luyện tập 2 lên trang 3)
    concept = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Tiếp tuyến và hai tiếp tuyến cắt nhau",
                "text": (
                    "$\\bullet$\\; \\textbf{Tiếp tuyến:} Qua $A \\in (O)$ và $\\perp OA$ (thuận và đảo).[[br]]"
                    "$\\bullet$\\; \\textbf{Hai tiếp tuyến cắt nhau tại $M$:} $MA = MB$; $MO$, $OM$ là phân giác "
                    "$\\widehat{AMB}$, $\\widehat{AOB}$; $MO \\perp AB$ tại trung điểm $H$ \\textit{(SGK T9 T1, Bài 16)}."
                ),
                "figure": {"type": "tikz", "tikz": H_LT1, "caption": ""},
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "DẠNG. Chứng minh hệ thức tích có tiếp tuyến",
                "text": (
                    "$\\bullet$\\; \\textbf{Bước 1 (nháp):} Đổi $a\\cdot d = b\\cdot c$ thành $\\tfrac{a}{b} = \\tfrac{c}{d}$ "
                    "để chọn hai tam giác.[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 2:} Tìm góc $90^\\circ$ (tiếp tuyến, chắn nửa ĐT), góc chung hay cạnh tỉ lệ.[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 3:} Đồng dạng (g.g hoặc c.g.c) $\\Rightarrow$ tỉ số cạnh $\\Rightarrow$ hệ thức tích."
                ),
            },
            {
                "type": "noted",
                "variant": "trap",
                "text": (
                    "- Dùng góc tạo bởi tiếp tuyến và dây cung (SGK KNTT không có).[[br]]"
                    "- Viết sai thứ tự đỉnh khi kết luận hai tam giác đồng dạng.[[br]]"
                    "- Thấy tiếp tuyến hoặc đường kính mà quên nêu góc $90^\\circ$."
                ),
            },
        ],
        "teacher_note": (
            "- Thời lượng: khoảng 8 phút, chốt hai thẻ kiến thức và ba bẫy điểm.[[br]]"
            "- Nhấn mạnh hai tiếp tuyến cắt nhau cho $MO$ là đường trung trực của $AB$ và góc vuông tại tiếp điểm.[[br]]"
            "- Nhắc học sinh KHÔNG dùng hệ thức lượng hoặc góc tạo bởi tiếp tuyến và dây cung trực tiếp."
        ),
    }

    # 3. Luyện tập 1 — Nhận biết (9 câu trên lớp = 30% NB)
    # Bài 3: sửa lời giải để có "trung trực" ngay trên dòng \perp + trung điểm (sạch trinh_bay_gate)
    nb3 = json.loads(json.dumps(NB["Bài 3."]))
    nb3["solution"] = (
        "Ta có $MA = MB$ (tính chất hai tiếp tuyến cắt nhau) và $OA = OB$ (bán kính $(O)$) "
        "nên $MO$ là đường trung trực của $AB$.[[br]]"
        "$\\Rightarrow$ Đường trung trực $MO \\perp AB$ tại trung điểm của $AB$.[[br]]"
        "Vậy khẳng định Đúng."
    )

    # Bài 4: đặt Hình 1 sang bên phải (pos="ben", width="0.35" để mcq_cols tự xếp 2 cột gọn)
    hinh_b4 = {"type": "figure", "tikz": H_B4, "caption": "Hình 1", "width": "0.35", "pos": "ben"}

    # Bài 8 (mới, thay câu song song không dùng): trường hợp đồng dạng c.g.c (Ví dụ 2 dùng trực tiếp)
    nb8 = {
        "statement": (
            "[NB] Hai tam giác $\\triangle ABC$ và $\\triangle DEF$ có $\\widehat{A} = \\widehat{D}$. "
            "Thêm điều kiện nào sau đây thì $\\triangle ABC \\backsim \\triangle DEF$ theo trường hợp cạnh -- góc -- cạnh?"
        ),
        "options": [
            "$\\tfrac{AB}{DE} = \\tfrac{BC}{EF}$",
            "$\\tfrac{AB}{DE} = \\tfrac{AC}{DF}$",
            "$\\tfrac{AB}{DF} = \\tfrac{AC}{DE}$",
            "$AB \\cdot DE = AC \\cdot DF$",
        ],
        "answer": "B",
        "solution": (
            "Theo trường hợp đồng dạng cạnh -- góc -- cạnh, hai tam giác có một cặp góc bằng nhau "
            "và hai cặp cạnh kề góc đó tỉ lệ: $\\widehat{A} = \\widehat{D}$ và "
            "$\\tfrac{AB}{DE} = \\tfrac{AC}{DF}$[[br]]"
            "thì $\\triangle ABC \\backsim \\triangle DEF$.[[br]]Vậy chọn B."
        ),
    }

    # Bài 9 (mới, bổ sung đủ 9 NB): hai góc cùng phụ trong tam giác vuông (Bài 14 BTVN dùng trực tiếp)
    nb9 = {
        "statement": (
            "[NB] Cho $\\triangle ABC$ vuông tại $A$, đường cao $AH$ ($H \\in BC$). "
            "Góc $\\widehat{HAB}$ bằng góc nào sau đây?"
        ),
        "options": [
            "$\\widehat{ACB}$",
            "$\\widehat{ABC}$",
            "$\\widehat{HAC}$",
            "$\\widehat{AHB}$",
        ],
        "answer": "A",
        "solution": (
            "Ta có $\\widehat{HAB} + \\widehat{ABC} = 90^\\circ$ ($\\triangle AHB$ vuông tại $H$) và "
            "$\\widehat{ACB} + \\widehat{ABC} = 90^\\circ$ ($\\triangle ABC$ vuông tại $A$).[[br]]"
            "$\\Rightarrow \\widehat{HAB} = \\widehat{ACB}$ (cùng phụ với $\\widehat{ABC}$).[[br]]"
            "Vậy chọn A."
        ),
    }

    p1 = [
        {
            "type": "para",
            "text": "\\textbf{Đích của buổi học:} Bài 12 --- chứng minh $\\triangle OIA\\backsim\\triangle OAM$ "
                    "và $OH\\cdot OK=R^2$ bằng hai cặp tam giác vuông đồng dạng.",
        },
        H("Nhận biết"),
        bai("Bài 1.", 1, "onclass", "NB1", NB["Bài 1."]),
        bai("Bài 2.", 1, "onclass", "NB2", NB["Bài 2."]),
        bai("Bài 3.", 1, "onclass", "NB3", nb3),
        bai("Bài 4.", 1, "onclass", "NB4", NB["Bài 4."], figure=hinh_b4),
        bai("Bài 5.", 1, "onclass", "NB5", NB["Bài 5."]),
        bai("Bài 6.", 1, "onclass", "NB6", NB["Bài 6."]),
        bai("Bài 7.", 1, "onclass", "NB7", NB["Bài 7."]),
        bai("Bài 8.", 1, "onclass", "NB8", nb8),
        bai("Bài 9.", 1, "onclass", "NB10", nb9),
    ]

    st1 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Nhận biết",
        "blocks": p1,
        "teacher_note": (
            "- Thời lượng: khoảng 22 phút, HS làm nhanh Bài 1--9 và GV chữa miệng.[[br]]"
            "- Bài 1--3 ôn tiếp tuyến; Bài 4--9 ôn đồng dạng (g.g, c.g.c), đổi hệ thức và góc phụ."
        ),
    }

    # 4. Luyện tập 2 — Thông hiểu, vận dụng (dời số Bài 10, 11, 12)
    vd1_de = (
        "\\textbf{Ví dụ 1.} Cho nửa đường tròn $(O;R)$ đường kính $BC$ và tiếp tuyến $Bx$ của nửa đường tròn (Hình 2). "
        "Lấy điểm $A$ trên nửa đường tròn ($A$ khác $B$, $C$). Tia $CA$ cắt $Bx$ tại $E$. Chứng minh $CA\\cdot CE=4R^2$. "
        + NGUON("Đề kiểm tra học kì I THCS Nguyễn Bỉnh Khiêm (Phúc Lợi, Hà Nội), 2025--2026, mã 901, Câu 4.2b")
    )
    vd1_lg = VD["Ví dụ 1"].replace(
        "$\\widehat{CAB} = [[fill:90^\\circ]]$",
        "Xét $(O)$ đường kính $BC$: $\\widehat{CAB} = [[fill:90^\\circ]]$",
    )

    vd2_de = (
        "\\textbf{Ví dụ 2.} Cho đường tròn $(O;R)$ và điểm $M$ nằm ngoài đường tròn. Kẻ hai tiếp tuyến $MA$, $MB$ "
        "($A$, $B$ là tiếp điểm) và đường kính $AD$ (Hình 3). Đoạn $MD$ cắt $(O)$ tại $C$ khác $D$. Chứng minh "
        "$MA^2=MC\\cdot MD$ và $\\triangle MBD\\backsim\\triangle MCB$. "
        + NGUON("Đề kiểm tra học kì I THCS Nhật Tân (Hà Nội), 2024--2025, Bài IV.4.2, ý 3")
    )
    vd2_lg = VD["Ví dụ 2"].replace(
        "([[fill:góc nội tiếp chắn nửa đường tròn]])$\\Rightarrow",
        "([[fill:góc nội tiếp chắn nửa đường tròn]]) $\\Rightarrow",
    ).replace(
        "([[fill:góc nội tiếp chắn nửa đường tròn]]) $\\Rightarrow",
        "([[fill:chắn nửa đường tròn]]) $\\Rightarrow",
    ).replace(
        "Xét $\\triangle MBD$ và $[[fill:\\triangle MCB]]$:[[br]]",
        "Xét $\\triangle MBD$ và $[[fill:\\triangle MCB]]$: ",
    ).replace("\\dfrac{", "\\tfrac{")

    # Bài 12 (Mai Dịch — đích): bỏ câu "Biết bốn điểm M, H, O, A cùng thuộc một đường tròn." (lời giải không dùng)
    b12_data = json.loads(json.dumps(BAI["Bài 11."]))
    b12_data["statement"] = b12_data["statement"].replace(
        " Biết bốn điểm $M$, $H$, $O$, $A$ cùng thuộc một đường tròn.", ""
    )

    p2 = [
        H("Thông hiểu"),
        vidu("0.64", vd1_de, H_VD1, 2, "2.3cm", vd1_lg),
        bai("Bài 10.", 2, "onclass", "TH1", BAI["Bài 9."], draw=True),
        bai("Bài 11.", 2, "onclass", "TH2", BAI["Bài 10."], draw=True),
        H("Vận dụng"),
        vidu("0.66", vd2_de, H_VD2, 3, "2.1cm", vd2_lg),
        bai("Bài 12.", 3, "onclass", "VD1", b12_data, draw=True),
    ]
    st2 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Thông hiểu, vận dụng",
        "blocks": p2,
        "teacher_note": (
            "- Ví dụ 1 làm mẫu cho Bài 10--11 (HS tự vẽ hình vào vở và tự giải, không gợi ý).[[br]]"
            "- Ví dụ 2 làm mẫu bắc cầu qua một hệ thức chung và đồng dạng c.g.c; rồi HS tự giải Bài 12 như đi thi."
        ),
    }

    # Bài 14, 15 BTVN: dùng \tfrac cho gọn để Mẹo sư phạm cuối trang 9 GV không rớt sang trang 10
    b14_data = json.loads(json.dumps(BAI["Bài 13."]))
    b14_data["solution"] = b14_data["solution"].replace("\\dfrac{", "\\tfrac{").replace(RULE, "")
    b15_data = json.loads(json.dumps(BAI["Bài 14."]))
    b15_data["solution"] = b15_data["solution"].replace("\\dfrac{", "\\tfrac{").replace(RULE, "")

    # 5. Tổng kết + BTVN (dời số Bài 13, 14, 15; mindmap 3 nhánh 5 lá để vừa khít trang 5)
    branches = [
        {
            "label": "Tiếp tuyến",
            "children": [
                {"label": "Tiếp tuyến $\\perp$ [[blank:1.5cm]] tại tiếp điểm"},
                {"label": "Góc chắn nửa đường tròn bằng [[blank:1.2cm]]"},
            ],
        },
        {
            "label": "Hai tiếp tuyến cắt nhau",
            "children": [
                {"label": "$MA = [[blank:1.2cm]]$, $MO$ là trung trực $AB$"},
            ],
        },
        {
            "label": "Hệ thức tích",
            "children": [
                {"label": "Hệ thức tích $\\Rightarrow$ hai tam giác [[blank:1.5cm]]"},
                {"label": "Hai trường hợp: [[blank:1.2cm]] và c.g.c"},
            ],
        },
    ]
    mm = G["mindmap"]
    refl = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "blocks": [
            {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": mm["root"], "branches": branches},
            {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
            bai("Bài 13.", 1, "btvn", "NB9", NB["Bài 12."]),
            bai("Bài 14.", 3, "btvn", "VD2", b14_data, draw=True),
            bai("Bài 15.", 3, "btvn", "VD3", b15_data, draw=True),
        ],
        "solution": "",
        "teacher_note": (
            "Sơ đồ tư duy 2 phút cuối buổi. BTVN (Bài 13--15) khoảng 40 phút; Bài 14, 15 HS tự vẽ hình vào vở."
        ),
    }

    seed = {
        "slug": OUT.stem,
        "title": "Hệ thức tích có tiếp tuyến",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 6",
        "grade_label": "Lớp 9 • Hình học",
        "class_tier": "C",
        "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "ve_vao_vo": True,
        "hinh_to": True,
        "don_trang": True,
        "stages": [review, concept, st1, st2, refl],
    }
    return seed


if __name__ == "__main__":
    seed = build_seed()
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(
                    f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} "
                    f"fig={'figure' in b} draw={b.get('draw', False)}"
                )
            elif b.get("variant") == "example":
                n = re.search(r"Ví dụ \d+", b["text"]).group(0)
                print("   ", n, "ô:", b["text"].split("Lời giải", 1)[1].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(REPO))
