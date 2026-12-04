#!/usr/bin/env python3
"""Dựng phiếu 2 chương IX 9C (Tứ giác nội tiếp) theo luật 30/11 (01/12/2026).

Khung: thuyết minh chương IX (scripts/tm_ch9_9c_luat_30_11.py, phiếu "2", 16 dòng).
Tái dùng phiếu D/phiếu 4 cũ đã soát toán (thùng rác 01/12): hình TikZ, lời giải; xếp lại hết NB → hết TH → VD,
mỗi bài một mức, TH/VD chỉ đề (HS tự vẽ). Chữ mới do Gemini viết (scripts/gemini/viec_0112_p2_ch9_9c.py),
script đọc lại storage/gemini/xong/dung-0112-p2-ch9-9c-{nb,lg}.json và vá các chỗ Claude soát.

    .venv/bin/python scripts/dung_phieu_2_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_2_ch9_9c.py --ghi    # ghi seed
"""
import json
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/phieu-4-tu-giac-noi-tiep.json")
NB = Path("storage/gemini/ch9-9c-0112/nb-cau.json")
GEM_NB = Path("storage/gemini/xong/dung-0112-p2-ch9-9c-nb.json")
GEM_LG = Path("storage/gemini/xong/dung-0112-p2-ch9-9c-lg.json")
OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-2-tu-giac-noi-tiep.json")
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"

cu = json.loads(CU.read_text(encoding="utf-8"))
st = {s["kind"]: s for s in cu["stages"]}
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        if b.get("variant") == "example":
            VIDU[re.search(r"Ví dụ \d+", b["text"]).group(0)] = b["text"]


def gem(p):
    g = json.loads(p.read_text(encoding="utf-8"))
    return {x["label"]: x for x in (g.get("ket_qua") or g)["sua"]}


GN, GL = gem(GEM_NB), gem(GEM_LG)
# --- soát đầu ra Gemini (Claude 01/12): bỏ chú thích thừa, chữ "suy ra", nhiễu vô lí ---
VA = [(" (thay số)", ""), (" (chia cả hai vế cho $2$)", ""), (", suy ra ", " nên "), ("suy ra ", "nên ")]


def va(s):
    for a, b in VA:
        s = s.replace(a, b)
    return s


for d in (GN, GL):
    for x in d.values():
        for k in ("statement", "solution"):
            if k in x:
                x[k] = va(x[k])
# Ví dụ 1: ô "tứ giác nội tiếp" lặp 4 lần làm dòng giãn ⇒ in sẵn cụm đó, mỗi dòng còn 2–3 ô (9 ô)
GL["Ví dụ 1"]["solution"] = (
    "$\\bullet$\\; Hình a): có một đỉnh nằm [[fill:trong]] đường tròn nên [[fill:không]] là tứ giác nội tiếp.[[br]]"
    "$\\bullet$\\; Hình b): có một đỉnh nằm [[fill:ngoài]] đường tròn nên [[fill:không]] là tứ giác nội tiếp.[[br]]"
    "$\\bullet$\\; Hình c): có [[fill:bốn đỉnh]] nằm [[fill:trên]] đường tròn nên [[fill:là]] tứ giác nội tiếp.[[br]]"
    "Vậy chỉ có Hình [[fill:c)]] vẽ [[fill:tứ giác nội tiếp]] đường tròn.")
GN["Bài 2."]["options"][3] = "$\\widehat{C} = 120^\\circ$, $\\widehat{D} = 80^\\circ$"
GN["Bài 14."]["statement"] = ("[NB] Giao điểm ba đường cao của một tam giác gọi là gì? Nếu $H$ là giao điểm hai đường cao $BE$ và $CF$ "
                              "của $\\triangle ABC$ thì $AH$ có quan hệ gì với $BC$?")

NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731


def bai(n, level, tier, dang, statement, solution, **kw):
    b = {"type": "problem", "label": f"Bài {n}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": statement, "solution": solution}
    b.update(kw)
    return b


def nb_tn(n, tier, dang):
    g = GN[f"Bài {n}."]
    return bai(n, 1, tier, dang, g["statement"], g["solution"], options=g["options"], answer=g["answer"])


def H(text):
    return {"type": "para", "variant": "heading", "text": text}


