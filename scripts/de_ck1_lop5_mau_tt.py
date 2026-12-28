#!/usr/bin/env python3
r"""Dựng 6 đề CK1 Toán 5 theo khuôn "Bộ đề ôn tập cuối HK I Toán 5 theo thông tư mới" (Thầy đưa 08/12/2026).

Mỗi đề MỘT file dữ liệu scripts/ck1_lop5_mau_tt/<key>.json (key = de1..de6) ⇒ 2 seed (đề + ma trận–đáp án).
Lệnh cho một đề (không đụng đề khác):

    .venv/bin/python scripts/gemini/viec_de_ck1_lop5_mau_tt.py de1           # 1. sinh việc Gemini
    python3 scripts/gemini/tho.py --mot de5-mautt-de1 --tu-duyet              # 2. thợ chạy (Bash nền, allowed_domains Google)
    .venv/bin/python scripts/de_ck1_lop5_mau_tt.py --gom de1                  # 3. gom storage/gemini/xong → scripts/ck1_lop5_mau_tt/de1.json
    .venv/bin/python scripts/de_ck1_lop5_mau_tt.py de1                        # 4. dựng 2 seed
    .venv/bin/python -m src.main validate inputs/seeds/lop-5/de-cuoi-ki-1/<slug>.json   # 5. validate từng seed

Sau bước 3, file dữ liệu là NGUỒN SỰ THẬT: sửa tay thì sửa thẳng trong file + ghi một dòng vào "sua_tay".
`--gom` từ chối ghi đè file đã có "sua_tay" (thêm `--ep` nếu thật sự muốn gom lại).

Định dạng một câu (giống schema Gemini scripts/gemini/schema/de-ck1-lop5-mau-tt.json):
  phan I|II · nhan · diem · diem_in_de · kieu (TN, Điền, Đ-S, Nối, TL, Đặt tính, Vẽ) · de_bai · y[{nhan,de,phuong_an,dap_an,diem}]
  · phuong_an · noi{trai,phai,cap[{trai,phai}]} · dap_an · loi_giai · tikz · hinh_vi_tri (khong|phai|trai|duoi)
  · so_dong · bai_giai · muc M1–M3 · dang · sua_so_voi_goc · nghi_ngo
  Tuỳ chọn: "nguon" (chuỗi nguồn ghi sẵn) hoặc "nguon_cu" ("ct1#C3" — câu lấy từ 6 đề cũ scripts/ck1_lop5_de.json,
  nguồn tự tra theo scripts/ck1_lop5_ke_hoach.py; câu GHÉP nhiều nguồn thì cho danh sách ["on1#C1", "on3#C2", …]).
  Không có thì nguồn = Bộ đề thông tư mới, Đề N, nhãn câu.
  Tuỳ chọn khác (08/12, sửa builder):
  · "tikz_dap_an": hình đáp án (bài Vẽ) — in ở lời giải GV, chỗ đánh dấu [[hinh_dap_an]] trong loi_giai (không có dấu
    thì cuối lời giải); builder tự chèn \par trước/sau khối hình.
  · ý có "nhan": "_" ⇒ in ý KHÔNG nhãn, không gạch đầu dòng ("" / "-" vẫn in "– " như cũ).
  · cấp đề (cạnh "cau"): "in_diem_ca_de" true/false — đề in điểm cả đề (tổng Phần I/II + điểm mọi câu có diem_in_de).
    Mặc định = mọi câu đều diem_in_de. Đề không in điểm cả đề vẫn in điểm riêng câu nào có diem_in_de.
    "ghi_khuon": câu cuối dòng "Khuôn" của ma trận (mặc định tự chọn: đề ghép / đề in điểm / đề không in điểm).
    "thu_tu": danh sách nhãn GỐC theo thứ tự in mới (chỉ đổi trong cùng phần); builder đánh số lại, nguồn giữ số gốc.
  Câu: "oly" (số dòng ô ly, ghi đè quy tắc so_dong_oly).

Bố cục (08/12): mỗi câu là MỘT KHỐI không ngắt trang (\interlinepenalty=10000 + \par\nopagebreak mọi chỗ xuống
đoạn trong đề, dòng kẻ/"Bài giải" dính liền đề); tiêu đề phần dính câu đầu. Bản GV (Sổ tay) không in "Bài giải" và
dòng kẻ, bảng Đặt tính chỉ liệt kê phép tính (nhận biết bản GV qua [[fill:…]] ⇒ \fillans, xem CO_GV).
TN có hình bên: chữ cạnh hình, phương án in RA NGOÀI, phía dưới, đủ bề ngang.
"""
import argparse
import copy
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

DIR = ROOT / "inputs/seeds/lop-5/de-cuoi-ki-1"
DATA = ROOT / "scripts/ck1_lop5_mau_tt"
XONG = ROOT / "storage/gemini/xong"
KHUNG = json.loads((ROOT / "config/khung-phan-dang/tieu-hoc-lop-5-kntt.json").read_text(encoding="utf-8"))
TEN_DANG = {d["ma"]: d["ten"] for d in KHUNG["dang"]}
KEYS = ["de1", "de2", "de3", "de4", "de5", "de6"]
SO_DE_PDF = {"de1": 1, "de2": 2, "de3": 3, "de4": 4, "de5": 5}
SLUG_DE = {"de1": "de-kiem-tra-cuoi-ki-1-de-1", "de2": "de-kiem-tra-cuoi-ki-1-de-2", "de3": "de-kiem-tra-cuoi-ki-1-de-3",
           "de4": "de-on-tap-cuoi-ki-1-so-1", "de5": "de-on-tap-cuoi-ki-1-so-2", "de6": "de-on-tap-cuoi-ki-1-so-3"}
SLUG_MT = {"de1": "ma-tran-va-dap-an-cuoi-ki-1-de-1", "de2": "ma-tran-va-dap-an-cuoi-ki-1-de-2",
           "de3": "ma-tran-va-dap-an-cuoi-ki-1-de-3", "de4": "ma-tran-va-dap-an-on-tap-so-1",
           "de5": "ma-tran-va-dap-an-on-tap-so-2", "de6": "ma-tran-va-dap-an-on-tap-so-3"}
NGUON_BO = "Bộ đề ôn tập CK1 Toán 5 theo thông tư mới (tài liệu Thầy cung cấp)"
HUONG_DAN_I = "Khoanh tròn vào chữ cái đặt trước đáp án đúng hoặc làm theo yêu cầu"
# Ô Đúng/Sai bo góc (giữ đúng kiểu trong patch 08/12, storage/thung-rac/2026-12-08-ck1-lop5-mau-thong-tu/)
O_TICK = r"\tikz[baseline=-0.15ex]{\draw[line width=0.6pt] (0,0) rectangle (0.3,0.3);}~"
O_DS = r"\tikz[baseline=0.6ex]{\draw[brand!80, line width=0.9pt, rounded corners=2.5pt, fill=white] (0,0) rectangle (0.85,0.52);}"


# ------------------------------------------------------------------ tiện ích
def so(x):
    return f"{x:g}".replace(".", ",")


def chu_tran(s):
    """Độ dài chữ HIỆN RA (bỏ lệnh LaTeX, ngoặc, $) — để chọn số cột."""
    s = re.sub(r"\\dfrac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", s)
    s = re.sub(r"\\makebox\[[^]]*\]\{\\dotfill\}", "xxxxxxxx", s)
    return len(re.sub(r"\\[a-zA-Z]+|[{}$^]", "", s).replace("\\,", ""))


# Nhận biết bản đang dựng: [[fill:…]] in \fillans ở Sổ tay GV, \fillblank ở phiếu HS/slide ⇒ đặt bộ đếm ckgv = 1
# ở bản GV. Slide không có \fillline ⇒ coi như HS và bỏ dòng kẻ. Para này đứng ĐẦU đề, không in ra chữ nào.
CO_GV = (r"\newcounter{ckgv}{\renewcommand{\fillans}[1]{\setcounter{ckgv}{1}}\renewcommand{\fillblank}[1]{}"
         r"[[fill:1|1pt]]}\newlength{\ckr}\newlength{\ckt}\newcounter{ckn}")  # ckr/ckn: ô ly co giãn tới đáy trang
LA_GV = r"\ifnum\ifdefined\fillline\value{ckgv}\else0\fi=1 "   # \ifnum… (bản GV) \else (HS/slide) \fi
LA_IN = r"\ifdefined\fillline\ifnum\value{ckgv}=0 "            # phiếu HS in giấy (đóng bằng \fi\fi)


def khong_ngat(s):
    r"""Khối không ngắt trang: mọi \par ⇒ \par\nopagebreak (bỏ \nopagebreak cũ đứng sát để khỏi lặp)."""
    return br_dinh(re.sub(r"\\par(?![a-zA-Z])(?:\s*\\nopagebreak(?:\[\d\])?)?", r"\\par\\nopagebreak", s))


