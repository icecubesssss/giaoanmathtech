#!/usr/bin/env python3
"""Dựng lại Phiếu 4 ch.IX 9C (29/12/2026) theo khung 8 NB + 2 TH + 1 VD, BTVN 2 NB + 2 TH + 1 VD.

Nguồn: bản sao lưu storage/thung-rac/2026-12-29-ch9-tich/phieu-4-truoc-sua-2912.json (giữ Bài 1, 2, Bài 7 cũ, Ví dụ 3 cũ,
Bài 10, 11 cũ, lý thuyết, mở màn) + kết quả Gemini storage/gemini/xong/p4-2912-ch9-9c.json (việc viec_2912_p4_ch9_9c.py).

    .venv/bin/python scripts/sua_2912_p4_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/sua_2912_p4_ch9_9c.py --ghi    # ghi seed
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED = REPO / ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
               "phieu-4-tu-giac-noi-tiep-bac-cau-goc-he-thuc-tich.json")
GOC = REPO / "storage/thung-rac/2026-12-29-ch9-tich/phieu-4-truoc-sua-2912.json"
GEM = REPO / "storage/gemini/xong/p4-2912-ch9-9c.json"
SUA_TAY = REPO / "storage/preview/ch9-tich-2912/p4-sua-tay.json"  # Claude soát xong sửa tay (nếu có)

TIKZ_VD1 = r"\begin{tikzpicture}[line width=0.8pt, font=\small]\draw[ink, dashed] (0,0) circle (1.5);\draw[ink] (-0.400,2.300) -- (-1.500,0.000) -- (1.500,0.000) -- cycle;\draw[ink] (-1.500,0.000) -- (0.283,1.473) (1.500,0.000) -- (-0.942,1.168);\draw[brand, line width=0.95pt] (-0.942,1.168) -- (0.283,1.473);\fill[ink] (-0.400,2.300) circle (1.2pt);\fill[ink] (-1.500,0.000) circle (1.2pt);\fill[ink] (1.500,0.000) circle (1.2pt);\fill[ink] (-0.942,1.168) circle (1.2pt);\fill[ink] (0.283,1.473) circle (1.2pt);\fill[ink] (-0.400,0.909) circle (1.2pt);\fill[ink] (0.000,0.000) circle (1.2pt);\node[inner sep=0pt] at (-0.450,2.550) {$A$};\node[inner sep=0pt] at (-1.750,-0.120) {$B$};\node[inner sep=0pt] at (1.750,-0.120) {$C$};\node[inner sep=0pt] at (-1.170,1.300) {$E$};\node[inner sep=0pt] at (0.500,1.660) {$D$};\node[inner sep=0pt] at (-0.400,0.500) {$H$};\node[inner sep=0pt] at (0.000,-0.250) {$O$};\end{tikzpicture}"

DAU_VD = r"\interlinepenalty=10000\clubpenalty=10000\widowpenalty=10000 \noindent\begin{minipage}[t]{0.55\linewidth}\vspace{0pt}"
GIUA_VD = (r"\end{minipage}\hfill\begin{minipage}[t]{0.42\linewidth}\vspace{0pt}\centering"
           r"\adjustbox{width=0.95\linewidth,max totalheight=4.3cm}{")
CUOI_HINH = (r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}%s}\end{minipage}\par\smallskip "
             r"\interlinepenalty=0\clubpenalty=150\widowpenalty=150 {\sffamily\bfseries\color{brand}Lời giải}[[br]]")
NGUON_VD1 = r"[[nguon:Đề kiểm tra cuối kỳ II Phòng GD\&ĐT Gia Lâm, 2024--2025, Bài IV.2b]]"
# Ví dụ 1 ban đầu là đề Cụm trường THCS công lập 2026 (vd1 của Gemini) — P3 đã dùng đề này ⇒ đổi sang Gia Lâm.
DE_VD1 = (r"Cho tam giác $ABC$ nhọn. Đường tròn $(O)$ đường kính $BC$ cắt $AB$, $AC$ lần lượt tại $E$ và $D$; "
          r"$BD$ cắt $CE$ tại $H$ (Hình 3). Chứng minh $AB \cdot AE = AC \cdot AD$.")
LG_VD1 = (r"Vì bốn điểm $B$, $E$, $D$, $C$ cùng thuộc đường tròn $(O)$ theo thứ tự đó nên tứ giác $[[fill:BEDC]]$ nội tiếp đường tròn $(O)$.[[br]]"
          r"$\Rightarrow \widehat{EDC} + [[fill:\widehat{EBC}]] = 180^\circ$ ([[fill:tổng hai góc đối của tứ giác nội tiếp]]).[[br]]"
          r"Mà $\widehat{ADE} + \widehat{EDC} = 180^\circ$ ([[fill:hai góc kề bù]], vì $D$ nằm giữa $A$ và $C$).[[br]]"
          r"$\Rightarrow \widehat{ADE} = [[fill:\widehat{EBC}]]$.[[br]]"
          r"Vì $E$ nằm giữa $A$ và $B$ nên $\widehat{EBC} = \widehat{ABC}$, hay $\widehat{ADE} = [[fill:\widehat{ABC}]]$.[[br]]"
          r"Xét $\triangle ADE$ và $\triangle ABC$ có: $\widehat{DAE} = \widehat{BAC}$ ([[fill:góc chung]]) và $\widehat{ADE} = \widehat{ABC}$ (chứng minh trên).[[br]]"
          r"$\Rightarrow [[fill:\triangle ADE \backsim \triangle ABC]]$ (g-g).[[br]]"
          r"$\Rightarrow [[fill:\dfrac{AD}{AB} = \dfrac{AE}{AC}]]$.[[br]]"
          r"Vậy $[[fill:AB \cdot AE = AC \cdot AD]]$.")


def nb(label, dang, k, tier="onclass"):
    b = {"type": "problem", "label": label, "level": 1, "tier": tier, "dang_id": dang,
         "statement": k["statement"], "solution": k["solution"]}
    if k.get("options"):
        b["options"] = k["options"]
    b["answer"] = k["answer"]
    return b


def tl(label, level, dang, k, tier="onclass"):
    st = k["statement"]
    if not st.startswith(r"\interlinepenalty"):
        st = r"\interlinepenalty=10000 " + st
    return {"type": "problem", "label": label, "level": level, "tier": tier, "dang_id": dang,
            "statement": st, "solution": k["solution"], "draw": True}


def main() -> int:
    ghi = "--ghi" in sys.argv
    goc = json.loads(GOC.read_text())
    gem = json.loads(GEM.read_text())["ket_qua"]
    K = {x["key"]: x for x in gem["khoi"]}
    if SUA_TAY.exists():
        for key, v in json.loads(SUA_TAY.read_text()).items():
            K[key].update(v)
    need = "nb3 nb4 nb5 nb6 nb7 nb8 vd1 th1 vd2 btvn_th1 btvn_th2 btvn_vd".split()
    thieu = [k for k in need if k not in K]
    if thieu:
        print("Gemini thiếu:", thieu)
        return 1

    st = {s["kind"]: s for s in goc["stages"]}
    cu = {}
    for s in goc["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                cu[b["label"]] = b
            elif b.get("type") == "noted" and b.get("variant") == "example":
                m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b["text"])
                cu[m.group(1)] = b

    moi = copy.deepcopy(goc)
    S = {s["kind"]: s for s in moi["stages"]}

    # --- Kiến thức cần nhớ: dời nhãn B (nét đường tròn đè), thêm lưu ý bắc cầu hai tích
    c = S["concept"]["blocks"]
    c[0]["text"] = c[0]["text"].replace(r"\node[inner sep=0pt] at (-1.110,-0.240) {$B$}",
                                        r"\node[inner sep=0pt] at (-1.300,-0.220) {$B$}")
    old_lu = r"\textbf{Lưu ý:} Chỉ rõ điểm nằm giữa / thuộc đoạn thẳng khi đổi tên góc trùng tia."
    assert old_lu in c[1]["text"]
    c[1]["text"] = c[1]["text"].replace(
        old_lu, old_lu + r"[[br]]\textbf{Bắc cầu hai tích:} Nếu $a \cdot b = c \cdot d$ và $c \cdot d = m \cdot n$ thì "
                         r"$a \cdot b = m \cdot n$ (hai tích cùng bằng một tích thứ ba).")

    # --- Luyện tập 1: 8 NB
    b1 = copy.deepcopy(cu["Bài 1."])
    b2 = copy.deepcopy(cu["Bài 2."])
    b2["figure"]["tikz"] = b2["figure"]["tikz"].replace(r"at (-1.110,-0.240) {$B$}", r"at (-1.300,-0.220) {$B$}")
    p1 = S["practice1"]
    nb8 = nb("Bài 8.", "NB8", K["nb8"])
    nb8["statement"] = nb8["statement"].replace("[[br]]", r" \\*[3pt] ")  # Đúng/Sai không tách trang
    p1["teacher_note"] = ("Khoảng 20 phút: HS làm nhanh Bài 1--8 để ôn đủ mảnh ghép cho phần sau: góc cùng chắn cung "
                          "trong tứ giác nội tiếp (Bài 1), góc ngoài tứ giác nội tiếp (Bài 2), bốn điểm trên $(O)$ tạo tứ "
                          "giác nội tiếp (Bài 3), đổi tên góc trùng tia (Bài 4), hai chiều tam giác đồng dạng "
                          "$\\leftrightarrow$ hệ thức tích (Bài 5, Bài 6), góc chung (Bài 7), bắc cầu góc và bắc cầu hai "
                          "tích (Bài 8).")
    p1["blocks"] = [
        {"type": "para", "text": r"\textbf{Đích của buổi học:} làm được Bài 11 (chuyển góc qua tứ giác nội tiếp $BCEF$ "
                                 r"và tứ giác $AMBC$ nội tiếp $(O)$ để chứng minh $KB \cdot KC = KE \cdot KF$ rồi bắc "
                                 r"cầu sang $KE \cdot KF = KA \cdot KM$)."},
        {"type": "para", "variant": "heading", "text": "Nhận biết"},
        b1, b2,
        nb("Bài 3.", "NB3", K["nb3"]), nb("Bài 4.", "NB4", K["nb4"]), nb("Bài 5.", "NB5", K["nb5"]),
        nb("Bài 6.", "NB6", K["nb6"]), nb("Bài 7.", "NB7", K["nb7"]), nb8,
    ]

    # --- Luyện tập 2: Ví dụ 1 + 2 TH, Ví dụ 2 + 1 VD
    vd1 = {"type": "noted", "variant": "example",
           "text": DAU_VD + r"\textbf{Ví dụ 1.} " + DE_VD1 + " " + NGUON_VD1 + GIUA_VD + TIKZ_VD1 + (CUOI_HINH % "Hình 3")
           + LG_VD1}
    vd2 = copy.deepcopy(cu["Ví dụ 3"])
    t = vd2["text"].replace(r"\textbf{Ví dụ 3.}", r"\textbf{Ví dụ 2.}").replace("Hình 6", "Hình 4")
    t = t.replace(r"\node[inner sep=0pt] at (-0.310,-0.367) {$H$}", r"\node[inner sep=0pt] at (-0.470,-0.440) {$H$}")
    for o, n in ((r"{minipage}[t]{0.55\linewidth}", r"{minipage}[t]{0.665\linewidth}"),
                 (r"{minipage}[t]{0.42\linewidth}", r"{minipage}[t]{0.32\linewidth}"),
                 ("max totalheight=3.8cm", "max totalheight=3.4cm")):
        assert o in t, o
        t = t.replace(o, n)
    vd2["text"] = t
    b10 = copy.deepcopy(cu["Bài 7."])
    b10["label"], b10["dang_id"] = "Bài 10.", "TH2"
    o = "Vì $D$ thuộc đoạn $AC$ và $E$ thuộc đoạn $BC$ nên"
    assert o in b10["solution"]
    b10["solution"] = b10["solution"].replace(o, "Vì $D$ thuộc đoạn $AC$ và $E$ thuộc đoạn $BC$ (như hình vẽ) nên")
    p2 = S["practice2"]
    p2["teacher_note"] = ("Ví dụ 1 mẫu cho Bài 9 và Bài 10 (góc ngoài của tứ giác nội tiếp $\\to$ đồng dạng $\\to$ hệ thức "
                          "tích); Ví dụ 2 mẫu cho Bài 11 (bắc cầu góc qua tứ giác nội tiếp và $(O)$ $\\to$ hệ thức tích). "
                          "Bài 11 là bài đích: ý sau bắc cầu hai hệ thức tích. Bài 9--11 HS tự vẽ hình vào vở và tự trình bày.")
    p2["blocks"] = [
        {"type": "para", "variant": "heading", "text": "Thông hiểu"},
        vd1, tl("Bài 9.", 2, "TH1", K["btvn_th2"]), b10,
        {"type": "para", "variant": "heading", "text": "Vận dụng"},
        vd2, tl("Bài 11.", 3, "VD1", K["vd2"]),
    ]

    # --- Tổng kết + BTVN
    rf = S["reflection"]
    rf["teacher_note"] = ("Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--15) in thành phiếu riêng; Bài 14, Bài 15 HS "
                          "tự vẽ hình vào vở.")
    keep = [b for b in rf["blocks"] if b.get("type") in ("mindmap", "para")]
    b12 = copy.deepcopy(cu["Bài 10."])
    b12["label"], b12["dang_id"] = "Bài 12.", "NB9"
    b12["figure"]["caption"] = "Hình 5"
    b12["statement"] = b12["statement"].replace("(Hình 7)", "(Hình 5)")
    b13 = copy.deepcopy(cu["Bài 11."])
    b13["label"], b13["dang_id"] = "Bài 13.", "NB10"
    rf["blocks"] = keep + [b12, b13,
                           # Thọ Lộc (btvn_th2) lên lớp làm Bài 9; Gia Lâm (th1) thành Ví dụ 1
                           tl("Bài 14.", 2, "TH3", K["btvn_th1"], "btvn"),
                           tl("Bài 15.", 3, "VD2", K["btvn_vd"], "btvn")]

    for s in moi["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                print(f"{b['label']:8} L{b['level']} {b['tier']:7} {b['dang_id']:5} {b['statement'][:90]}")
    print("Ghi chú Gemini:", gem.get("ghi_chu", ""))
    if ghi:
        SEED.write_text(json.dumps(moi, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", SEED.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