def vidu(ten, so, hinh_moi=None, sua=()):
    t = VIDU[ten]
    for a, b in sua:
        assert a in t, (ten, a)
        t = t.replace(a, b)
    t = t.replace(f"\\textbf{{{ten}.}}", f"\\textbf{{Ví dụ {so}.}}")
    if hinh_moi:
        t = t.replace(hinh_moi[0], hinh_moi[1])
    de = t.split(MLG, 1)[0]
    return {"type": "noted", "variant": "example", "text": de + MLG + "[[br]]" + GL[ten]["solution"]}


# ---------------- Khám phá ----------------
OPENER_TIKZ = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]\n"
    "  \\draw[ink] (0,0) circle (1.5);\n"
    "  \\coordinate (O) at (0,0); \\coordinate (A) at (-0.6339,1.3595); \\coordinate (B) at (-1.4095,-0.5130);\n"
    "  \\coordinate (C) at (0.9642,-1.1491); \\coordinate (D) at (1.4489,0.3882);\n"
    "  \\draw[ink] (A)--(B)--(C)--(D)--cycle;\n"
    "  \\foreach \\p in {O,A,B,C,D}{\\fill[ink] (\\p) circle (1.3pt);}\n"
    "  \\node[right=2pt] at (O) {$O$}; \\node[above left=1pt] at (A) {$A$}; \\node[left=2pt] at (B) {$B$};\n"
    "  \\node[below right=1pt] at (C) {$C$}; \\node[right=2pt] at (D) {$D$};\n"
    "\\end{tikzpicture}")
review = json.loads(json.dumps(st["review"]))
for b in review["blocks"]:
    if b["type"] == "opener":
        b["text"] = ("Trả lời nhanh (xem hình bên, bốn điểm $A$, $B$, $C$, $D$ nằm trên đường tròn $(O)$):[[br]]"
                     "1) Góc $\\widehat{BAD}$ là góc nội tiếp chắn cung nào? Góc $\\widehat{BCD}$ chắn cung nào?[[br]]"
                     "2) Hai cung đó ghép lại thành cả đường tròn. Tổng số đo hai cung bằng bao nhiêu độ?[[br]]"
                     "3) Theo định lí góc nội tiếp, hãy đoán tổng $\\widehat{BAD} + \\widehat{BCD}$.")
        b["tikz"] = OPENER_TIKZ
    elif b.get("variant") == "note":  # chỉ giữ dấu hiệu song song (phân giác đã có câu NB Bài 7)
        b["text"] = ("\\textbf{Nhắc lại dấu hiệu nhận biết hai đường thẳng song song (lớp 7).}[[br]]"
                     "Đường thẳng $c$ cắt hai đường thẳng $a$, $b$ tạo thành một cặp góc so le trong bằng nhau "
                     "(hoặc một cặp góc đồng vị bằng nhau) thì $a \\parallel b$.")
        tk = b["figure"]["tikz"].split("\n")
        b["figure"]["tikz"] = "\n".join(x for x in tk if not re.search(r"\((?:5\.7|6\.|7\.|8\.|9\.)", x))
        b["figure"]["width"] = "0.30"
review["solution"] = ("1) $\\widehat{BAD}$ chắn cung $BCD$, $\\widehat{BCD}$ chắn cung $BAD$. 2) $360^\\circ$. "
                     "3) $\\widehat{BAD} + \\widehat{BCD} = \\dfrac{360^\\circ}{2} = 180^\\circ$.")
review["teacher_note"] = ("3--5 phút: HS trả lời miệng. $\\widehat{BAD}$ chắn cung $BCD$ (không chứa $A$), $\\widehat{BCD}$ chắn cung $BAD$ "
                          "(không chứa $C$); hai cung cộng lại bằng $360^\\circ$; mỗi góc bằng nửa cung bị chắn nên "
                          "$\\widehat{BAD} + \\widehat{BCD} = 180^\\circ$ — dẫn vào định lí tứ giác nội tiếp. Hộp nhắc lại song song dùng cho "
                          "Bài 10 và Ví dụ 3.")

concept = json.loads(json.dumps(st["concept"]))

