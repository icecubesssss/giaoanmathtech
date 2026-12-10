#!/usr/bin/env python3
"""Dựng phiếu 4 chương I Đại số 9C — Ôn tập chương I (phần ôn ~57′ của buổi "ôn tập + kiểm tra chương 90′")
theo luật 30/11.

Khung: thuyết minh chương I đã duyệt (phiếu "4", 16 dòng lớp + 19 dòng BTVN, kiem_tra_phut 90) — sinh từ
scripts/khung_ch1_9c_luat_30_11.py (PHIEU[3]) + scripts/tm_ch1_9c_luat_30_11.py.
Đề NGUYÊN VĂN từ ngân hàng inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json (chỉ đổi sang LaTeX, bỏ chữ
"a)" khi chỉ lấy một ý); hai câu NB ngoài ngân hàng chép từ ảnh SGK Toán 8 Cánh Diều tập 1 (PDF trang 38, 44):
  tr.37 Bài 1b (điều kiện xác định của 4x/(x^2+16)) · tr.43 Bài 5c (xí nghiệp 10 000 sản phẩm).
Đề kiểm tra chương (DE_KT) KHÔNG đụng — do việc khác dựng trong de-kiem-tra.json.

Chữ (lý thuyết ôn tập, kiểm tra bài cũ, sơ đồ tư duy, lời giải) do Gemini viết:
  scripts/gemini/viec_1012_p4_ch1_9c.py → storage/gemini/xong/dung-1012-p4-ch1-9c-{lop,btvn}.json
Đáp số đúng tính bằng SymPy ở hàm dap_so() (đưa vào prompt + soát đầu ra).

    .venv/bin/python scripts/dung_phieu_4_ch1_9c.py          # in tóm tắt + kiểm đáp số
    .venv/bin/python scripts/dung_phieu_4_ch1_9c.py --ghi    # ghi seed (cần kết quả Gemini)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
SLUG = "phieu-4-on-tap-chuong-i"
OUT = DIR / f"{SLUG}.json"
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json"
XONG = ROOT / "storage/gemini/xong"
ID_LOP, ID_BTVN = "dung-1012-p4-ch1-9c-lop", "dung-1012-p4-ch1-9c-btvn"
ID_NB_MOI = "dung-1012-p4-ch1-9c-nb-moi"   # lời giải NB thay thế (cd-b2-lt3)
ID_VD_MOI = "dung-1012-p4-ch1-9c-vd-moi"   # lời giải VD thêm (gk1-tam-hiep-2025-3.2)


def he(*pt: str) -> str:
    return r"$\begin{cases}" + r"\\".join(pt) + r"\end{cases}$"


def ng(ma: str, them: str = "") -> str:
    """Thẻ nguồn (ẩn trên bản HS) — lấy đúng chuỗi nguồn ngân hàng, bỏ '(tr.PDF …)'."""
    if ma.startswith("ngoai:"):
        s = ma[6:]
    else:
        s = NGUON[ma]
    s = re.sub(r"\s*\(tr\.PDF[^)]*\)", "", s).replace("&", r"\&").replace("%", r"\%")
    return f"[[nguon:{s}{them}]]"


NGUON = {r["ma"]: r["nguon"] for r in json.loads(BANK.read_text(encoding="utf-8"))["rows"]}

# Mỗi bài: khoá = mã ngân hàng (thứ tự = thứ tự in trên phiếu), giá trị = dict.
#   tm: số dòng TM (stt) · muc · tier · de (statement) · options/answer cho trắc nghiệm
#   Thứ tự trên phiếu gom theo mạch (PT bậc nhất hai ẩn → hệ → kiến thức cũ), khác thứ tự dòng TM.
BAI: list[dict] = []


def bai(ma, tm, muc, tier, de, **them):
    BAI.append(dict(ma=ma, tm=tm, muc=muc, tier=tier, de=de, **them))


# ───────────────────────────── TRÊN LỚP — NHẬN BIẾT ─────────────────────────────
# Mạch 1: phương trình bậc nhất hai ẩn
bai("ctst-cc-tn4", 5, "NB", "onclass",
    r"[NB] Phương trình nào sau đây không phải là phương trình bậc nhất hai ẩn? " + ng("ctst-cc-tn4"),
    options=[r"$5x-y=3$.", r"$\sqrt5x+0y=0$.", r"$0x-4y=\sqrt6$.", r"$0x+0y=12$."], answer="D")
bai("ctst-2-th2", 6, "NB", "onclass",
    r"Cho phương trình $3x+2y=4$. (1) " + ng("ctst-2-th2", ", ý a, b")
    + r"[[br]]a) [NB] Trong hai cặp số $(1;2)$ và $(2;-1)$, cặp số nào là nghiệm của phương trình (1)?"
    r"[[br]]b) [NB] Tìm $y_0$ để cặp số $(4;y_0)$ là nghiệm của phương trình (1).")
bai("cd-b2-bt1", 7, "NB", "onclass",
    r"Trong các cặp số $(8;1)$, $(-3;6)$, $(4;-1)$, $(0;2)$, cho biết cặp số nào là nghiệm của mỗi phương trình "
    r"sau: " + ng("cd-b2-bt1")
    + r"[[br]]a) [NB] $x-2y=6$;\qquad b) [NB] $x+y=3$.")
# Mạch 2: hệ hai phương trình bậc nhất hai ẩn
bai("tl-pthpt2-13-tr3", 1, "NB", "onclass",
    r"[NB] Trong các hệ phương trình sau, hệ nào không phải là hệ phương trình bậc nhất hai ẩn? "
    + ng("tl-pthpt2-13-tr3"),
    options=[he("3x-y=5", "x+2y=-1"), he("-3y=6", "3x+5y=15"), he("x^2-4y^2=0", "2x+5y=7"),
             he("2x-3y=-3", "3x-15=0")], answer="C")
bai("tl-pthpt2-3-tr1", 8, "NB", "onclass",
    r"[NB] Chỉ ra các hệ hai phương trình bậc nhất hai ẩn trong các hệ phương trình sau: "
    + ng("tl-pthpt2-3-tr1")
    + r"[[br]]" + he("y+2x^2=1", "y^2+2x=1") + r";\qquad " + he("3x-4y=-5", "4x+3y=15") + r";\qquad "
    + he(r"\dfrac1y-7x=-1", "x+y=2") + r";\qquad " + he("y=9", "x=0") + r";\qquad " + he("y^3-x=0", "x-y=0") + ".")
bai("gk1-thach-ban-2024-I", 9, "NB", "onclass",
    r"Cho hệ phương trình sau: $\begin{cases}x+3y=-2 & (1)\\5x+8y=11 & (2)\end{cases}$ "
    + ng("gk1-thach-ban-2024-I")
    + r"[[br]]a) [NB] Kiểm tra xem cặp số $(1;-1)$ có là nghiệm của phương trình (1) không?"
    r"[[br]]b) [NB] Kiểm tra xem cặp số $\left(0;-\dfrac23\right)$ có là nghiệm của hệ phương trình trên không?")
bai("cd-b2-vd8", 10, "NB", "onclass",
    r"Cho hệ phương trình: " + he("2x-3y=5", "x+3y=-11") + ". Trong các cặp số sau, cặp số nào là nghiệm của hệ "
    r"phương trình đã cho? " + ng("cd-b2-vd8")
    + r"[[br]]a) [NB] $(-2;-3)$.\qquad b) [NB] $(1;-1)$.")
# Mạch 3: kiến thức cũ dùng cho hệ đặt ẩn phụ
bai("ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b", 11, "NB", "onclass",
    r"[NB] Viết điều kiện xác định của phân thức sau: $\dfrac{4x}{x^2+16}$. "
    + ng("ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b"))

# ───────────────────────────── TRÊN LỚP — THÔNG HIỂU, VẬN DỤNG ─────────────────────────────
bai("gk1-nguyen-cong-tru-2024-1c", 12, "TH", "onclass",
    r"[TH] Giải hệ phương trình sau: " + he("2x+3y=5", "5x-4y=1") + ". " + ng("gk1-nguyen-cong-tru-2024-1c"))
bai("gk1-tung-thien-2026-2", 13, "TH", "onclass",
    r"[TH] Giải hệ phương trình sau: " + he("2(x+3y)-(x-3y)=2", "3(x-2y)+4x=y-1") + ". "
    + ng("gk1-tung-thien-2026-2", ", ý b"))
bai("gk1-xuan-phuong-2024-3", 14, "TH", "onclass",
    r"[TH] Giải bài toán bằng cách lập phương trình hoặc hệ phương trình. " + ng("gk1-xuan-phuong-2024-3")
    + r"[[br]]Hai lớp 9A và 9B có tổng số $82$ học sinh. Trong dịp tết trồng cây, mỗi học sinh lớp 9A trồng $2$ "
    r"cây, mỗi học sinh lớp 9B trồng $3$ cây, nên cả hai lớp trồng được $206$ cây. Tính số học sinh của mỗi lớp?")
bai("gk2-nam-tu-liem-2025-III", 15, "TH", "onclass",
    r"[TH] Bác Lan có $400$ triệu đồng để đầu tư vào hai khoản: trái phiếu và gửi tiết kiệm ngân hàng với kì hạn "
    r"$12$ tháng. Lãi suất của trái phiếu và gửi tiết kiệm ngân hàng lần lượt là $7\%$/năm và $6\%$/năm. Tính số "
    r"tiền mà bác Lan đầu tư vào mỗi khoản để mỗi năm nhận được tiền lãi là $25$ triệu đồng từ hai khoản đầu tư "
    r"đó. " + ng("gk2-nam-tu-liem-2025-III"))
bai("ck2-pgd-ha-dong-2024-III1", 16, "TH", "btvn",
    r"[TH] Bác Bình mua một chiếc quạt trần và một chiếc tivi với tổng giá niêm yết là $7{,}7$ triệu đồng. Nhân dịp "
    r"ngày lễ 30 tháng 4, cửa hàng giảm giá bán của quạt trần giảm $10\%$, giảm giá bán của tivi là $15\%$. Do đó "
    r"bác Bình được giảm $980$ nghìn đồng với cả hai mặt hàng so với giá niêm yết. Hỏi giá niêm yết của mỗi mặt "
    r"hàng trên là bao nhiêu? " + ng("ck2-pgd-ha-dong-2024-III1"))

# ───────────────────────────── BTVN — NHẬN BIẾT ─────────────────────────────
bai("ctst-2-bt1", 17, "NB", "btvn",
    r"Trong các phương trình sau, phương trình nào là phương trình bậc nhất hai ẩn? Xác định các hệ số $a$, $b$, "
    r"$c$ của mỗi phương trình bậc nhất hai ẩn đó. " + ng("ctst-2-bt1")
    + r"[[br]]a) [NB] $2x+5y=-7$;\qquad b) [NB] $0x-0y=5$;\qquad c) [NB] $0x-\dfrac54y=3$;\qquad "
    r"d) [NB] $0{,}2x+0y=-1{,}5$.")
bai("tl-pthpt2-1-tr1", 23, "NB", "btvn",
    r"[NB] Chỉ ra các phương trình bậc nhất hai ẩn $x$ và $y$ trong các trường hợp sau: " + ng("tl-pthpt2-1-tr1")
    + r"[[br]]$y-2x^2=1$;\qquad $3x-4y=5$;\qquad $\dfrac1x-y=7$;\qquad $0x+y=9$;\qquad $y^3-x=0$.")
bai("ctst-2-vd2", 21, "NB", "btvn",
    r"[NB] Cho phương trình $3x-y=1$. Trong hai cặp số $(1;2)$ và $(1;-2)$, cặp số nào là nghiệm của phương trình "
    r"đã cho? " + ng("ctst-2-vd2"))
bai("cd-b2-lt2", 24, "NB", "btvn",
    r"[NB] Nêu hai nghiệm của phương trình: $6x-5y=11$. " + ng("cd-b2-lt2"))
bai("cd-b2-vd4", 18, "NB", "btvn",
    r"[NB] Cho phương trình $x+0y=2$. Chứng tỏ rằng các cặp số $(2;1)$, $(2;2)$, $(2;3)$ là nghiệm của phương "
    r"trình trên. " + ng("cd-b2-vd4", ", ý a"))
bai("cd-b2-vd5", 19, "NB", "btvn",
    r"[NB] Cho phương trình $0x+2y=4$. Chứng tỏ rằng các cặp số $(-1;2)$, $(1;2)$, $(2;2)$ là nghiệm của phương "
    r"trình trên. " + ng("cd-b2-vd5", ", ý a"))
bai("cd-b2-vd6", 20, "NB", "btvn",
    r"[NB] Cho phương trình $2x+y=4$. Chứng tỏ rằng các cặp số $(2;0)$, $(0;4)$ là nghiệm của phương trình trên. "
    + ng("cd-b2-vd6", ", ý a"))
bai("ctst-2-vd4", 22, "NB", "btvn",
    r"Trong các hệ phương trình sau, hệ phương trình nào là hệ hai phương trình bậc nhất hai ẩn? "
    + ng("ctst-2-vd4")
    + r"[[br]]a) [NB] " + he("x+3y=3", "2x+y=-4") + r";\qquad b) [NB] " + he("0x+0y=-5", "2x+7y=3")
    + r";\qquad c) [NB] " + he("2x+0y=0", "0x-3y=1") + ".")
bai("cd-b2-lt3", 25, "NB", "btvn",
    r"[NB] Cho ví dụ về hệ hai phương trình bậc nhất hai ẩn. " + ng("cd-b2-lt3"))

# ───────────────────────────── BTVN — THÔNG HIỂU, VẬN DỤNG ─────────────────────────────
bai("gk1-le-quy-don-duong-noi-2026-II", 26, "TH", "btvn",
    r"[TH] Giải hệ phương trình sau: " + he("3(x+y)-2(y+2)=-4", "2(x-y)+y=5") + ". "
    + ng("gk1-le-quy-don-duong-noi-2026-II", ", ý b"))
bai("gk1-ngoc-thuy-2025-II", 27, "TH", "btvn",
    r"[TH] Giải hệ phương trình sau: " + he("2(x-1)+2(y+3)=8", "5(x-2)+3(y-1)=-3") + ". "
    + ng("gk1-ngoc-thuy-2025-II", ", ý 2"))
bai("ck1-giang-vo-2025-III", 28, "TH", "btvn",
    r"[TH] Giải bài toán sau bằng cách lập phương trình hoặc hệ phương trình. " + ng("ck1-giang-vo-2025-III")
    + r"[[br]]Trong một chuyến đi ủng hộ đồng bào miền Trung chịu ảnh hưởng bởi bão lũ, một tổ chức từ thiện đã "
    r"thuê $20$ chiếc xe để vận chuyển hàng hóa cứu trợ. Tổ chức đó thuê hai loại phương tiện: xe tải lớn có thể "
    r"chở được tối đa $7$ tấn và xe bán tải có thể chở được tối đa $3$ tấn mỗi xe. Biết rằng các xe đều chở tối "
    r"đa khối lượng hàng cho phép và sau một chuyến vận chuyển, số hàng cứu trợ được chở đi là $112$ tấn. Hỏi tổ "
    r"chức đã thuê bao nhiêu chiếc xe mỗi loại?")
bai("ck1-hai-ba-trung-2024-I2", 29, "TH", "btvn",
    r"[TH] Giải bài toán bằng cách lập phương trình hoặc hệ phương trình. " + ng("ck1-hai-ba-trung-2024-I2")
    + r"[[br]]Một nhóm cổ động viên bóng đá dự định mua vé xem đội tuyển Việt Nam thi đấu. Ban tổ chức phát hành "
    r"hai loại vé với mệnh giá khác nhau. Nếu mua $3$ vé loại I và $5$ vé loại II thì hết tổng số tiền $1\,900$ "
    r"nghìn đồng. Nếu mua $4$ vé loại I và $4$ vé loại II thì hết tổng số tiền là $2\,000$ nghìn đồng. Tính giá "
    r"tiền của một vé loại I và một vé loại II.")
bai("gk1-dich-vong-hau-2025-II1", 30, "TH", "btvn",
    r"[TH] Giải bài toán sau bằng cách lập phương trình hoặc hệ phương trình. " + ng("gk1-dich-vong-hau-2025-II1")
    + r"[[br]]Bạn An muốn mua hai quyển sách tham khảo Toán và Ngữ văn tại nhà sách. Tổng giá bìa (giá gốc) của "
    r"hai quyển sách tham khảo này là $450\,000$ đồng. Nhân dịp đầu năm học mới, nhà sách giảm giá $20\%$ cho "
    r"quyển sách tham khảo Toán và $10\%$ cho quyển sách tham khảo Ngữ văn. Do đó, bạn An chỉ phải trả tổng cộng "
    r"$380\,000$ đồng. Hỏi giá bìa (giá gốc) của mỗi quyển sách tham khảo trên là bao nhiêu?")
bai("gk1-ba-dinh-2026-III", 31, "TH", "btvn",
    r"[TH] Giải bài toán bằng cách lập phương trình hoặc hệ phương trình. " + ng("gk1-ba-dinh-2026-III")
    + r"[[br]]Sau khi tổ chức Đại hội chi đội thành công, cô giáo chủ nhiệm quyết định thưởng mỗi bạn trong lớp "
    r"một cốc trà sữa. Cô giáo đã mua $45$ cốc trà sữa gồm trà sữa trân châu và trà sữa phô mai. Giá mỗi cốc trà "
    r"sữa trân châu, trà sữa phô mai lần lượt là $33\,000$ đồng và $28\,000$ đồng. Tổng số tiền cô giáo thanh toán "
    r"cho cửa hàng là $1\,360\,000$ đồng. Hỏi cô giáo đã mua bao nhiêu cốc trà sữa mỗi loại?")
bai("gk1-le-quy-don-2024-III1", 32, "TH", "btvn",
    r"[TH] Giải bài toán sau bằng cách lập phương trình hoặc hệ phương trình: " + ng("gk1-le-quy-don-2024-III1")
    + r"[[br]]Trong kì thi tuyển sinh vào lớp 10 THPT năm học 2024 -- 2025, hai trường THCS A và B có tất cả "
    r"$750$ học sinh dự thi. Trong số học sinh của trường A dự thi có $80\%$ số học sinh trúng tuyển, còn trong số "
    r"học sinh trường B dự thi có $70\%$ số học sinh trúng tuyển. Biết tổng số học sinh trúng tuyển của hai trường "
    r"là $560$ học sinh. Tính số học sinh dự thi của mỗi trường?")
bai("gk1-le-quy-don-2025-1", 33, "VD", "btvn",
    r"[VD] Giải hệ phương trình " + he(r"\dfrac1x-\dfrac2y=2", r"\dfrac3x+\dfrac1y=1") + ". "
    + ng("gk1-le-quy-don-2025-1", ", ý b"))
bai("gk1-thanh-cong-2025-III1", 34, "VD", "onclass",
    r"[VD] Hai vòi nước cùng chảy vào một bể không có nước thì sau $12$ giờ đầy bể. Nếu hai vòi cùng chảy vào bể "
    r"trong $3$ giờ rồi khóa vòi 2 lại, vòi 1 chảy tiếp trong $15$ giờ nữa sẽ đầy bể. Hỏi nếu chảy một mình thì "
    r"mỗi vòi chảy trong bao lâu sẽ đầy bể? " + ng("gk1-thanh-cong-2025-III1"))
bai("gk2-nhat-tan-2025-III1", 35, "TH", "btvn",
    r"[TH] Năm ngoái, hai công ty kinh doanh bán được $7\,200$ sản phẩm. Năm nay, công ty thứ nhất bán được số sản "
    r"phẩm vượt mức $15\%$, công ty thứ hai bán được số sản phẩm vượt mức $12\%$ so với năm ngoái. Do đó năm nay, "
    r"cả hai công ty bán được $8\,190$ sản phẩm. Hỏi năm ngoái, mỗi công ty đã bán được bao nhiêu sản phẩm? "
    + ng("gk2-nhat-tan-2025-III1"))

# Thầy duyệt 10/12 (sau): BTVN 75′ < 90′ ⇒ thêm 1 VD làm chung – làm riêng (C1-07), cuối BTVN.
bai("gk1-tam-hiep-2025-3.2", 33, "VD", "btvn",
    r"[VD] Ban tổ chức Chương trình nghệ thuật quốc gia “80 năm hành trình Độc lập -- Tự do -- Hạnh phúc” thuê "
    r"hai đội kỹ thuật (Đội I và Đội II) cùng lắp đặt hệ thống âm thanh và ánh sáng. Nếu cả hai đội cùng làm việc "
    r"thì sau $6$ giờ sẽ hoàn thành công việc. Thực tế, đội I làm trong $4$ giờ rồi nghỉ thì đội II phải làm trong "
    r"$12$ giờ để hoàn thành công việc. Hỏi nếu mỗi đội làm một mình thì bao lâu xong việc? "
    + ng("gk1-tam-hiep-2025-3.2"))

# ───────────────────────────── NHÃN, MÃ DẠNG ─────────────────────────────
def gan_nhan():
    """Nhãn Bài 1… theo thứ tự in; dang_id = mức + thứ tự dòng trong nhóm mức của TM (khớp spec_gate)."""
    thu_tu_tm = sorted(BAI, key=lambda b: b["tm"])
    dem = {}
    for b in thu_tu_tm:
        dem[b["muc"]] = dem.get(b["muc"], 0) + 1
        b["dang_id"] = f'{b["muc"]}{dem[b["muc"]]}'
    for i, b in enumerate(BAI, 1):
        b["label"] = f"Bài {i}."


# Thầy chốt 10/12 (qua điều phối) — chuẩn mức bài lập hệ có %: lấy % một lần trên ẩn = TH, hai lớp = VD.
#   quạt trần (giảm giá một lần) VD→TH xuống BTVN; hai công ty vượt mức VD→TH; hai vòi nước (VD làm chung)
#   lên lớp; NB xí nghiệp (hai bước, trùng P3) thay bằng SGK Cánh Diều 9 tập 1 §2 Luyện tập 3 (cd-b2-lt3).
# KHUNG_MOI = thứ tự tuple PHIEU[3] trong khung SAU khi sửa ("lop" rồi "btvn") ⇒ dang_id đếm theo mức.
KHUNG_MOI = ["tl-pthpt2-13-tr3", "ctst-cc-tn4", "ctst-2-th2", "cd-b2-bt1", "tl-pthpt2-3-tr1", "gk1-thach-ban-2024-I",
             "cd-b2-vd8", "ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b", "gk1-nguyen-cong-tru-2024-1c",
             "gk1-tung-thien-2026-2", "gk1-xuan-phuong-2024-3", "gk2-nam-tu-liem-2025-III", "gk1-thanh-cong-2025-III1",
             "ctst-2-bt1", "cd-b2-vd4", "cd-b2-vd5", "cd-b2-vd6", "ctst-2-vd2", "ctst-2-vd4", "tl-pthpt2-1-tr1",
             "cd-b2-lt2", "cd-b2-lt3", "gk1-le-quy-don-duong-noi-2026-II", "gk1-ngoc-thuy-2025-II",
             "ck1-giang-vo-2025-III", "ck1-hai-ba-trung-2024-I2", "gk1-dich-vong-hau-2025-II1", "gk1-ba-dinh-2026-III",
             "gk1-le-quy-don-2024-III1", "ck2-pgd-ha-dong-2024-III1", "gk2-nhat-tan-2025-III1", "gk1-le-quy-don-2025-1",
             "gk1-tam-hiep-2025-3.2"]
THU_TU_IN = ["ctst-cc-tn4", "ctst-2-th2", "cd-b2-bt1", "tl-pthpt2-13-tr3", "tl-pthpt2-3-tr1", "gk1-thach-ban-2024-I",
             "cd-b2-vd8", "ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b", "gk1-nguyen-cong-tru-2024-1c",
             "gk1-tung-thien-2026-2", "gk1-xuan-phuong-2024-3", "gk2-nam-tu-liem-2025-III", "gk1-thanh-cong-2025-III1",
             "ctst-2-bt1", "tl-pthpt2-1-tr1", "ctst-2-vd2", "cd-b2-lt2", "cd-b2-vd4", "cd-b2-vd5", "cd-b2-vd6",
             "ctst-2-vd4", "cd-b2-lt3", "gk1-le-quy-don-duong-noi-2026-II", "gk1-ngoc-thuy-2025-II",
             "ck1-giang-vo-2025-III", "ck1-hai-ba-trung-2024-I2", "gk1-dich-vong-hau-2025-II1", "gk1-ba-dinh-2026-III",
             "gk1-le-quy-don-2024-III1", "ck2-pgd-ha-dong-2024-III1", "gk2-nhat-tan-2025-III1", "gk1-le-quy-don-2025-1",
             "gk1-tam-hiep-2025-3.2"]
_B = {b["ma"]: b for b in BAI}
assert sorted(_B) == sorted(KHUNG_MOI) == sorted(THU_TU_IN)
BAI[:] = [_B[m] for m in THU_TU_IN]
for _i, _m in enumerate(KHUNG_MOI, 1):
    _B[_m]["tm"] = _i

gan_nhan()
NHAN = {b["ma"]: b["label"] for b in BAI}
# Thầy duyệt 10/12 (qua điều phối): cắt 3 câu NB lặp kiểu "cặp số nào là nghiệm" — TM dòng 2, 3, 4
# (2x+y=4 trùng BTVN; hai câu hệ chỉ thay số). TM sẽ xoá 3 dòng này ⇒ dang_id đánh theo TM sau khi xoá.
CAT = ("tl-pthpt2-2-tr1", "tl-pthpt2-4-tr2", "ctst-2-th4", "ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~43, Bài 5c")
# Thứ tự in lúc giao Gemini (nhãn Bài 1–35 trong storage/gemini/xong/dung-1012-p4-ch1-9c-*.json).
THU_TU_CU = ["ctst-cc-tn4", "tl-pthpt2-2-tr1", "ctst-2-th2", "cd-b2-bt1", "tl-pthpt2-13-tr3", "tl-pthpt2-3-tr1",
             "tl-pthpt2-4-tr2", "ctst-2-th4", "gk1-thach-ban-2024-I", "cd-b2-vd8",
             "ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b", "gk1-nguyen-cong-tru-2024-1c", "gk1-tung-thien-2026-2",
             "gk1-xuan-phuong-2024-3", "gk2-nam-tu-liem-2025-III", "ck2-pgd-ha-dong-2024-III1", "ctst-2-bt1",
             "tl-pthpt2-1-tr1", "ctst-2-vd2", "cd-b2-lt2", "cd-b2-vd4", "cd-b2-vd5", "cd-b2-vd6", "ctst-2-vd4",
             "ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~43, Bài 5c", "gk1-le-quy-don-duong-noi-2026-II",
             "gk1-ngoc-thuy-2025-II", "ck1-giang-vo-2025-III", "ck1-hai-ba-trung-2024-I2", "gk1-dich-vong-hau-2025-II1",
             "gk1-ba-dinh-2026-III", "gk1-le-quy-don-2024-III1", "gk1-le-quy-don-2025-1", "gk1-thanh-cong-2025-III1",
             "gk2-nhat-tan-2025-III1"]


# ───────────────────────────── ĐÁP SỐ (SymPy) ─────────────────────────────
def dap_so() -> dict[str, str]:
    """Đáp số đúng từng bài (khoá = nhãn), tính bằng SymPy — đưa vào prompt Gemini và để soát đầu ra."""
    from sympy import Rational as R, symbols, solve, simplify, together, factor
    x, y, u, v = symbols("x y u v")

    def la_nghiem(pts, *pt):
        return [all(simplify(e.subs({x: a, y: b})) == 0 for e in pt) for a, b in pts]

    def giai(*pt):
        s = solve(pt, [x, y], dict=True)
        assert len(s) == 1, s
        return s[0][x], s[0][y]

    D = {}
    L = {**NHAN, **{m: "_cat_" + m for m in CAT}}
    D[L["ctst-cc-tn4"]] = "Chọn D ($0x+0y=12$ có $a=b=0$)."
    r = la_nghiem([(1, 2), (3, -2), (-4, R(1, 2))], 2 * x + y - 4)
    assert r == [True, True, False]
    D[L["tl-pthpt2-2-tr1"]] = "$(1;2)$ và $(3;-2)$ là nghiệm; $(-4;0{,}5)$ không là nghiệm ($2\\cdot(-4)+0{,}5=-7{,}5\\ne4$)."
    assert la_nghiem([(1, 2), (2, -1)], 3 * x + 2 * y - 4) == [False, True]
    y0 = solve(3 * 4 + 2 * y - 4, y)[0]
    assert y0 == -4
    D[L["ctst-2-th2"]] = "a) $(2;-1)$ là nghiệm, $(1;2)$ không là nghiệm ($3+4=7\\ne4$). b) $12+2y_0=4$ nên $y_0=-4$."
    pts = [(8, 1), (-3, 6), (4, -1), (0, 2)]
    assert la_nghiem(pts, x - 2 * y - 6) == [True, False, True, False]
    assert la_nghiem(pts, x + y - 3) == [False, True, True, False]
    D[L["cd-b2-bt1"]] = "a) $(8;1)$ và $(4;-1)$. b) $(-3;6)$ và $(4;-1)$."
    D[L["tl-pthpt2-13-tr3"]] = "Chọn C (phương trình $x^2-4y^2=0$ có $x^2$, $y^2$)."
    D[L["tl-pthpt2-3-tr1"]] = ("Hai hệ " + he("3x-4y=-5", "4x+3y=15") + " và " + he("y=9", "x=0")
                               + "; ba hệ còn lại có $x^2$, $y^2$, $\\dfrac1y$, $y^3$ nên không phải.")
    assert la_nghiem([(1, 2), (-2, 3)], 3 * x + y - 5, 2 * x - 3 * y + 4) == [True, False]
    D[L["tl-pthpt2-4-tr2"]] = "$(1;2)$ là nghiệm của hệ; $(-2;3)$ không ($3\\cdot(-2)+3=-3\\ne5$)."
    assert la_nghiem([(0, 2), (-5, 3)], x + 5 * y - 10, 2 * x - y + 13) == [False, True]
    D[L["ctst-2-th4"]] = "$(-5;3)$ là nghiệm; $(0;2)$ không ($2\\cdot0-2=-2\\ne-13$)."
    assert la_nghiem([(1, -1)], x + 3 * y + 2) == [True]
    assert la_nghiem([(0, R(-2, 3))], x + 3 * y + 2) == [True]
    assert la_nghiem([(0, R(-2, 3))], 5 * x + 8 * y - 11) == [False]
    D[L["gk1-thach-ban-2024-I"]] = ("a) Có ($1+3\\cdot(-1)=-2$). b) Không: thỏa (1) nhưng "
                                    "$5\\cdot0+8\\cdot\\left(-\\dfrac23\\right)=-\\dfrac{16}3\\ne11$.")
    assert la_nghiem([(-2, -3), (1, -1)], 2 * x - 3 * y - 5, x + 3 * y + 11) == [True, False]
    D[L["cd-b2-vd8"]] = "a) $(-2;-3)$ là nghiệm. b) $(1;-1)$ không: thỏa PT thứ nhất, $1+3\\cdot(-1)=-2\\ne-11$."
    D[L["ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b"]] = (
        "Điều kiện $x^2+16\\ne0$; vì $x^2+16\\ge16>0$ với mọi $x$ nên phân thức xác định với mọi số thực $x$.")
    assert giai(2 * x + 3 * y - 5, 5 * x - 4 * y - 1) == (1, 1)
    D[L["gk1-nguyen-cong-tru-2024-1c"]] = "$(x;y)=(1;1)$."
    s = giai(2 * (x + 3 * y) - (x - 3 * y) - 2, 3 * (x - 2 * y) + 4 * x - (y - 1))
    assert s == (R(1, 14), R(3, 14))
    D[L["gk1-tung-thien-2026-2"]] = ("Thu gọn: $x+9y=2$, $7x-7y=-1$; nghiệm $(x;y)=\\left(\\dfrac1{14};\\dfrac3{14}\\right)$ "
                                     "(đáp án đề gốc cũng ra số này).")
    assert giai(x + y - 82, 2 * x + 3 * y - 206) == (40, 42)
    D[L["gk1-xuan-phuong-2024-3"]] = "Hệ $x+y=82$, $2x+3y=206$; lớp 9A $40$ học sinh, lớp 9B $42$ học sinh."
    assert giai(x + y - 400, R(7, 100) * x + R(6, 100) * y - 25) == (100, 300)
    D[L["gk2-nam-tu-liem-2025-III"]] = ("Hệ $x+y=400$, $0{,}07x+0{,}06y=25$ (triệu đồng); trái phiếu $100$ triệu đồng, "
                                        "gửi tiết kiệm $300$ triệu đồng.")
    assert giai(x + y - R(77, 10), R(1, 10) * x + R(15, 100) * y - R(98, 100)) == (R(7, 2), R(21, 5))
    D[L["ck2-pgd-ha-dong-2024-III1"]] = ("Đổi $980$ nghìn đồng $=0{,}98$ triệu đồng. Hệ $x+y=7{,}7$, $0{,}1x+0{,}15y=0{,}98$; "
                                         "quạt trần $3{,}5$ triệu đồng, tivi $4{,}2$ triệu đồng.")
    D[L["ctst-2-bt1"]] = ("a) Có: $a=2$, $b=5$, $c=-7$. b) Không ($a=b=0$). c) Có: $a=0$, $b=-\\dfrac54$, $c=3$. "
                          "d) Có: $a=0{,}2$, $b=0$, $c=-1{,}5$.")
    D[L["tl-pthpt2-1-tr1"]] = "$3x-4y=5$ và $0x+y=9$."
    assert la_nghiem([(1, 2), (1, -2)], 3 * x - y - 1) == [True, False]
    D[L["ctst-2-vd2"]] = "$(1;2)$ là nghiệm; $(1;-2)$ không ($3+2=5\\ne1$)."
    assert la_nghiem([(1, -1), (-4, -7), (6, 5)], 6 * x - 5 * y - 11) == [True, True, True]
    D[L["cd-b2-lt2"]] = ("Chẳng hạn $(1;-1)$ và $(6;5)$ (mọi cặp $(x_0;y_0)$ với $6x_0-5y_0=11$ đều đúng; "
                         "SGK gợi ý $(1;-1)$, $(-4;-7)$).")
    assert la_nghiem([(2, 1), (2, 2), (2, 3)], x + 0 * y - 2) == [True] * 3
    D[L["cd-b2-vd4"]] = "Thay từng cặp: $2+0\\cdot1=2$, $2+0\\cdot2=2$, $2+0\\cdot3=2$."
    assert la_nghiem([(-1, 2), (1, 2), (2, 2)], 0 * x + 2 * y - 4) == [True] * 3
    D[L["cd-b2-vd5"]] = "Thay từng cặp: $0\\cdot(-1)+2\\cdot2=4$, $0\\cdot1+2\\cdot2=4$, $0\\cdot2+2\\cdot2=4$."
    assert la_nghiem([(2, 0), (0, 4)], 2 * x + y - 4) == [True] * 2
    D[L["cd-b2-vd6"]] = "Thay từng cặp: $2\\cdot2+0=4$, $2\\cdot0+4=4$."
    D[L["cd-b2-lt3"]] = ("Chẳng hạn " + he("x+y=3", "x-y=1") + " (mỗi phương trình có dạng $ax+by=c$ với $a$, $b$ "
                         "không đồng thời bằng $0$; SGK nhận mọi ví dụ đúng).")
    D[L["ctst-2-vd4"]] = "a) Có. b) Không ($0x+0y=-5$ có $a=b=0$). c) Có."
    e = together(R(10080) / (x - 1) - R(10000) / x)
    assert simplify(e - (80 * x + 10000) / (x * (x - 1))) == 0
    D[L["ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~43, Bài 5c"]] = (
        "Theo dự định mỗi ngày làm $\\dfrac{10\\,000}{x}$ sản phẩm; thực tế làm $10\\,080$ sản phẩm trong $x-1$ ngày, "
        "mỗi ngày $\\dfrac{10\\,080}{x-1}$ sản phẩm. Phân thức cần tìm: "
        "$\\dfrac{10\\,080}{x-1}-\\dfrac{10\\,000}{x}=\\dfrac{80x+10\\,000}{x(x-1)}$.")
    assert giai(3 * (x + y) - 2 * (y + 2) + 4, 2 * (x - y) + y - 5) == (1, -3)
    D[L["gk1-le-quy-don-duong-noi-2026-II"]] = "Thu gọn: $3x+y=0$, $2x-y=5$; nghiệm $(x;y)=(1;-3)$."
    assert giai(2 * (x - 1) + 2 * (y + 3) - 8, 5 * (x - 2) + 3 * (y - 1) + 3) == (2, 0)
    D[L["gk1-ngoc-thuy-2025-II"]] = "Thu gọn: $x+y=2$, $5x+3y=10$; nghiệm $(x;y)=(2;0)$."
    assert giai(x + y - 20, 7 * x + 3 * y - 112) == (13, 7)
    D[L["ck1-giang-vo-2025-III"]] = "Hệ $x+y=20$, $7x+3y=112$; $13$ xe tải lớn, $7$ xe bán tải."
    assert giai(3 * x + 5 * y - 1900, 4 * x + 4 * y - 2000) == (300, 200)
    D[L["ck1-hai-ba-trung-2024-I2"]] = "Hệ $3x+5y=1\\,900$, $4x+4y=2\\,000$; vé loại I $300$ nghìn đồng, vé loại II $200$ nghìn đồng."
    assert giai(x + y - 450000, R(8, 10) * x + R(9, 10) * y - 380000) == (250000, 200000)
    D[L["gk1-dich-vong-hau-2025-II1"]] = ("Hệ $x+y=450\\,000$, $0{,}8x+0{,}9y=380\\,000$; sách Toán $250\\,000$ đồng, "
                                          "sách Ngữ văn $200\\,000$ đồng.")
    assert giai(x + y - 45, 33 * x + 28 * y - 1360) == (20, 25)
    D[L["gk1-ba-dinh-2026-III"]] = ("Hệ $x+y=45$, $33x+28y=1\\,360$ (nghìn đồng); $20$ cốc trà sữa trân châu, "
                                    "$25$ cốc trà sữa phô mai.")
    assert giai(x + y - 750, R(8, 10) * x + R(7, 10) * y - 560) == (350, 400)
    D[L["gk1-le-quy-don-2024-III1"]] = "Hệ $x+y=750$, $0{,}8x+0{,}7y=560$; trường A $350$ học sinh, trường B $400$ học sinh."
    su = solve([u - 2 * v - 2, 3 * u + v - 1], [u, v], dict=True)[0]
    assert (su[u], su[v]) == (R(4, 7), R(-5, 7))
    assert giai(1 / x - 2 / y - 2, 3 / x + 1 / y - 1) == (R(7, 4), R(-7, 5))
    D[L["gk1-le-quy-don-2025-1"]] = ("Điều kiện $x\\ne0$, $y\\ne0$. Đặt $u=\\dfrac1x$, $v=\\dfrac1y$: $u-2v=2$, $3u+v=1$ "
                                     "nên $u=\\dfrac47$, $v=-\\dfrac57$; $(x;y)=\\left(\\dfrac74;-\\dfrac75\\right)$ (thỏa mãn).")
    s = solve([1 / x + 1 / y - R(1, 12), R(3, 12) + 15 / x - 1], [x, y], dict=True)
    assert s == [{x: 20, y: 30}]
    D[L["gk1-thanh-cong-2025-III1"]] = ("Gọi $x$, $y$ (giờ) là thời gian vòi 1, vòi 2 chảy một mình đầy bể ($x>12$, $y>12$). "
                                        "Hệ $\\dfrac1x+\\dfrac1y=\\dfrac1{12}$, $\\dfrac3{12}+\\dfrac{15}x=1$; "
                                        "vòi 1: $20$ giờ, vòi 2: $30$ giờ.")
    assert giai(x + y - 7200, R(115, 100) * x + R(112, 100) * y - 8190) == (4200, 3000)
    D[L["gk2-nhat-tan-2025-III1"]] = ("Hệ $x+y=7\\,200$, $1{,}15x+1{,}12y=8\\,190$; công ty thứ nhất $4\\,200$ sản phẩm, "
                                      "công ty thứ hai $3\\,000$ sản phẩm.")
    s = solve([1 / x + 1 / y - R(1, 6), 4 / x + 12 / y - 1], [x, y], dict=True)
    assert s == [{x: 8, y: 24}], s
    D[L["gk1-tam-hiep-2025-3.2"]] = ("Gọi $x$, $y$ (giờ) là thời gian đội I, đội II làm một mình xong việc ($x>6$, $y>6$). "
                                     "Hệ $\\dfrac1x+\\dfrac1y=\\dfrac16$, $\\dfrac4x+\\dfrac{12}y=1$; đặt $u=\\dfrac1x$, "
                                     "$v=\\dfrac1y$: $u=\\dfrac18$, $v=\\dfrac1{24}$; đội I $8$ giờ, đội II $24$ giờ.")
    D = {k: v for k, v in D.items() if not k.startswith("_cat_")}
    assert set(D) == set(NHAN.values()), set(NHAN.values()) - set(D)
    return D


# ───────────────────────────── GHÉP PHIẾU ─────────────────────────────
H = r"[[br]]"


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


def lap_seed(lg: dict, lt: dict) -> dict:
    probs = []
    for b in BAI:
        p = {"type": "problem", "label": b["label"], "level": {"NB": 1, "TH": 2, "VD": 3}[b["muc"]],
             "tier": b["tier"], "dang_id": b["dang_id"], "statement": b["de"], "solution": lg[b["label"]],
             "hints": []}
        if "options" in b:
            p.update(options=b["options"], answer=b["answer"])
        probs.append(p)
    P = {b["ma"]: p for b, p in zip(BAI, probs)}
    lop = [p for p in probs if p["tier"] == "onclass"]
    nha = [p for p in probs if p["tier"] == "btvn"]
    m1 = [P[m] for m in ("ctst-cc-tn4", "ctst-2-th2", "cd-b2-bt1")]
    m2 = [P[m] for m in ("tl-pthpt2-13-tr3", "tl-pthpt2-3-tr1", "gk1-thach-ban-2024-I", "cd-b2-vd8")]
    m3 = [P["ngoai:SGK Toán 8 Cánh Diều tập 1, tr.~37, Bài 1b"]]
    th_he = [P["gk1-nguyen-cong-tru-2024-1c"], P["gk1-tung-thien-2026-2"]]
    th_bt = [P["gk1-xuan-phuong-2024-3"], P["gk2-nam-tu-liem-2025-III"]]
    vd = [P["gk1-thanh-cong-2025-III1"]]
    nb_lop = m1 + m2 + m3
    assert [p["label"] for p in nb_lop + th_he + th_bt + vd] == [p["label"] for p in lop]

    dich = {"type": "para", "text": (
        rf"\textbf{{Đích của buổi học:}} {so(vd)} — giải bài toán làm chung, làm riêng bằng cách lập hệ phương "
        rf"trình trước khi làm bài kiểm tra chương I.[[br]]{so(m1)} ôn phương trình bậc nhất hai ẩn và nghiệm "
        rf"của nó; {so(m2)} ôn hệ hai phương trình bậc nhất hai ẩn và nghiệm của hệ; {so(m3)} ôn điều kiện xác định "
        rf"của phân thức; {so(th_he)} giải hệ (có phá ngoặc); {so(th_bt)} lập hệ; {so(vd)} vận dụng.")}
    review = {"kind": "review", "number": 1, "title": "Khám phá",
              "teacher_note": ("Kiểm tra bài cũ 3--5 phút: HS trả lời miệng các câu hỏi nhớ lại kiến thức trọng tâm "
                               "chương I trước khi vào ôn tập và kiểm tra chương."),
              "blocks": [{"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": lt["opener_text"]},
                         {"type": "para", "text": r"\textbf{Nhắc lại kiến thức đã học.}"},
                         {"type": "noted", "variant": "note", "text": KIEN_THUC_NEN}]}
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ",
               "teacher_note": ("Hệ thống nhanh các khung kiến thức của chương I (5 phút) để HS đối chiếu khi làm "
                                "bài ôn tập và đề kiểm tra."),
               "blocks": [{"type": "noted", "variant": "theory", "title": c["title"], "text": c["text"]}
                          for c in lt["concept_blocks"]]}
    p1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết",
          "teacher_note": (f"Khoảng 18 phút — {so(nb_lop)} là câu nhận biết, HS trả lời miệng hoặc viết nhanh, GV "
                           f"chữa nhanh. {so(m1)}: nhận dạng phương trình bậc nhất hai ẩn, kiểm tra cặp số là nghiệm "
                           f"(thay vào phương trình); {so(m2)}: nhận dạng hệ, nghiệm của hệ phải thỏa CẢ HAI phương "
                           f"trình; {so(m3)}: điều kiện xác định của phân thức (dùng khi giải hệ đặt ẩn phụ ở mẫu)."),
          "blocks": [dich, heading("Nhận biết — phương trình bậc nhất hai ẩn"), *m1,
                     heading("Nhận biết — hệ hai phương trình bậc nhất hai ẩn"), *m2,
                     heading("Nhận biết — điều kiện xác định của phân thức"), *m3]}
    p2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu và vận dụng",
          "teacher_note": (f"Khoảng 36 phút — HS TỰ làm, không gợi ý, GV gọi lên bảng chữa: {so(th_he)} giải hệ "
                           f"(thế hoặc cộng đại số; {so(th_he[1:])} phá ngoặc, thu gọn trước); {so(th_bt)} lập hệ "
                           f"(chọn ẩn, điều kiện, hai phương trình, đối chiếu). {so(vd)} làm cá nhân rồi chữa: ẩn là "
                           "thời gian chảy một mình, lập hệ theo phần bể chảy được trong 1 giờ, đặt ẩn phụ khi giải."),
          "blocks": [heading("Thông hiểu — giải hệ phương trình"), *th_he,
                     heading("Thông hiểu — giải bài toán bằng cách lập hệ phương trình"), *th_bt,
                     heading("Vận dụng"), *vd]}
    refl = {"kind": "reflection", "number": 5, "title": "Tổng kết",
            "teacher_note": (f"Sơ đồ tư duy 3--5 phút cuối phần ôn tập. Bài tập về nhà {so(nha)} in thành phiếu "
                             "riêng. Dành 90 phút còn lại làm đề kiểm tra chương I."),
            "blocks": [dict(type="mindmap", **sua_so_do(lt["mindmap"])), {"type": "para", "text": r"\textbf{Bài tập về nhà}"},
                       *nha]}
    return {"slug": SLUG, "title": "Ôn tập chương I", "eyebrow": "ĐẠI SỐ — CHƯƠNG I · PHIẾU 4",
            "grade_label": "Lớp 9 • Ôn vào 10", "class_tier": "C",
            "chuong": "chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an",
            "btvn_phieu_rieng": True, "kiem_tra_phut": 90, "luat_16_11": True, "luat_30_11": True,
            "don_trang": True, "stages": [review, concept, p1, p2, refl]}


def sua_so_do(m: dict) -> dict:
    """Ô điền là CHỮ (thế, hai, điều kiện…) thì đặt ngoài $…$ (Gemini bọc cả vào $…$)."""
    m = json.loads(json.dumps(m))
    for nh in m["branches"]:    # bỏ ô không có chỗ điền: khung đòi chỗ 2 + 0,7·(số ô) cm, 8 ô làm trang 5 trắng 8 cm
        nh["children"] = [c for c in nh["children"] if "[[blank" in c["label"]]
    for nh in m["branches"]:
        for c in nh["children"]:
            c["label"] = c["label"].replace("$[[blank:1.8cm]]$", "[[blank:1.8cm]]")
            c["label"] = c["label"].replace("đặt [[blank:1.8cm]]", "đặt [[blank:2.4cm]]")
    return m


KIEN_THUC_NEN = (r"$\bullet$\; Giải phương trình bậc nhất một ẩn, quy tắc chuyển vế (Toán 8).[[br]]"
                 r"$\bullet$\; Nhân đa thức với đa thức, quy tắc dấu ngoặc (Toán 7, Toán 8).[[br]]"
                 r"$\bullet$\; Điều kiện xác định của phân thức (Toán 8).[[br]]"
                 r"$\bullet$\; Tỉ số phần trăm: $a\%$ của $x$ là $\dfrac{a}{100}x$; tiền lãi; năng suất "
                 r"$\dfrac1x$ công việc mỗi giờ (Toán 6, Toán 7, Toán 8).")


def main() -> int:
    D = dap_so()
    for b in BAI:
        print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} TM{b["tm"]:<3} {b["de"][:80]}')
    print(f"Đáp số SymPy: {len(D)} bài OK")
    # thẻ mức: một bài một mức, khớp muc
    for b in BAI:
        the = re.findall(r"\[(NB|TH|VD)\]", b["de"])
        assert the and set(the) == {b["muc"]}, b["label"]
    if "--ghi" not in sys.argv:
        return 0
    g1, g2 = gem(ID_LOP), gem(ID_BTVN)
    assert g1 and g2, "chưa có kết quả Gemini"
    lg = {m["label"]: m["solution"] for g in (g1, g2) for m in g["loi_giai"]}
    lg = {k: nhip(k, v) for k, v in lg.items()}          # nhip() theo nhãn CŨ (lúc giao Gemini)
    cu = {f"Bài {i}.": ma for i, ma in enumerate(THU_TU_CU, 1)}
    lg = {NHAN[cu[k]]: v for k, v in lg.items() if cu[k] not in CAT}
    g3 = gem(ID_NB_MOI)
    assert g3, "chưa có kết quả Gemini NB mới"
    lg[NHAN["cd-b2-lt3"]] = next(m["solution"] for m in g3["loi_giai"] if m["label"] == "cd-b2-lt3")
    g4 = gem(ID_VD_MOI)
    assert g4, "chưa có kết quả Gemini VD mới"
    lg[NHAN["gk1-tam-hiep-2025-3.2"]] = nhip("Bài 99.", next(m["solution"] for m in g4["loi_giai"]
                                                        if m["label"] == "gk1-tam-hiep-2025-3.2"))
    lg.update(SUA_TAY)
    thieu = set(NHAN.values()) - set(lg)
    assert not thieu, thieu
    out = lap_seed(lg, g1)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT.relative_to(ROOT))
    return 0


def nhip(nhan: str, g: str) -> str:
    """Claude sửa nhịp chữ Gemini (không đổi toán): mỗi bước một dòng như HS đi thi.
    BTVN: ', suy ra $…$' tách thành dòng riêng; Bài 31 mỗi phép đổi một dòng; Bài 12, 13, 26, 27, 33 'ta có hệ'."""
    so = int(nhan[4:-1])
    if so >= 17:
        g = g.replace(", suy ra $", ".[[br]]$")
        g = g.replace("nghìn đồng; ", "nghìn đồng.[[br]]Đổi ")
    if so == 99:                        # bài VD thêm (Tam Hiệp): bỏ "Suy ra" đầu dòng
        g = g.replace("[[br]]Suy ra $", "[[br]]$")
    if so in (12, 13, 26, 27, 33):      # sgk_style đòi cụm căn cứ ("ta có")
        g = g.replace(", ta được hệ $", ", ta có hệ $", 1)
        g = g.replace(r", ta được $\begin{cases}", r", ta có hệ $\begin{cases}", 1)
    return g


# Lời giải Claude sửa tay sau khi soát (nhãn → lời giải); trống nếu Gemini đúng hết.
SUA_TAY: dict[str, str] = {}

if __name__ == "__main__":
    sys.exit(main())
