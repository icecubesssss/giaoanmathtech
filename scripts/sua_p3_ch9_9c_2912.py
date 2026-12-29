#!/usr/bin/env python3
"""Sửa phiếu 3 ch.IX 9C (đường kính phụ ⇒ hệ thức tích) — 29/12/2026.

Khung Claude chốt: trên lớp 8 NB + 2 TH + 1 VD (đích Mỹ Đình 2), BTVN 2 NB + 1 TH + 1 VD.
Chữ mới (NB6–10, lời giải Quốc Oai, Cụm THCS, Ví dụ 1–2) lấy từ việc Gemini p3ch9-2912.
Bản trước sửa: storage/thung-rac/2026-12-29-ch9-tich/phieu-3-truoc-sua.json (đọc từ đó ⇒ chạy lại được).
    python3 scripts/sua_p3_ch9_9c_2912.py [--ghi]
"""
import copy
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-3-duong-kinh-phu-goc-noi-tiep-he-thuc-tich.json"
CU = REPO / "storage/thung-rac/2026-12-29-ch9-tich/phieu-3-truoc-sua.json"
GM = json.loads((REPO / "storage/gemini/xong/p3ch9-2912.json").read_text())
GM = GM.get("ket_qua") or GM.get("json") or GM
NB = {x["ma"]: x for x in GM["nb"]}
BAI = {x["ma"]: x for x in GM["bai"]}
VD = {x["ma"]: x for x in GM["vi_du"]}

d = json.loads(CU.read_text())
st = d["stages"]
cu = {}
for s in st:
    for b in s["blocks"]:
        if b.get("type") == "problem":
            cu[b["label"]] = b
        elif b.get("type") == "noted" and b.get("variant") == "example":
            cu[re.search(r"Ví dụ \d+", b["text"]).group(0)] = b


def nb(label, ma, dang, tier, figure=None):
    x = NB[ma]
    b = {"type": "problem", "label": label, "level": 1, "tier": tier, "dang_id": dang,
         "statement": x["statement"], "solution": x["solution"], "options": x["options"], "answer": x["answer"]}
    if figure:
        b["figure"] = figure
        b["figure_given"] = True
    return b


def bai(label, level, dang, tier, tag, de, sol, nguon):
    return {"type": "problem", "label": label, "level": level, "tier": tier, "dang_id": dang,
            "statement": f"\\interlinepenalty=10000 [{tag}] {de} [[nguon:{nguon}]]", "solution": sol, "draw": True}


def doi(b, label, dang):
    b = copy.deepcopy(b)
    b["label"], b["dang_id"] = label, dang
    return b


def vi_du(goc, so_cu, so_moi, de_moi, sol, hinh_cu, hinh_moi, tikz=None):
    """Thay đề + lời giải trong khung minipage của ví dụ cũ, giữ hình (hoặc thay tikz)."""
    t = goc["text"]
    dau = t.index(f"\\textbf{{Ví dụ {so_cu}.}}")
    het = t.index("\\end{minipage}", dau)
    t = t[:dau] + f"\\textbf{{Ví dụ {so_moi}.}} " + de_moi + t[het:]
    if tikz:
        a = t.index("\\begin{tikzpicture}")
        z = t.index("\\end{tikzpicture}") + len("\\end{tikzpicture}")
        t = t[:a] + tikz + t[z:]
    t = t.replace(f"Hình {hinh_cu}}}", f"Hình {hinh_moi}}}")
    k = t.index("{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]") + len("{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]")
    return {**goc, "text": t[:k] + sol}