# ---------------- Luyện tập 1 — Nhận biết ----------------
TB = next(p for p in json.loads(NB.read_text(encoding="utf-8"))["phieu"] if p["code"] == "2")["tren_lop"]
b2 = nb_tn(2, "onclass", "NB2")
b2["figure"] = BAI["Bài 2."]["figure"]
p1 = [
    {"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 11 — biết tứ giác $BFEC$ nội tiếp, chứng minh $EH$ là tia phân giác "
                             "của $\\widehat{DEF}$."},
    H("Nhận biết"),
    vidu("Ví dụ 1", 1, sua=[("max totalheight=3.8cm", "max totalheight=2.5cm")]),
    bai(1, 1, "onclass", "NB1", "[NB] Đa giác nào dưới đây không luôn nội tiếp một đường tròn? "
        + NGUON("SGK Toán 9 tập hai, Bài tập cuối chương IX, Câu 9.39"),
        "Hình bình hành nói chung không có tổng hai góc đối bằng $180^\\circ$ nên không luôn nội tiếp đường tròn.[[br]]Vậy chọn C.",
        options=["Đa giác đều.", "Hình chữ nhật.", "Hình bình hành.", "Tam giác."], answer="C"),
    vidu("Ví dụ 2", 2, sua=[("[inner sep=0pt] at (-0.0887,-0.8037)", "[inner sep=0pt, font=\\scriptsize] at (-0.0887,-0.8037)"),
                            ("[inner sep=0pt] at (0.4334,-0.4719)", "[inner sep=0pt, font=\\scriptsize] at (0.4334,-0.4719)")]),
    b2,
    nb_tn(3, "onclass", "NB3"),
    nb_tn(4, "onclass", "NB4"),
    nb_tn(5, "onclass", "NB5"),
    bai(6, 1, "onclass", "NB6", "[NB] Xét tính Đúng/Sai của khẳng định sau:",
        "Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì song song với nhau "
        "(quan hệ từ vuông góc đến song song).[[br]]Vậy khẳng định \\textbf{Đúng}.",
        dung_sai=[TB[3]["cau"].replace("Đúng hay sai: ", "")], answer="Đúng"),
    nb_tn(7, "onclass", "NB7"),
    nb_tn(8, "onclass", "NB8"),
]
# Căn trang (01/12): ba câu NB nhắc định lí (ngắn) lên trước Ví dụ 1 để lấp đáy trang 2; đánh số lại theo thứ tự in.
_tn = {b.get("label"): b for b in p1 if b.get("type") == "problem"}
p1 = p1[:2] + [_tn["Bài 3."], _tn["Bài 4."], _tn["Bài 5."]] + [b for b in p1[2:] if b.get("label") not in ("Bài 3.", "Bài 4.", "Bài 5.")]
_k = 0
for b in p1:
    if b.get("type") == "problem":
        _k += 1
        b["label"] = f"Bài {_k}."

# ---------------- Luyện tập 2 — Thông hiểu, vận dụng ----------------
DE9 = ("[TH] Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Các đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$. "
       "Chứng minh tứ giác $BFEC$ nội tiếp. " + NGUON("Thi thử vào 10 lần 4 THCS Thọ Lộc (Phúc Thọ), 2026--2027, Bài IV.2a"))
DE10 = ("[TH] Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Kẻ đường cao $AH$ của $\\triangle ABC$ và đường kính "
        "$AK$ của $(O)$. Gọi $M$ là hình chiếu của $C$ trên $AK$. Biết tứ giác $AHMC$ nội tiếp. Chứng minh $HM \\parallel BK$. "
        + NGUON("HK2 THCS Nghĩa Tân, 2025--2026, Bài IV.2b1"))
DE11 = ("[VD] Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O; R)$. Các đường cao $AD$, $BE$, $CF$ của "
        "$\\triangle ABC$ cắt nhau tại $H$. Biết tứ giác $BFEC$ nội tiếp. Chứng minh $EH$ là tia phân giác của góc $\\widehat{DEF}$. "
        + NGUON("HK2 THCS Đoàn Thị Điểm, 2025--2026, Bài 7b"))
VD3_HINH = ("max totalheight=3.6cm", "max totalheight=4.3cm")
p2 = [
    H("Thông hiểu"),
    bai(9, 2, "onclass", "TH1", DE9, GL["Bài 9."]["solution"], draw=True),
    bai(10, 2, "onclass", "TH2", DE10, GL["Bài 10."]["solution"], draw=True),
    H("Vận dụng"),
    vidu("Ví dụ 3", 3, sua=[VD3_HINH, ("[line width=0.8pt, font=\\scriptsize]", "[line width=0.8pt, font=\\small]"),
                            ("Hình 5", "Hình 4")]),
    bai(11, 3, "onclass", "VD1", DE11, GL["Bài 11."]["solution"], draw=True),
]

