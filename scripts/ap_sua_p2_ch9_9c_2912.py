#!/usr/bin/env python3
"""Áp bản sửa P2 ch.IX 9C (29/12/2026): 8 NB + 2 TH + 1 VD trên lớp, BTVN 2 NB + 2 TH + 1 VD.

Nguồn chữ: storage/gemini/xong/p2-2912-ch9-9c.json (Gemini soạn, Claude soát + vá dòng góc chung của bài VD BTVN).
Đọc bản sao lưu storage/thung-rac/2026-12-29-ch9-tich/phieu-2-…truoc-sua.json (KHÔNG đọc seed đang sửa ⇒ chạy lại được).
    .venv/bin/python scripts/ap_sua_p2_ch9_9c_2912.py
"""
import copy
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-2-goc-noi-tiep-dong-dang-he-thuc-tich.json"
GOC = REPO / "storage/thung-rac/2026-12-29-ch9-tich/phieu-2-goc-noi-tiep-dong-dang-he-thuc-tich.truoc-sua.json"
GEM = REPO / "storage/gemini/xong/p2-2912-ch9-9c.json"

d = json.loads(GOC.read_text(encoding="utf-8"))
k = json.loads(GEM.read_text(encoding="utf-8"))
k = {b["key"]: b for b in (k.get("ket_qua") or k.get("json") or k)["khoi"]}

old = {}
vidu = {}
for s in d["stages"]:
    for b in s["blocks"]:
        if b.get("type") == "problem":
            old[b["label"]] = b
        elif b.get("variant") == "example":
            n = b["text"].split(r"\textbf{Ví dụ ")[1][0]
            vidu[n] = b


def nb(label, dang, key, fig=None, cap=None, tu_soan=True, btvn=False):
    g = k[key]
    st = g["statement"]
    st = st.replace("ĐÚNG?", r"\textbf{ĐÚNG}?")
    st = st.replace(r"dây $AB$ không đi qua $O$, $P$ là điểm chính giữa", r"dây $AB$ không đi qua tâm $O$. Gọi $P$ là điểm chính giữa")
    st = st.replace(r"của cung lớn $AB$, đường kính $PQ$ cắt", r"của cung lớn $AB$; đường kính $PQ$ cắt")
    if tu_soan:
        st = st.replace("[NB] ", "[NB] [TỰ SOẠN] ", 1)
    b = {"type": "problem", "label": label, "level": 1, "tier": "btvn" if btvn else "onclass",
         "dang_id": dang, "statement": st, "solution": g["solution"]}
    if g["options"]:
        b["options"] = g["options"]
    b["answer"] = g["answer"]
    if fig:
        b["figure"] = {"tikz": fig, "caption": cap, "pos": "ben", "width": "0.28"}
        b["figure_given"] = True
    return b


def relabel(b, label, dang, **kw):
    b = copy.deepcopy(b)
    b["label"], b["dang_id"] = label, dang
    b.update(kw)
    return b


def doi_hinh(b, cu, moi):
    b = copy.deepcopy(b)
    for f in ("statement", "text"):
        if f in b:
            b[f] = b[f].replace(f"Hình {cu}", f"Hình {moi}")
    if "figure" in b:
        b["figure"]["caption"] = f"Hình {moi}"
    return b