# ---------- hình ----------
TIKZ_VD1 = (r"\begin{tikzpicture}[line width=0.8pt, font=\small]\draw[ink] (0,0) circle (1.40);"
            r"\coordinate (O) at (0.000,0.000);\coordinate (A) at (-0.524,1.298);\coordinate (B) at (-1.212,-0.700);"
            r"\coordinate (C) at (1.212,-0.700);\coordinate (K) at (0.524,-1.298);\coordinate (D) at (-0.524,-0.700);"
            r"\coordinate (E) at (0.169,0.501);\coordinate (H) at (-0.524,-0.102);"
            r"\draw[ink] (A)--(B)--(C)--cycle (A)--(D) (B)--(E) (C)--(K);\draw[brand] (A)--(K);"
            r"\draw[ink, line width=0.55pt] (-0.524,-0.570) -- (-0.394,-0.570) -- (-0.394,-0.700);"
            r"\draw[ink, line width=0.55pt] (1.127,-0.602) -- (1.029,-0.687) -- (1.114,-0.785);"
            r"\foreach \p in {O,A,B,C,K,D,E,H}{\fill[ink] (\p) circle (1.1pt);}"
            r"\node[right=2pt] at (O) {$O$};\node[above=1pt] at (A) {$A$};\node[below left=1pt] at (B) {$B$};"
            r"\node[below right=1pt] at (C) {$C$};\node[below=2pt] at (K) {$K$};\node[below=2pt] at (D) {$D$};"
            r"\node[above right=1pt] at (E) {$E$};\node[inner sep=0pt] at (-0.34,-0.34) {$H$};\end{tikzpicture}")
TIKZ_N10 = (r"\begin{tikzpicture}[line width=0.8pt, font=\small, scale=0.88]\draw[ink] (0,0) circle (1.25);"
            r"\coordinate (O) at (0.000,0.000);\coordinate (A) at (-1.250,0.000);\coordinate (B) at (1.250,0.000);"
            r"\coordinate (M) at (-0.428,1.175);\coordinate (N) at (-0.017,1.762);"
            r"\draw[ink] (A)--(B) (M)--(B);\draw[brand] (A)--(N);"
            r"\draw[ink, line width=0.55pt] (-0.313,1.094) -- (-0.233,1.209) -- (-0.347,1.289);"
            r"\foreach \p in {O,A,B,M,N}{\fill[ink] (\p) circle (1.2pt);}"
            r"\node[below=2pt] at (O) {$O$};\node[left=2pt] at (A) {$A$};\node[right=2pt] at (B) {$B$};"
            r"\node[above left=1pt] at (M) {$M$};\node[above=1pt] at (N) {$N$};\end{tikzpicture}")
FIG_N10 = {"tikz": TIKZ_N10, "caption": "Hình 6", "pos": "ben", "width": "0.31"}

# ---------- đề mới ----------
DE_VD1 = (r"Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O; R)$. Hai đường cao $AD$, $BE$ của $\triangle ABC$ cắt nhau tại $H$. "
          r"Kẻ đường kính $AK$ của $(O)$ (Hình 4). Chứng minh $\triangle ADB \backsim \triangle ACK$ và $AB \cdot AC = 2AD \cdot R$. "
          r"[[nguon:GK2 THCS Ba Đình, 2024--2025, Bài IV.2b]]")
DE_VD2 = (r"Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Vẽ các đường cao $AD$, $BE$, $CF$ của $\triangle ABC$ ($D \in BC$, $E \in AC$, $F \in AB$), "
          r"$H$ là trực tâm của $\triangle ABC$. Gọi $AQ$ là đường kính của đường tròn $(O)$ (Hình 5). Chứng minh $\widehat{BAD} = \widehat{QAC}$ và $AE \cdot AQ = AB \cdot AH$. "
          r"[[nguon:GK2 THCS Chương Dương, 2024--2025, Bài IV.2b]]")
DE_QO = (r"Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$, đường kính $AD$ (điểm $B$ thuộc cung nhỏ $AC$). Gọi $H$ là giao điểm của $AC$ và $BD$; "
         r"kẻ $HK$ vuông góc với $AD$ tại $K$. Chứng minh $AH \cdot AC = AK \cdot AD$.")
DE_CUM = (r"Cho đường tròn $(O)$ và dây cung $AB$ khác đường kính. Trên tia đối của tia $AB$ lấy điểm $C$. Từ điểm chính giữa $P$ của cung lớn $AB$ "
          r"kẻ đường kính $PQ$ của đường tròn $(O)$ cắt dây $AB$ tại $D$. Tia $CP$ cắt đường tròn $(O)$ tại điểm $I$ (điểm $I$ khác điểm $P$). "
          r"Các dây $AB$ và $QI$ cắt nhau tại $K$. Chứng minh rằng $CI \cdot CP = CK \cdot CD$.")