# ---------------- Tổng kết + BTVN ----------------
refl = json.loads(json.dumps(st["reflection"]))
keep = [b for b in refl["blocks"] if b["type"] in ("mindmap", "para")]
b15 = BAI["Bài 7."]
b16 = BAI["Bài 8."]
DE16 = ("[VD] Cho tam giác $ABC$ ($AB > AC$) nội tiếp đường tròn tâm $O$. Gọi $M$ là trung điểm của đoạn thẳng $BC$; $E$, $F$ lần lượt "
        "là chân đường vuông góc kẻ từ $M$ đến các đường thẳng $AB$, $AC$. Đường thẳng $AM$ cắt đường tròn $(O)$ tại điểm thứ hai là $K$. "
        "Biết tứ giác $AEMF$ nội tiếp. Chứng minh $\\widehat{KBC} = \\widehat{MEF}$. "
        + NGUON("Thi thử vào 10 lần 1 THPT Sơn Tây, 2024--2025, Bài IV ý 2a"))
SOL16 = b16["solution"].split("[[br]]b) ", 1)[1].replace("\\hspace*{1.4em}", "")
SOL16 = SOL16.replace("Trong đường tròn đường kính $AM$ đi qua bốn điểm $A$, $E$, $M$, $F$,",
                      "Tứ giác $AEMF$ nội tiếp (giả thiết), trong đường tròn đi qua bốn điểm $A$, $E$, $M$, $F$,").replace(
    "[[br]]$\\Rightarrow \\widehat{KBC} = \\widehat{MEF}$.[[br]]Vậy", "[[br]]Vậy")
btvn = [
    nb_tn(12, "btvn", "NB9"),
    nb_tn(13, "btvn", "NB10"),
    nb_tn(14, "btvn", "NB11"),
    bai(15, 2, "btvn", "TH3", b15["statement"].replace(" Biết tứ giác $CHDE$ nội tiếp. [[nguon:", " Biết tứ giác $CHDE$ nội tiếp. Chứng minh "
                                                       "$\\widehat{DAB} = \\widehat{DEH}$. [[nguon:").replace("[[br]]Chứng minh $\\widehat{DAB} = \\widehat{DEH}$.", ""),
        b15["solution"].replace("\\hspace*{1.4em}", "")
        .replace("Trong đường tròn đi qua bốn điểm", "Tứ giác $CHDE$ nội tiếp (giả thiết), trong đường tròn đi qua bốn điểm")
        .replace("[[br]]$\\Rightarrow \\widehat{DAB} = \\widehat{DEH}$.[[br]]Vậy", "[[br]]Vậy"), draw=True),
    bai(16, 3, "btvn", "VD2", DE16, SOL16, draw=True),
]
refl["blocks"] = keep + btvn
refl["teacher_note"] = ("Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--16) in thành phiếu riêng, khoảng 40 phút; "
                        "Bài 15, 16 HS tự vẽ hình vào vở.")

st1 = json.loads(json.dumps(st["practice1"]))
st1.update(title="Luyện tập 1 — Nhận biết", blocks=p1,
           teacher_note="Khoảng 20 phút: Bài 1--2 nhắc định lí tứ giác nội tiếp, Bài 3 hai tam giác vuông chung cạnh huyền; Ví dụ 1 làm mẫu "
                        "cho Bài 4, Ví dụ 2 cho Bài 5; Bài 6--8 ôn song song, tia phân giác, góc phụ nhau (dùng ở Bài 9--11). HS khoanh nhanh, GV chữa miệng.")
st2 = json.loads(json.dumps(st["practice2"]))
st2.update(title="Luyện tập 2 — Thông hiểu, vận dụng", blocks=p2,
           teacher_note="Khoảng 35 phút: Bài 9, 10 HS tự đọc đề, tự vẽ hình vào vở, tự làm (không gợi ý). Ví dụ 3 mẫu bắc cầu góc "
                        "qua tứ giác nội tiếp và $(O)$, rồi HS tự giải Bài 11 như đi thi.")

seed = {
    "slug": OUT.stem,
    "title": "Bài 29. Tứ giác nội tiếp",
    "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 2",
    "grade_label": cu["grade_label"], "class_tier": "C", "chuong": cu["chuong"],
    "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True,
    "stages": [review, concept, st1, st2, refl],
}

if __name__ == "__main__":
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} fig={'figure' in b} "
                      f"opt={'options' in b} draw={b.get('draw', False)} {b['statement'][:60]}")
            elif b.get("variant") == "example":
                t = b["text"]
                print("   ", re.search(r"Ví dụ \d+", t).group(0), "ô:", t.count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