def br_dinh(s):
    r"""[[br]] ⇒ \\*[3pt]: \\[3pt] đặt khoảng hở SAU dòng bằng \vadjust — chỗ đó ngắt trang được, lách cả
    \interlinepenalty lẫn \clubpenalty (Bài 2 ma trận: một dòng lời giải bị bỏ lại cuối trang). Bản có * chèn
    \penalty10000 trước khoảng hở. Không đổi khi [[br]] đứng ngay sau khối (\end{…}, \par}, \noindent)."""
    def f(m):
        truoc = s[:m.start()].rstrip()
        if re.search(r"(\\end\{[a-zA-Z*]+\}|\\par\}|\\noindent)$", truoc):
            return m.group(0)
        return r" \\*[3pt] "
    return re.sub(r"\s*\[\[br\]\]\s*", f, s)


def ops(opts):
    """Phương án A–D, bề rộng TƯƠNG ĐỐI \\linewidth (dùng được cả trong minipage cạnh hình).
    18/12 (Thầy bắt tràn dòng phương án): Python ước số cột TỐI ĐA theo số ký tự; TeX ĐO bề ngang thật từng phương án
    (\\settowidth, length \\mcqmax/\\mcqdo của preamble; slide không có thì tự tạo) — không vừa ô thì giảm 4 → 2 → 1 cột."""
    m = max(chu_tran(o) for o in opts)
    n0 = 4 if m <= 14 else (2 if m <= 36 else 1)
    W = {4: "0.235", 2: "0.48", 1: "0.97"}
    cells = [f"{{\\raggedright \\textbf{{{'ABCD'[i]}.}} {o}}}" for i, o in enumerate(opts)]

    def luoi(n):
        rows = [" & ".join(cells[i:i + n]) for i in range(0, len(cells), n)]
        return ("\\noindent{\\setlength{\\tabcolsep}{2pt}\\begin{tabular}{@{}" + f"p{{{W[n]}\\linewidth}}" * n + "@{}}"
                + " \\tabularnewline[2pt] ".join(rows) + "\\end{tabular}}")
    do = "\\ifdefined\\mcqmax\\else\\newlength{\\mcqmax}\\newlength{\\mcqdo}\\fi\\global\\mcqmax=0pt " + "".join(
        f"\\settowidth{{\\mcqdo}}{{\\textbf{{{'ABCD'[i]}.}} {o}}}\\ifdim\\mcqdo>\\mcqmax\\global\\mcqmax=\\mcqdo\\fi " for i, o in enumerate(opts))
    chon = luoi(1)
    for n in (2, 4):
        if n <= n0:
            chon = f"\\ifdim\\mcqmax>{W[n]}\\linewidth {chon}\\else {luoi(n)}\\fi "
    return "\\par\\nopagebreak\\vspace{1pt}" + do + chon


def nhan_y(y):
    n = (y.get("nhan") or "").strip().rstrip(").")
    if n == "_":  # ý không nhãn, không gạch (in như dòng thường)
        return ""
    if n in ("", "-", "–", "•"):
        return "-- "
    return f"\\textbf{{{n})}} "


def dong_y(ys):
    """Các ý a) b)… (điền / tự luận): ghép cặp 2 cột cho các ý ngắn đứng cạnh nhau, ý dài xuống dòng riêng."""
    out = []
    i = 0
    while i < len(ys):
        if i + 1 < len(ys) and chu_tran(ys[i]["de"]) <= 42 and chu_tran(ys[i + 1]["de"]) <= 42:
            rows = []
            while i + 1 < len(ys) and chu_tran(ys[i]["de"]) <= 42 and chu_tran(ys[i + 1]["de"]) <= 42:
                rows.append(f"{nhan_y(ys[i])}{ys[i]['de']} & {nhan_y(ys[i + 1])}{ys[i + 1]['de']}")
                i += 2
            out.append("\\par\\nopagebreak\\vspace{3pt}\\noindent\\begin{tabular}{@{}p{0.48\\linewidth}p{0.48\\linewidth}@{}}"
                       + " \\tabularnewline[8pt] ".join(rows) + "\\end{tabular}")
        else:
            out.append(f"\\par\\nopagebreak\\vspace{{4pt}}\\noindent {nhan_y(ys[i])}{ys[i]['de']}")
            i += 1
    return "".join(out)


def dung_sai(ys):
    if len(ys) >= 2 and all(chu_tran(y["de"]) <= 30 for y in ys):
        cells = [f"{nhan_y(y)}{y['de']} & {O_DS}" for y in ys]
        rows = [" & ".join(cells[i:i + 2]) for i in range(0, len(cells), 2)]
        return ("\\par\\nopagebreak\\vspace{2pt}\\noindent\\begin{tabular}{@{}p{0.36\\linewidth}@{\\hspace{0.02\\linewidth}}l"
                "@{\\hspace{0.06\\linewidth}}p{0.36\\linewidth}@{\\hspace{0.02\\linewidth}}l@{}}"
                + " \\\\[7pt]".join(rows) + "\\end{tabular}")
    rows = [f"{nhan_y(y)}{y['de']} & {O_DS}" for y in ys]
    return ("\\par\\nopagebreak\\vspace{2pt}\\noindent\\begin{tabular}{@{}p{0.87\\linewidth}@{\\hspace{0.02\\linewidth}}r@{}}"
            + " \\\\[6pt]".join(rows) + "\\end{tabular}")


def noi_tikz(noi):
    """Hai cột ô như ảnh gốc: trái ô bầu dục, phải ô chữ nhật; HS tự nối."""
    tr, ph = noi["trai"], noi["phai"]
    h = max(len(tr), len(ph)) * 0.95
    out = ["\\begin{tikzpicture}[font=\\normalsize]"]
    for i, t in enumerate(tr):
        y = h - (i + 0.5) * h / len(tr)
        out.append(f"  \\node[draw, ellipse, line width=0.7pt, minimum width=3.2cm, minimum height=0.85cm] at (0,{y:.2f}) {{{t}}};")
    for i, t in enumerate(ph):
        y = h - (i + 0.5) * h / len(ph)
        out.append(f"  \\node[draw, line width=0.7pt, minimum width=2.8cm, minimum height=0.7cm] at (8,{y:.2f}) {{{t}}};")
    out.append("\\end{tikzpicture}")
    return "\n".join(out)


# Ô LY (Thầy 08/12: HS viết bài trên đề phải là ô ly như đề lớp 5 cũ, để rèn chữ) — cùng kiểu \olyline của
# templates/preamble/_macros.tex.j2: ô nhỏ 0,25cm nét ink!15, kẻ đậm mỗi 1cm (4 ô nhỏ) nét ink!35.
# Một "dòng ô ly" = 1cm (một hàng kẻ đậm). Dòng chấm của gốc ≈ 0,8cm ⇒ quy đổi giữ tổng chiều cao.
def dong_oly(so_dong):
    """Số dòng ô ly (cm) thay cho so_dong dòng chấm của gốc: round(0,8 × so_dong), ít nhất 2."""
    return max(2, round(0.8 * so_dong))


SAN_OLY = {"D14": 5, "D15": 5, "D25": 5}  # biểu thức, thuận tiện, đố vui/tư duy


def dong_loi_giai(q):
    """Số dòng lời giải chuẩn: tách theo [[br]], bỏ dòng rỗng/chỉ ghi điểm."""
    n = 0
    for x in q["loi_giai"].replace("[[hinh_dap_an]]", "").split("[[br]]"):
        x = re.sub(r"\\hfill\s*\\textit\{\([^)]*đ\)\}", "", x).strip()
        if x:
            n += 1
    return n


def so_dong_oly(q):
    """Số dòng ô ly (1 dòng = 1cm) — Thầy CHỐT 08/12: ĐÚNG số dòng chấm của bài trong đề mẫu (so_dong); bài mẫu
    không có dòng chấm ⇒ 0 (không ô ly). Trường "oly" ghi đè (Đề 6 không có mẫu: lấy theo bài cùng loại Đề 1–2).
    Trả về (số dòng, lý do)."""
    if q.get("oly") is not None and q.get("dang", "")[:3] not in ("D14", "D15"):
        return q["oly"], "ghi tay (trường oly)"
    if q.get("oly") is not None:  # Đề 6: mẫu theo bài cùng loại Đề 1 (oly), cộng 2 như mọi bài thuận tiện
        q = {**q, "so_dong": q["oly"], "oly": None}
    if q["kieu"] == "Đặt tính":
        return 0, "bảng đặt tính"
    n = q.get("so_dong") or 0
    if q.get("dang", "")[:3] in ("D14", "D15") and q["kieu"] == "TL":
        # Thầy 08/12: "bài tính thuận tiện thêm dòng" ⇒ thuận tiện / giá trị biểu thức = mẫu + 2, ít nhất 5
        return max(n + 2, 5), f"thuận tiện/biểu thức: mẫu {n} + 2, ít nhất 5"
    return n, (f"theo mẫu: {n} dòng chấm" if n else "mẫu không có dòng chấm")