VD2 = 'Vì $MC \\perp AB$ tại $M$ và $I, K \\in MC$ nên $\\widehat{AMI} = \\widehat{KMB} = [[fill:90^\\circ]]$.[[br]]Xét nửa đường tròn $(O)$ đường kính $AB$: $\\widehat{ADB} = [[fill:90^\\circ]]$ ([[fill:góc nội tiếp chắn nửa đường tròn]]).[[br]]$\\triangle ADB$ vuông tại $D$: $\\widehat{MAI} + \\widehat{KBM} = 90^\\circ$ ($I \\in AD$, $D \\in BK$).[[br]]$\\triangle KMB$ vuông tại $M$: $\\widehat{MKB} + \\widehat{KBM} = 90^\\circ$.[[br]]$\\Rightarrow \\widehat{MAI} = [[fill:\\widehat{MKB}]]$ ([[fill:cùng phụ với]] $\\widehat{KBM}$).[[br]]Xét $\\triangle AMI$ và $\\triangle KMB$ có: $\\widehat{AMI} = \\widehat{KMB} = 90^\\circ$;\\quad $\\widehat{MAI} = \\widehat{MKB}$.[[br]]$\\Rightarrow \\triangle AMI \\backsim [[fill:\\triangle KMB]]$ ([[fill:g.g]]) $\\Rightarrow \\dfrac{AM}{KM} = \\dfrac{[[fill:MI]]}{MB}$\\rule[-1.2ex]{0pt}{3.7ex}[[br]]$\\Rightarrow MI \\cdot MK = [[fill:AM \\cdot MB]]$.[[br]]Mà $M$ là trung điểm của $OA$ nên $AM = [[fill:\\dfrac{R}{2}]]$, $MB = MO + OB = [[fill:\\dfrac{3R}{2}]]$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]$\\Rightarrow MI \\cdot MK = \\dfrac{R}{2} \\cdot \\dfrac{3R}{2} = [[fill:\\dfrac{3R^2}{4}]]$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]Vậy $\\triangle AMI \\backsim [[fill:\\triangle KMB]]$ và $MI \\cdot MK = [[fill:\\dfrac{3R^2}{4}]]$.\\rule[-1.2ex]{0pt}{3.7ex}'

# ---------- NB trên lớp ----------
nb1 = nb("Bài 1.", "NB1", "nb1", k["nb1"]["tikz"], "Hình 1")
nb1["statement"] = nb1["statement"].replace("(như hình vẽ)", "(Hình 1)")
nb2 = relabel(old["Bài 2."], "Bài 2.", "NB2")
nb3 = doi_hinh(relabel(old["Bài 10."], "Bài 3.", "NB3", tier="onclass"), 7, 3)
nb3["options"][2] = r"$\widehat{ABK} = \widehat{BAK}$ (hai góc nội tiếp chắn hai cung bằng nhau $AK$ và $BK$)"
t3 = nb3["figure"]["tikz"]
t3 = t3.replace(r"\node[right=3pt] at (O) {$O$}", r"\node[below=2pt, inner sep=0pt] at (O) {$O$}")
# điểm D (giao AK, BC) không có trong đề Bài 3 ⇒ bỏ chấm + nhãn (không đổi toạ độ điểm nào khác)
t3 = t3.replace(r"\foreach \p in {O,A,B,C,K,D}", r"\foreach \p in {O,A,B,C,K}").replace(r"\node[above right=1pt] at (D) {$D$}", "")
assert "{$D$}" not in t3 and "{O,A,B,C,K}" in t3
nb3["figure"]["tikz"] = t3
nb4 = doi_hinh(relabel(old["Bài 3."], "Bài 4.", "NB4"), 3, 4)
nb5 = nb("Bài 5.", "NB5", "nb5")
nb5["options"] = [r"$45^\circ$", r"$60^\circ$", r"$90^\circ$", r"$180^\circ$"]
nb5["answer"] = "C"
nb5["statement"] = nb5["statement"].replace(r"Tính số đo $\widehat{BCE}$.", r"Số đo $\widehat{BCE}$ bằng")
nb5["solution"] = nb5["solution"].replace(r"Vậy $\widehat{BCE} = 90^\circ$.", "Vậy chọn C.")
nb6 = nb("Bài 6.", "NB6", "nb6")
nb7 = nb("Bài 7.", "NB7", "nb7")
nb8 = nb("Bài 8.", "NB8", "nb8")

# ---------- TH / VD trên lớp ----------
vd1 = doi_hinh(vidu["1"], 4, 5)
th1 = relabel(old["Bài 6."], "Bài 9.", "TH1")
vd2 = doi_hinh(vidu["2"], 5, 6)
t = vd2["text"]
t = t.replace(r"Chứng minh $\triangle AMI \backsim \triangle KMB$. [[nguon:",
              r"Chứng minh tam giác $AMI$ đồng dạng với tam giác $KMB$ và $MI \cdot MK = \dfrac{3R^2}{4}$. [[nguon:")
