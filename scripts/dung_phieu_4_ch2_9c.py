#!/usr/bin/env python3
"""Dựng phiếu 4 chương II Đại số 9C — Ôn tập chương II (phần ôn ~57′ của buổi "ôn tập + kiểm tra chương 90′")
theo luật 30/11. Khuôn chép: scripts/dung_phieu_4_ch1_9c.py.

Khung: PHIEU[3] của scripts/khung_ch2_9c_luat_30_11.py (đọc qua import lúc chạy, máy so mã từng dòng) — thuyết minh
chương II phiếu "4": 15 dòng lớp + 25 dòng BTVN, kiem_tra_phut 90. Ôn C2-01 → C2-05, C2-08 → C2-10.
Đề NGUYÊN VĂN từ ngân hàng inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json (chỉ đổi sang LaTeX; lấy một ý
thì bỏ chữ "a)" và đổi "các phương trình" thành "phương trình"). Bài biển báo (tl-bdt-tr003-5) vẽ lại hai biển
bằng TikZ theo ảnh trang 3 tài liệu "1. BẤT ĐẲNG THỨC.pdf".
Đề kiểm tra chương KHÔNG đụng (việc khác dựng de-kiem-tra.json / kiem-tra-chuong/).

Chữ (kiểm tra bài cũ, khung lý thuyết ôn tập, sơ đồ tư duy, lời giải) do Gemini viết:
  scripts/gemini/viec_1112_p4_ch2_9c.py → storage/gemini/xong/p4ch2-1112-{lop,btvn-nb,btvn-th}.json
Đáp số đúng tính bằng SymPy ở dap_so() (đưa vào prompt + soát đầu ra).

    .venv/bin/python scripts/dung_phieu_4_ch2_9c.py          # in tóm tắt + kiểm đáp số (--kiem)
    .venv/bin/python scripts/dung_phieu_4_ch2_9c.py --ghi    # ghi seed (cần kết quả Gemini)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
DIR = ROOT / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
SLUG = "phieu-4-on-tap-chuong-ii"
OUT = DIR / f"{SLUG}.json"
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json"
XONG = ROOT / "storage/gemini/xong"
ID_LOP, ID_NB, ID_TH = "p4ch2-1112-lop", "p4ch2-1112-btvn-nb", "p4ch2-1112-btvn-th"
ID_SUA = "p4ch2-1112-sua"   # Thầy chốt 11/12: lời giải 3 câu NB thay (nhãn = mã ngân hàng)
MOI = ("gk1-ththcs-le-quy-don-2026-I3/c", "tl-bdt-tr003-6")

NGUON = {r["ma"]: r["nguon"] for r in json.loads(BANK.read_text(encoding="utf-8"))["rows"]}


def ng(ma: str, them: str = "") -> str:
    """Thẻ nguồn (ẩn trên bản HS) — chuỗi nguồn ngân hàng, bỏ số trang PDF."""
    s = NGUON[ma.split("/")[0]] if ma.split("/")[0] in NGUON else NGUON[ma]
    s = re.sub(r",\s*tr\.PDF\s*\d+", "", s)
    s = re.sub(r"\s*\(tr\.PDF[^)]*\)", "", s).replace("&", r"\&").replace("%", r"\%")
    return f"[[nguon:{s}{them}]]"


BAI: list[dict] = []


def bai(ma, muc, tier, de, **them):
    BAI.append(dict(ma=ma, muc=muc, tier=tier, de=de, **them))


Q = r"\qquad "
BR = r"[[br]]"

# ───────────────────────────── TRÊN LỚP — NHẬN BIẾT ─────────────────────────────
# Phương trình quy về bậc nhất
bai("ck1-hoang-liet-2025-1-1", "NB", "onclass",
    r"[NB] Giải phương trình: $(x+5)(3x-9)=0$. " + ng("ck1-hoang-liet-2025-1-1"))
bai("ck1-ly-son-2025-I2a", "NB", "onclass",
    r"[NB] Giải phương trình sau: $(x-5)(5x-1)=0$. " + ng("ck1-ly-son-2025-I2a"))
bai("ctst9-tr010-1", "NB", "onclass",
    r"Tìm điều kiện xác định của mỗi phương trình sau: " + ng("ctst9-tr010-1")
    + BR + r"a) [NB] $\dfrac{2x-1}{x+3}=1$;" + Q + r"b) [NB] $\dfrac{-2x}{2x+5}=\dfrac{1}{4-x}-1$.")
# Bất đẳng thức
bai("tl-pbt-tr035-11", "NB", "onclass",
    r"Hãy chỉ ra các bất đẳng thức diễn tả mỗi khẳng định sau: " + ng("tl-pbt-tr035-11")
    + BR + r"1) [NB] $a$ là số âm;" + Q + r"2) [NB] $b$ là số dương;"
    + BR + r"3) [NB] $t$ lớn hơn hoặc bằng $20$;" + Q + r"4) [NB] $m$ lớn hơn $50$.")
bai("ctst9-tr031-2/a", "NB", "onclass",
    r"[NB] Hãy cho biết bất đẳng thức được tạo thành khi cộng hai vế của bất đẳng thức $m>5$ với $-4$. "
    + ng("ctst9-tr031-2", ", ý a"))
# Thầy chốt 11/12 (NB lệch mức thì thay): gk1-luong-the-vinh-2026-2_2 (tính cước + so sánh) → câu dưới.
bai("gk1-ththcs-le-quy-don-2026-I3/c", "NB", "onclass",
    r"[NB] Cho $a<b$. Hãy so sánh: $-2a$ và $-2b$. " + ng("gk1-ththcs-le-quy-don-2026-I3", ", ý c"))
# Bất phương trình bậc nhất một ẩn
bai("ctst9-tr033-2", "NB", "onclass",
    r"[NB] Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn? " + ng("ctst9-tr033-2")
    + BR + r"$0x<0$;" + Q + r"$3x<0$;" + Q + r"$x^3+1\ge0$;" + Q + r"$-x+1\le0$.")
bai("cd9-tr037-2", "NB", "onclass",
    r"Cho biết giá trị $x=3$ là nghiệm của bất phương trình nào trong các bất phương trình sau: " + ng("cd9-tr037-2")
    + BR + r"a) [NB] $5x+4>4x-12$;" + Q + r"b) [NB] $x^2-3x+5\le4$.")
bai("ctst9-tr033-3", "NB", "onclass",
    r"[NB] Cho bất phương trình $x+3>0$. (1) Trong hai giá trị $x=0$ và $x=-5$, giá trị nào thoả mãn bất phương "
    r"trình? " + ng("ctst9-tr033-3"))
# Khung lượt 3 (12/12): trở lại ck1-thanh-tri-2024-I/2 — tl-pbt-tr045-7/2 trùng nguyên văn tl-pbt-tr036-1 (P3 BTVN);
# Thầy chốt giải ax + b dạng chuẩn là NB. Lời giải dùng lại bản Gemini lượt đầu (việc p4ch2-1112-lop, đã soát).
bai("ck1-thanh-tri-2024-I/2", "NB", "onclass",
    r"[NB] Giải bất phương trình sau: $-2x+6\ge0$. " + ng("ck1-thanh-tri-2024-I", ", ý 2"))

# ───────────────────────────── TRÊN LỚP — THÔNG HIỂU, VẬN DỤNG ─────────────────────────────
bai("ck1-nguyen-truong-to-2025-I1", "TH", "onclass",
    r"[TH] Giải phương trình: $10(2x-1)=(3x+7)(2x-1)$. " + ng("ck1-nguyen-truong-to-2025-I1"))
bai("gk1-ai-mo-2025-d2-I/b", "TH", "onclass",
    r"[TH] Giải phương trình sau: $\dfrac{3}{x+2}-\dfrac{4}{2-x}=\dfrac{7}{x^2-4}$. "
    + ng("gk1-ai-mo-2025-d2-I", ", ý b"))
bai("ck1-ai-mo-2025-II2", "TH", "onclass",
    r"[TH] Giải bất phương trình sau: $\dfrac{8-3x}{2}-x<5$. " + ng("ck1-ai-mo-2025-II2"))
bai("ck1-phuc-tho-2024-III2", "TH", "onclass",
    r"[TH] Trong một kì thi gồm ba môn Toán, Ngữ văn và Tiếng Anh. Điểm môn Toán và môn Ngữ văn tính theo hệ số $2$, "
    r"điểm môn Tiếng Anh tính theo hệ số $1$. Để trúng tuyển, điểm số trung bình của ba môn ít nhất phải bằng $8$. "
    r"Bạn Linh đã đạt $9{,}0$ điểm môn Toán và $7{,}5$ điểm môn Ngữ văn. Hãy tìm điểm số tối thiểu môn Tiếng Anh mà "
    r"bạn Linh phải đạt để trúng tuyển? " + ng("ck1-phuc-tho-2024-III2"))
bai("ck1-ai-mo-2025-III2", "VD", "onclass",
    r"[VD] Một người đi xe máy từ $A$ đến $B$ với vận tốc $40$ km/h. Lúc về, cũng trên quãng đường đó xe máy đi với "
    r"vận tốc $30$ km/h nên thời gian về nhiều hơn thời gian đi là $45$ phút. Tính độ dài quãng đường $AB$. "
    + ng("ck1-ai-mo-2025-III2"))

# ───────────────────────────── BTVN — NHẬN BIẾT ─────────────────────────────
bai("cd9-tr007-2", "NB", "btvn", r"[NB] Giải phương trình: $(4x+5)(3x-2)=0$. " + ng("cd9-tr007-2"))
bai("gk1-ai-mo-2025-d3-I/a", "NB", "btvn",
    r"[NB] Giải phương trình sau: $(x-2)\cdot(2x+6)=0$. " + ng("gk1-ai-mo-2025-d3-I", ", ý a"))
bai("gk1-bat-trang-2025-d1-2/a", "NB", "btvn",
    r"[NB] Giải phương trình sau: $(2x+1)(5-x)=0$. " + ng("gk1-bat-trang-2025-d1-2", ", ý a"))
bai("gk1-son-dong-2024-d2-1/a", "NB", "btvn",
    r"[NB] Giải phương trình sau: $(x+5)(x-4)=0$. " + ng("gk1-son-dong-2024-d2-1", ", ý a"))
bai("ctst9-tr009-2", "NB", "btvn",
    r"Giải các phương trình: " + ng("ctst9-tr009-2")
    + BR + r"a) [NB] $(x-7)(5x+4)=0$;" + Q + r"b) [NB] $(2x+9)\left(\dfrac23x-5\right)=0$.")
bai("cd9-tr009-1", "NB", "btvn",
    r"Tìm điều kiện xác định của mỗi phương trình sau: " + ng("cd9-tr009-1")
    + BR + r"a) [NB] $\dfrac{2x+1}{x-2}=5$;" + Q + r"b) [NB] $\dfrac{2}{5x-3}=1+\dfrac{1}{x+2}$.")
bai("tl-bdt-tr003-5", "NB", "btvn",
    r"Dùng các dấu $>$, $<$, $\ge$, $\le$ để diễn tả: " + ng("tl-bdt-tr003-5")
    + BR + r"a) [NB] Tốc độ $v$ đúng quy định với biển báo giao thông ở Hình a."
    + BR + r"b) [NB] Trọng tải $P$ của toàn bộ xe khi đi qua cầu đúng quy định với biển báo giao thông ở Hình b.",
    figure={"tikz": (r"\begin{tikzpicture}"
                     r"\draw[line width=3pt, red!85!black, fill=white] (0,0) circle (0.8);"
                     r"\node at (0,0) {\bfseries\LARGE 70};"
                     r"\node at (0,-1.15) {\small Hình a};"
                     r"\draw[line width=3pt, red!85!black, fill=white] (2.2,0) circle (0.8);"
                     r"\node at (2.2,0) {\bfseries\LARGE 10\textsuperscript{t}};"
                     r"\node at (2.2,-1.15) {\small Hình b};"
                     r"\end{tikzpicture}"),
            "pos": "right", "width": "0.30"})
bai("tl-bdt-tr001-1", "NB", "btvn",
    r"Trong các cặp bất đẳng thức sau đây, cặp bất đẳng thức nào cùng chiều? " + ng("tl-bdt-tr001-1")
    + BR + r"a) [NB] $3<4$ và $11<23$;" + Q + r"b) [NB] $\sqrt{50}>7$ và $6>\sqrt{34}$;"
    + Q + r"c) [NB] $\sqrt{17}>\sqrt{13}$ và $\sqrt{82}<\sqrt{97}$.")
bai("tl-bdt-tr006-3/a", "NB", "btvn",
    r"[NB] Không thực hiện phép tính, hãy so sánh: $2+28{,}5\cdot6$ và $3+28{,}5\cdot6$. "
    + ng("tl-bdt-tr006-3", ", ý a"))
bai("tl-bdt-tr006-2/a", "NB", "btvn",
    r"[NB] Cho $a<b$, hãy so sánh: $a-3$ và $b-3$. " + ng("tl-bdt-tr006-2", ", ý a"))
bai("ctst9-tr031-3/a", "NB", "btvn",
    r"[NB] So sánh hai số $x$ và $y$ trong trường hợp sau: $x+5>y+5$. " + ng("ctst9-tr031-3", ", ý a"))
bai("tl-cd123-tr013-2", "NB", "btvn",
    r"Những bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn? " + ng("tl-cd123-tr013-2")
    + BR + r"a) [NB] $2x-1>0$." + Q + r"b) [NB] $x^2-3x+1\le0$." + Q + r"c) [NB] $12-0x>5$."
    + BR + r"d) [NB] $\sqrt{x}+1\ge0$." + Q + r"e) [NB] $\sqrt{2}x-4\le1$.")
bai("tl-pbt-tr002-1", "NB", "btvn",
    r"[NB] Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn? Hãy chọn câu đúng? " + ng("tl-pbt-tr002-1"),
    options=[r"$x-\dfrac{1}{2y^2}<0$", r"$y<10-2x$", r"$\dfrac34-y<1$", r"$0+0\cdot y\ge8$"], answer="C")
bai("tl-bpt-tr002-4", "NB", "btvn",
    r"Kiểm tra xem số $x=3$ có phải là nghiệm của mỗi bất phương trình sau hay không: " + ng("tl-bpt-tr002-4")
    + BR + r"a) [NB] $2x-7<0$;" + Q + r"b) [NB] $-0{,}3x+1{,}7\le0$;" + Q + r"c) [NB] $-5x^2+2x>0$.")
bai("tl-bpt-tr002-6", "NB", "btvn",
    r"Kiểm tra xem số nào là nghiệm của mỗi bất phương trình tương ứng sau đây. " + ng("tl-bpt-tr002-6")
    + BR + r"a) [NB] $x^2-3x+2>0$ với $x=-3$; $x=1{,}5$."
    + BR + r"b) [NB] $2-2x<3x+1$ với $x=\dfrac25$; $x=\dfrac15$.")
# Thầy chốt 11/12: tl-pbt-tr026-2 (lập BPT một bước, sát TH) → câu dưới; vẽ hai biển theo bảng trang 3 tài liệu.
bai("tl-bdt-tr003-6", "NB", "btvn",
    r"Dưới đây là hình ảnh của hai biển báo tốc độ giao thông (đơn vị: km/h) dành cho ô tô, máy kéo, mô tô. Gọi $v$ "
    r"(km/h) là tốc độ lưu thông của các phương tiện cơ giới khi đi trên đoạn đường có một trong hai biển báo trên. "
    r"Hãy dùng các bất đẳng thức để mô tả điều kiện của $v$ theo quy định thể hiện trên mỗi biển báo. "
    + ng("tl-bdt-tr003-6")
    + BR + r"a) [NB] Biển báo ghi $50$ (tốc độ tối đa cho phép là $50$ km/h);"
    + BR + r"b) [NB] Biển báo ghi $30$ (tốc độ tối thiểu cho phép là $30$ km/h).",
    figure={"tikz": (r"\begin{tikzpicture}"
                     r"\draw[line width=2.4pt, red!85!black, fill=white] (0,0) circle (0.6);"
                     r"\node at (0,0) {\bfseries\Large 50};"
                     r"\node[align=center, font=\scriptsize] at (0,-1.1) {Tốc độ tối đa\\cho phép là 50 km/h};"
                     r"\fill[cyan!60!blue] (2.6,0) circle (0.6);"
                     r"\node[white] at (2.6,0) {\bfseries\Large 30};"
                     r"\node[align=center, font=\scriptsize] at (2.6,-1.1) {Tốc độ tối thiểu\\cho phép là 30 km/h};"
                     r"\end{tikzpicture}"),
            "pos": "ben", "width": "0.40"})

# ───────────────────────────── BTVN — THÔNG HIỂU, VẬN DỤNG ─────────────────────────────
bai("gk1-ban-mai-2024-1/b", "TH", "btvn",
    r"[TH] Giải phương trình sau: $2x(x+5)-(x^2-25)=0$. " + ng("gk1-ban-mai-2024-1", ", ý b"))
bai("gk1-dich-vong-hau-2025-I1", "TH", "btvn",
    r"[TH] Giải phương trình: $(x-3)(x+2)-x^2+9=0$. " + ng("gk1-dich-vong-hau-2025-I1"))
bai("ck1-nguyen-truong-to-2025-I2", "TH", "btvn",
    r"[TH] Giải phương trình: $\dfrac{2x-2}{x-3}-\dfrac{x-5}{x+3}=\dfrac{-21}{x^2-9}$. "
    + ng("ck1-nguyen-truong-to-2025-I2"))
bai("gk1-nguyen-cong-tru-2024-21/b", "TH", "btvn",
    r"[TH] Một mảnh vườn hình vuông có kích thước một cạnh bằng $x$ ($x>0$, m). Người ta mở rộng mảnh vườn đó thành "
    r"hình chữ nhật có chiều rộng là $x$ (m) và chiều dài là $x+3$ (m). Tìm $x$ biết rằng phần diện tích tăng thêm "
    r"của mảnh vườn là $21$ m$^2$. " + ng("gk1-nguyen-cong-tru-2024-21", ", ý b"))
bai("cd9-tr032-6", "TH", "btvn", r"[TH] Cho $a\ge b$. Chứng minh: $5b-2\le5a-2$. " + ng("cd9-tr032-6"))
bai("ck1-ba-dinh-2024-I3", "TH", "btvn",
    r"[TH] Giải bất phương trình $x^2-3x+1\ge2(x-1)-x(3-x)$. " + ng("ck1-ba-dinh-2024-I3"))
bai("ck1-phan-dinh-giot-2024-III2", "TH", "btvn",
    r"[TH] Bạn Mai làm một bài thi Toán gồm $30$ câu hỏi trắc nghiệm, mỗi câu đúng được cộng $4$ điểm, mỗi câu sai "
    r"bị trừ $1$ điểm, câu nào không làm thì không bị trừ cũng không được cộng điểm. Bạn Mai đã làm $25$ câu và đạt "
    r"hơn $82$ điểm. Hãy cho biết bạn Mai cần trả lời ít nhất bao nhiêu câu hỏi đúng để đạt số điểm như trên? "
    + ng("ck1-phan-dinh-giot-2024-III2"))
bai("ck1-ngo-si-lien-2025-22", "VD", "btvn",
    r"[VD] Hằng ngày, Hải thường đạp xe với vận tốc $8$ km/h trên cung đường từ nhà đến trường để vừa kịp giờ vào "
    r"lớp. Sáng nay, vì muốn tranh thủ ôn bài đầu giờ, Hải dự định đạp xe nhanh hơn $4$ km/h so với mọi ngày để "
    r"đến sớm $10$ phút. Hỏi quãng đường từ nhà Hải đến trường dài bao nhiêu km? " + ng("ck1-ngo-si-lien-2025-22"))
bai("cd9-tr034-1", "VD", "btvn",
    r"[VD] Chỉ số khối cơ thể, thường được biết đến với tên viết tắt BMI (tiếng Anh là Body Mass Index) cho phép "
    r"đánh giá thể trạng của một người là gầy, bình thường hay béo. Chỉ số khối cơ thể của một người được tính theo "
    r"công thức sau: $\mathrm{BMI}=\dfrac{m}{h^2}$, trong đó $m$ là khối lượng cơ thể tính theo kilôgam, $h$ là chiều "
    r"cao tính theo mét. Căn cứ vào bảng đánh giá thể trạng ở người lớn theo BMI đối với khu vực châu Á -- Thái Bình "
    r"Dương, một người đàn ông có $\mathrm{BMI}\ge 30$ sẽ bị béo phì độ II (trung bình) hoặc độ III (nặng). Bác Dũng "
    r"có chiều cao $1{,}65$ m và cân nặng ít nhất $82$ kg. Hỏi bác Dũng có bị béo phì độ II hoặc độ III hay không? "
    + ng("cd9-tr034-1"))

# Số thẻ (= số [NB]/[TH]/[VD] trong đề) phải khớp khung.
for _b in BAI:
    _b["the"] = len(re.findall(r"\[(?:NB|TH|VD)\]", _b["de"]))


def khop_khung() -> None:
    """So BAI với PHIEU[3] của khung (đọc import lúc chạy, lấy bản mới nhất): mã, mức, số thẻ, thứ tự, lớp/BTVN."""
    import khung_ch2_9c_luat_30_11 as K
    p = K.PHIEU[3]
    k = [(t[1], t[2], t[3], "onclass") for t in p["lop"]] + [(t[1], t[2], t[3], "btvn") for t in p["btvn"]]
    m = [(b["ma"], b["muc"], b["the"], b["tier"]) for b in BAI]
    assert k == m, "LỆCH KHUNG:\n" + "\n".join(f"  khung {a}  ≠  phiếu {b}" for a, b in zip(k, m) if a != b) \
        + (f"\n  độ dài {len(k)} ≠ {len(m)}" if len(k) != len(m) else "")


def gan_nhan():
    """dang_id = mức + thứ tự dòng trong nhóm mức của TM (thứ tự khung); nhãn Bài N theo thứ tự in."""
    dem = {}
    for b in BAI:
        dem[b["muc"]] = dem.get(b["muc"], 0) + 1
        b["dang_id"] = f'{b["muc"]}{dem[b["muc"]]}'
    for i, b in enumerate(BAI_IN, 1):
        b["label"] = f"Bài {i}."


# Thứ tự in khác khung một chỗ: BTVN câu trắc nghiệm tl-pbt-tr002-1 đứng TRƯỚC câu tự trình bày tl-cd123-tr013-2
# (dan_dat_gate: chọn → tự trình bày, không quay ngược). dang_id vẫn theo dòng TM.
_DOI = ("tl-cd123-tr013-2", "tl-pbt-tr002-1")
BAI_IN = list(BAI)
_i, _j = (next(k for k, b in enumerate(BAI_IN) if b["ma"] == m) for m in _DOI)
BAI_IN[_i], BAI_IN[_j] = BAI_IN[_j], BAI_IN[_i]
# tl-bdt-tr003-6 (biển tốc độ, BĐT) đứng ngay sau tl-bdt-tr003-5 trong mạch bất đẳng thức, không đứng cuối mạch BPT.
_b6 = next(b for b in BAI_IN if b["ma"] == "tl-bdt-tr003-6")
BAI_IN.remove(_b6)
BAI_IN.insert(next(k for k, b in enumerate(BAI_IN) if b["ma"] == "tl-bdt-tr003-5") + 1, _b6)
gan_nhan()
NHAN = {b["ma"]: b["label"] for b in BAI}


# ───────────────────────────── ĐÁP SỐ (SymPy) ─────────────────────────────
def dap_so() -> dict[str, str]:
    from sympy import (Rational as R, symbols, solveset, S, Eq, simplify, expand, solve_univariate_inequality,
                       Interval, oo, sqrt, Symbol)
    x = symbols("x", real=True)
    a, b = symbols("a b", real=True)

    def nghiem(lhs, rhs=0):
        return solveset(Eq(lhs, rhs), x, S.Reals)

    def bpt(e):
        return solve_univariate_inequality(e, x, relational=False)

    D = {}
    L = NHAN
    assert nghiem((x + 5) * (3 * x - 9)) == {-5, 3}
    D[L["ck1-hoang-liet-2025-1-1"]] = "$x=-5$ hoặc $x=3$."
    assert nghiem((x - 5) * (5 * x - 1)) == {5, R(1, 5)}
    D[L["ck1-ly-son-2025-I2a"]] = r"$x=5$ hoặc $x=\dfrac15$."
    D[L["ctst9-tr010-1"]] = r"a) $x\ne-3$. b) $x\ne-\dfrac52$ và $x\ne4$."
    D[L["tl-pbt-tr035-11"]] = r"1) $a<0$. 2) $b>0$. 3) $t\ge20$. 4) $m>50$."
    D[L["ctst9-tr031-2/a"]] = r"$m+(-4)>5+(-4)$, tức là $m-4>1$."
    D[L["gk1-ththcs-le-quy-don-2026-I3/c"]] = r"$a<b$ nên $-2a>-2b$ (nhân hai vế với $-2<0$ thì đổi chiều)."
    D[L["ctst9-tr033-2"]] = r"$3x<0$ và $-x+1\le0$ ($0x<0$ có hệ số của $x$ bằng $0$; $x^3+1\ge0$ có $x^3$)."
    assert 5 * 3 + 4 > 4 * 3 - 12 and not (9 - 9 + 5 <= 4)
    D[L["cd9-tr037-2"]] = (r"a) $x=3$ là nghiệm ($19>0$ đúng). b) $x=3$ không là nghiệm ($3^2-3\cdot3+5=5\le4$ sai). "
                           r"Vậy $x=3$ là nghiệm của bất phương trình a).")
    assert 0 + 3 > 0 and not (-5 + 3 > 0)
    D[L["ctst9-tr033-3"]] = r"$x=0$ thoả mãn ($3>0$ đúng); $x=-5$ không thoả mãn ($-2>0$ sai)."
    assert bpt(-2 * x + 6 >= 0) == Interval(-oo, 3)
    D[L["ck1-thanh-tri-2024-I/2"]] = r"$x\le3$."
    assert nghiem(10 * (2 * x - 1), (3 * x + 7) * (2 * x - 1)) == {R(1, 2), 1}
    D[L["ck1-nguyen-truong-to-2025-I1"]] = r"$(2x-1)(3-3x)=0$; $x=\dfrac12$ hoặc $x=1$."
    s = nghiem(3 / (x + 2) - 4 / (2 - x), 7 / (x ** 2 - 4))
    assert s == {R(5, 7)}, s
    D[L["gk1-ai-mo-2025-d2-I/b"]] = (r"ĐKXĐ: $x\ne2$, $x\ne-2$. Quy đồng: $3(x-2)+4(x+2)=7$, $7x+2=7$, "
                                     r"$x=\dfrac57$ (thoả mãn ĐKXĐ).")
    assert bpt((8 - 3 * x) / 2 - x < 5) == Interval.open(R(-2, 5), oo)
    D[L["ck1-ai-mo-2025-II2"]] = r"$8-3x-2x<10$, $-5x<2$, $x>-\dfrac25$."
    assert bpt((2 * 9 + 2 * R(15, 2) + x) / 5 >= 8) == Interval(7, oo)
    D[L["ck1-phuc-tho-2024-III2"]] = (r"Gọi $x$ là điểm môn Tiếng Anh ($0\le x\le10$). "
                                      r"$\dfrac{2\cdot9{,}0+2\cdot7{,}5+x}{5}\ge8$, $33+x\ge40$, $x\ge7$. "
                                      r"Điểm tối thiểu môn Tiếng Anh là $7$ điểm.")
    assert nghiem(x / 30 - x / 40, R(3, 4)) == {90}
    D[L["ck1-ai-mo-2025-III2"]] = (r"Gọi độ dài $AB$ là $x$ (km, $x>0$). Đổi $45$ phút $=\dfrac34$ giờ. "
                                   r"$\dfrac{x}{30}-\dfrac{x}{40}=\dfrac34$, $\dfrac{x}{120}=\dfrac34$, $x=90$. "
                                   r"Quãng đường $AB$ dài $90$ km.")
    # BTVN
    assert nghiem((4 * x + 5) * (3 * x - 2)) == {R(-5, 4), R(2, 3)}
    D[L["cd9-tr007-2"]] = r"$x=-\dfrac54$ hoặc $x=\dfrac23$."
    assert nghiem((x - 2) * (2 * x + 6)) == {2, -3}
    D[L["gk1-ai-mo-2025-d3-I/a"]] = r"$x=2$ hoặc $x=-3$."
    assert nghiem((2 * x + 1) * (5 - x)) == {R(-1, 2), 5}
    D[L["gk1-bat-trang-2025-d1-2/a"]] = r"$x=-\dfrac12$ hoặc $x=5$."
    assert nghiem((x + 5) * (x - 4)) == {-5, 4}
    D[L["gk1-son-dong-2024-d2-1/a"]] = r"$x=-5$ hoặc $x=4$."
    assert nghiem((x - 7) * (5 * x + 4)) == {7, R(-4, 5)}
    assert nghiem((2 * x + 9) * (R(2, 3) * x - 5)) == {R(-9, 2), R(15, 2)}
    D[L["ctst9-tr009-2"]] = r"a) $x=7$ hoặc $x=-\dfrac45$. b) $x=-\dfrac92$ hoặc $x=\dfrac{15}2$."
    D[L["cd9-tr009-1"]] = r"a) $x\ne2$. b) $x\ne\dfrac35$ và $x\ne-2$."
    D[L["tl-bdt-tr003-5"]] = r"a) $v\le70$ (km/h). b) $P\le10$ (tấn)."
    assert sqrt(50) > 7 and 6 > sqrt(34) and sqrt(17) > sqrt(13) and sqrt(82) < sqrt(97)
    D[L["tl-bdt-tr001-1"]] = r"Cặp a) và cặp b) cùng chiều; cặp c) không cùng chiều (một dấu $>$, một dấu $<$)."
    D[L["tl-bdt-tr006-3/a"]] = r"$2<3$ nên $2+28{,}5\cdot6<3+28{,}5\cdot6$ (cộng cùng một số vào hai vế)."
    D[L["tl-bdt-tr006-2/a"]] = r"$a<b$ nên $a+(-3)<b+(-3)$, tức là $a-3<b-3$."
    D[L["ctst9-tr031-3/a"]] = r"Cộng $-5$ vào hai vế: $x>y$."
    D[L["tl-cd123-tr013-2"]] = r"a) và e) là bất phương trình bậc nhất một ẩn; b), c), d) không phải."
    D[L["tl-pbt-tr002-1"]] = r"Chọn C ($\dfrac34-y<1$ có dạng $ay+b<0$ với $a=-1\ne0$)."
    assert (2 * 3 - 7 < 0) and not (R(-3, 10) * 3 + R(17, 10) <= 0) and not (-5 * 9 + 6 > 0)
    D[L["tl-bpt-tr002-4"]] = (r"a) Có ($-1<0$ đúng). b) Không ($0{,}8\le0$ sai). c) Không ($-39>0$ sai).")
    f = x ** 2 - 3 * x + 2
    assert f.subs(x, -3) == 20 and f.subs(x, R(3, 2)) == R(-1, 4)
    assert (2 - 2 * R(2, 5) < 3 * R(2, 5) + 1) and not (2 - 2 * R(1, 5) < 3 * R(1, 5) + 1)
    D[L["tl-bpt-tr002-6"]] = (r"a) $x=-3$ là nghiệm ($20>0$); $x=1{,}5$ không ($-0{,}25>0$ sai). "
                              r"b) $x=\dfrac25$ là nghiệm ($\dfrac65<\dfrac{11}5$); $x=\dfrac15$ không "
                              r"($\dfrac85<\dfrac85$ sai).")
    D[L["tl-bdt-tr003-6"]] = r"a) $v\le50$. b) $v\ge30$."
    assert nghiem(2 * x * (x + 5) - (x ** 2 - 25)) == {-5}
    D[L["gk1-ban-mai-2024-1/b"]] = r"$(x+5)(2x-x+5)=0$, $(x+5)^2=0$, $x=-5$."
    assert nghiem((x - 3) * (x + 2) - x ** 2 + 9) == {3}
    D[L["gk1-dich-vong-hau-2025-I1"]] = r"$(x-3)(x+2)-(x-3)(x+3)=0$, $-(x-3)=0$, $x=3$."
    s = nghiem((2 * x - 2) / (x - 3) - (x - 5) / (x + 3), R(-21) / (x ** 2 - 9))
    assert s == {0, -12}, s
    D[L["ck1-nguyen-truong-to-2025-I2"]] = (r"ĐKXĐ: $x\ne3$, $x\ne-3$. Quy đồng: $(2x-2)(x+3)-(x-5)(x-3)=-21$, "
                                            r"$x^2+12x=0$, $x(x+12)=0$; $x=0$ hoặc $x=-12$ (đều thoả mãn ĐKXĐ).")
    assert expand(x * (x + 3) - x ** 2) == 3 * x and nghiem(3 * x, 21) == {7}
    D[L["gk1-nguyen-cong-tru-2024-21/b"]] = (r"Phần diện tích tăng thêm: $x(x+3)-x^2=3x$ (m$^2$). "
                                             r"$3x=21$, $x=7$ (thoả mãn $x>0$). Vậy $x=7$ (m).")
    D[L["cd9-tr032-6"]] = r"$a\ge b$ nên $5a\ge5b$ (nhân với $5>0$), $5a-2\ge5b-2$, tức là $5b-2\le5a-2$."
    assert bpt(x ** 2 - 3 * x + 1 >= 2 * (x - 1) - x * (3 - x)) == Interval(-oo, R(3, 2))
    D[L["ck1-ba-dinh-2024-I3"]] = r"Rút gọn: $-3x+1\ge-x-2$, $-2x\ge-3$, $x\le\dfrac32$."
    assert bpt(4 * x - (25 - x) > 82) == Interval.open(R(107, 5), oo)
    D[L["ck1-phan-dinh-giot-2024-III2"]] = (r"Gọi $x$ là số câu trả lời đúng ($x\in\mathbb{N}$, $x\le25$); số câu sai "
                                            r"$25-x$. $4x-(25-x)>82$, $5x>107$, $x>21{,}4$. Bạn Mai cần trả lời "
                                            r"đúng ít nhất $22$ câu.")
    assert nghiem(x / 8 - x / 12, R(1, 6)) == {4}
    D[L["ck1-ngo-si-lien-2025-22"]] = (r"Gọi quãng đường là $x$ (km, $x>0$). Vận tốc sáng nay $8+4=12$ (km/h); "
                                       r"đổi $10$ phút $=\dfrac16$ giờ. $\dfrac{x}{8}-\dfrac{x}{12}=\dfrac16$, "
                                       r"$\dfrac{x}{24}=\dfrac16$, $x=4$. Quãng đường dài $4$ km.")
    assert R(82, 1) / (R(165, 100) ** 2) > 30
    D[L["cd9-tr034-1"]] = (r"$h=1{,}65$ m nên $h^2=2{,}7225>0$; $m\ge 82$ nên "
                           r"$\mathrm{BMI}=\dfrac{m}{h^2}\ge\dfrac{82}{2{,}7225}\approx 30{,}12>30$. "
                           r"Bác Dũng bị béo phì độ II hoặc độ III.")
    assert set(D) == set(NHAN.values()), set(NHAN.values()) - set(D)
    return D


# ───────────────────────────── GHÉP PHIẾU ─────────────────────────────
def gem(i):
    p = XONG / f"{i}.json"
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))["ket_qua"]


def heading(t):
    return {"type": "para", "variant": "heading", "text": t}


def so(ds):
    n = [int(b["label"][4:-1]) for b in ds]
    return f"Bài {n[0]}--{n[-1]}" if len(n) > 1 else f"Bài {n[0]}"


MACH_NB = {  # mạch của câu NB trên lớp (tiêu đề nhỏ)
    "pt": ("ck1-hoang-liet-2025-1-1", "ck1-ly-son-2025-I2a", "ctst9-tr010-1"),
    "bdt": ("tl-pbt-tr035-11", "ctst9-tr031-2/a", "gk1-ththcs-le-quy-don-2026-I3/c"),
    "bpt": ("ctst9-tr033-2", "cd9-tr037-2", "ctst9-tr033-3", "ck1-thanh-tri-2024-I/2"),
}


def lap_seed(lg: dict, lt: dict) -> dict:
    probs = []
    for b in BAI_IN:
        p = {"type": "problem", "label": b["label"], "level": {"NB": 1, "TH": 2, "VD": 3}[b["muc"]],
             "tier": b["tier"], "dang_id": b["dang_id"], "statement": b["de"], "solution": lg[b["label"]],
             "hints": []}
        if "options" in b:
            p.update(options=b["options"], answer=b["answer"])
        if "figure" in b:
            p["figure"] = b["figure"]
        probs.append(p)
    P = {b["ma"]: p for b, p in zip(BAI_IN, probs)}
    lop = [p for p in probs if p["tier"] == "onclass"]
    nha = [p for p in probs if p["tier"] == "btvn"]
    m1, m2, m3 = ([P[m] for m in MACH_NB[k]] for k in ("pt", "bdt", "bpt"))
    th_pt = [P["ck1-nguyen-truong-to-2025-I1"], P["gk1-ai-mo-2025-d2-I/b"]]
    th_bpt = [P["ck1-ai-mo-2025-II2"], P["ck1-phuc-tho-2024-III2"]]
    vd = [P["ck1-ai-mo-2025-III2"]]
    nb_lop = m1 + m2 + m3
    assert [p["label"] for p in nb_lop + th_pt + th_bpt + vd] == [p["label"] for p in lop]

    dich = {"type": "para", "text": (
        rf"\textbf{{Đích của buổi học:}} {so(vd)} — giải bài toán bằng cách lập phương trình (chuyển động) trước khi "
        rf"làm bài kiểm tra chương II.[[br]]{so(m1)} ôn phương trình tích và điều kiện xác định; {so(m2)} ôn bất đẳng "
        rf"thức và tính chất; {so(m3)} ôn bất phương trình bậc nhất một ẩn và nghiệm của nó; {so(th_pt)} giải "
        rf"phương trình quy về bậc nhất; {so(th_bpt)} giải và lập bất phương trình; {so(vd)} vận dụng.")}
    review = {"kind": "review", "number": 1, "title": "Khám phá",
              "teacher_note": ("Kiểm tra bài cũ 3--5 phút: HS trả lời miệng các câu hỏi nhớ lại kiến thức trọng tâm "
                               "chương II trước khi vào ôn tập và kiểm tra chương."),
              "blocks": [{"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": lt["opener_text"]},
                         {"type": "para", "text": r"\textbf{Nhắc lại kiến thức đã học.}"},
                         {"type": "noted", "variant": "note", "text": KIEN_THUC_NEN}]}
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ",
               "teacher_note": ("Hệ thống nhanh các khung kiến thức của chương II (5 phút) để HS đối chiếu khi làm "
                                "bài ôn tập và đề kiểm tra."),
               "blocks": [{"type": "noted", "variant": "theory", "title": c["title"], "text": c["text"]}
                          for c in lt["concept_blocks"]]}
    p1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết",
          "teacher_note": (f"Khoảng 22 phút — {so(nb_lop)} là câu nhận biết, HS trả lời miệng hoặc viết nhanh, GV "
                           f"chữa nhanh. {so(m1)}: phương trình tích $A\\cdot B=0$ thì $A=0$ hoặc $B=0$; điều kiện "
                           f"xác định là mọi mẫu khác $0$. {so(m2)}: viết bất đẳng thức, cộng cùng một số vào hai vế. "
                           f"{so(m3)}: nhận dạng $ax+b>0$ với $a\\ne0$, thay giá trị kiểm tra nghiệm, giải bất "
                           f"phương trình (nhân, chia với số âm thì đổi chiều)."),
          "blocks": [dich, heading("Nhận biết — phương trình quy về phương trình bậc nhất một ẩn"), *m1,
                     heading("Nhận biết — bất đẳng thức"), *m2,
                     heading("Nhận biết — bất phương trình bậc nhất một ẩn"), *m3]}
    p2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu và vận dụng",
          "teacher_note": (f"Khoảng 36 phút — HS TỰ làm, không gợi ý, GV gọi lên bảng chữa: {so(th_pt)} giải "
                           f"phương trình ({so(th_pt[:1])} chuyển vế, đặt nhân tử chung; {so(th_pt[1:])} điều kiện "
                           f"xác định, quy đồng, đối chiếu); {so(th_bpt)} bất phương trình ({so(th_bpt[1:])} chọn ẩn, "
                           f"điều kiện, lập bất phương trình theo \"ít nhất\"). {so(vd)} làm cá nhân rồi chữa: ẩn là "
                           "quãng đường, đổi phút ra giờ, lập phương trình theo thời gian."),
          "blocks": [heading("Thông hiểu — phương trình quy về phương trình bậc nhất một ẩn"), *th_pt,
                     heading("Thông hiểu — bất phương trình bậc nhất một ẩn"), *th_bpt,
                     heading("Vận dụng"), *vd]}
    # BTVN chia mạch bằng tiêu đề nhỏ (để trắc nghiệm đứng đầu mạch BPT, dan_dat_gate);
    # bài BTVN đầu tiên không có tiêu đề (BTVN in trang riêng, tiêu đề sẽ rơi lại trang trước)
    dau_mach = {"tl-bdt-tr003-5": "Nhận biết — bất đẳng thức",
                "tl-pbt-tr002-1": "Nhận biết — bất phương trình bậc nhất một ẩn",
                "gk1-ban-mai-2024-1/b": "Thông hiểu", "ck1-ngo-si-lien-2025-22": "Vận dụng"}
    nha_mach = []
    for b, p in zip(BAI_IN, probs):
        if p["tier"] != "btvn":
            continue
        if b["ma"] in dau_mach:
            nha_mach.append(heading(dau_mach[b["ma"]]))
        nha_mach.append(p)
    refl = {"kind": "reflection", "number": 5, "title": "Tổng kết",
            "teacher_note": (f"Sơ đồ tư duy 3--5 phút cuối phần ôn tập. Bài tập về nhà {so(nha)} in thành phiếu "
                             "riêng. Dành 90 phút còn lại làm đề kiểm tra chương II."),
            "blocks": [dict(type="mindmap", **sua_so_do(lt["mindmap"])),
                       {"type": "para", "text": r"\textbf{Bài tập về nhà}"}, *nha_mach]}
    return {"slug": SLUG, "title": "Ôn tập chương II", "eyebrow": "ĐẠI SỐ — CHƯƠNG II · PHIẾU 4",
            "grade_label": "Lớp 9 • Ôn vào 10", "class_tier": "C",
            "chuong": "chuong-02-bat-dang-thuc-bat-phuong-trinh",
            "btvn_phieu_rieng": True, "kiem_tra_phut": 90, "luat_16_11": True, "luat_30_11": True,
            "don_trang": True, "stages": [review, concept, p1, p2, refl]}


def sua_so_do(m: dict) -> dict:
    """Chỉ giữ con có ô điền (khung đòi chỗ theo số ô); ô điền chữ để ngoài $…$."""
    m = json.loads(json.dumps(m))
    for nh in m["branches"]:
        nh["children"] = [c for c in nh["children"] if "[[blank" in c["label"]]
        for c in nh["children"]:
            c["label"] = re.sub(r"\$(\[\[blank:[0-9.]+cm\]\])\$", r"\1", c["label"])
    return m


KIEN_THUC_NEN = (r"$\bullet$\; Phân tích đa thức thành nhân tử: đặt nhân tử chung, hằng đẳng thức (Toán 8).[[br]]"
                 r"$\bullet$\; Mẫu thức chung, quy đồng mẫu các phân thức (Toán 8).[[br]]"
                 r"$\bullet$\; Giải phương trình bậc nhất một ẩn, quy tắc chuyển vế (Toán 8).[[br]]"
                 r"$\bullet$\; Quãng đường, vận tốc, thời gian: $s=v\cdot t$, $t=\dfrac{s}{v}$ (Toán 7, Toán 8).")


def nhip(g: str) -> str:
    """Claude sửa nhịp chữ Gemini (không đổi toán): dấu chấm tròn Unicode ⇒ $\\bullet$ như phần trên lớp."""
    g = g.replace("[[br]]Suy ra $", "[[br]]$").replace("[[br]]suy ra $", "[[br]]$")
    g = g.replace("• ", r"$\bullet$\; ")
    return g


# Sửa tay sau khi soát đầu ra Gemini (nhãn → [(cũ, mới)]), mỗi cặp phải khớp đúng một lần.
SUA_CHU: dict[str, list[tuple[str, str]]] = {
    NHAN["ctst9-tr031-3/a"]: [("vào hai vế của bất phương trình $x+5>y+5$", "vào hai vế của bất đẳng thức $x+5>y+5$")],
    "Bài 34.": [("[[br]]$x^2-9\\ne0$ nên $x\\ne3$ và $x\\ne-3$.", ""),
                ("$x(x+12)=0$[[br]]$x(x+12)=0$ nên", "$x(x+12)=0$ nên"),
                ("$x=0$ hoặc $x+12=0$.[[br]]$\\bullet$\; $x=0$ (thoả mãn ĐKXĐ).[[br]]$\\bullet$\; $x+12=0$ nên $x=-12$ (thoả mãn ĐKXĐ).",
                 "$x=0$ hoặc $x+12=0$.[[br]]$x+12=0$ nên $x=-12$.[[br]]Giá trị $x=0$ và $x=-12$ đều thoả mãn ĐKXĐ.")],
    "Bài 13.": [("Nhân hai vế với $2>0$, ta được: $", "Nhân hai vế với $2>0$ (giữ chiều bất phương trình), ta có[[br]]$")],
    "Bài 36.": [("(giữ chiều bất đẳng thức), ta được $5a", "(giữ chiều bất đẳng thức), ta có $5a")],
    "Bài 37.": [("[[br]]$x^2-3x+1\\ge2x-2-3x+x^2$", "[[br]]Phá ngoặc ở vế phải, ta có $x^2-3x+1\\ge2x-2-3x+x^2$")],
    "Bài 12.": [("[[br]]$2-x\\ne0$ nên", "[[br]]\\hspace*{1.4em}$2-x\\ne0$ nên")],
}
SUA_TAY: dict[str, str] = {
    "Bài 40.": (
        r"Gọi $m$ (kg) là cân nặng của bác Dũng. Theo đề bài, ta có $m\ge 82$.[[br]]"
        r"Với chiều cao $h=1{,}65$ m, ta tính $h^2=1{,}65^2=2{,}7225>0$.[[br]]"
        r"Chia hai vế của bất đẳng thức $m\ge 82$ cho $2{,}7225>0$ (giữ chiều bất đẳng thức), ta có[[br]]"
        r"$\mathrm{BMI}=\dfrac{m}{h^2}\ge\dfrac{82}{2{,}7225}$.[[br]]"
        r"Ta có $\dfrac{82}{2{,}7225}\approx 30{,}12>30$.[[br]]"
        r"Theo tính chất bắc cầu, ta có $\mathrm{BMI}>30$.[[br]]"
        r"Vậy bác Dũng bị béo phì độ II hoặc độ III."
    ),
}


def sua_chu(lg: dict) -> dict:
    for k, ds in SUA_CHU.items():
        for cu, moi in ds:
            assert lg[k].count(cu) == 1, (k, cu)
            lg[k] = lg[k].replace(cu, moi)
    return lg


def main() -> int:
    khop_khung()
    D = dap_so()
    for b in BAI:
        print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} {b["the"]} {b["de"][:80]}')
    print(f"Khớp khung PHIEU[3]: {len(BAI)} bài · Đáp số SymPy: {len(D)} bài OK")
    for b in BAI:
        the = re.findall(r"\[(NB|TH|VD)\]", b["de"])
        assert the and set(the) == {b["muc"]}, b["label"]
    if "--ghi" not in sys.argv:
        return 0
    gs = [gem(i) for i in (ID_LOP, ID_NB, ID_TH)]
    assert all(gs), "chưa có kết quả Gemini"
    lg = {m["label"]: nhip(m["solution"]) for g in gs for m in g["loi_giai"]}
    # Gemini nhận nhãn theo thứ tự khung (trước khi đổi chỗ _DOI) ⇒ đổi sang nhãn in.
    cu = {f"Bài {i}.": b["ma"] for i, b in enumerate(BAI, 1)}
    lg = {NHAN[cu[k]]: v for k, v in lg.items() if cu[k] not in MOI and NHAN[cu[k]] not in SUA_TAY}   # vị trí đã thay câu: bỏ lời giải cũ
    g4 = gem(ID_SUA)
    assert g4, "chưa có kết quả Gemini việc sửa"
    lg.update({NHAN[m["label"]]: nhip(m["solution"]) for m in g4["loi_giai"] if m["label"] in MOI})
    lg = sua_chu(lg)
    lg.update(SUA_TAY)
    thieu = set(NHAN.values()) - set(lg)
    assert not thieu, thieu
    out = lap_seed(lg, gs[0])
    from gop_bai_ch2_9c import gop_bai_cung_lenh
    gop_bai_cung_lenh(out, [
        # Trên lớp — Nhận biết
        {"labels": ["Bài 1.", "Bài 2."], "lenh": "Giải các phương trình:", "per_line": 2},
        # Trên lớp — Thông hiểu
        {"labels": ["Bài 11.", "Bài 12."], "lenh": "Giải các phương trình:", "per_line": 2},
        # BTVN — Nhận biết
        {"labels": ["Bài 16.", "Bài 17.", "Bài 18.", "Bài 19.", "Bài 20."], "lenh": "Giải các phương trình:", "per_line": 2},
        # BTVN — Thông hiểu
        {"labels": ["Bài 32.", "Bài 33.", "Bài 34."], "lenh": "Giải các phương trình:", "per_line": 2},
    ])
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