def so_dong_oly_cu(q):  # TẮT 08/12 (quy tắc sàn cũ, giữ để tham khảo)
    """Số dòng ô ly (1 dòng = 1cm = một dòng viết của vở ô ly) cho chỗ HS viết — quy tắc Thầy 08/12:
    = số dòng lời giải chuẩn + 2, không ít hơn mức sàn theo loại bài. Trường "oly" trong JSON ghi đè.
    Trả về (số dòng, lý do); 0 = không in ô ly."""
    if q.get("oly") is not None:
        return q["oly"], "ghi tay (trường oly)"
    k, nhan = q["kieu"], q["nhan"]
    if k not in ("TL", "Điền") or not nhan.startswith("Bài"):
        return 0, "không ô ly (" + ("vẽ thẳng lên hình" if k == "Vẽ" else "chỗ điền ngắn / Phần I") + ")"
    lg = dong_loi_giai(q)
    if k == "Điền":  # đáp số viết vào chỗ chấm; ô ly là chỗ nháp
        return 3, "điền kết quả nhiều ý / tính nhẩm: sàn 3"
    if q.get("bai_giai"):
        buoc = q["loi_giai"].count("là:") + q["loi_giai"].count("Đổi")  # mỗi câu lời giải / đổi đơn vị một bước
        co_ab = len(q.get("y") or []) >= 2
        if buoc >= 4 or (co_ab and buoc >= 3):
            san, ly = 12, f"lời văn {buoc} bước" + (" có ý a, b" if co_ab else "")
        elif buoc >= 3 or co_ab:
            san, ly = 10, f"lời văn {buoc} bước" + (" có ý a, b" if co_ab else "")
        else:
            san, ly = 8, f"lời văn {buoc} bước"
    else:
        san = SAN_OLY.get(q.get("dang", "")[:3], 5)
        ly = {"D14": "biểu thức", "D15": "tính thuận tiện", "D25": "đố vui"}.get(q.get("dang", "")[:3], "tự luận")
    n = max(lg + 2, san)
    return n, f"{ly}: lời giải {lg} dòng + 2 = {lg + 2}, sàn {san}"


def gian_oly(n, x_sau, them=0.0):
    r"""TeX đặt bộ đếm ckn = số dòng ô ly: n, hoặc kéo tới đáy trang nếu câu SAU (ước x_sau cm) không vừa phần còn
    lại. Chỗ còn = \pagegoal-\pagetotal (ngay sau \nopagebreak nên đã cập nhật); nếu khối n dòng không vừa trang này
    (cả câu sẽ sang trang mới) thì tính trên trang mới: \textheight − (chiều cao phần đề đã đặt, đo từ \ckt).
    them = phần cao cố định ngoài lưới. Chỉ TĂNG, không dưới n và KHÔNG QUÁ n + 3 (Thầy 08/12: trần +3 dòng)."""
    c = n + them + 0.9  # 0,9cm: \\vspace 5pt+2pt của \\olyline + \\parskip 7pt + nét lưới
    return (f"\\setlength{{\\ckr}}{{\\dimexpr\\pagegoal-\\pagetotal-{c - n:.2f}cm\\relax}}\\setcounter{{ckn}}{{{n}}}"
            f"\\ifdim\\pagegoal<\\maxdimen\\ifdim\\ckr<{n}cm\\setlength{{\\ckr}}{{\\dimexpr\\textheight-\\pagetotal+\\ckt-{c - n:.2f}cm\\relax}}\\fi"
            f"\\ifdim\\ckr>{n}cm\\ifdim\\dimexpr\\ckr-{n}cm\\relax<{x_sau:.1f}cm "
            f"\\setcounter{{ckn}}{{\\numexpr(\\ckr-932340)/1864679\\relax}}\\fi\\fi\\fi "
            f"\\ifnum\\value{{ckn}}>{n + 3} \\setcounter{{ckn}}{{{n + 3}}}\\fi ")


def oly_tach(n, het="", cho_chia=False):
    r"""Ô ly n dòng TÁCH ĐƯỢC qua trang (Thầy 08/12: "đẩy dòng lên cũng được, không nhất thiết sang trang"): mỗi dòng
    1cm là một hộp riêng (khung bao đúng 1cm nên các dòng khít nhau); 2 dòng đầu dính đề (\nopagebreak), từ dòng 3
    được ngắt giữa các dòng (không cắt ngang một dòng). het: chữ HẾT dính liền dòng cuối (câu cuối đề)."""
    dong = ("\\noindent\\tikz{\\useasboundingbox (0,0) rectangle (\\linewidth,1);"
            "\\draw[step=0.25cm,ink!15,line width=0.3pt] (0,0) grid (\\linewidth,1);"
            "\\draw[step=1cm,ink!35,line width=0.5pt] (0,0) grid (\\linewidth,1);}\\par")
    t = "{\\parskip=0pt\\relax\\par\\nointerlineskip\\vspace{3pt}" + dong
    for i in range(1, n):
        # 2 dòng đầu + dòng cuối không lẻ loi; bài ngắn (≤ 6 dòng) không chia qua trang (Thầy 08/12)
        t += ("\\nopagebreak" if (n <= 6 and not cho_chia) or i < 2 or i == n - 1 else "\\penalty0") + "\\nointerlineskip" + dong
    t += ("\\nopagebreak\\vspace{6pt}\\nopagebreak" + het) if het else "\\vspace{2pt}"
    return t + "}"


def luoi_oly(rong, cao):
    """Lưới ô ly TikZ (rong là độ dài TeX, cao tính bằng cm) — dùng được trong ô bảng (rong=\linewidth)."""
    return (f"\\tikz{{\\draw[step=0.25cm,ink!15,line width=0.3pt] (0,0) grid ({rong},{cao});"
            f"\\draw[step=1cm,ink!35,line width=0.5pt] (0,0) grid ({rong},{cao});}}")


def _so(x):
    return x.strip().replace("{,}", ".").replace(",", ".").replace(" ", "").replace("\\,", "")


def dong_phep(de):
    """Số dòng (1 dòng = 1cm ô ly) HS cần để đặt tính một phép; kèm chú thích cách tính.
    Cộng/trừ: 2 số + kết quả = 3. Nhân: 2 thừa số + mỗi chữ số của thừa số thứ hai một tích riêng (nếu ≥ 2 chữ số)
    + tích = 2 + k + 1. Chia: dòng số bị chia | số chia (thương viết dưới số chia) + mỗi lượt chia một dòng số dư."""
    from decimal import Decimal
    t = de.replace("$", "")
    if "\\times" in t:
        a, b = t.split("\\times")
        k = len(re.sub(r"\D", "", _so(b)).lstrip("0"))
        n = 2 + (k if k >= 2 else 0) + 1
        return n, f"nhân {k} chữ số"
    if ":" in t:
        a, b = (Decimal(_so(x)) for x in t.split(":"))
        while b != b.to_integral_value():  # dời dấu phẩy cho số chia thành số tự nhiên
            a, b = a * 10, b * 10
        b = int(b)
        so_bi_chia = format(a.normalize(), "f")
        nguyen, _, thap = so_bi_chia.partition(".")
        chu = list(nguyen) + list(thap)
        # chia kiểu Việt Nam: lấy dần chữ số; mỗi chữ số thương (từ lượt đầu đủ chia) là một dòng dư
        r, buoc, bat_dau, i = 0, 0, False, 0
        while True:
            if i < len(chu):
                r = r * 10 + int(chu[i])
            elif r == 0 or buoc > 8:
                break
            else:
                r = r * 10  # thêm 0 vào phần thập phân
            i += 1
            if not bat_dau and r < b and i < len(chu):
                continue
            bat_dau = True
            r %= b
            buoc += 1
            if i >= len(chu) and r == 0:
                break
        return 1 + buoc, f"chia {buoc} lượt"
    return 3, "cộng/trừ"


def cao_dat_tinh(ys, so_dong):
    """Chiều cao (số dòng ô ly) chung cho cả bảng = số dòng chấm của bảng trong mẫu (so_dong); ít hơn số dòng phép
    cần nhiều nhất thì lấy số dòng phép. CỐ ĐỊNH, không co giãn (Thầy chốt 08/12)."""
    ds = [(dong_phep(y["de"]), y["de"]) for y in ys]
    (n, ly), de = max(ds, key=lambda x: x[0][0])
    return max(n, so_dong), de, ly