VD["VD1"]["solution"] = VD["VD1"]["solution"].replace(
    r"Vậy $\triangle ADB \backsim \triangle ACK$ và $AB \cdot AC = 2AD \cdot R$.",
    r"Vậy $\triangle ADB \backsim [[fill:\triangle ACK]]$ và $AB \cdot AC = [[fill:2AD \cdot R]]$.")
v2 = VD["VD2"]["solution"]
for a, b in [(r"Vậy $\widehat{BAD} = \widehat{QAC}$ và $AE \cdot AQ = AB \cdot AH$.",
              r"Vậy $\widehat{BAD} = [[fill:\widehat{QAC}]]$ và $AE \cdot AQ = [[fill:AB \cdot AH]]$."),
             (r"$\Rightarrow \widehat{BAD} = \widehat{QAC}$ (hai góc tương ứng).", r"$\Rightarrow \widehat{BAD} = [[fill:\widehat{QAC}]]$ ([[fill:hai góc tương ứng]])."),
             (r"nên $\widehat{ADB} = 90^\circ$.", r"nên $\widehat{ADB} = [[fill:90^\circ]]$."),
             (r"nên $\widehat{AEH} = 90^\circ$.", r"nên $\widehat{AEH} = [[fill:90^\circ]]$.")]:
    assert a in v2, a
    v2 = v2.replace(a, b)
VD["VD2"]["solution"] = v2
assert "[[fill:2AD" in VD["VD1"]["solution"]
N10 = copy.deepcopy(NB["N10"])
NB["N10"]["statement"] = N10["statement"].replace("(Hình 8)", "(Hình 6)")

# ---------- stage 2: NB ----------
s2 = st[2]
s2["blocks"] = s2["blocks"][:2] + [cu[f"Bài {i}."] for i in range(1, 6)] + [
    nb("Bài 6.", "N6", "NB6", "onclass"), nb("Bài 7.", "N7", "NB7", "onclass"), nb("Bài 8.", "N8", "NB8", "onclass")]
s2["blocks"][0]["text"] = (r"\textbf{Đích của buổi học:} làm được Bài 11 (kẻ đường kính phụ $FP$, chứng minh hai cặp tam giác đồng dạng "
                           r"rồi bắc cầu qua tích trung gian $FD \cdot FE$ để được $FN \cdot FP = FG \cdot FH$).")
s2["teacher_note"] = (r"Khoảng 19 phút: HS làm nhanh Bài 1--8; GV chữa miệng. Bài 1, 2 đọc góc chắn nửa đường tròn và góc nội tiếp cùng chắn cung "
                      r"khi kẻ đường kính phụ; Bài 3, 6 thay $AK = 2R$, $MO \cdot MN = 2R^2$; Bài 4 suy góc tương ứng (dùng ở Ví dụ 2); "
                      r"Bài 5 soi lỗi trình bày; Bài 7 chọn cặp tam giác từ hệ thức tích cần chứng minh; Bài 8 bắc cầu qua tích trung gian (dùng ở Bài 11).")

# ---------- stage 3: TH, VD ----------
s3 = st[3]
H_TH, H_VD = s3["blocks"][0], s3["blocks"][6]
s3["blocks"] = [
    H_TH,
    {**(v1 := vi_du(cu["Ví dụ 1"], 1, 1, DE_VD1, VD["VD1"]["solution"], 4, 4, TIKZ_VD1)),
     "text": v1["text"].replace("max totalheight=3.8cm", "max totalheight=3.0cm")},
    doi(cu["Bài 8."], "Bài 9.", "TH1"),
    bai("Bài 10.", 2, "TH2", "onclass", "TH", DE_QO, BAI["B-QO"]["solution"],
        r"Thi thử vào 10 lần 1 Phòng GD\&ĐT Quốc Oai, 2024--2025, Câu 4a"),
    H_VD,
    vi_du(cu["Ví dụ 3"], 3, 2, DE_VD2, VD["VD2"]["solution"], 6, 5),
    {**doi(cu["Bài 13."], "Bài 11.", "VD1"), "tier": "onclass"},
]
s3["teacher_note"] = (r"Ví dụ 1 (GV chữa) là mô hình đường kính phụ hay gặp nhất: $\triangle ADB \backsim \triangle ACK$ rồi thay $AK = 2R$. "
                      r"Bài 9, 10 HS tự làm, khác hình nhưng cùng cách nghĩ: góc nội tiếp chắn nửa đường tròn cho góc vuông, thêm góc chung "
                      r"hoặc góc nội tiếp cùng chắn cung để có đồng dạng, rồi ra tích (Bài 9 thay $MO \cdot MN = 2R^2$). "
                      r"Ví dụ 2 mẫu cho bắc cầu hai tích: hai cặp tam giác đồng dạng cho (1), (2), ghép (1), (2) ra hệ thức cần chứng minh. "
                      r"Bài 11 là đích buổi học (đường kính phụ $FP$, bắc cầu qua $FD \cdot FE$). Bài 9--11 HS tự vẽ hình vào vở và tự trình bày.")