dau, _ = t.split(r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]")
vd2["text"] = dau + r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]" + VD2
assert "3R^2}{4}$. [[nguon:" in vd2["text"]
th2 = relabel(old["Bài 8."], "Bài 10.", "TH2")
vd3 = doi_hinh(vidu["3"], 6, 7)
vd3["text"] = vd3["text"].replace(r"\node[above right=3pt] at (O) {$O$}", r"\node[below right=2pt] at (O) {$O$}")
assert r"\node[below right=2pt] at (O)" in vd3["text"]
vd_1 = relabel(old["Bài 9."], "Bài 11.", "VD1")

# ---------- BTVN ----------
bt1 = nb("Bài 12.", "NB9", "bt_nb1", k["bt_nb1"]["tikz"], "Hình 8", btvn=True)
bt1["statement"] = bt1["statement"].replace("(như hình vẽ)", "(Hình 8)")
bt1["figure"]["tikz"] = bt1["figure"]["tikz"].replace(r"\node[below right=1pt] at (D) {$D$}", r"\node[above right=2pt, inner sep=0pt] at (D) {$D$}")
bt2 = nb("Bài 13.", "NB10", "bt_nb2", btvn=True)
bt4 = relabel(old["Bài 13."], "Bài 14.", "TH3", level=2)
bt4["statement"] = bt4["statement"].replace("[VD]", "[TH]")
# Bài VD BTVN: CK2 Hai Bà Trưng 2024–2025 IV.2b1 (ngân hàng xếp VD: góc nội tiếp chắn nửa đường tròn + hai góc cùng phụ).
# (Đề Cụm THCS công lập HN 2026–2027 đã bị P3 dùng song song ⇒ nhường, xem báo cáo.)
bt5 = relabel(old["Bài 12."], "Bài 15.", "VD2", level=3)
bt5["statement"] = bt5["statement"].replace("[TH]", "[VD]")
assert "[VD]" in bt5["statement"]

# ---------- lắp ----------
st = {s["kind"]: s for s in d["stages"]}
p1 = st["practice1"]
p1["teacher_note"] = (r"Khoảng 20 phút: HS làm 8 câu Nhận biết (Bài 1--8): ba cơ chế chuyển góc nội tiếp trong $(O)$ "
                      r"(cùng chắn cung, hai cung bằng nhau, góc chắn nửa đường tròn), hai chiều đồng dạng $\leftrightarrow$ hệ thức tích "
                      r"và hệ thức bình phương; GV chữa miệng.")
dich = copy.deepcopy(p1["blocks"][0])
dich["text"] = dich["text"].replace("Bài 9", "Bài 11")
p1["blocks"] = [dich, p1["blocks"][1], nb1, nb2, nb3, nb4, nb5, nb6, nb7, nb8]

p2 = st["practice2"]
p2["teacher_note"] = (r"Ví dụ 1 mẫu cho Bài 9 (góc chắn nửa đường tròn $90^\circ$ + góc chung suy đồng dạng, ra hệ thức tích); "
                      r"Ví dụ 2 mẫu cho Bài 10 (góc vuông, hai góc cùng phụ suy đồng dạng rồi tính tích theo $R$); "
                      r"Ví dụ 3 mẫu cho Bài 11 (dây vuông góc đường kính tạo hai cung bằng nhau suy hệ thức bình phương). "
                      r"Bài 9--11 HS tự vẽ hình vào vở và tự trình bày.")
hd_th, hd_vd = p2["blocks"][0], p2["blocks"][6]
p2["blocks"] = [hd_th, vd1, th1, vd2, th2, hd_vd, vd3, vd_1]

rf = st["reflection"]
rf["teacher_note"] = ("Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 12--15) in thành phiếu riêng, khoảng 40 phút; "
                      "Bài 14, 15 HS tự vẽ hình vào vở.")
rf["blocks"] = rf["blocks"][:2] + [bt1, bt2, bt4, bt5]

SEED.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Đã ghi", SEED.relative_to(REPO))