def dat_tinh(ys, so_dong, x_sau=0.0):
    """Bảng đặt tính NGANG như gốc: mỗi phép một cột có khung, dòng đầu là phép tính, dưới là Ô LY (cao theo phép
    cần nhiều dòng nhất, cả 4 cột bằng nhau)."""
    n = len(ys)
    w = f"{0.97 / n - 0.012:.3f}"
    cao = cao_dat_tinh(ys, so_dong)[0]
    head = " & ".join(f"\\centering {y['de']}" for y in ys) + " \\tabularnewline\\hline"
    luoi = luoi_oly("\\linewidth", cao)
    o = " & ".join(["\\vspace{2pt}\\noindent" + luoi] * n) + " \\tabularnewline"
    return ("\\par\\nopagebreak\\vspace{2pt}\\noindent{\\setlength{\\tabcolsep}{4pt}\\begin{tabular}{|" + f"p{{{w}\\linewidth}}|" * n + "}\\hline "
            + head + " " + o + "[2pt] \\hline\\end{tabular}}")


def canh_hinh(chu, tikz, vi_tri):
    w_h = 0.36
    hinh = f"\\begin{{minipage}}[c]{{{w_h}\\linewidth}}\\centering {tikz}\\end{{minipage}}"
    van = f"\\begin{{minipage}}[c]{{{0.97 - w_h:.2f}\\linewidth}}\\raggedright {chu}\\end{{minipage}}"
    return "\\par\\nopagebreak\\noindent" + (hinh + "\\hfill" + van if vi_tri == "trai" else van + "\\hfill" + hinh)


def than(q):
    """Thân câu (statement) theo kiểu."""
    k, ys, de = q["kieu"], q.get("y") or [], q["de_bai"].strip().replace("\n", "\\par\\vspace{2pt}\\noindent ")
    tikz = (q.get("tikz") or "").strip()
    vt = q.get("hinh_vi_tri") or "khong"
    if k == "TN" and q.get("phuong_an") and tikz and vt in ("phai", "trai"):
        # chữ cạnh hình, phương án RA NGOÀI phía dưới đủ bề ngang (như gốc) — khỏi gãy "dm²" trong khung 0,61
        return canh_hinh(de, tikz, vt) + ops(q["phuong_an"])
    if k == "TN" and q.get("phuong_an"):
        phan = ops(q["phuong_an"])
    elif k == "TN":
        phan = "".join(f"\\par\\vspace{{2pt}}\\noindent {nhan_y(y)}{y['de']}" + ops(y["phuong_an"]) for y in ys)
    elif k == "Đ-S":
        phan = dung_sai(ys)
    elif k == "Nối":
        phan = "\\par\\vspace{3pt}{\\centering " + noi_tikz(q["noi"]) + "\\par}"
    elif k == "Đặt tính":  # bản GV chỉ liệt kê phép tính, không in bảng trống
        phan = LA_GV + liet_ke_phep(q) + "\\else " + dat_tinh(ys, q.get("so_dong") or 4, q.get("_x_sau", 0.0)) + "\\fi "
    else:  # Điền, TL, Vẽ
        phan = dong_y(ys) if ys else ""
    if tikz and vt == "phai":
        return canh_hinh(de + phan, tikz, vt)
    if tikz and vt == "trai":  # như ảnh gốc: lời dẫn trên, hình trái + các ý bên phải
        return de + "\\par\\nopagebreak" + canh_hinh(phan, tikz, vt)
    if tikz:
        return de + "\\par\\vspace{2pt}{\\centering " + tikz + "\\par}" + phan
    return de + phan


def liet_ke_phep(q):
    """Đuôi sau lời dẫn Đặt tính ở bản GV: ': a) …; b) …' (lời dẫn đã có ':' thì không thêm)."""
    # "\\ " (cách cứng): dấu cách thường bị nuốt làm dấu kết thúc số của \ifnum…=1 trong LA_GV ("tính:a)")
    return ("" if q["de_bai"].strip().endswith(":") else ":") + "\\ " + "; \\quad ".join(f"{nhan_y(y)}{y['de']}" for y in q["y"])


def than_gv(q):
    """Đề in lại trong phần đáp án GV (ma trận): Đặt tính chỉ liệt kê phép tính (không in bảng trống)."""
    if q["kieu"] == "Đặt tính":
        return q["de_bai"].strip().rstrip(":").rstrip() + liet_ke_phep({**q, "de_bai": ""})
    return than(q)


def loi_giai(q):
    r"""Lời giải + hình đáp án (tikz_dap_an) ở dấu [[hinh_dap_an]] hoặc cuối; \par trước/sau khối hình."""
    lg = q["loi_giai"]
    t = (q.get("tikz_dap_an") or "").strip()
    if not t:
        return lg.replace("[[hinh_dap_an]]", "")
    khoi = "\\par\\nopagebreak{\\centering " + t + "\\par}\\noindent "
    if "[[hinh_dap_an]]" in lg:
        return re.sub(r"\s*\[\[hinh_dap_an\]\]\s*", lambda m: khoi, lg)
    return lg.rstrip() + khoi


def noi_dong(a, b):
    r"""Nối hai đoạn lời giải bằng [[br]], trừ khi đoạn trước vừa hết một khối hình (\\ ở đó lỗi 'no line here to end')."""
    return a + b if a.rstrip().endswith("\\noindent") else a + " [[br]] " + b


def nguon_ngan(key, q):
    """Nguồn gọn cho cột bảng ma trận (tên bộ đề đã ghi ở đầu trang)."""
    n = nguon(key, q)
    return n.replace(NGUON_BO + ", ", "") if n.startswith(NGUON_BO) else n


def nguon(key, q):
    if q.get("nguon"):
        return q["nguon"]
    if q.get("nguon_cu"):
        from ck1_lop5_ke_hoach import DE as KH  # noqa: E402
        from de_ck1_lop5 import nguon_nhom  # noqa: E402
        ds = q["nguon_cu"] if isinstance(q["nguon_cu"], list) else [q["nguon_cu"]]
        refs = []
        for x in ds:
            de, o = x.split("#")
            refs += next(r for oo, r, _ in KH[de] if oo == o)
        return ("Ghép từ đề cũ: " if len(ds) > 1 else "") + nguon_nhom(refs)
    return f"{NGUON_BO}, Đề {SO_DE_PDF[key]}, {q.get('nhan_goc', q['nhan'])}"


HET = "\\centerline{\\textbf{--- HẾT ---}}"


def khoi_cau(key, q, in_diem, x_sau=0.0, cuoi=False):
    # Cả câu một khối: \interlinepenalty cấm ngắt giữa các dòng (nằm trong nhóm {} của template), \par\nopagebreak
    # cấm ngắt giữa các đoạn — chỗ ngắt duy nhất là khoảng hở TRƯỚC nhãn câu.
    st = ("\\interlinepenalty=10000\\emergencystretch=3cm\\relax "  # emergencystretch: chỗ chấm cuối dòng khỏi lòi ra lề
          + ("\\raggedright " if "\\makebox" in q["de_bai"] else "")  # câu có chỗ chấm: khỏi dãn chữ thưa
          + (f"\\textbf{{({so(q['diem'])} điểm)}} " if in_diem and q.get("diem_in_de") else "") + khong_ngat(than({**q, "_x_sau": x_sau})))
    src = nguon(key, q)
    if q.get("sua_so_voi_goc"):
        src += "; đã sửa so với gốc: " + q["sua_so_voi_goc"].rstrip(".")
    blk = {"type": "problem", "label": q["nhan"].rstrip(".") + ".", "level": int(q["muc"][1]),
           "statement": st, "answer": q["dap_an"],
           "solution": noi_dong(loi_giai(q), f"\\textit{{(Nguồn: {src}.)}}"), "tier": "onclass"}
    sau = []
    n = so_dong_oly(q)[0]
    if n > 0:
        # "Bài giải" + ô ly DÍNH LIỀN đề; bản GV/slide không in (in lời giải thay)
        t = LA_IN + "\\par\\nopagebreak"
        if q.get("bai_giai"):
            t += "\\centerline{\\textbf{Bài giải}}\\nopagebreak"
        # Ô LY CO GIÃN (Thầy 08/12 "còn nhiều khoảng trắng"): đo chỗ còn lại của trang (\\nopagebreak vừa chạy
        # bộ dựng trang nên \\pagetotal đúng); ô ly n dòng vừa trang mà câu SAU (ước x_sau cm) không vừa phần còn
        # lại ⇒ kéo ô ly tới đáy trang (chỉ TĂNG, không dưới n). Câu cuối x_sau=0 ⇒ không kéo (HẾT phải dính).
        # số dòng = số dòng chấm của mẫu (co giãn gian_oly đã TẮT); ô ly tách được qua trang; câu cuối: HẾT dính dòng cuối
        t += oly_tach(n, HET if cuoi else "", q.get("cho_chia", False)) + "\\fi\\fi"  # cho_chia: bài ngắn vẫn được chia (ghi tay)
        sau.append({"type": "para", "text": t})
    return blk, sau


# ------------------------------------------------------------------ đặt tính dọc ở đáp án GV (18/12)
# Nhận xét tổ chuyên môn 18/12: "đề yêu cầu đặt tính rồi tính nhưng đáp án không có điểm phần đặt tính, thiếu kết luận"
# ⇒ lời giải Bài Đặt tính SINH TỰ ĐỘNG (nap): hàng phép tính dọc + mỗi ý "đặt tính đúng / tính đúng" (chia đôi điểm ý)
# + kết luận "Vậy …". Phép tính dọc dựng bằng chính phép tính (tự kiểm đáp án) ⇒ trường loi_giai trong deN.json bỏ qua.

