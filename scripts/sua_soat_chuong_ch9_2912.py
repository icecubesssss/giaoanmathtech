"""Sửa ch.IX 9C theo soát toàn chương 29/12/2026 (Thầy chốt mục 1–20).

Chạy MỘT lần trên seed hiện tại (sao lưu *.truoc-soat-chuong.json ở storage/thung-rac/2026-12-29-ch9-tich/).
Chạy lại: khôi phục từ bản sao lưu rồi chạy (script tự làm nếu bản sao lưu đã có).
"""
import json, re, shutil
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
SEED = GOC / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
LUU = GOC / "storage/thung-rac/2026-12-29-ch9-tich"
P = {i: next(SEED.glob(f"phieu-{i}-*.json")) for i in range(1, 7)}
TM = SEED / "thuyet-minh.json"
KT = SEED / "de-kiem-tra.json"


def nap(p):
    luu = LUU / (p.stem + ".truoc-soat-chuong.json")
    if not luu.exists():
        shutil.copy(p, luu)
    return json.loads(luu.read_text())


def ghi(p, d):
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2))


def khoi(d, nhan):
    for st in d["stages"]:
        for b in st["blocks"]:
            if b.get("label") == nhan:
                return b
    raise KeyError(nhan)


def khoi_chua(d, chu):
    for st in d["stages"]:
        for b in st["blocks"]:
            if chu in json.dumps(b, ensure_ascii=False):
                return b
    raise KeyError(chu)


def stage(d, chu):
    return [s for s in d["stages"] if chu in s.get("title", "")][0]


def thay_moi_chuoi(x, cap):
    """Thay chữ trong mọi chuỗi (đệ quy)."""
    if isinstance(x, dict):
        return {k: thay_moi_chuoi(v, cap) for k, v in x.items()}
    if isinstance(x, list):
        return [thay_moi_chuoi(v, cap) for v in x]
    if isinstance(x, str):
        for a, b in cap:
            x = x.replace(a, b)
    return x


def doi_so_hinh(x, f):
    if isinstance(x, dict):
        return {k: doi_so_hinh(v, f) for k, v in x.items()}
    if isinstance(x, list):
        return [doi_so_hinh(v, f) for v in x]
    if isinstance(x, str):
        return re.sub(r"Hình (\d+)", lambda m: f"Hình {f(int(m.group(1)))}", x)
    return x


def bai(nhan, muc, tier, dang, de, giai, **them):
    b = {"type": "problem", "label": nhan, "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
         "dang_id": dang, "statement": de, "solution": giai}
    b.update(them)
    return b


def thay_khoi(d, nhan, moi):
    for st in d["stages"]:
        for i, b in enumerate(st["blocks"]):
            if b.get("label") == nhan:
                st["blocks"][i] = moi
                return
    raise KeyError(nhan)


IP = "\\interlinepenalty=10000 "

# ---------------------------------------------------------------- P1
def sua_p1(d):
    # mục 2: tên tứ giác tự cắt
    b = khoi_chua(d, "TH1: Cùng một phía")
    b["text"] = b["text"].replace("\\Rightarrow ABDC$ nội tiếp", "\\Rightarrow ABCD$ nội tiếp")
    # mục 13
    b = khoi(d, "Bài 4.")
    b["statement"] = b["statement"].replace(" chuẩn SGK Kết nối tri thức:", ":")
    # mục 1, 17, 18: Bài 6 gọn lại, đủ giả thiết cát tuyến, hình nhỏ, dời nhãn
    b = khoi(d, "Bài 6.")
    b["statement"] = ("[NB] Quan sát Hình 7 ($MA$, $MB$ là hai tiếp tuyến của $(O)$; $MCD$ là cát tuyến, "
                      "$I$ là trung điểm dây $CD$). Năm điểm $M, A, O, I, B$ cùng thuộc đường tròn nào?")
    b["options"] = ["Đường tròn đường kính $OM$", "Đường tròn đường kính $AB$", "Đường tròn $(O)$",
                    "Đường tròn đường kính $MI$"]
    b["answer"] = "A"
    b["solution"] = ("$MA \\perp OA$, $MB \\perp OB$ (tính chất tiếp tuyến) và $OI \\perp CD$ ($I$ là trung điểm dây $CD$)"
                     "[[br]]$\\Rightarrow \\triangle OAM$, $\\triangle OBM$, $\\triangle OIM$ lần lượt vuông tại $A$, $B$, $I$ "
                     "và có chung cạnh huyền $OM$.[[br]]Vậy năm điểm $M, A, O, I, B$ cùng thuộc đường tròn đường kính $OM$. Chọn A.")
    b["figure"]["pos"] = "ben"
    b["figure"]["width"] = "0.30"
    t = b["figure"]["tikz"]
    t = t.replace("\\node[above right=2pt] at (C) {$C$};", "\\node[above left=1pt] at (C) {$C$};")
    t = t.replace("\\node[above=2pt] at (I) {$I$};", "\\node[below=2pt] at (I) {$I$};")
    b["figure"]["tikz"] = t
    # mục 7: Bài 9 trùng đề gốc với KT Câu 7 -> Ngô Gia Tự đề 01
    b = khoi(d, "Bài 9.")
    b["statement"] = (IP + "[TH] Cho nửa đường tròn $(O)$, đường kính $AB$. Lấy điểm $D$ thuộc nửa đường tròn, điểm $C$ "
                      "thuộc cung $AD$; $AC$ cắt $BD$ tại $E$, $AD$ cắt $BC$ tại $H$. Chứng minh bốn điểm $C, H, D, E$ cùng "
                      "thuộc một đường tròn và tứ giác $CHDE$ nội tiếp. "
                      "[[nguon:HK2 THCS Ngô Gia Tự (Việt Hưng), 2025--2026, Đề 1, Bài 4.2a]]")
    b["solution"] = ("Vẽ hình đúng.[[br]]Xét nửa đường tròn $(O)$ đường kính $AB$: $\\widehat{ACB} = \\widehat{ADB} = 90^\\circ$ "
                     "(góc nội tiếp chắn nửa đường tròn).[[br]]Vì $H$ thuộc đoạn $BC$ nên $\\widehat{ACH} = 90^\\circ$."
                     "[[br]]$C$ nằm giữa $A$ và $E$ nên $\\widehat{ECH} = 180^\\circ - \\widehat{ACH} = 90^\\circ$ (hai góc kề bù)"
                     "[[br]]$\\Rightarrow \\triangle ECH$ vuông tại $C \\Rightarrow E, C, H$ cùng thuộc đường tròn đường kính $EH$."
                     "[[br]]Vì $H$ thuộc đoạn $AD$ nên $\\widehat{BDH} = 90^\\circ$."
                     "[[br]]$D$ nằm giữa $B$ và $E$ nên "
                     "$\\widehat{EDH} = 180^\\circ - \\widehat{BDH} = 90^\\circ$ (hai góc kề bù)"
                     "[[br]]$\\Rightarrow \\triangle EDH$ vuông tại $D \\Rightarrow E, D, H$ cùng thuộc đường tròn đường kính $EH$."
                     "[[br]]Vậy bốn điểm $C, H, D, E$ cùng thuộc đường tròn đường kính $EH$ và tứ giác $CHDE$ nội tiếp đường tròn đó.")
    # mục 18: nhãn K Bài 10 (dời sau khi soi nhan_hinh)


