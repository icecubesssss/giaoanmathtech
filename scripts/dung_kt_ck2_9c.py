#!/usr/bin/env python3
"""Dựng ĐỀ KIỂM TRA CUỐI HỌC KÌ II chính thức lớp 9C (90′) — 17/12/2026.

Khung theo ĐỀ CHUẨN: CK2 THCS Ngô Gia Tự (Việt Hưng) 2025–2026, 90′ (I 1,0 · II 1,5 · III 3,5 · IV 3,5 · V 0,5), đề thật
không có bài rút gọn căn (Toán 9 tập một). Phạm vi: Toán 9 KNTT tập hai, chương VI–X. Đề nguyên văn từ CK2 thật 2024–2026,
không trùng phiếu 9C. Chữ đáp án do Gemini viết (scripts/gemini/viec_1712_kt_ck2_9c.py).

    .venv/bin/python scripts/dung_kt_ck2_9c.py             # kiểm số + ghi tờ đề
    .venv/bin/python scripts/dung_kt_ck2_9c.py --dap-an    # + soát Gemini, ghi ma trận, đáp án
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dung_kt_ch2_9c import CAM, ghi, nap_kq, so  # noqa: E402

KT = ROOT / "inputs/seeds/lop-9/de-kiem-tra-cuoi-ki-2"
XONG = ROOT / "storage/gemini/xong/kt-9c-ck2-dap-an.json"
PHUT = 90
PHAM_VI = ("Toán 9 tập hai (chương VI đến chương X): phương trình bậc hai, định lí Viète, giải bài toán bằng cách lập phương "
           "trình; tần số, tần số tương đối; xác suất; góc nội tiếp, tứ giác nội tiếp; hình trụ.")
LV = {"NB": 1, "TH": 2, "VD": 3}

# (ý, nội dung, chương, mức, điểm, phút, nguồn, đáp số)
Y = [
    ("I.a", "Tìm cỡ mẫu từ bảng tần số ghép nhóm", "VII", "NB", 0.5, 2, "THCS Phúc Đồng, 2025--2026, Bài I.1", "$40$ học sinh"),
    ("I.b", "Lập bảng tần số tương đối ghép nhóm", "VII", "TH", 0.5, 4, "THCS Phúc Đồng, 2025--2026, Bài I.1",
     r"$12{,}5\%$; $37{,}5\%$; $30\%$; $20\%$"),
    ("II.1", "Tính xác suất của biến cố khi rút một thẻ", "VIII", "NB", 1.0, 5, "THCS Thăng Long, 2025--2026, Câu I.2", r"$\dfrac{1}{4}$"),
    ("II.2", "Tính xác suất khi lấy đồng thời hai viên bi", "VIII", "TH", 0.5, 6, "THCS Nguyễn Du, 2025--2026, Bài III.2", r"$\dfrac{1}{2}$"),
    ("III.1", "Giải bài toán bằng cách lập phương trình bậc hai (chia đều sản phẩm)", "VI", "VD", 2.0, 14,
     "THCS Phúc Đồng, 2025--2026, Bài III.1", "$20$ công nhân"),
    ("III.2a", "Chứng tỏ phương trình có hai nghiệm phân biệt với mọi $m$", "VI", "TH", 0.75, 5, "Quận Hà Đông, 2024--2025, Câu III.2",
     r"$\Delta=(m+1)^2+12>0$"),
    ("III.2b", "Tìm $m$ theo hệ thức đối xứng giữa hai nghiệm", "VI", "TH", 0.75, 6, "Quận Hà Đông, 2024--2025, Câu III.2", "$m=5$"),
    ("IV.1a", "Tính thể tích hình trụ", "X", "NB", 0.5, 4, "THCS Thị trấn Văn Điển, 2024--2025, Bài IV.1", r"$1{,}413$ m$^3$"),
    ("IV.1b", "Tính thời gian vòi chảy đầy bể", "X", "TH", 0.5, 4, "THCS Thị trấn Văn Điển, 2024--2025, Bài IV.1", r"$\approx 0{,}7$ giờ"),
    ("IV.2a", "Chứng minh tứ giác nội tiếp (hai góc vuông)", "IX", "NB", 1.0, 8, "Phòng GD\\&ĐT Hoài Đức, 2024--2025, Bài IV.2", "chứng minh"),
    ("IV.2b", "Chứng minh đẳng thức tích bằng tam giác đồng dạng", "IX", "TH", 1.0, 8, "Phòng GD\\&ĐT Hoài Đức, 2024--2025, Bài IV.2", "chứng minh"),
    ("IV.2c", "Chứng minh tia phân giác bằng góc nội tiếp cùng chắn một cung", "IX", "VD", 0.5, 10,
     "Phòng GD\\&ĐT Hoài Đức, 2024--2025, Bài IV.2", "chứng minh"),
    ("V", "Tìm hai cạnh biết tổng và tích, so sánh thể tích hai hình trụ", "VI, X", "VD", 0.5, 8,
     "Phòng GD\\&ĐT Cầu Giấy, 2024--2025, Câu V", r"$448\pi$ cm$^3$"),
]
SUA_CHU = [
    "Bài I: tách một câu hỏi của đề gốc thành hai ý a, b; thêm đơn vị (cm).",
    "Bài III.1: thêm dòng lệnh giải bằng cách lập phương trình.",
    "Bài IV.1 và IV.2: giữ nguyên văn, chỉ sắp lại ý làm tròn và viết kí hiệu theo chuẩn in.",
]

BANG = (r"\par\smallskip{\centering\renewcommand{\arraystretch}{1.25}\begin{tabular}{|l|c|c|c|c|}\hline "
        r"\textbf{Nhóm chiều cao (cm)} & $[140; 150)$ & $[150; 160)$ & $[160; 170)$ & $[170; 180)$ \\ \hline "
        r"\textbf{Tần số} & $5$ & $15$ & $12$ & $8$ \\ \hline\end{tabular}\par}\smallskip ")
HINH_TRU = (r"\adjustbox{max width=\linewidth, max height=3.4cm}{\begin{tikzpicture}[line width=0.8pt]"
            r"\fill[blue!8] (-1,0) -- (-1,-2.5) arc[start angle=180,end angle=360,x radius=1,y radius=0.28] -- (1,0) "
            r"arc[start angle=0,end angle=-180,x radius=1,y radius=0.28];"
            r"\draw (0,0) ellipse[x radius=1,y radius=0.28];\draw (-1,0)--(-1,-2.5) (1,0)--(1,-2.5);"
            r"\draw (-1,-2.5) arc[start angle=180,end angle=360,x radius=1,y radius=0.28];"
            r"\draw[dashed] (1,-2.5) arc[start angle=0,end angle=180,x radius=1,y radius=0.28];"
            r"\draw[dashed] (0,0)--(0,-2.5)--(1,-2.5);\fill (0,0) circle (1.3pt) (0,-2.5) circle (1.3pt);"
            r"\draw[<->,line width=0.5pt] (1.3,0)--(1.3,-2.5) node[midway,right] {\small $1{,}8$ m};"
            r"\node at (0.5,-1.98) {\scriptsize $0{,}5$ m};\end{tikzpicture}}")
DE = {
    "I": (r"\textbf{(1,0 điểm)} Một cuộc khảo sát về chiều cao một nhóm học sinh cho ra kết quả như sau:" + BANG +
          r"a) \textbf{(0,5 điểm)} Cho biết có bao nhiêu học sinh được khảo sát chiều cao.[[br]]"
          r"b) \textbf{(0,5 điểm)} Lập bảng tần số tương đối ghép nhóm cho kết quả điều tra."),
    "II": (r"\textbf{(1,5 điểm)}[[br]]1) \textbf{(1,0 điểm)} Một hộp có $20$ thẻ cùng loại, mỗi thẻ được ghi một trong các số "
           r"$1$; $2$; $3$; $4$; $5$; $\ldots$; $20$, hai thẻ khác nhau thì ghi số khác nhau. Rút ngẫu nhiên một thẻ trong hộp. Tính xác suất "
           r"của biến cố: \textquotedblleft Rút được thẻ mang số chia cho $4$ dư $1$\textquotedblright.[[br]]"
           r"2) \textbf{(0,5 điểm)} Một hộp đựng ba viên bi màu xanh và một viên bi màu đỏ (các viên bi có cùng kích thước và khối "
           r"lượng). Lấy ngẫu nhiên đồng thời trong hộp ra hai viên bi. Tính xác suất của biến cố $A$: \textquotedblleft Lấy được "
           r"một viên bi màu xanh và một viên bi màu đỏ\textquotedblright."),
    "III": (r"\textbf{(3,5 điểm)}[[br]]1) \textbf{(2,0 điểm)} \textit{Giải bài toán sau bằng cách lập phương trình:}[[br]]"
            r"Một xưởng thủ công mỹ nghệ dự định sản xuất một lô hàng gồm $300$ cái giỏ tre. Trước khi tiến hành, xưởng được bổ "
            r"sung thêm $5$ công nhân nên số giỏ tre mỗi người phải làm giảm $3$ cái so với dự định. Hỏi lúc đầu xưởng có bao nhiêu "
            r"công nhân? Biết rằng số giỏ tre được giao cho mỗi công nhân là như nhau.\par\newpage\noindent "
            r"2) \textbf{(1,5 điểm)} Cho phương trình $x^2+(m+1)x-3=0$.[[br]]"
            r"a) \textbf{(0,75 điểm)} Chứng tỏ rằng phương trình luôn có $2$ nghiệm phân biệt với mọi giá trị của~$m$.[[br]]"
            r"b) \textbf{(0,75 điểm)} Gọi $x_1$, $x_2$ là nghiệm của phương trình trên. Tìm giá trị của $m$ để[[br]]"
            r"$\dfrac{1}{x_1}+\dfrac{1}{x_2}=2$."),
    "IV": (r"\textbf{(3,5 điểm)}\par\nopagebreak\noindent\begin{minipage}[t]{0.72\linewidth}\vspace{0pt}1) \textbf{(1,0 điểm)} "
           r"Một bể nước hình trụ có chiều cao $1{,}8$ m và bán kính đáy $0{,}5$ m. (Lấy $\pi\approx 3{,}14$.)[[br]]"
           r"a) \textbf{(0,5 điểm)} Tính thể tích của bể nước (bỏ qua bề dày của thành bể).[[br]]"
           r"b) \textbf{(0,5 điểm)} Ban đầu bể cạn nước. Một vòi nước được đặt phía trên miệng bể và chảy được $2$ m$^3$ nước mỗi "
           r"giờ. Hỏi vòi nước chảy sau bao lâu đầy bể? (Không cho nước chảy ra trước khi vòi chảy đầy bể; làm tròn kết quả đến "
           r"hàng phần mười.)\end{minipage}\hfill\begin{minipage}[t]{0.25\linewidth}\vspace{0pt}\centering" + HINH_TRU +
           r"\end{minipage}\par\smallskip\noindent "
           r"2) \textbf{(2,5 điểm)} Cho đường tròn $(O;R)$, đường kính $AB$ vuông góc với dây $CD$ tại điểm $I$ (biết $I$ nằm giữa "
           r"$A$ và $O$). Lấy điểm $E$ bất kì trên cung nhỏ $BC$ ($E$ khác $B$ và $C$), $AE$ cắt $CD$ tại $K$.[[br]]"
           r"a) \textbf{(1,0 điểm)} Chứng minh tứ giác $KEBI$ là tứ giác nội tiếp.[[br]]"
           r"b) \textbf{(1,0 điểm)} Chứng minh $AK\cdot AE=AI\cdot AB$.[[br]]"
           r"c) \textbf{(0,5 điểm)} Gọi $P$ là giao điểm của tia $BE$ và tia $DC$, $Q$ là giao điểm của $AP$ và $BK$. Chứng minh "
           r"$IK$ là phân giác của $\widehat{EIQ}$."),
    "V": (r"\textbf{(0,5 điểm)} Một hình chữ nhật có chu vi là $30$ cm và diện tích là $56$ cm$^2$. Quay hình chữ nhật một vòng "
          r"quanh một cạnh cố định để được một hình trụ. Tìm thể tích lớn nhất của hình trụ có thể đạt được."),
}
MUC_BAI = {"I": 2, "II": 2, "III": 3, "IV": 3, "V": 3}
THEN_CHOT = {
    "Bài I": ["5+15+12+8=40", "12,5", "37,5", "30", "20"],
    "Bài II": ["17", r"\dfrac{5}{20}=\dfrac{1}{4}", r"\dfrac{3}{6}=\dfrac{1}{2}"],
    "Bài III": [r"\dfrac{300}{x}-\dfrac{300}{x+5}=3", "x^2+5x-500=0", "-25", "20", "(m+1)^2+12", r"\dfrac{m+1}{3}", "m=5"],
    "Bài IV": ["1,413", "0,7065", "0,7", r"\widehat{AEB}=90^\circ", r"\widehat{KIB}=90^\circ", r"AK\cdotAE=AI\cdotAB", "trực tâm",
               r"\widehat{KIQ}=\widehat{KIE}"],
    "Bài V": ["x+y=15", "xy=56", r"392\pi", r"448\pi"],
}


def toa_do() -> dict:
    """Dựng hình Bài IV.2 bằng toạ độ, R = 2."""
    r = 2.0
    a, b, i = (-r, 0.0), (r, 0.0), (-0.7, 0.0)
    h = math.sqrt(r * r - i[0] ** 2)
    e = (r * math.cos(math.radians(62)), r * math.sin(math.radians(62)))

    def giao(p, q, u, v):
        d = (q[0] - p[0]) * (v[1] - u[1]) - (q[1] - p[1]) * (v[0] - u[0])
        t = ((u[0] - p[0]) * (v[1] - u[1]) - (u[1] - p[1]) * (v[0] - u[0])) / d
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    c, d = (i[0], h), (i[0], -h)
    k = giao(a, e, c, d)
    p = giao(b, e, d, c)
    return dict(O=(0.0, 0.0), A=a, B=b, C=c, D=d, I=i, E=e, K=k, P=p, Q=giao(a, p, b, k))


def hinh_iv2() -> str:
    t = toa_do()
    nodes = "".join(rf"\coordinate ({n}) at ({x:.3f},{y:.3f});" for n, (x, y) in t.items())
    vt = {"O": "below", "A": "left", "B": "right", "C": "above left", "D": "below", "I": "below right", "E": "right=3pt", "K": "above left=-1pt",
          "P": "above", "Q": "left"}
    nhan = "".join(rf"\node[{v}] at ({n}) {{\small ${n}$}};" for n, v in vt.items())
    return (r"\par\smallskip{\centering\adjustbox{max width=0.7\linewidth, max height=7.6cm}{\begin{tikzpicture}[line width=0.7pt,scale=1.15]"
            + nodes + r"\draw (O) circle (2);\draw (A)--(B) (D)--(P) (A)--(E) (B)--(P)--(A) (B)--(Q);"
            r"\draw[dashed] (I)--(E) (I)--(Q);"
            r"\draw[line width=0.5pt] ($(I)+(0.16,0)$)--($(I)+(0.16,0.16)$)--($(I)+(0,0.16)$);"
            r"\foreach \p in {O,A,B,C,D,I,E,K,P,Q}{\fill (\p) circle (1.3pt);}" + nhan + r"\end{tikzpicture}}\par}\smallskip ")


def kiem() -> list[str]:
    from itertools import combinations

    from sympy import Rational as R, simplify, solve, symbols
    loi = []

    def can(ten, thuc, mong):
        if thuc != mong:
            loi.append(f"{ten}: {thuc} ≠ {mong}")
    n = [5, 15, 12, 8]
    can("I", [sum(n)] + [R(100 * v, 40) for v in n], [40, R(25, 2), R(75, 2), 30, 20])
    can("II1", R(len([k for k in range(1, 21) if k % 4 == 1]), 20), R(1, 4))
    cap = list(combinations(["x1", "x2", "x3", "d"], 2))
    can("II2", R(sum(("d" in c) for c in cap), len(cap)), R(1, 2))
    x, m = symbols("x m")
    can("III1", sorted(solve(300 / x - 300 / (x + 5) - 3, x)), [-25, 20])
    can("III2a", simplify((m + 1) ** 2 + 12 - ((m + 1) ** 2 - 4 * 1 * -3)), 0)
    can("III2b", solve(-(m + 1) / R(-3) - 2, m), [5])
    v = 3.14 * 0.5 ** 2 * 1.8
    can("IV1", [round(v, 6), round(v / 2, 1)], [1.413, 0.7])
    can("V", [sorted(solve(x ** 2 - 15 * x + 56, x)), 7 ** 2 * 8, 8 ** 2 * 7], [[7, 8], 392, 448])
    t = toa_do()

    def kc(p, q):
        return math.dist(t[p], t[q])

    def goc(p, o, q):
        a, b = [(t[z][0] - t[o][0], t[z][1] - t[o][1]) for z in (p, q)]
        return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / math.hypot(*a) / math.hypot(*b)))
    for ten, sai in {"KEB=90": goc("K", "E", "B") - 90, "KIB=90": goc("K", "I", "B") - 90, "tích": kc("A", "K") * kc("A", "E") - kc("A", "I") * 4,
                     "AQB=90": goc("A", "Q", "B") - 90, "Q thuộc (O)": kc("O", "Q") - 2,
                     "phân giác": goc("E", "I", "K") - goc("K", "I", "Q")}.items():
        if abs(sai) > 1e-6:
            loi.append(f"IV.2 {ten}: lệch {sai}")
    tong = {}
    for y in Y:
        tong[y[0].split(".")[0]] = tong.get(y[0].split(".")[0], 0) + y[4]
    can("khung điểm", tong, {"I": 1.0, "II": 1.5, "III": 3.5, "IV": 3.5, "V": 0.5})
    if sum(y[5] for y in Y) > PHUT:
        loi.append("quá 90 phút")
    return loi


def para(t: str) -> dict:
    return {"type": "para", "text": t}


def to_de() -> dict:
    kinds = ["review", "concept", "practice1", "practice2", "reflection"]
    st = [{"kind": k, "number": i, "title": "", "blocks": [{"type": "problem", "label": f"Bài {b}.", "level": MUC_BAI[b], "tier": "onclass",
                                                            "statement": DE[b]}]}
          for i, (k, b) in enumerate(zip(kinds, DE), 1)]
    st[-1]["blocks"].append(para("\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}"))
    return {"slug": "de-kiem-tra-cuoi-ki-2-chinh-thuc-lop-9c", "title": "Đề kiểm tra cuối học kì II — Đề chính thức (90 phút)",
            "eyebrow": "LỚP 9C • KIỂM TRA CUỐI HỌC KÌ II", "grade_label": "Lớp 9", "class_tier": "C", "theme": "de_thi",
            "trinh_bay": "thoang", "stages": st}


TACH = [  # (bài, chữ Gemini, chữ thay): ngắt dòng để cột điểm không rớt hàng
    ("Bài II", "kết quả có thể khi rút ngẫu nhiên một thẻ trong hộp, các", "kết quả có thể, các"),
    ("Bài II", r"X_3\text{Đ}\}$, có $6$ kết quả có thể đồng khả năng.", r"X_3\text{Đ}\}$.[[br]]Có $6$ kết quả có thể, các kết quả này đồng khả năng."),
    ("Bài III", "nên ta có phương trình $", "nên ta có phương trình[[br]]$"),
    ("Bài III", "Phương trình có hai nghiệm phân biệt $x_1=", "Phương trình có hai nghiệm phân biệt:[[br]]$x_1="),
    ("Bài III", "(thoả mãn điều kiện) và $x_2", "(thoả mãn điều kiện);[[br]]$x_2"),
    ("Bài IV", r"đường kính $AB$, ta có $\widehat{QAE}", r"đường kính $AB$.[[br]]Ta có $\widehat{QAE}"),
]


def tach_dong(kq: dict) -> list[str]:
    loi = []
    for b, cu, moi in TACH:
        c = next(c for c in kq["cau"] if c["ma"] == b)
        if c["text"].count(cu) != 1:
            loi.append(f"{b}: không khớp chỗ tách dòng {cu!r}")
        c["text"] = c["text"].replace(cu, moi)
    return loi


def soat_gemini(kq: dict) -> list[str]:
    loi, cau = [], {c["ma"]: c["text"] for c in kq["cau"]}
    for b in DE:
        t = cau.get(f"Bài {b}")
        if t is None:
            loi.append(f"thiếu Bài {b}")
            continue
        d = sum(y[4] for y in Y if y[0].split(".")[0] == b)
        tong = sum(float(v.replace(",", ".")) for v in re.findall(r"\((\d+(?:,\d+)?)đ\)", t))
        if abs(tong - d) > 1e-9:
            loi.append(f"barem Bài {b}: {tong} ≠ {d}")
        gon = re.sub(r"\s|\\,|\\left|\\right|\\!", "", t).replace("{,}", ",").replace(r"^{\circ}", r"^\circ")
        loi += [f"Bài {b} thiếu {k}" for k in THEN_CHOT[f"Bài {b}"] if re.sub(r"\s", "", k) not in gon]
    for v in [kq["bieu_diem"], kq["tru_diem"], *cau.values()]:
        for pat in CAM:
            for m in re.finditer(pat, v.replace(r"\par\smallskip{\centering", "")):  # bảng đáp án Bài I do mình quy định
                loi.append(f"từ cấm /{pat}/: …{v[max(0, m.start() - 30):][:70]}")
    return loi


def ma_tran_dap_an(kq: dict) -> dict:
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    tong = {m: [sum(y[4] for y in Y if y[3] == m), sum(y[5] for y in Y if y[3] == m)] for m in LV}
    bang = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.15}\n\\begin{tabular}{|c|p{8.2cm}|c|c|c|c|}\n\\hline\n"
            "\\textbf{Ý} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Chương} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} \\\\ \\hline\n"
            + "".join(f"{y[0]} & {y[1]} & {y[2]} & {y[3]} & ${so(y[4])}$ & ${so(y[5])}$ \\\\ \\hline\n" for y in Y) + "\\end{tabular}\\end{center}")

    def hang(ten, i):
        return (f"{ten} & " + " & ".join(f"${so(v[i])}$" for v in tong.values())
                + f" & \\textbf{{{so(sum(v[i] for v in tong.values()))}}} \\\\ \\hline\n")
    bt = ("\\begin{center}\\footnotesize\n\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n\\textbf{Mức} & \\textbf{NB} & \\textbf{TH} & "
          "\\textbf{VD} & \\textbf{Tổng} \\\\ \\hline\n" + hang("Điểm", 0) + hang("Phút", 1) + "\\end{tabular}\\end{center}")
    nguon = {}
    for y in Y:
        nguon.setdefault(y[6], []).append(y[0])
    ng = "[[br]]".join(f"\\textbf{{{', '.join(v)}:}} kiểm tra cuối học kì II {k}." for k, v in nguon.items())
    moc = "[[br]]2) "
    t4 = cau["Bài IV"]
    p = t4.index(moc) + len("[[br]]")
    t4 = t4[:p].removesuffix("[[br]]"), t4[p:]
    stages = [
        ("review", "Ma trận đề", [
            para(f"\\textbf{{Thời gian:}} ${PHUT}$ phút, thang điểm $10$, tự luận. \\textbf{{Phạm vi:}} {PHAM_VI} Học sinh làm ước "
                 f"${so(sum(y[5] for y in Y))}$ phút.[[br]]\\textbf{{Đề chuẩn về cấu trúc:}} kiểm tra cuối học kì II THCS Ngô Gia Tự, "
                 "2025--2026 ($90$ phút)."), para(bang), para(bt)]),
        ("concept", "Đáp án Bài I và Bài II", [para(cau["Bài I"]), para(cau["Bài II"])]),
        ("practice1", "Đáp án Bài III", [para(cau["Bài III"])]),
        ("practice2", "Đáp án Bài IV và Bài V", [para(t4[0]), para(hinh_iv2()), para(t4[1]), para(cau["Bài V"])]),
        ("reflection", "Biểu điểm tổng hợp", [para(kq["bieu_diem"]), para(kq["tru_diem"]), para("{\\small\\textbf{Nguồn đề}[[br]]" + ng + "}")]),
    ]
    return {"slug": "ma-tran-va-dap-an-cuoi-ki-2-chinh-thuc-lop-9c", "title": "Ma trận và đáp án — Kiểm tra cuối học kì II",
            "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CUỐI HỌC KÌ II", "grade_label": "Lớp 9", "class_tier": "C", "theme": "de_thi",
            "stages": [{"kind": k, "number": i, "title": t, "blocks": b} for i, (k, t, b) in enumerate(stages, 1)]}


def main() -> int:
    loi = kiem()
    if not loi:
        print("số liệu + hình SẠCH;", sum(y[5] for y in Y), "phút;", {m: sum(y[4] for y in Y if y[3] == m) for m in LV})
        ghi(KT / "de-kiem-tra-cuoi-ki-2-chinh-thuc.json", to_de())
        if "--dap-an" in sys.argv:
            kq = nap_kq(XONG)
            loi = tach_dong(kq)
            for c in kq["cau"]:  # Thầy 23/11/2026: không dùng chữ "biệt thức"
                c["text"] = c["text"].replace("Tính biệt thức $", "Ta có $")
            print("ghi_chu Gemini:", kq.get("ghi_chu") or "(trống)")
            loi += soat_gemini(kq)
            if not loi:
                print("đáp án Gemini: soát SẠCH")
                ghi(KT / "ma-tran-va-dap-an-cuoi-ki-2-chinh-thuc.json", ma_tran_dap_an(kq))
    for x in loi:
        print("✗", x)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