# ---------- stage 4: BTVN ----------
s4 = st[4]
mm = s4["blocks"][0]
mm["branches"][1]["children"][1]["label"] = r"Bắc cầu qua tích [[blank:1.6cm]]"
s4["blocks"] = [mm, s4["blocks"][1],
                nb("Bài 12.", "N9", "NB9", "btvn"),
                nb("Bài 13.", "N10", "NB10", "btvn", FIG_N10),
                doi(cu["Bài 12."], "Bài 14.", "TH3"),
                bai("Bài 15.", 3, "VD2", "btvn", "VD", DE_CUM, BAI["B-CUM"]["solution"],
                    r"Thi thử vào 10 Cụm trường THCS công lập, 2026--2027, Bài IV.2b")]
s4["teacher_note"] = (r"Sơ đồ tư duy 2 phút cuối buổi (đáp án: $90^\circ$ · $2R$ · cung bị chắn · trung gian). "
                      r"Bài tập về nhà (Bài 12--15) in thành phiếu riêng, khoảng 40 phút; Bài 14, 15 HS tự vẽ hình vào vở.")

# ---------- thẻ lý thuyết 2 ----------
t2 = st[1]["blocks"][1]
t2["title"] = r"2. Bắc cầu góc, bắc cầu hai tích và thay $2R$, $2R^2$"
t2["text"] = t2["text"].replace(
    r"$\bullet$\; Kết hợp trực tâm $H$: dùng thêm góc vuông $\widehat{ABQ} = 90^\circ$ để chứng minh $\triangle AEH \backsim \triangle ABQ$.",
    r"$\bullet$\; \textbf{Bắc cầu hai tích:} chứng minh hai cặp tam giác đồng dạng được hai hệ thức (1), (2) có chung một tích "
    r"(hoặc chung đoạn thẳng), rồi ghép (1), (2) ra hệ thức cần chứng minh.")
assert "Bắc cầu hai tích" in t2["text"]
st[1]["teacher_note"] = (r"Khoảng 7 phút: Chốt hai mảng trọng tâm của Phiếu 3: (1) mô hình đường kính phụ $AK = 2R$ sinh ra ngay 1 góc vuông "
                         r"($\widehat{ACK} = 90^\circ$) và 1 cặp góc nội tiếp cùng chắn cung ($\widehat{ABC} = \widehat{AKC}$), suy ra "
                         r"$AB \cdot AC = 2R \cdot AD$; (2) bắc cầu: góc tương ứng $\widehat{BAD} = \widehat{QAC}$ và ghép hai hệ thức tích qua tích trung gian.")

st[0]["teacher_note"] = st[0]["teacher_note"].replace("($AK, AQ, AT, BK, FP$)", "($AK$, $AQ$, $FP$, $PQ$)").replace(
    "hệ thức tích chứa $2R$ hoặc $2R^2$.", "hệ thức tích chứa $2R$, $2R^2$, kể cả bắc cầu hai tích.")
assert "$PQ$)" in st[0]["teacher_note"]
out = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
if "--ghi" in sys.argv:
    SEED.write_text(out)
    print("Đã ghi", SEED.relative_to(REPO))
else:
    for s in st:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                print(s["kind"], b["label"], b["level"], b["tier"], b["dang_id"], b["statement"][:90])