# ---------------------------------------------------------------- P2
TIKZ_VD2_P2 = (
    "\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
    "\\draw[ink] (1.6,0) arc (0:180:1.6);"
    "\\coordinate (A) at (-1.6,0);\\coordinate (B) at (1.6,0);\\coordinate (O) at (0,0);"
    "\\coordinate (M) at (-0.8,0);\\coordinate (C) at (-0.8,1.386);\\coordinate (I) at (-0.8,0.7);"
    "\\coordinate (D) at (0.212,1.586);\\coordinate (K) at (-0.8,2.743);"
    "\\draw[ink] (A)--(B) (M)--(K) (A)--(D) (B)--(K);"
    "\\draw[ink, line width=0.55pt] (-0.95,0) -- (-0.95,0.15) -- (-0.8,0.15);"
    "\\draw[ink, line width=0.55pt] (0.099,1.487) -- (0.198,1.374) -- (0.311,1.473);"
    "\\foreach \\p in {A,B,O,M,C,I,D,K}{\\fill[ink] (\\p) circle (1.2pt);}"
    "\\node[left=1pt] at (A) {$A$};\\node[right=1pt] at (B) {$B$};\\node[below=1pt] at (O) {$O$};"
    "\\node[below=1pt] at (M) {$M$};\\node[left=1pt] at (C) {$C$};\\node[left=1pt] at (I) {$I$};"
    "\\node[above right=1pt] at (D) {$D$};\\node[above=1pt] at (K) {$K$};"
    "\\end{tikzpicture}")


def vi_du(so, de, nguon, tikz, hinh, cao, loi_giai, rong=0.55):
    return ("\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{%.2f\\linewidth}"
            "\\vspace{0pt}\\textbf{Ví dụ %d.} %s [[nguon:%s]]\\end{minipage}\\hfill\\begin{minipage}[t]{%.2f\\linewidth}"
            "\\vspace{0pt}\\centering\\adjustbox{width=0.95\\linewidth,max totalheight=%.1fcm}{%s}\\par\\vspace{2pt}"
            "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
            "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 {\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]%s"
            % (rong, so, de, nguon, 0.97 - rong, cao, tikz, hinh, loi_giai))