PHAY = r"\makebox[0pt][l]{,}"


def _doc_phep(de):
    s = de.replace("$", "").replace("{,}", ",").replace(" ", "")
    m = re.fullmatch(r"([\d,]+)(\+|-|\\times|:)([\d,]+)", s)
    if not m:
        raise ValueError(f"không đọc được phép đặt tính: {de!r}")
    a, op, b = m.groups()
    return a, {"+": "+", "-": "-", "\\times": "x", ":": ":"}[op], b


def _D(s):
    return Decimal(s.replace(",", "."))


def _chu(d):
    """Decimal ⇒ chữ số thập phân kiểu Việt (bỏ 0 thừa)."""
    t = format(d.normalize(), "f")
    if "." in t:
        t = t.rstrip("0").rstrip(".")
    return t.replace(".", ",")


def _tex(s):
    return s.replace(",", "{,}")


def _o(ds_pos, ncol):
    """ds_pos: {cột: (chữ số, có phẩy sau)} ⇒ list ô theo cột 0..ncol-1 (cột 0 bên trái)."""
    out = []
    for c in range(ncol):
        if c in ds_pos:
            ch, ph = ds_pos[c]
            out.append(ch + (PHAY if ph else ""))
        else:
            out.append("")
    return out


def _array(rows, ncol, gach, dau, chia=None):
    """rows: list ô; gach: chỉ số dòng có gạch TRÊN; dau: {dòng: dấu}; chia: (cột chia) — không dùng ở đây."""
    spec = "@{}c@{\\hspace{3pt}}" + "@{\\hspace{3.2pt}}c" * ncol + "@{}"
    L = []
    for i, r in enumerate(rows):
        if i in gach:
            L.append(f"\\cline{{2-{ncol + 1}}}")
        L.append(" & ".join([dau.get(i, "")] + r) + " \\\\")
    return "$\\begin{array}{" + spec + "}" + " ".join(L) + "\\end{array}$"


def _theo_phay(s, maxi, maxd):
    """Số s căn theo dấu phẩy: cột = maxi-1-p (phần nguyên), maxi-1+j (phần thập phân)."""
    i, _, d = s.partition(",")
    pos = {}
    for k, ch in enumerate(i):
        pos[maxi - len(i) + k] = (ch, bool(d) and k == len(i) - 1)
    for k, ch in enumerate(d):
        pos[maxi + k] = (ch, False)
    return pos


def cong_tru(a, op, b, kq):
    nums = [a, b, kq]
    maxi = max(len(x.partition(",")[0]) for x in nums)
    maxd = max(len(x.partition(",")[2]) for x in nums)
    n = maxi + maxd
    rows = [_o(_theo_phay(x, maxi, maxd), n) for x in nums]
    return _array(rows, n, {2}, {1: "+" if op == "+" else "-"})


def _phai(s, ncol, phay_tu_phai):
    """Số (chuỗi chữ số) căn PHẢI; phẩy sau chữ số có phay_tu_phai chữ số đứng sau nó."""
    pos = {}
    for k, ch in enumerate(s):
        c = ncol - len(s) + k
        sau = len(s) - 1 - k
        pos[c] = (ch, phay_tu_phai > 0 and sau == phay_tu_phai)
    return pos


def nhan(a, b, kq):
    da, db = len(a.partition(",")[2]), len(b.partition(",")[2])
    A, B = a.replace(",", ""), b.replace(",", "")
    Ai = int(A)
    tich = [str(Ai * int(ch)) for ch in reversed(B)]  # tích riêng, hàng đơn vị trước
    tong = str(Ai * int(B))
    ncol = max(len(A), len(B), max(len(t) + i for i, t in enumerate(tich)), len(tong)) 
    rows = [_o(_phai(A, ncol, da), ncol), _o(_phai(B, ncol, db), ncol)]
    if len(tich) > 1:
        for i, t in enumerate(tich):
            rows.append(_o(_phai(t, ncol - i, 0), ncol))
    rows.append(_o(_phai(tong, ncol, da + db), ncol))
    gach = {2, len(rows) - 1} if len(tich) > 1 else {2}
    assert _D(tong[:len(tong) - (da + db)] + "," + tong[len(tong) - (da + db):] if da + db else tong) == _D(kq), (a, b, kq)
    return _array(rows, ncol, gach, {1: "\\times"})


def chia(a, b, kq):
    db = len(b.partition(",")[2])
    A = _D(a) * (10 ** db)
    B = int(_D(b) * (10 ** db))
    As = _chu(A)
    ip, _, dp = As.partition(",")
    ds = [int(c) for c in ip + dp]
    ci = len(ip)
    cur, i, q, phay, dong = 0, 0, "", False, []
    while i < len(ds) and cur < B:
        cur = cur * 10 + ds[i]
        i += 1
    buoc = 0
    while True:
        buoc += 1
        assert buoc < 30
        if i - 1 >= ci and not phay:
            q += ","
            phay = True
        q += str(cur // B)
        r = cur % B
        if i < len(ds):
            cur = r * 10 + ds[i]
            dong.append((str(r) + str(ds[i]), i))
            i += 1
        elif r:
            cur = r * 10
            dong.append((str(r) + "0", i))
            i += 1
        else:
            dong.append(("0", i - 1))
            break
    assert _D(q) == _D(kq), (a, b, q, kq)
    ncol = max(len(ds), max(c for _, c in dong) + 1)
    trai = [_o({k: (str(d), dp != "" and k == ci - 1) for k, d in enumerate(ds)}, ncol)]
    for s, c in dong:
        trai.append(_o({c - len(s) + 1 + k: (ch, False) for k, ch in enumerate(s)}, ncol))
    phai = [str(B), _tex(q)] + [""] * (len(trai) - 2)
    spec = "@{}" + "@{\\hspace{3.2pt}}c" * ncol + "@{\\hspace{4pt}}|@{\\hspace{4pt}}l@{}"
    L = []
    for j, (r, p) in enumerate(zip(trai, phai)):
        L.append(" & ".join(r + [p]) + " \\\\")
        if j == 0:
            L.append(f"\\cline{{{ncol + 1}-{ncol + 1}}}")
    doi = "" if db == 0 else f"\\mbox{{\\scriptsize ${_tex(a)} : {_tex(b)} = {_tex(As)} : {B}$}}\\par\\vspace{{2pt}}"
    return doi + "$\\begin{array}{" + spec + "}" + " ".join(L) + "\\end{array}$"


def doc(y):
    a, op, b = _doc_phep(y["de"])
    kq = y["dap_an"].replace("$", "").replace("{,}", ",").strip()
    tinh = {"+": _D(a) + _D(b), "-": _D(a) - _D(b), "x": _D(a) * _D(b), ":": _D(a) / _D(b)}[op]
    if tinh != _D(kq):
        raise ValueError(f"đáp án sai: {y['de']} = {_chu(tinh)} (dữ liệu ghi {kq})")
    return a, op, b, kq


def phep_doc(y):
    a, op, b, kq = doc(y)
    if op in "+-":
        return cong_tru(a, op, b, kq)
    if op == "x":
        return nhan(a, b, kq)
    return chia(a, b, kq)


def loi_giai_dat_tinh(q):
    """Lời giải GV bài Đặt tính: hàng phép tính dọc + mỗi ý: đặt tính đúng / tính đúng (chia đôi điểm ý) + kết luận."""
    ys = q["y"]
    d = [y.get("diem") or q["diem"] / len(ys) for y in ys]
    w = f"{0.97 / len(ys):.3f}"
    o = []
    for y in ys:
        n = (y.get("nhan") or "").strip().rstrip(").")
        o.append(f"\\textbf{{{n})}}\\par\\vspace{{1pt}}" + phep_doc(y))
    bang = ("\\par\\nopagebreak\\vspace{2pt}\\noindent{\\small\\setlength{\\tabcolsep}{2pt}\\begin{tabular}{@{}"
            + f"p{{{w}\\linewidth}}" * len(ys) + "@{}}" + " & ".join(o) + "\\end{tabular}}\\par\\vspace{3pt}\\noindent ")
    from_so = lambda x: f"{x:g}".replace(".", ",")
    dong = []
    for y, dd in zip(ys, d):
        n = (y.get("nhan") or "").strip().rstrip(").")
        dong.append(f"{n}) Đặt tính đúng \\textit{{({from_so(dd / 2)}đ)}}; "
                    f"tính đúng \\textit{{({from_so(dd / 2)}đ)}}. Vậy ${y['de'].strip().strip('$')} = {y['dap_an'].strip().strip('$')}$.")
    return bang + " [[br]] ".join(dong)


# ------------------------------------------------------------------ seed đề
THAY_KY_TU = {"→": r"\ensuremath{\rightarrow}", "⇒": r"\ensuremath{\Rightarrow}", "≈": r"\ensuremath{\approx}"}


def lam_sach(x):
    """Ký tự font đề không có (in ra ô vuông) ⇒ lệnh LaTeX."""
    if isinstance(x, str):
        for a, b in THAY_KY_TU.items():
            x = x.replace(a, b)
        return x
    if isinstance(x, list):
        return [lam_sach(v) for v in x]
    if isinstance(x, dict):
        return {k: lam_sach(v) for k, v in x.items()}
    return x


def nap(key):
    f = DATA / f"{key}.json"
    d = lam_sach(json.loads(f.read_text(encoding="utf-8")))
    for q in d["cau"]:
        q.setdefault("y", [])
        q["muc"] = q.get("muc") or "M1"
        if q["kieu"] == "Đặt tính":
            q["loi_giai"] = loi_giai_dat_tinh(q)
    if d.get("thu_tu"):
        # Thầy 08/12: được đổi thứ tự câu TRONG CÙNG MỘT PHẦN để lấp khoảng trắng; "thu_tu" = nhãn GỐC theo thứ tự
        # mới. Đánh số lại liên tục (Câu 1.., Bài 1..); nhan_goc giữ số gốc cho dòng nguồn ("Đề N, Câu k" của gốc).
        theo = {q["nhan"]: q for q in d["cau"]}
        assert sorted(d["thu_tu"]) == sorted(theo), "thu_tu phải liệt kê đủ, không trùng các nhãn gốc"
        moi = [theo[n] for n in d["thu_tu"]]
        assert [q["phan"] for q in moi] == sorted(q["phan"] for q in moi), "thu_tu không được đổi câu sang phần khác"
        dem = {}
        for q in moi:
            tien = q["nhan"].split()[0]
            dem[tien] = dem.get(tien, 0) + 1
            q["nhan_goc"], q["nhan"] = q["nhan"], f"{tien} {dem[tien]}"
        d["cau"] = moi
    return d


def tong(qs, phan=None):
    return sum(q["diem"] for q in qs if phan is None or q["phan"] == phan)


# \penalty0 trước \stageneedspace: buộc TeX dồn trang (chạy output nếu trang đã đầy) TRƯỚC khi đo chỗ trống —
# không thì ngay sau một đoạn vừa bị ngắt dở, \pagetotal còn tính cả phần sẽ sang trang ⇒ \newpage oan, trang gần trắng.
def cao_gv(q):
    """Ước chiều cao (cm) đề ở bản GV + hộp lời giải (tối đa 4cm) — chỉ để \\stageneedspace, không cần đúng tuyệt đối."""
    # hộp lời giải (chữ nhỏ ~0,5cm/dòng): dòng đáp án + các dòng [[br]] + nguồn; quá 4cm thì để hộp tự ngắt
    hop = 0.5 * (q["loi_giai"].count("[[br]]") + 1 + 3) + 0.6 + (3.0 if q.get("tikz_dap_an") else 0)
    return min(cao_de(q) + min(hop, 4.0), 14)


def cao_hs(q):
    """Ước chiều cao (cm) cả khối câu ở phiếu HS (đề + Bài giải + ô ly / bảng đặt tính) — để quyết định có kéo
    ô ly câu TRƯỚC tới đáy trang không (câu này không vừa phần còn lại thì kéo)."""
    h = cao_de(q) + 0.9  # dư 0,4cm: ước thiếu thì ô ly câu trước không kéo, để hổng đáy trang
    if q["kieu"] == "Đặt tính":
        h += cao_dat_tinh(q["y"], q.get("so_dong") or 4)[0] + 2.1
    n = so_dong_oly(q)[0]
    if n:
        h += n + 1.0 + (0.8 if q.get("bai_giai") else 0)  # 1,0: khoảng trên/dưới \\olyline + \\parskip
    return h


def cao_de(q):
    """Ước chiều cao (cm) phần đề (chữ 13pt)."""
    import math
    de = q["de_bai"]
    h = 0.7 * max(1, math.ceil(chu_tran(re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", de, flags=re.S)) / 80))
    h += 0.7 * de.count("\\par")
    vt = q.get("hinh_vi_tri") or "khong"
    if "tikzpicture" in de or (q.get("tikz") or "").strip():
        # hình bên: chữ nằm cạnh hình ⇒ khối cao bằng cái cao hơn (+ dòng nhãn); hình dưới: cộng thêm
        h = max(h, 2.8) + 0.6 if vt in ("phai", "trai") or "tikzpicture" in de else h + 3.0
    if "frac" in de:
        h += 0.3
    if q.get("phuong_an"):
        h += (0.7 + 0.3 * any("frac" in o for o in q["phuong_an"])) * (1 if max(chu_tran(o) for o in q["phuong_an"]) <= 14 else 2)
    ys = q.get("y") or []
    if q["kieu"] != "Đặt tính":
        h += 0.75 * len(ys) + sum(0.7 * (2 if max(chu_tran(o) for o in y["phuong_an"]) <= 36 else 4)
                                  for y in ys if y.get("phuong_an"))
    if q["kieu"] == "Nối":
        h += 0.95 * max(len(q["noi"]["trai"]), len(q["noi"]["phai"])) + 0.5
    return h


def in_diem_ca_de(d):
    r"""Đề in điểm CẢ ĐỀ (tổng Phần I/II + điểm từng câu). Khác 'điểm in riêng một câu' (vd Đề 4 Bài 6)."""
    if "in_diem_ca_de" in d:
        return bool(d["in_diem_ca_de"])
    return all(q.get("diem_in_de") for q in d["cau"])


def dung_de(key, d):
    f = DIR / f"{SLUG_DE[key]}.json"
    goc = json.loads(f.read_text(encoding="utf-8"))
    qs = d["cau"]
    in_diem = in_diem_ca_de(d)
    s = copy.deepcopy(goc)
    st = s["stages"]
    o_diem = {"type": "para", "text": (
        # slide (không có \\fillline) hẹp hơn 15,7 cm ⇒ ô điểm tràn lề phải 2,5 cm (18/12) ⇒ bề rộng theo \\linewidth
        "\\ifdefined\\mcqmax\\else\\newlength{\\mcqmax}\\newlength{\\mcqdo}\\fi"
        "\\ifdefined\\fillline\\setlength{\\mcqdo}{3.5cm}\\setlength{\\mcqmax}{12.2cm}\\else\\setlength{\\mcqdo}{0.2\\linewidth}\\setlength{\\mcqmax}{0.72\\linewidth}\\fi"
        "\\begin{tabular}{|p{\\mcqdo}|p{\\mcqmax}|}\n\\hline\n\\centering\\textbf{Điểm} & \\centering\\textbf{Lời nhận xét của thầy cô} "
        "\\tabularnewline\n\\rule{0pt}{2.4cm} &  \\tabularnewline\n\\hline\n\\end{tabular}\n\\par\\vspace{4pt}")}
    d1 = f" ({so(tong(qs, 'I'))} điểm)" if in_diem else ""
    d2 = f" ({so(tong(qs, 'II'))} điểm)" if in_diem else ""
    h1 = {"type": "para", "text": f"\\noindent\\textbf{{I. PHẦN TRẮC NGHIỆM{d1}}}\\par\\nopagebreak\\vspace{{1pt}}\\noindent\\textbf{{\\textit{{{HUONG_DAN_I}}}}}\\par\\nopagebreak"}
    h2 = {"type": "para", "text": f"\\par\\vspace{{4pt}}\\noindent\\textbf{{II. PHẦN TỰ LUẬN{d2}}}\\par\\nopagebreak"}
    p1, p2 = [], []
    for i, q in enumerate(qs):
        x_sau = 0.0 if i + 1 == len(qs) else cao_hs(qs[i + 1]) + (1.0 if qs[i + 1]["phan"] != q["phan"] else 0)
        blk, sau = khoi_cau(key, q, in_diem or (q.get("diem_in_de") and "rieng"), x_sau, cuoi=i + 1 == len(qs))
        # Sổ tay GV: đề không ngắt nhưng hộp lời giải thì ngắt được ⇒ đòi đủ chỗ cho đề + đầu lời giải.
        # \\penalty0: chỗ ngắt giữa hai câu (đề kết thúc bằng \\par\\nopagebreak thì không còn chỗ ngắt nào khác).
        # Khoảng giữa hai câu chỉ giãn tối đa 6pt (Thầy 08/12: KHÔNG giãn tự do — đáy trang lấp bằng đổi thứ tự câu
        # và kéo ô ly). \\ckt = mốc đo chiều cao phần đề cho ô ly co giãn.
        # \\vskip -5pt: siết khoảng giữa hai câu (Thầy 08/12: câu kế tiếp chỉ thiếu chút thì kéo lên trang trước)
        gian = ("\\ifdefined\\fillline\\par" + ("" if i == 0 else "\\vskip -5pt\\penalty0\\vskip 0pt plus 6pt\\relax")
                + "\\setlength{\\ckt}{\\pagetotal}\\fi ")
        ns = {"type": "para", "text": gian + LA_GV + f"\\par\\penalty0\\stageneedspace{{{cao_gv(q):.1f}cm}}\\fi"}
        (p1 if q["phan"] == "I" else p2).append([ns, blk] + sau)
    st[0]["blocks"] = [{"type": "para", "text": CO_GV}, o_diem, h1] + [b for g in p1 for b in g]
    st[0]["teacher_note"] = f"Phần I: {len(p1)} câu" + (f", {so(tong(qs, 'I'))} điểm." if in_diem else ".")
    # Phần II chia 3 chặng (1, 2, 3) cho có điểm ngắt tự nhiên; chặng 4 chỉ còn HẾT
    n = len(p2)
    a, b = (n + 2) // 3, (2 * n + 2) // 3
    if p2:  # chỗ đòi của bài đầu đứng TRƯỚC tiêu đề phần II (không thì \newpage chen giữa tiêu đề và Bài 1)
        p2[0] = [p2[0][0], h2] + p2[0][1:]
    st[1]["blocks"] = ([] if p2 else [h2]) + [x for g in p2[:a] for x in g]
    st[2]["blocks"] = [x for g in p2[a:b] for x in g]
    st[3]["blocks"] = [x for g in p2[b:] for x in g]
    st[1]["teacher_note"] = f"Phần II: {n} bài" + (f", {so(tong(qs, 'II'))} điểm." if in_diem else ".")
    st[2]["teacher_note"] = ""
    st[3]["teacher_note"] = ""
    for i in (2, 3):
        if not st[i]["blocks"]:
            st[i]["blocks"] = [{"type": "para", "text": "\\relax"}]
    # Thầy chốt 08/12: BỎ khung "Phiếu tự kiểm tra bài làm"; chỉ giữ HẾT, dính ngay sau câu cuối
    het = "\\par\\nopagebreak\\vspace{6pt}\\nopagebreak" + HET
    if so_dong_oly(qs[-1])[0] > 0:  # phiếu HS: HẾT đã in liền ô ly câu cuối ⇒ ở đây chỉ in cho bản GV/slide
        het = "\\ifdefined\\fillline\\ifnum\\value{ckgv}=0 \\else " + het + "\\fi\\else " + het + "\\fi "
    st[4]["blocks"] = [{"type": "para", "text": het + "\\par\\vskip 0pt plus 1fill\\relax"}]  # fill: trang cuối khỏi giãn
    st[4]["teacher_note"] = ""
    f.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    return f


# ------------------------------------------------------------------ seed ma trận
def tab(rows, head, cols):
    out = ["\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{1.05}\\setlength{\\tabcolsep}{3.5pt}", "\\begin{tabular}{" + cols + "}", "\\hline",
           " & ".join(f"\\textbf{{{h}}}" for h in head) + " \\tabularnewline \\hline"]
    out += [" & ".join(map(str, r)) + " \\tabularnewline \\hline" for r in rows]
    return "\n".join(out + ["\\end{tabular}", "\\end{center}"])


def gop_lg(qs):
    """Giải thích Phần I: mỗi câu một đoạn KHÔNG ngắt trang (khỏi 'Câu 5' cuối trang, 'Chọn B.' đầu trang sau)."""
    return "".join("{\\interlinepenalty=10000\\relax\\noindent" f"\\textbf{{{q['nhan']}.}} {khong_ngat(loi_giai(q))}\\par}}"
                   for q in qs)


def dap_an_noi(q):
    tr, ph = q["noi"]["trai"], q["noi"]["phai"]
    return "; ".join(f"{tr[c['trai'] - 1]} -- {ph[c['phai'] - 1]}" for c in q["noi"]["cap"])


def dung_ma_tran(key, d):
    f = DIR / f"{SLUG_MT[key]}.json"
    goc = json.loads(f.read_text(encoding="utf-8"))
    qs = d["cau"]
    in_diem = in_diem_ca_de(d)
    ten_de = goc["title"].split("—", 1)[-1].strip()
    rows, muc = [], {m: [0, 0.0] for m in ("M1", "M2", "M3")}
    for q in qs:
        rows.append([q["nhan"], q["kieu"], f"{q['dang']} -- {TEN_DANG.get(q['dang'], '?')}", q["muc"], so(q["diem"]) + "đ",
                     nguon_ngan(key, q)])
        muc[q["muc"]][0] += 1
        muc[q["muc"]][1] += q["diem"]
    T = tong(qs)
    rows_m = [[m, c, so(dd) + "đ", f"{round(100 * dd / T) if T else 0}\\%"] for m, (c, dd) in muc.items()]
    rows_m.append(["Tổng", len(qs), so(T) + "đ", "100\\%"])
    if d.get("ghi_khuon"):
        ghi_diem = d["ghi_khuon"]
    elif key not in SO_DE_PDF:  # đề GHÉP (Đề 6): không có "đề gốc" để in điểm
        ghi_diem = ("Câu chọn và chép từ 6 đề cũ (nguồn ghi từng câu), không trùng câu với 5 đề mẫu; điểm theo khuôn "
                    "Đề 1–2 của bộ mẫu, " + ("có in điểm từng câu." if in_diem else "không in điểm trên đề."))
    elif in_diem:
        ghi_diem = "Điểm từng câu in trong đề gốc."
    else:
        rieng = [q["nhan"] for q in qs if q.get("diem_in_de")]
        ghi_diem = ("Đề gốc KHÔNG in điểm" + (f" (trừ {', '.join(rieng)})" if rieng else "")
                    + "; điểm trong bảng là điểm đề xuất để chấm, chờ Thầy chốt.")
    head = (f"\\textbf{{MA TRẬN -- {ten_de.upper()}}} [[br]] Khuôn: {NGUON_BO}"
            + (f", Đề {SO_DE_PDF[key]}" if key in SO_DE_PDF else "") + ". "
            f"Phần I {sum(1 for q in qs if q['phan'] == 'I')} câu ({so(tong(qs, 'I'))}đ); "
            f"Phần II {sum(1 for q in qs if q['phan'] == 'II')} bài ({so(tong(qs, 'II'))}đ). {ghi_diem}")
    s = copy.deepcopy(goc)
    st = s["stages"]
    st[0]["title"] = "Ma trận đề"
    st[0]["blocks"] = [
        {"type": "para", "text": head + "\n\\par\\vspace{2pt}\\noindent\\textbf{Bảng phân bố câu hỏi:}\\par\\vspace{-4pt}\n"
         # bảng TÁCH hai khúc Phần I / Phần II (mỗi khúc có dòng tiêu đề): tabular không ngắt trang được, bảng
         # một khúc cao ~14cm (Đề 6, cột nguồn dài) nhảy sang trang 2, bỏ trang 1 gần trắng
         + "".join(tab([r for r, q in zip(rows, qs) if q["phan"] == ph],
                       ["Câu", "Kiểu", "Dạng bài (khung KNTT lớp 5)", "Mức", "Điểm", "Nguồn câu"], "|c|c|p{5.6cm}|c|c|p{4.2cm}|")
                   for ph in ("I", "II"))},
        {"type": "para", "text": "\\par\\penalty0\\stageneedspace{3.4cm}"},
        {"type": "para", "text": "\\noindent\\textbf{Tổng hợp theo mức (Thông tư 27):}\n"
         + tab(rows_m, ["Mức", "Số câu", "Điểm", "Tỉ lệ"], "|c|c|c|c|")}]
    sua = [q for q in qs if q.get("sua_so_voi_goc")]
    if sua:
        st[0]["blocks"].append({"type": "para", "text": "\\noindent\\textbf{Chỗ đã sửa so với đề gốc:} "
                                + " ".join(f"\\textbf{{{q['nhan']}:}} {q['sua_so_voi_goc']}" for q in sua)})
    st[0]["teacher_note"] = ""
    p1 = [q for q in qs if q["phan"] == "I"]
    p2 = [q for q in qs if q["phan"] == "II"]

    def da(q):
        return dap_an_noi(q) if q["kieu"] == "Nối" else q["dap_an"]
    st[1]["title"] = "Đáp án Phần I"
    st[1]["blocks"] = [
        {"type": "para", "text": f"\\textbf{{BẢNG ĐÁP ÁN PHẦN I ({so(tong(qs, 'I'))} ĐIỂM)}} [[br]]\n"
         + tab([[q["nhan"], da(q), so(q["diem"]) + "đ"] for q in p1], ["Câu", "Đáp án", "Điểm"], "|c|p{9.6cm}|c|")},
        {"type": "para", "text": "\\noindent\\textbf{GIẢI THÍCH CHI TIẾT}\\par\\nopagebreak " + gop_lg(p1)}]
    st[1]["teacher_note"] = ""
    # cả Phần II một chặng (bỏ thanh "Đáp án Phần II (tiếp)" chen giữa — chặng 3 để trống, không thanh tiêu đề)
    for i, nhom, ten in ((2, p2, "Đáp án Phần II"), (3, [], "")):
        st[i]["title"] = ten
        bl = []
        for j, q in enumerate(nhom):
            if j:
                bl.append({"type": "para", "text": "\\par\\penalty0\\stageneedspace{4cm}"})
            # nhãn + đề một khối không ngắt, dính đầu lời giải
            bl.append({"type": "para", "text": "{\\interlinepenalty=10000\\relax\\noindent"
                       f"\\textbf{{ĐÁP ÁN {q['nhan'].upper()}}} \\textbf{{({so(q['diem'])} điểm).}} "
                       + khong_ngat(than_gv(q)) + "\\par}\\nopagebreak"})
            bl.append({"type": "para", "text": "\\par\\nopagebreak\\vspace{3pt}{\\widowpenalty=10000\\relax"  # dòng cuối (Đáp số) không bị bỏ lại một mình đầu trang
                       "\\noindent " + br_dinh(loi_giai(q)) + "\\par}"})
        # chặng 3 (rỗng, không thanh): đòi chỗ cho thanh "Hướng dẫn chấm" + cả khối hướng dẫn (khối không ngắt)
        st[i]["blocks"] = bl or [{"type": "para", "text": "\\par\\penalty0\\stageneedspace{6.5cm}"}]
        st[i]["teacher_note"] = ""
    hd = []
    for q in p1:
        ys = [y for y in q["y"] if y.get("diem")]
        if ys and len({y["diem"] for y in ys}) == 1:
            hd.append(f"{q['nhan']} ({so(q['diem'])}đ): mỗi ý đúng {so(ys[0]['diem'])}đ.")
        elif ys:
            hd.append(f"{q['nhan']} ({so(q['diem'])}đ): " + ", ".join(f"ý {y['nhan']} {so(y['diem'])}đ" for y in ys) + ".")
        elif len(q["y"]) >= 2 and q["kieu"] in ("Đ-S", "Điền", "TN"):
            hd.append(f"{q['nhan']} ({so(q['diem'])}đ): mỗi ý đúng {so(q['diem'] / len(q['y']))}đ.")
        else:
            hd.append(f"{q['nhan']}: {so(q['diem'])}đ.")
    st[4]["title"] = "Hướng dẫn chấm"
    st[4]["blocks"] = [
        {"type": "para", "text": "\\noindent\\begin{minipage}{\\linewidth}\\textbf{HƯỚNG DẪN CHẤM} \\begin{itemize}\\setlength{\\itemsep}{1pt}\\setlength{\\parskip}{0pt}"
         f"\\item Phần I: {' '.join(hd)}"
         "\\item Phần II: chấm theo điểm thành phần ghi cuối mỗi dòng của đáp án. Đặt tính: mỗi phép, đặt tính đúng (thẳng cột, thẳng dấu phẩy) "
         "được nửa số điểm phép đó, tính đúng kết quả được nửa còn lại. Bài giải: câu lời giải sai nhưng phép tính đúng vẫn cho điểm phép tính; "
         "thiếu hoặc sai đơn vị ở đáp số trừ $0{,}25$đ."
         "\\item Học sinh làm cách khác đúng vẫn cho đủ điểm."
         "\\item Điểm toàn bài làm tròn thành số nguyên theo Thông tư 27 ($\\ge 0{,}5$ làm tròn lên)."
         "\\end{itemize}\\end{minipage}"}]
    st[4]["teacher_note"] = ""
    f.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    return f, muc, T


# ------------------------------------------------------------------ gom + kiểm
def gom(key, ep=False):
    ung = sorted(XONG.glob(f"de5-mautt-{key}.json")) + sorted(XONG.glob(f"de5-mautt-{key}-l*.json"),
                                                                key=lambda p: int(p.stem.rsplit("-l", 1)[1]))
    if not ung:
        sys.exit(f"CHƯA THẤY storage/gemini/xong/de5-mautt-{key}*.json")
    src = ung[-1]
    out = DATA / f"{key}.json"
    if out.exists() and json.loads(out.read_text(encoding="utf-8")).get("sua_tay") and not ep:
        sys.exit(f"{out.relative_to(ROOT)} đã có sua_tay — thêm --ep nếu thật sự muốn gom đè.")
    kq = json.loads(src.read_text(encoding="utf-8"))["ket_qua"]
    DATA.mkdir(parents=True, exist_ok=True)
    d = {"key": key, "tho": src.stem, "nguon_de": NGUON_BO + (f", Đề {SO_DE_PDF[key]}" if key in SO_DE_PDF else ""),
         "cau": kq["cau"], "ghi_chu": kq.get("ghi_chu", ""), "sua_tay": []}
    out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"gom {src.name} → {out.relative_to(ROOT)}: {len(kq['cau'])} câu")
    kiem(d)


CAM = [r"\bem\b", "ta thấy ngay", "viết lại", "nháp", "Suy ra gì", "×", "÷", "²", "−", r"(?<!\\)%", r"\\dots(?!fill)", "……"]


def kiem(d):
    """Kiểm máy móc: tổng điểm, TN đủ 4 phương án không trùng, Đ-S có Đ/S, chữ cấm, ngoặc $ cân."""
    loi = []
    qs = d["cau"]
    for q in qs:
        n = q["nhan"]
        if q["kieu"] == "TN":
            for pa in [q.get("phuong_an") or []] + [y.get("phuong_an") or [] for y in q["y"]]:
                if pa and (len(pa) != 4 or len(set(pa)) != 4):
                    loi.append(f"{n}: phương án không đủ 4 hoặc trùng {pa}")
        if q["kieu"] == "Đ-S" and any(y["dap_an"].strip() not in ("Đ", "S") for y in q["y"]):
            loi.append(f"{n}: ý Đ-S thiếu đáp án Đ/S")
        if q["kieu"] == "Nối" and not q["noi"]["cap"]:
            loi.append(f"{n}: Nối thiếu cặp")
        chu = json.dumps({k: q[k] for k in ("de_bai", "y", "phuong_an", "dap_an", "loi_giai")}, ensure_ascii=False)
        for c in CAM:
            if re.search(c, chu):
                loi.append(f"{n}: có chữ/ký tự cấm {c!r}")
        for k in ("de_bai", "loi_giai", "dap_an"):
            if q[k].replace("\\$", "").count("$") % 2:
                loi.append(f"{n}: {k} lệch dấu $")
        if q["phan"] == "II" and q["kieu"] != "Vẽ":
            pts = [float(x.replace(",", ".")) for x in re.findall(r"\\textit\{\(([\d,]+)đ\)\}", q["loi_giai"])]
            if q.get("diem_in_de") and pts and abs(sum(pts) - q["diem"]) > 1e-9:
                loi.append(f"{n}: điểm thành phần {so(sum(pts))} ≠ {so(q['diem'])}")
        if "\\boldmath" in (q.get("tikz") or "") + (q.get("tikz_dap_an") or ""):
            loi.append(f"{n}: \\boldmath trong tikz (font không có, xelatex lỗi)")
        if q.get("nghi_ngo"):
            print(f"  ⚠ {n} nghi ngờ: {q['nghi_ngo']}")
        if q.get("sua_so_voi_goc"):
            print(f"  ✎ {n} sửa so với gốc: {q['sua_so_voi_goc']}")
    T = tong(qs)
    if abs(T - 10) > 1e-9:
        loi.append(f"tổng điểm {so(T)} ≠ 10")
    print(f"  Phần I {so(tong(qs, 'I'))}đ · Phần II {so(tong(qs, 'II'))}đ · tổng {so(T)}đ")
    for x in loi:
        print("  ✗", x)
    return loi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key", choices=KEYS)
    ap.add_argument("--gom", action="store_true", help="gom kết quả Gemini (lần mới nhất) vào scripts/ck1_lop5_mau_tt/<key>.json")
    ap.add_argument("--ep", action="store_true", help="cho --gom ghi đè file đã có sua_tay")
    ap.add_argument("--kiem", action="store_true", help="chỉ kiểm file dữ liệu, không dựng seed")
    a = ap.parse_args()
    if a.gom:
        gom(a.key, a.ep)
        return
    d = nap(a.key)
    loi = kiem(d)
    if a.kiem:
        return
    if loi:
        print("  (còn lỗi kiểm máy — vẫn dựng để xem, sửa xong dựng lại)")
    f1 = dung_de(a.key, d)
    f2, muc, T = dung_ma_tran(a.key, d)
    print(f"✓ {f1.relative_to(ROOT)}\n✓ {f2.relative_to(ROOT)}")
    print("  mức: " + " · ".join(f"{m} {c} câu {so(dd)}đ" for m, (c, dd) in muc.items()))


if __name__ == "__main__":
    main()