def sua_p2(d):
    # KTBC: bỏ hai cung bằng nhau
    b = khoi_chua(d, "Nhắc lại kiến thức đã học:")
    t = b["text"]
    t = t.replace(" hoặc chắn hai cung bằng nhau thì bằng nhau", " thì bằng nhau")
    t = re.sub(r"\[\[br\]\]\$\\bullet\$\\; \\textbf\{Dây vuông góc đường kính.*?\\stackrel\{\\frown\}\{AN\}\$\.", "", t)
    assert "AN}$" not in t and "cung bằng nhau" not in t, t
    b["text"] = t
    # phương pháp: thêm cùng phụ
    b = khoi_chua(d, "2. Phương pháp chứng minh hệ thức tích")
    b["text"] = (b["text"].replace("Tìm cặp góc thứ hai: hai góc nội tiếp cùng chắn một cung.",
                                   "Tìm cặp góc thứ hai: hai góc nội tiếp cùng chắn một cung, hoặc hai góc cùng phụ với một góc.")
                 .replace("Góc 2: cùng\\\\chắn một cung", "Góc 2: cùng chắn\\\\cung / cùng phụ"))
    assert "cùng phụ với một góc" in b["text"] and "cung / cùng phụ" in b["text"]
    # đích
    b = khoi_chua(d, "Đích của buổi học")
    b["text"] = ("\\textbf{Đích của buổi học:} làm được Bài 10 (dùng góc nội tiếp chắn nửa đường tròn và hai góc cùng phụ "
                 "với một góc để chứng minh hai tam giác đồng dạng (g.g), suy ra hệ thức tích $KA \\cdot KB = KH \\cdot KD$).")
    # Ví dụ 2 mới: Trưng Vương GK2 2024–2025
    b = khoi_chua(d, "\\textbf{Ví dụ 2.}")
    de = ("Cho nửa đường tròn $(O; R)$, đường kính $AB$ và điểm $M$ là trung điểm của đoạn $OA$. Đường thẳng qua $M$ và "
          "vuông góc với $AB$ cắt nửa đường tròn $(O)$ tại $C$. Lấy điểm $I$ bất kì thuộc đoạn $MC$. Tia $AI$ cắt nửa đường "
          "tròn $(O)$ tại điểm thứ hai $D$. Tia $MC$ cắt tia $BD$ tại $K$ (Hình 4). Chứng minh "
          "$\\triangle AMI \\backsim \\triangle KMB$ và $MI \\cdot MK = \\dfrac{3R^2}{4}$.")
    lg = ("Xét nửa đường tròn $(O)$ đường kính $AB$: $\\widehat{ADB} = [[fill:90^\\circ]]$ ([[fill:góc nội tiếp chắn nửa đường tròn]])."
          "[[br]]Vì $MK \\perp AB$ tại $M$ nên $\\widehat{AMI} = \\widehat{KMB} = [[fill:90^\\circ]]$."
          "[[br]]Xét $\\triangle ADB$ vuông tại $D$: $\\widehat{DAB} + \\widehat{ABD} = 90^\\circ$; "
          "xét $\\triangle KMB$ vuông tại $M$: $\\widehat{MKB} + \\widehat{MBK} = 90^\\circ$."
          "[[br]]Mà $\\widehat{MBK} = \\widehat{ABD}$ ($M \\in BA$, $D \\in BK$) nên $\\widehat{DAB} = \\widehat{MKB}$ "
          "([[fill:cùng phụ]] với $\\widehat{ABD}$), hay $\\widehat{MAI} = \\widehat{MKB}$ ($I \\in AD$, $M \\in AB$)."
          "[[br]]Xét $\\triangle AMI$ và $\\triangle KMB$ có: $\\widehat{AMI} = \\widehat{KMB} = 90^\\circ$;\\quad "
          "$\\widehat{MAI} = [[fill:\\widehat{MKB}]]$ (chứng minh trên)."
          "[[br]]$\\Rightarrow \\triangle AMI \\backsim [[fill:\\triangle KMB]]$ ([[fill:g.g]]) "
          "$\\Rightarrow \\dfrac{MA}{[[fill:MK]]} = \\dfrac{[[fill:MI]]}{MB}$\\rule[-1.2ex]{0pt}{3.7ex}"
          "[[br]]$\\Rightarrow MI \\cdot MK = [[fill:MA \\cdot MB]]$."
          "[[br]]Vì $M$ là trung điểm của $OA$ nên $MA = [[fill:\\dfrac{R}{2}]]$ và $MB = MO + OB = [[fill:\\dfrac{3R}{2}]]$."
          "\\rule[-1.2ex]{0pt}{3.7ex}[[br]]Vậy $MI \\cdot MK = \\dfrac{R}{2} \\cdot \\dfrac{3R}{2} = [[fill:\\dfrac{3R^2}{4}]]$.")
    b["text"] = vi_du(2, de, "GK2 THCS Trưng Vương, 2024--2025, Bài IV.2b", TIKZ_VD2_P2, 4, 3.6, lg)
    # Bài 10 (đích) <- Hai Bà Trưng (đang là Bài 15)
    hbt = dict(khoi(d, "Bài 15."))
    hbt.update(label="Bài 10.", tier="onclass", dang_id="VD1")
    thay_khoi(d, "Bài 10.", hbt)
    # Bài 15 (BTVN VD) <- Lê Hồng Phong
    moi = bai("Bài 15.", "VD", "btvn", "VD2",
              IP + "[VD] Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$ và có đường cao $AD$. Gọi $M$ là chân đường vuông góc "
              "hạ từ điểm $O$ đến đường thẳng $BC$. Kẻ đường cao $BF$ của tam giác $ABC$. Gọi $I$ là trung điểm của đoạn thẳng "
              "$CF$. Chứng minh $CA \\cdot CI = CD \\cdot CM$. "
              "[[nguon:CK2 THCS Lê Hồng Phong (Hà Đông), 2025--2026, Bài V.2b]]",
              "Vẽ hình đúng.[[br]]Xét $\\triangle OBC$ có $OB = OC$ (bán kính) nên $\\triangle OBC$ cân tại $O$."
              "[[br]]Mà $OM \\perp BC$ tại $M$ nên $OM$ là đường cao đồng thời là đường trung tuyến của $\\triangle OBC$."
              "[[br]]$\\Rightarrow M$ là trung điểm của $BC \\Rightarrow CB = 2CM$."
              "[[br]]$I$ là trung điểm của $CF \\Rightarrow CF = 2CI$."
              "[[br]]Vì $AD$, $BF$ là các đường cao của $\\triangle ABC$ nên $\\widehat{CDA} = \\widehat{CFB} = 90^\\circ$."
              "[[br]]Xét $\\triangle CDA$ và $\\triangle CFB$ có: $\\widehat{CDA} = \\widehat{CFB} = 90^\\circ$;\\quad "
              "$\\widehat{ACB}$ là góc chung.[[br]]$\\Rightarrow \\triangle CDA \\backsim \\triangle CFB$ (g.g) "
              "$\\Rightarrow \\dfrac{CD}{CF} = \\dfrac{CA}{CB}$\\rule[-1.2ex]{0pt}{3.7ex}"
              "[[br]]$\\Rightarrow CD \\cdot CB = CF \\cdot CA$."
              "[[br]]$\\Rightarrow CD \\cdot 2CM = 2CI \\cdot CA$.[[br]]Vậy $CA \\cdot CI = CD \\cdot CM$.",
              draw=True)
    thay_khoi(d, "Bài 15.", moi)
    # sơ đồ tư duy
    for st in d["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "mindmap":
                b.update(thay_moi_chuoi(b, [("Cùng chắn 1 cung / 2 cung bằng nhau thì", "Cùng chắn 1 cung thì")]))
    cap = [("(cùng chắn cung, chắn hai cung bằng nhau, chắn nửa đường tròn)", "(cùng chắn một cung, chắn nửa đường tròn, hai góc cùng phụ)"),
           ("(1) ba cơ chế chuyển góc nội tiếp trong $(O)$ (cùng chắn cung, chắn hai cung bằng nhau từ dây vuông góc đường kính "
            "hoặc điểm chính giữa cung, góc chắn nửa đường tròn $90^\\circ$)",
            "(1) các cách có cặp góc bằng nhau trong $(O)$ (cùng chắn một cung, góc chắn nửa đường tròn $90^\\circ$, hai góc cùng phụ)"),
           ("ba cơ chế chuyển góc nội tiếp trong $(O)$ (cùng chắn cung, hai cung bằng nhau, góc chắn nửa đường tròn)",
            "các cách có cặp góc bằng nhau trong $(O)$ (cùng chắn cung, góc chắn nửa đường tròn, hai góc cùng phụ)"),
           ("Ví dụ 2 mẫu cho Bài 10 (dây vuông góc đường kính tạo hai cung bằng nhau suy hệ thức bình phương)",
            "Ví dụ 2 mẫu cho Bài 10 (góc chắn nửa đường tròn + hai góc cùng phụ suy đồng dạng, ra hệ thức tích)")]
    d["stages"] = thay_moi_chuoi(d["stages"], cap)


# ---------------------------------------------------------------- P3
def sua_p3(d, p2):
    # mục 9: KTBC ôn kiến thức P2, không trùng NB Bài 1–2 (hình lấy từ P2 Bài 4)
    hinh = khoi(p2, "Bài 4.")["figure"]["tikz"]
    st = stage(d, "Khám phá")
    b = [x for x in st["blocks"] if x["type"] == "opener"][0]
    b["text"] = ("Quan sát hình bên (nửa đường tròn $(O)$ đường kính $AB$, $C$ thuộc nửa đường tròn, $CH \\perp AB$ tại $H$) "
                 "và trả lời nhanh:[[br]]1) $\\widehat{ACB}$ bằng bao nhiêu độ? Vì sao?[[br]]2) Hai tam giác $ACH$ và $ABC$ "
                 "có những cặp góc nào bằng nhau?[[br]]3) Từ $\\triangle ACH \\backsim \\triangle ABC$, viết hệ thức tích "
                 "liên hệ $AC$, $AH$, $AB$.")
    b["tikz"] = hinh
    st["teacher_note"] = ("Thời lượng: 3--5 phút.[[br]]1) $\\widehat{ACB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn). "
                          "2) $\\widehat{AHC} = \\widehat{ACB} = 90^\\circ$ và $\\widehat{CAH} = \\widehat{BAC}$ (góc chung). "
                          "3) $\\dfrac{AC}{AB} = \\dfrac{AH}{AC} \\Rightarrow AC^2 = AH \\cdot AB$.[[br]]Dẫn vào bài: hôm nay "
                          "đề không có sẵn góc vuông thì ta kẻ thêm đường kính để tạo góc vuông và thay độ dài $2R$.")
    # phương pháp: thêm cùng phụ
    b = khoi_chua(d, "1. Phương pháp chứng minh hệ thức tích")
    b["text"] = b["text"].replace("Tìm cặp góc thứ hai: hai góc nội tiếp cùng chắn một cung.",
                                  "Tìm cặp góc thứ hai: hai góc nội tiếp cùng chắn một cung (hoặc cùng phụ với một góc).")
    assert "cùng phụ với một góc" in b["text"]
    # mục 8: Bài 14 bối cảnh khác (tiếp tuyến) — Văn Điển
    thay_khoi(d, "Bài 14.", bai(
        "Bài 14.", "TH", "btvn", "TH3",
        IP + "[TH] Cho nửa đường tròn $(O)$, đường kính $AB$, $D$ là điểm thuộc nửa đường tròn sao cho $AD < BD$. Vẽ tiếp tuyến "
        "$Bx$ của nửa đường tròn $(O)$. Kẻ tiếp tuyến của $(O)$ tại $D$, tiếp tuyến này cắt $Bx$ tại $C$. $AC$ cắt $(O)$ tại "
        "$M$ ($M \\ne A$). Chứng minh $AM \\cdot AC = AB^2$. "
        "[[nguon:CK2 THCS Thị trấn Văn Điển (Thanh Trì), 2024--2025, Đề 2, Bài IV.2b]]",
        "Vẽ hình đúng.[[br]]Xét $(O)$ đường kính $AB$: $\\widehat{AMB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn)."
        "[[br]]Vì $Bx$ là tiếp tuyến của $(O)$ tại $B$ và $C \\in Bx$ nên $CB \\perp AB \\Rightarrow \\widehat{ABC} = 90^\\circ$."
        "[[br]]Xét $\\triangle AMB$ và $\\triangle ABC$ có:[[br]]$\\widehat{AMB} = \\widehat{ABC} = 90^\\circ$;\\quad "
        "$\\widehat{MAB} = \\widehat{BAC}$ (góc chung, vì $M \\in AC$)."
        "[[br]]$\\Rightarrow \\triangle AMB \\backsim \\triangle ABC$ (g.g) $\\Rightarrow \\dfrac{AM}{AB} = \\dfrac{AB}{AC}$"
        "\\rule[-1.2ex]{0pt}{3.7ex}[[br]]$\\Rightarrow AM \\cdot AC = AB^2$.[[br]]Vậy $AM \\cdot AC = AB^2$.",
        draw=True))
    # mục 6 + 20: Bài 15 HS tự kẻ đường kính phụ
    thay_khoi(d, "Bài 15.", bai(
        "Bài 15.", "VD", "btvn", "VD2",
        IP + "[VD] Cho đường tròn $(O; R)$ và dây $BC$ cố định không đi qua tâm $O$. Gọi $A$ là một điểm bất kì trên cung lớn "
        "$BC$ ($A$ khác $B$ và $C$) sao cho tam giác $ABC$ nhọn ($AB < AC$). Kẻ đường cao $AD$ của tam giác $ABC$. "
        "Chứng minh $AB \\cdot AC = 2R \\cdot AD$. "
        "[[nguon:CK2 THCS Thăng Long (Giảng Võ), 2025--2026, Câu IV.2b (chỉnh: bỏ dữ kiện kẻ đường kính)]]",
        "Vẽ hình đúng.[[br]]Kẻ đường kính $AK$ của đường tròn $(O)$ (đường kính phụ) $\\Rightarrow AK = 2R$."
        "[[br]]Xét $(O)$ đường kính $AK$: $\\widehat{ACK} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn)."
        "[[br]]$AD$ là đường cao của $\\triangle ABC \\Rightarrow \\widehat{ADB} = 90^\\circ$."
        "[[br]]Xét $(O)$: $\\widehat{ABC} = \\widehat{AKC}$ (hai góc nội tiếp cùng chắn cung $AC$), hay "
        "$\\widehat{ABD} = \\widehat{AKC}$ (vì $D \\in BC$)."
        "[[br]]Xét $\\triangle ADB$ và $\\triangle ACK$ có: $\\widehat{ADB} = \\widehat{ACK} = 90^\\circ$;\\quad "
        "$\\widehat{ABD} = \\widehat{AKC}$ (chứng minh trên)."
        "[[br]]$\\Rightarrow \\triangle ADB \\backsim \\triangle ACK$ (g.g) $\\Rightarrow \\dfrac{AB}{AK} = \\dfrac{AD}{AC}$"
        "\\rule[-1.2ex]{0pt}{3.7ex}[[br]]$\\Rightarrow AB \\cdot AC = AK \\cdot AD = 2R \\cdot AD$."
        "[[br]]Vậy $AB \\cdot AC = 2R \\cdot AD$.",
        draw=True))
    st = stage(d, "Tổng kết")
    st["teacher_note"] += (" Bài 15 đề không cho sẵn đường kính: HS phải tự nhận ra thiếu góc vuông và $2R$ "
                           "$\\Rightarrow$ kẻ đường kính $AK$ (bước B4 của phương pháp).")


# ---------------------------------------------------------------- P4
def sua_p4(d):
    # mục 3: Bài 9 thay đề (bài cũ phụ thuộc hình: E có thể ngoài đoạn BC)
    thay_khoi(d, "Bài 9.", bai(
        "Bài 9.", "TH", "onclass", "TH2",
        IP + "[TH] Cho nửa đường tròn tâm $O$, đường kính $AB = 2R$. Lấy điểm $C$ thuộc đường tròn $(O)$ ($C$ không trùng với "
        "$A$, $B$). Kẻ $CH$ vuông góc với $AB$ ($H \\in AB$), $HM$ vuông góc với $AC$ ($M \\in AC$), $HN$ vuông góc với $BC$ "
        "($N \\in BC$); biết tứ giác $CMHN$ nội tiếp. Chứng minh $\\triangle NMC \\backsim \\triangle ABC$. "
        "[[nguon:HK2 THCS Chu Văn An (Tây Hồ), 2024--2025, Bài IV.2b]]",
        "Vẽ hình đúng.[[br]]Xét đường tròn ngoại tiếp tứ giác nội tiếp $CMHN$, ta có $\\widehat{CNM} = \\widehat{CHM}$ "
        "(hai góc nội tiếp cùng chắn cung $CM$).[[br]]Xét $\\triangle CMH$ vuông tại $M$: $\\widehat{CHM} + \\widehat{HCM} = 90^\\circ$; "
        "xét $\\triangle CHA$ vuông tại $H$: $\\widehat{CAH} + \\widehat{HCA} = 90^\\circ$."
        "[[br]]Vì $M$ thuộc đoạn $AC$ nên $\\widehat{HCM} = \\widehat{HCA} \\Rightarrow \\widehat{CHM} = \\widehat{CAH}$ "
        "(cùng phụ với $\\widehat{HCA}$), hay $\\widehat{CHM} = \\widehat{CAB}$ (vì $H \\in AB$)."
        "[[br]]$\\Rightarrow \\widehat{CNM} = \\widehat{CAB}$."
        "[[br]]Xét $\\triangle NMC$ và $\\triangle ABC$ có: $\\widehat{MCN} = \\widehat{BCA}$ (góc chung) và "
        "$\\widehat{CNM} = \\widehat{CAB}$ (chứng minh trên).[[br]]Vậy $\\triangle NMC \\backsim \\triangle ABC$ (g-g).",
        draw=True))
    # mục 10: Bài 11 đổi bối cảnh — góc ngoài, không hình
    b = khoi(d, "Bài 11.")
    b["statement"] = ("[NB] Cho tứ giác $MNPQ$ nội tiếp đường tròn $(O)$. Vẽ tia $Nx$ là tia đối của tia $NM$. "
                      "Góc $\\widehat{PNx}$ bằng góc nào sau đây?")
    b["options"] = ["$\\widehat{MQP}$", "$\\widehat{NPQ}$", "$\\widehat{MNP}$", "$\\widehat{NMQ}$"]
    b["answer"] = "A"
    b["solution"] = ("Vì tứ giác $MNPQ$ nội tiếp nên $\\widehat{MNP} + \\widehat{MQP} = 180^\\circ$ (tổng hai góc đối)."
                     "[[br]]Mà $\\widehat{PNx} + \\widehat{MNP} = 180^\\circ$ (hai góc kề bù)."
                     "[[br]]$\\Rightarrow \\widehat{PNx} = \\widehat{MQP}$ (góc ngoài bằng góc trong ở đỉnh đối diện). Vậy chọn A.")
    for k in ("figure", "figure_given"):
        b.pop(k, None)
    # mục 16: Bài 7 không vắt trang
    b = khoi(d, "Bài 7.")
    if not b["statement"].startswith("\\interlinepenalty"):
        b["statement"] = IP + b["statement"]
    cap = [("Đổi tên góc trùng tia ôn ở BTVN (Bài 13).", "Viết góc theo tia trùng nhau (nêu điểm nằm giữa) ôn ở BTVN (Bài 13)."),
           ("đổi tên tia", "tia trùng nhau (nêu điểm nằm giữa)")]
    d["stages"] = thay_moi_chuoi(d["stages"], cap)


# ---------------------------------------------------------------- P5
def sua_p5(d):
    # mục 10: Bài 6 bối cảnh tam giác có hai đường cao, bỏ hình
    b = khoi(d, "Bài 6.")
    b["statement"] = ("[NB] Cho tam giác $ABC$ nhọn có hai đường cao $BE$, $CF$. Nhận định nào sau đây là \\textbf{đúng}?")
    b["options"] = ["$\\widehat{BEF} = \\widehat{BCF}$", "$\\widehat{BEF} = \\widehat{BFE}$", "$\\widehat{BEF} = \\widehat{ECB}$",
                    "$\\widehat{BEF} = \\widehat{AFE}$"]
    b["answer"] = "A"
    b["solution"] = ("$\\widehat{BEC} = \\widehat{BFC} = 90^\\circ \\Rightarrow$ tứ giác $BFEC$ nội tiếp đường tròn đường kính $BC$."
                     "[[br]]Xét đường tròn đó: $\\widehat{BEF} = \\widehat{BCF}$ (hai góc nội tiếp cùng chắn cung $BF$). Vậy chọn A.")
    for k in ("figure", "figure_given"):
        b.pop(k, None)
    # Bài 7: hai tam giác vuông chung cạnh huyền, hỏi khẳng định sai
    b = khoi(d, "Bài 7.")
    b["statement"] = ("[NB] Cho $\\triangle AHC$ vuông tại $H$ và $\\triangle AMC$ vuông tại $M$, hai điểm $H$, $M$ nằm cùng "
                      "phía đối với đường thẳng $AC$ (Hình 4). Khẳng định nào sau đây là \\textbf{sai}?")
    b["options"] = ["Bốn điểm $A, H, M, C$ cùng thuộc đường tròn đường kính $AC$", "$\\widehat{AMH} = \\widehat{ACH}$",
                    "$\\widehat{HAM} = \\widehat{HCM}$", "$\\widehat{AMH} = \\widehat{AHM}$"]
    b["answer"] = "D"
    b["solution"] = ("$\\triangle AHC$ vuông tại $H$, $\\triangle AMC$ vuông tại $M$ chung cạnh huyền $AC \\Rightarrow A, H, M, C$ "
                     "cùng thuộc đường tròn đường kính $AC$ (A đúng).[[br]]Trong đường tròn đó: $\\widehat{AMH} = \\widehat{ACH}$ "
                     "(cùng chắn cung $AH$, B đúng); $\\widehat{HAM} = \\widehat{HCM}$ (cùng chắn cung $HM$, C đúng)."
                     "[[br]]$\\widehat{AMH}$ và $\\widehat{AHM}$ không chắn cùng một cung nên không suy ra bằng nhau (D sai). Vậy chọn D.")
    # mục 12: Bài 8 hỏi thẳng
    b = khoi(d, "Bài 8.")
    b["statement"] = ("[NB] Cho điểm $F$ nằm giữa $C$ và $Q$, điểm $E$ nằm giữa $B$ và $P$. "
                      "Nhận định nào sau đây là \\textbf{đúng}?")
    # Bài 14: điền khuyết trong bối cảnh đề thi (phục vụ Bài 17)
    b = khoi(d, "Bài 14.")
    b["statement"] = ("[NB] Cho tam giác $ABC$ có đường cao $AH$; $M$, $N$ lần lượt là hình chiếu của $H$ trên $AB$, $AC$ "
                      "(Hình 9). Điền vào chỗ trống:[[br]]Vì $\\widehat{AMH} = \\widehat{ANH} = 90^\\circ$ nên tứ giác $AMHN$ "
                      "nội tiếp đường tròn đường kính [[blank:1.0cm]].[[br]]Xét đường tròn đó: $\\widehat{ANM} =$ [[blank:1.4cm]] "
                      "(hai góc nội tiếp cùng chắn cung [[blank:1.0cm]]).")
    b["solution"] = ("Vì $\\widehat{AMH} = \\widehat{ANH} = 90^\\circ$ nên tứ giác $AMHN$ nội tiếp đường tròn đường kính $AH$."
                     "[[br]]Xét đường tròn đó: $\\widehat{ANM} = \\widehat{AHM}$ (hai góc nội tiếp cùng chắn cung $AM$).")
    b.pop("options", None)
    b.pop("answer", None)
    # bỏ Hình 3 (Bài 6) => đánh lại số hình
    d["stages"] = doi_so_hinh(d["stages"], lambda k: k - 1 if k >= 4 else k)
    cap = [("Đổi tên góc: nêu điểm [[blank:1.4cm]]", "Tia trùng nhau: nêu điểm [[blank:1.4cm]]"),
           ("$\\bullet$\\; Đổi tên góc (ví dụ $\\widehat{BCF} = \\widehat{BCQ}$) nhưng quên giải thích điểm nằm giữa ($F$ nằm giữa $C$ và $Q$).",
            "$\\bullet$\\; Viết $\\widehat{BCF} = \\widehat{BCQ}$ nhưng quên nêu lí do: $F$ nằm giữa $C$ và $Q$ (hai tia $CF$, $CQ$ trùng nhau)."),
           ("đổi tên góc trùng tia và chốt đồng vị + cát tuyến (Bài 8--9)",
            "nêu điểm nằm giữa để viết góc theo tia trùng nhau, chốt đồng vị + cát tuyến (Bài 8--9)"),
           ("đổi tên tia", "tia trùng nhau (nêu điểm nằm giữa)")]
    d["stages"] = thay_moi_chuoi(d["stages"], cap)


# ---------------------------------------------------------------- P6
def sua_p6(d):
    b = khoi(d, "Bài 3.")
    b["statement"] = b["statement"].replace("\\dfrac{PQ}{PM} = \\dfrac{RS}{RN}", "\\dfrac{PQ}{RS} = \\dfrac{PM}{RN}")
    assert "\\dfrac{PQ}{RS}" in b["statement"]
    b = khoi_chua(d, "DẠNG. Bài hình tổng hợp")
    t = b["text"]
    i = t.index("$\\bullet$\\; \\textbf{Hệ thức tích:}")
    b["text"] = t[:i] + ("$\\bullet$\\; \\textbf{Hệ thức tích (phương pháp chung):} tích $\\Rightarrow$ tỉ lệ thức "
                         "($a \\cdot b = c \\cdot d \\Rightarrow \\dfrac{a}{c} = \\dfrac{d}{b}$) $\\Rightarrow$ ghép hai tam giác "
                         "$\\Rightarrow$ góc 1 (vuông, chung, đối đỉnh) $\\Rightarrow$ góc 2 (cùng chắn một cung trong $(O)$ hoặc "
                         "chuyển qua tứ giác nội tiếp; thiếu góc vuông thì kẻ đường kính phụ) $\\Rightarrow$ đồng dạng (g.g).")
    # mục 11: Bài 9 khác mô hình P4 Bài 10 — Sở HN minh họa 2025
    thay_khoi(d, "Bài 9.", bai(
        "Bài 9.", "VD", "btvn", "VD2",
        "[VD] Cho đường tròn $(O)$ có hai đường kính $AB$ và $MN$ vuông góc với nhau. Trên tia đối của tia $MA$ lấy điểm $C$ "
        "khác điểm $M$. Gọi $H$ là chân đường vuông góc kẻ từ điểm $M$ đến đường thẳng $BC$; biết bốn điểm $O$, $M$, $H$, $B$ "
        "cùng thuộc một đường tròn. Chứng minh $\\widehat{MHO} = \\widehat{MNA}$. "
        "[[nguon:Đề minh họa tuyển sinh lớp 10 Sở GD\\&ĐT Hà Nội 2025, Bài IV.2b]]",
        "Vẽ hình đúng.[[br]]Vì bốn điểm $O$, $M$, $H$, $B$ cùng thuộc một đường tròn nên tứ giác $OMHB$ nội tiếp."
        "[[br]]Xét đường tròn ngoại tiếp tứ giác $OMHB$: $\\widehat{MHO} = \\widehat{MBO}$ (hai góc nội tiếp cùng chắn cung $MO$)."
        "[[br]]Vì $O$ thuộc đoạn $AB$ nên $\\widehat{MBO} = \\widehat{MBA}$."
        "[[br]]Xét $(O)$: $\\widehat{MBA} = \\widehat{MNA}$ (hai góc nội tiếp cùng chắn cung $MA$)."
        "[[br]]Vậy $\\widehat{MHO} = \\widehat{MNA}$.",
        draw=True))


# ---------------------------------------------------------------- TM
def sua_tm(d):
    ph = d["phieu"]

    def dong(i, ref):
        for r in ph[i]["rows"]:
            if ref in r["source_refs"]:
                return r
        raise KeyError((i, ref))

    r = dong(0, "tu-soan-p1-nb6")
    r["dang"] = ("[TỰ SOẠN] Hai tiếp tuyến $MA, MB$, cát tuyến $MCD$, $I$ trung điểm $CD$ (Hình 7): ba tam giác vuông chung "
                 "cạnh huyền $OM$ $\\Rightarrow$ năm điểm $M, A, O, I, B$ cùng thuộc đường tròn đường kính $OM$ (trắc nghiệm).")
    r = dong(0, "ck2-hoai-duc-2024-IV2")
    r["dang"] = ("Bài TH3 (khác phía — góc kề bù với góc chắn nửa đường tròn): nửa đường tròn đường kính $AB$, $AC \\cap BD = E$, "
                 "$AD \\cap BC = H$, chứng minh $C, H, D, E$ cùng thuộc một đường tròn và $CHDE$ nội tiếp "
                 "(HK2 THCS Ngô Gia Tự (Việt Hưng) 2025--2026, Đề 1, Bài 4.2a). Thay đề Hoài Đức để không trùng đề KT Câu 7.")
    r["source_refs"] = ["ck2-ngo-gia-tu-2025-d1-4-2"]

    ph[1]["dich"] = ("Dòng 14: Nửa đường tròn đường kính $AB$, $HK \\perp AB$, dùng hai góc cùng phụ chứng minh "
                     "$KA \\cdot KB = KH \\cdot KD$ (CK2 Phòng GD\\&ĐT Hai Bà Trưng 2024--2025, Bài IV.2b).")
    r = dong(1, "v10-chuong-my-l4-2025-IV2")
    r["dang"] = ("Ví dụ (VD — hai góc cùng phụ $+$ thay độ dài theo $R$): nửa đường tròn $(O; R)$, $M$ trung điểm $OA$, "
                 "chứng minh $\\triangle AMI \\backsim \\triangle KMB$ và $MI \\cdot MK = \\dfrac{3R^2}{4}$ (GK2 THCS Trưng Vương "
                 "2024--2025, Bài IV.2b). Bài (VD — hai góc cùng phụ): nửa đường tròn đường kính $AB$, $HK \\perp AB$, chứng minh "
                 "$KA \\cdot KB = KH \\cdot KD$ (CK2 Phòng GD\\&ĐT Hai Bà Trưng 2024--2025, Bài IV.2b).")
    r["source_refs"] = ["gk2-trung-vuong-2024-IV2", "ck2-hai-ba-trung-2024-IV2"]
    r = [x for x in ph[1]["rows"] if x["source_refs"] == ["ck2-hai-ba-trung-2024-IV2"]][0]
    r["dang"] = ("BTVN (VD — góc vuông $+$ góc chung, thay trung điểm): $OM \\perp BC$, $I$ trung điểm $CF$, chứng minh "
                 "$CA \\cdot CI = CD \\cdot CM$ (CK2 THCS Lê Hồng Phong (Hà Đông) 2025--2026, Bài V.2b).")
    r["source_refs"] = ["ck2-le-hong-phong-2025-V2"]

    r = dong(2, "ck2-thang-long-2025-IV2")
    r["dang"] = ("BTVN (TH — tiếp tuyến tạo góc vuông $+$ góc chắn nửa đường tròn): tiếp tuyến $Bx$, $AC$ cắt $(O)$ tại $M$, "
                 "chứng minh $AM \\cdot AC = AB^2$ (CK2 THCS Thị trấn Văn Điển 2024--2025, Đề 2, Bài IV.2b).")
    r["source_refs"] = ["ck2-van-dien-2024-IV2"]
    r = dong(2, "v10-cum-thcs-cong-lap-2026-IV2")
    r["dang"] = ("BTVN (VD — HS tự kẻ đường kính phụ) [TỰ SOẠN — chỉnh đề]: $\\triangle ABC$ nhọn nội tiếp $(O; R)$, đường cao "
                 "$AD$, chứng minh $AB \\cdot AC = 2R \\cdot AD$ (chỉnh từ CK2 THCS Thăng Long 2025--2026, Câu IV.2b: bỏ dữ kiện "
                 "kẻ đường kính $AK$ để HS tự quyết định kẻ theo bước B4).")
    r["source_refs"] = ["ck2-thang-long-2025-IV2"]

    r = dong(3, "gk2-mai-dich-2025-4-2")
    r["dang"] = ("Bài (TH — chuyển góc qua tứ giác nội tiếp $+$ cùng phụ): $CMHN$ nội tiếp, chứng minh "
                 "$\\triangle NMC \\backsim \\triangle ABC$ (HK2 THCS Chu Văn An (Tây Hồ) 2024--2025, Bài IV.2b). Thay đề Mai Dịch "
                 "vì lời giải cũ phụ thuộc vị trí $E$ trên đoạn $BC$.")
    r["source_refs"] = ["ck2-chu-van-an-2024-IV2"]
    r = dong(3, "tu-soan-p4t3-btvn1")
    r["dang"] = ("BTVN [TỰ SOẠN]: Góc ngoài của tứ giác nội tiếp $MNPQ$ (tia $Nx$ đối tia $NM$) bằng góc trong ở đỉnh đối diện "
                 "$\\widehat{MQP}$ (không hình).")
    r = dong(3, "tu-soan-p4t3-nb4")
    r["dang"] = "BTVN [TỰ SOẠN] Viết góc theo tia trùng nhau khi $B$ nằm giữa $K$ và $C$ ($\\widehat{KCE} = \\widehat{BCE}$)."

    r = dong(4, "tu-soan-p4-nb6")
    r["dang"] = ("[TỰ SOẠN] Tam giác $ABC$ có hai đường cao $BE$, $CF$ (không hình): nhận ra $BFEC$ nội tiếp rồi chọn "
                 "$\\widehat{BEF} = \\widehat{BCF}$.")
    r = dong(4, "tu-soan-p4-nb7")
    r["dang"] = ("[TỰ SOẠN] Hai tam giác vuông $AHC$, $AMC$ chung cạnh huyền $AC$ (Hình 3): chọn khẳng định sai về bốn điểm và "
                 "các cặp góc cùng chắn cung.")
    r = dong(4, "tu-soan-p4-nb8")
    r["dang"] = ("[TỰ SOẠN] $F$ nằm giữa $C$ và $Q$, $E$ nằm giữa $B$ và $P$: nhận định đúng về hai góc có tia trùng nhau.")
    r = dong(4, "tu-soan-p4-btvn2")
    r["dang"] = ("BTVN [TỰ SOẠN] Điền khuyết: đường cao $AH$, hình chiếu $M, N$ của $H$ (Hình 8) $\\Rightarrow AMHN$ nội tiếp "
                 "đường kính $AH$, $\\widehat{ANM} = \\widehat{AHM}$ (phục vụ Bài 17).")

    r = dong(5, "tu-soan-p5-nb2")
    r["dang"] = r["dang"].replace("\\frac{PQ}{PM} = \\frac{RS}{RN}", "\\frac{PQ}{RS} = \\frac{PM}{RN}")
    r = dong(5, "gk2-nhat-tan-2024-IV2")
    r["dang"] = ("BTVN (VD — bắc cầu góc qua tứ giác nội tiếp $OMHB$ rồi $(O)$): hai đường kính $AB \\perp MN$, chứng minh "
                 "$\\widehat{MHO} = \\widehat{MNA}$ (Đề minh họa tuyển sinh lớp 10 Hà Nội 2025, Bài IV.2b). Thay đề Nhật Tân vì "
                 "cùng mô hình bài đích P4.")
    r["source_refs"] = ["so-hn-minhhoa-IV2"]

    cap = [("Cùng chắn một cung, hai cung bằng nhau (dây $\\perp$ đường kính, điểm chính giữa cung), góc chắn nửa ĐT",
            "Cùng chắn một cung, hai góc cùng phụ, góc chắn nửa ĐT"),
           ("đường kính vuông góc dây hoặc điểm chính giữa cung", "góc vuông hoặc hai góc cùng phụ"),
           ("; đường kính vuông góc dây và điểm chính giữa cung", "; hai góc cùng phụ với một góc"),
           ("khi đổi tên góc trùng tia", "khi viết góc theo tia trùng nhau"),
           ("đổi tên góc theo tia trùng nhau", "viết góc theo tia trùng nhau"),
           ("Đổi tên góc theo tia trùng nhau", "Viết góc theo tia trùng nhau")]
    for k in list(d.keys()):
        d[k] = thay_moi_chuoi(d[k], cap)


def sua_kt(d):
    return thay_moi_chuoi(d, [("Phạm vi phiếu 1--5 (bản mới 5 buổi)",
                               "Phạm vi phiếu 1--5 (chương 6 buổi: P1--P5 dạy mới, P6 ôn tập và kiểm tra)")])


import math, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.validators.nhan_hinh_gate import nhan_bi_de, _COORD_DEF, _DIEM, _doc_diem, _TIKZ

NODE = re.compile(r"\\node\s*(\[[^\]]*\])?\s*at\s*\(([^()]*)\)\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}")
HUONG = {"above": 90, "below": 270, "left": 180, "right": 0, "above left": 135, "above right": 45,
         "below left": 225, "below right": 315}


def toa_do(body):
    ten = {}
    for c in _COORD_DEF.finditer(body):
        mp = _DIEM.match("(" + c.group(2) + ")")
        p = _doc_diem(mp, ten) if mp else None
        if p is not None:
            ten[c.group(1)] = p
    return ten


def doi_nhan(tikz):
    """Dời mọi nhãn bị nét cắt sang chỗ trống gần nhất (toạ độ tường minh, inner sep=0)."""
    for _ in range(6):
        hong = nhan_bi_de(tikz)
        if not hong:
            return tikz, []
        ten = toa_do(tikz)
        nodes = list(NODE.finditer(tikz))
        moc = []
        for m in nodes:
            mp = _DIEM.match("(" + m.group(2) + ")")
            moc.append(_doc_diem(mp, ten) if mp else None)
        sua = False
        for i, m in enumerate(nodes):
            if m.group(3).strip() not in hong or moc[i] is None:
                continue
            opts = (m.group(1) or "")
            goc0 = 90
            for k in sorted(HUONG, key=len, reverse=True):
                if re.search(r"\b" + k + r"\b", opts):
                    goc0 = HUONG[k]; break
            if "inner sep" in opts and m.group(2).strip()[0] in "-0123456789":
                goc0 = None
            mau = re.sub(r"(above|below|left|right)( left| right)?\s*(=\s*[\d.]+\s*(pt|cm|mm)?)?,?\s*", "", opts.strip("[]")).strip(", ")
            x0, y0 = moc[i]
            ung = []
            for r in (0.16, 0.2, 0.24, 0.28, 0.32, 0.38):
                for a in range(0, 360, 15):
                    x, y = x0 + r * math.cos(math.radians(a)), y0 + r * math.sin(math.radians(a))
                    if any(j != i and p and math.hypot(x - p[0], y - p[1]) < 0.22 for j, p in enumerate(moc)):
                        continue
                    o = "[" + ", ".join(t for t in (mau, "inner sep=0pt") if t) + "]"
                    moi = "\\node%s at (%.2f,%.2f) {%s}" % (o, x, y, m.group(3))
                    thu = tikz[:m.start()] + moi + tikz[m.end():]
                    if m.group(3).strip() not in nhan_bi_de(thu):
                        lech = 0 if goc0 is None else min(abs(a - goc0), 360 - abs(a - goc0))
                        ung.append((r + lech / 400, moi))
            if ung:
                ung.sort()
                tikz = tikz[:m.start()] + ung[0][1] + tikz[m.end():]
                sua = True
                break
        if not sua:
            return tikz, hong
    return tikz, nhan_bi_de(tikz)


# ---------------------------------------------------------------- lượt 2 (sau validate)
def doi_cho(d, nhan_moi):
    """nhan_moi: {nhãn cũ: nhãn mới}; đổi nhãn rồi xếp lại các khối trong stage theo nhãn mới."""
    for st in d["stages"]:
        idx = [i for i, b in enumerate(st["blocks"]) if b.get("label") in nhan_moi]
        if not idx:
            continue
        cu = [st["blocks"][i] for i in idx]
        for b in cu:
            b["label"] = nhan_moi[b["label"]]
        cu.sort(key=lambda b: int(re.search(r"\d+", b["label"]).group()))
        for i, b in zip(idx, cu):
            st["blocks"][i] = b


def hinh_cua(b):
    return int(re.search(r"Hình (\d+)", b["figure"]["caption"] + b["statement"]).group(1))


def luot2_p1(d):
    # dan_dat: trắc nghiệm (Bài 6) phải đứng trước điền khuyết (Bài 4, 5)
    b4, b5, b6 = khoi(d, "Bài 4."), khoi(d, "Bài 5."), khoi(d, "Bài 6.")
    map_hinh = {7: 5, 5: 6, 6: 7}
    for b in (b4, b5, b6):
        for k in ("statement", "solution"):
            b[k] = re.sub(r"Hình ([567])\b", lambda m: f"Hình {map_hinh[int(m.group(1))]}", b[k])
        b["figure"] = doi_so_hinh(b["figure"], lambda k: map_hinh.get(k, k))
    doi_cho(d, {"Bài 4.": "Bài 5.", "Bài 5.": "Bài 6.", "Bài 6.": "Bài 4."})
    # bản in: hình trắc nghiệm đặt dưới để "4. Luyện tập 2" không mồ côi cuối trang 4
    khoi(d, "Bài 4.")["figure"]["pos"] = "below"


def luot2_p5(d):
    doi_cho(d, {"Bài 14.": "Bài 15.", "Bài 15.": "Bài 14."})
    # bản in: Bài 7 gọn (phương án ngắn, hình nhỏ) để vừa trang 3, Tổng kết lên trang 5
    b = khoi(d, "Bài 7.")
    b["figure"]["width"] = "0.24"
    b["options"][0] = "$\\widehat{MAC} = \\widehat{MHC}$"
    b["solution"] = b["solution"].replace(
        "cùng thuộc đường tròn đường kính $AC$ (A đúng).[[br]]Trong đường tròn đó: $\\widehat{AMH} = \\widehat{ACH}$",
        "cùng thuộc đường tròn đường kính $AC$.[[br]]Trong đường tròn đó: $\\widehat{MAC} = \\widehat{MHC}$ "
        "(cùng chắn cung $MC$, A đúng); $\\widehat{AMH} = \\widehat{ACH}$")
    assert "MHC" in b["solution"]


def luot2_p4(d):
    b = khoi(d, "Bài 11.")
    b["statement"] = b["statement"].replace("Vẽ tia $Nx$ là tia đối của tia $NM$.", "Gọi $Nx$ là tia đối của tia $NM$.")
    # bản in: hình Ví dụ 1 thấp lại để Ví dụ 2 lên trang 4 (hết trắng 6cm)
    st = stage(d, "Luyện tập 2")
    st["blocks"][1]["text"] = st["blocks"][1]["text"].replace("max totalheight=3.4cm", "max totalheight=2.7cm")


def luot2_tm(d):
    def xep(i, thu_tu):
        rows = d["phieu"][i]["rows"]
        theo = {r["source_refs"][0]: r for r in rows}
        stt = sorted(theo[k]["stt"] for k in thu_tu)
        vi_tri = sorted(rows.index(theo[k]) for k in thu_tu)
        for vt, st_, k in zip(vi_tri, stt, thu_tu):
            theo[k]["stt"] = st_
            rows[vt] = theo[k]
    xep(0, ["tu-soan-p1-nb6", "tu-soan-p1-nb4", "tu-soan-p1-nb5"])
    xep(4, ["tu-soan-p4-btvn1", "tu-soan-p4-btvn3", "tu-soan-p4-btvn2"])
    for r in d["phieu"][0]["rows"]:
        if r["source_refs"] == ["tu-soan-p1-nb6"]:
            r["dang"] = r["dang"].replace("(Hình 7)", "(Hình 5)")


def doi_nhan_moi_hinh(x):
    if isinstance(x, dict):
        return {k: doi_nhan_moi_hinh(v) for k, v in x.items()}
    if isinstance(x, list):
        return [doi_nhan_moi_hinh(v) for v in x]
    if isinstance(x, str) and "tikzpicture" in x:
        def mot(m):
            moi, con = doi_nhan(m.group(0))
            if con:
                print("NHÃN CÒN ĐÈ:", con)
            return moi
        return re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", mot, x, flags=re.S)
    return x


if __name__ == "__main__":
    ds = {i: nap(P[i]) for i in P}
    sua_p1(ds[1]); sua_p2(ds[2]); sua_p3(ds[3], ds[2]); sua_p4(ds[4]); sua_p5(ds[5]); sua_p6(ds[6])
    luot2_p1(ds[1]); luot2_p4(ds[4]); luot2_p5(ds[5])
    for i in ds:
        ds[i]["stages"] = doi_nhan_moi_hinh(ds[i]["stages"])
    # nhãn K (Bài 10 P1): đặt trong góc giữa AD và CK cho khỏi lẫn với H, O trên AB
    f = khoi(ds[1], "Bài 10.")["figure"]
    f["tikz"] = f["tikz"].replace("\\node[inner sep=0pt] at (-0.31,-0.13) {$K$}", "\\node[inner sep=0pt] at (-0.23,0.54) {$K$}")
    assert "(-0.23,0.54) {$K$}" in f["tikz"]
    for i in P:
        ghi(P[i], ds[i])
    tm = nap(TM); sua_tm(tm); luot2_tm(tm); ghi(TM, tm)
    kt = nap(KT); ghi(KT, sua_kt(kt))
    # soát chữ sót
    for p in list(P.values()) + [TM, KT]:
        s = p.read_text()
        for k in ("cung bằng nhau", "chính giữa", "ổi tên", "Bài 4.2b2]]"):
            for m in re.finditer(k, s):
                print("CÒN", p.name[:20], k, "|", s[max(0, m.start() - 90):m.end() + 40].replace("\n", " "))
    print("xong")
