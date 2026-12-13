#!/usr/bin/env python3
"""Dựng phiếu 3 chương II Đại số 9C (Bất phương trình bậc nhất một ẩn — giải, lập BPT) theo luật 30/11.

Khung: scripts/khung_ch2_9c_luat_30_11.py (PHIEU, phiếu 3, bản 11/12 lượt 2: lớp 118,5′, BTVN 91′) và
thuyết minh chương II (phiếu "3": 31 dòng lớp + 19 dòng BTVN).
Đề NGUYÊN VĂN (chỉ đổi sang LaTeX): ngân hàng inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json; NB ngoài
ngân hàng chép từ ảnh trang SGK (đã mở ảnh): CTST 8 t1 tr.17 BT 1b; CD 7 t2 tr.61 LT 2a; CTST 6 t1 tr.43 BT 1d, 1e;
CTST 6 t2 tr.48 BT 1a, 1b, 2, 3; CD 7 t2 tr.46 Bài 6a.
Khung lượt 3 (12/12): tm="m…" là câu thay; lời giải ở việc Gemini p3ch2-1112-sua.
Chữ (lời giải, ví dụ điền khuyết, mở màn, thẻ lý thuyết, sơ đồ) do Gemini viết:
scripts/gemini/viec_1112_p3_ch2_9c.py → storage/gemini/xong/p3ch2-1112-<việc>.json. Đáp số Claude tính (--kiem, SymPy).

Lệch khung:
  - Bỏ ví dụ mẫu `tl-bpt-tr007-1` (BPT mẹo cộng thêm 1): khung đã định bỏ (SUA P3 "tl-bpt-tr007-1": []) nhưng mục này
    nằm sau dấu # trong script khung nên không có tác dụng; một buổi một dạng VD — VD chỉ lập BPT, không bài nào đi sau
    ví dụ đó.
  - Ví dụ 2 (lập BPT diện tích, mức TH) đặt ngay trước nhóm bài lập BPT mức TH (Bài 27–29) thay vì đứng chung với Ví dụ 1
    trước Bài 22 (ví dụ đi cùng bài).
Sửa lỗi in rõ ràng trong nguồn: "nghin", "ngìn" → "nghìn" (Bài 41); "bạn Hóa" → "bạn Hoa" (Bài 47).

    .venv/bin/python scripts/dung_phieu_3_ch2_9c.py           # in tóm tắt
    .venv/bin/python scripts/dung_phieu_3_ch2_9c.py --kiem    # kiểm đáp số bằng SymPy
    .venv/bin/python scripts/dung_phieu_3_ch2_9c.py --ghi     # ghi seed
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FOLDER = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
SLUG = "phieu-3-bat-phuong-trinh-bac-nhat-mot-an"
OUT = FOLDER / f"{SLUG}.json"
XONG = REPO / "storage/gemini/xong"
TIEN_TO = "p3ch2-1112-"
H = r"[[br]]\hspace*{1.4em}"

TLNT = r"Tài liệu học tập Toán 9, Nhóm Toán 9 THCS Nguyễn Trãi (HK1 2025--2026), Câu hỏi trắc nghiệm"
PBT = r"Phiếu bài tập Toán 9, Chương 2 (THCS.TOANMATH.com)"
TLB = r"tài liệu MathTech, Bất phương trình bậc nhất một ẩn"
QD = r"\qquad "

# ─────────────── ĐỀ (nguyên văn, chỉ thêm LaTeX) ───────────────
# tm = số dòng TM (stt); dang = dang_id theo thứ tự dòng trong band; de = đề không thẻ ngoài, không nguồn;
# dap = đáp số Claude đã tính (nhúng prompt Gemini); options/answer = trắc nghiệm nguyên văn nguồn.
NB_LOP = [
    dict(tm=1, ma="tl-hk1bt-tr003-5", de=r"Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?",
         options=[r"$x-4<x+1$", r"$2x+5y\ge 0$", r"$6x^2-1\le 0$", r"$-3x+5>0$"], answer="D",
         nguon=TLNT + r", Câu 4",
         dap=r"D. $-3x+5>0$ có dạng $ax+b>0$ với $a=-3\ne0$. A thu gọn thành $0x-5<0$ ($a=0$); B có hai ẩn; C có $x^2$."),
    dict(tm=2, ma="gk1-phuc-loi-2024-31",
         de=r"Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?"
            r"[[br]]a) [NB] $5x+2<0$." + QD + r"b) [NB] $y\le 0$." + QD + r"c) [NB] $y^2>0$."
            r"[[br]]d) [NB] $3x-7\ge 5x$." + QD + r"e) [NB] $6(x+7)-x>0$." + QD + r"f) [NB] $\dfrac1x-6>0$.",
         nguon=r"GK1 THCS Phúc Lợi, 2024--2025, Bài 3.1",
         dap=r"a) Có ($a=5$, $b=2$); b) Có (ẩn $y$, $a=1$, $b=0$); c) Không (có $y^2$); d) Có (chuyển vế: $-2x-7\ge0$); "
             r"e) Có (thu gọn: $5x+42>0$); f) Không (ẩn ở mẫu)."),
    dict(tm=3, ma="tl-pbt-tr002-3",
         de=r"Hãy xác định hệ số $a$, $b$ của bất phương trình bậc nhất một ẩn sau $x-2024>0$",
         options=[r"$a=1$; $b=2024$", r"$a=1$; $b=-2024$", r"$a=x$; $b=-2024$", r"$a=-x$; $b=2024$"], answer="B",
         nguon=PBT + r", Trắc nghiệm, Câu 5", dap=r"B. $x-2024>0$ có dạng $ax+b>0$ với $a=1$, $b=-2024$."),
    dict(tm=4, ma="tl-pbt-tr002-4",
         de=r"Tìm $m$ để bất phương trình $(m-1)x+m^2-1\le 0$ là bất phương trình bậc nhất một ẩn",
         options=[r"$m\ne 1$", r"$m\ne -1$", r"$m\ne \pm 1$", r"$m=\pm 1$"], answer="A",
         nguon=PBT + r", Trắc nghiệm, Câu 6", dap=r"A. Hệ số của $x$ là $a=m-1\ne0$ nên $m\ne1$."),
    dict(tm=5, ma="gk1-luong-the-vinh-2025-21/a",
         de=r"Hỏi $x=-1$ có phải là một nghiệm của bất phương trình $2x-1\ge -5$ không? Vì sao?",
         nguon=r"GK1 THCS \& THPT Lương Thế Vinh, 2025--2026, Bài 2.1a",
         dap=r"Thay $x=-1$: $2\cdot(-1)-1=-3$ và $-3\ge-5$ là khẳng định đúng. Vậy $x=-1$ là một nghiệm."),
    dict(tm=6, ma="tl-hk1bt-tr004-2", de=r"Giá trị $x=-1$ là nghiệm của bất phương trình nào sau đây?",
         options=[r"$3x+1<0$", r"$x-1>0$", r"$3-x<0$", r"$2x-1>0$"], answer="A", nguon=TLNT + r", Câu 8",
         dap=r"A: $3\cdot(-1)+1=-2<0$ đúng. B: $-2>0$ sai; C: $4<0$ sai; D: $-3>0$ sai."),
    # 12/12 khung lượt 3: tl-pbt-tr002-7 (band TH, thay 4 phương án) → ctst9-tr033-4
    dict(tm="m7", ma="ctst9-tr033-4",
         de=r"Trong hai giá trị $x=1$ và $x=2$, giá trị nào là nghiệm của bất phương trình $3x-4\le 0$?",
         nguon=r"SGK Toán 9 tập một (Chân trời sáng tạo), Bài 2, Ví dụ 2",
         dap=r"$x=1$: $3\cdot1-4=-1\le0$ đúng nên $x=1$ là nghiệm; $x=2$: $3\cdot2-4=2\le0$ sai nên $x=2$ không là nghiệm."),
    dict(tm=8, ma="ctst9-tr033-5",
         de=r"Tìm một số là nghiệm và một số không phải là nghiệm của bất phương trình $4x+5>0$.",
         nguon=r"SGK Toán 9 tập một (Chân trời sáng tạo), Bài 2, Thực hành 2",
         dap=r"Chẳng hạn $x=0$: $4\cdot0+5=5>0$ đúng nên $0$ là nghiệm; $x=-2$: $4\cdot(-2)+5=-3>0$ sai nên $-2$ không là nghiệm."),
    dict(tm=9, ma="gk1-m-v-lomonoxop-2026-3", de=r"Nghiệm của bất phương trình $x+2>-5$ là:",
         options=[r"$x>-7$", r"$x>-3$", r"$x<-3$", r"$x<-7$"], answer="A",
         nguon=r"GK1 THCS \& THPT M.V. Lô-mô-nô-xốp, 2026--2027, Phần I, Câu 3",
         dap=r"A. Chuyển vế: $x>-5-2$, tức $x>-7$."),
    dict(tm=10, ma="ctst9-tr036-3/a", de=r"Giải bất phương trình sau: $6<x-3$.",
         nguon=r"SGK Toán 9 tập một (Chân trời sáng tạo), Bài 2, Bài tập 3a",
         dap=r"$6+3<x$, tức $x>9$. Vậy nghiệm của bất phương trình là $x>9$."),
    dict(tm=11, ma="tl-bpt-tr003-2/3", de=r"Giải bất phương trình sau: $\dfrac12x>5$.",
         nguon=TLB + r", Dạng 2, Bài 1.3",
         dap=r"Nhân hai vế với $2>0$: $x>10$. Vậy nghiệm của bất phương trình là $x>10$."),
    dict(tm=12, ma="cd9-tr043-2",
         de=r"Trong các phát biểu sau, phát biểu nào đúng, phát biểu nào sai?"
            r"[[br]]a) [NB] Bất phương trình $ax+b<0$ với $a>0$ có nghiệm là $x<-\dfrac ba$."
            r"[[br]]b) [NB] Bất phương trình $ax+b<0$ với $a\ne0$ có nghiệm là $x<-\dfrac ba$."
            r"[[br]]c) [NB] Bất phương trình $ax+b<0$ với $a<0$ có nghiệm là $x>-\dfrac ba$."
            r"[[br]]d) [NB] Bất phương trình $ax+b<0$ với $a\ne0$ có nghiệm là $x>-\dfrac ba$.",
         nguon=r"SGK Toán 9 tập một (Cánh Diều), Bài tập cuối chương II, Bài 2",
         dap=r"a) Đúng; b) Sai (khi $a<0$ phải đổi chiều); c) Đúng; d) Sai (khi $a>0$ giữ chiều)."),
    dict(tm=13, ma="gk1-ly-nam-de-2024-II1/a", de=r"Giải bất phương trình sau: $9-3x\le 0$.",
         nguon=r"GK1 THCS Lý Nam Đế, 2024--2025, Bài II.1a",
         dap=r"$-3x\le-9$; chia hai vế cho $-3<0$, đổi chiều: $x\ge3$. Vậy nghiệm của bất phương trình là $x\ge3$."),
    dict(tm=14, ma="ngoai:SGK CTST 8 tập 1 tr.17 Bài 1b", de=r"Tính: $2x-y-(3x-5y)$.",
         nguon=r"SGK Toán 8 tập một (Chân trời sáng tạo), tr.~17, Bài tập 1b",
         dap=r"$2x-y-3x+5y=-x+4y$."),
    dict(tm=15, ma="ngoai:SGK CD 7 tập 2 tr.61 Luyện tập 2a", de=r"Tính: $\dfrac12x(6x-4)$.",
         nguon=r"SGK Toán 7 tập hai (Cánh Diều), tr.~61, Luyện tập 2a",
         dap=r"$\dfrac12x\cdot6x-\dfrac12x\cdot4=3x^2-2x$."),
    dict(tm=16, ma="ngoai:SGK CTST 6 tập 1 tr.43 Bài tập 1d, 1e",
         de=r"Tìm:[[br]]a) [NB] BCNN$(10, 1, 12)$;" + QD + r"b) [NB] BCNN$(5, 14)$.",
         nguon=r"SGK Toán 6 tập một (Chân trời sáng tạo), tr.~43, Bài tập 1d, 1e",
         dap=r"a) $10=2\cdot5$, $12=2^2\cdot3$ nên BCNN$(10,1,12)=2^2\cdot3\cdot5=60$; b) $5$ và $14$ nguyên tố cùng nhau nên BCNN$(5,14)=70$."),
    # 12/12 khung lượt 3: ông Trí ctst9-tr032-2 ("gọi x… viết hệ thức" gắn tình huống) → tl-pbt-tr035-10
    dict(tm="m17", ma="tl-pbt-tr035-10",
         # print_gate/soi ảnh 12/12: đề cuối tr.3, 4 ý rơi sang tr.4 ⇒ xuống dòng không ngắt trang (\\*) để cả bài liền khối
         de=r"Hãy chỉ ra các bất đẳng thức diễn tả mỗi khẳng định sau:"
            r" \\*[3pt] 1) [NB] $x$ lớn hơn $10$;" + QD + r"2) [NB] $x$ không lớn hơn $y$;"
            r" \\*[3pt] 3) [NB] $p$ không nhỏ hơn $q$;" + QD + r"4) [NB] $x$ nhỏ hơn hoặc bằng $-7$.",
         nguon=PBT + r", Bài 11",
         dap=r"1) $x>10$; 2) ``không lớn hơn'' là $\le$: $x\le y$; 3) ``không nhỏ hơn'' là $\ge$: $p\ge q$; 4) $x\le-7$."),
    dict(tm=18, ma="ngoai:SGK CTST 6 tập 2 tr.48 Bài tập 1a, 1b",
         de=r"Một quyển sách có giá $48\,000$ đồng. Tìm giá mới của quyển sách sau khi:"
            r"[[br]]a) [NB] giảm giá $25\%$;" + QD + r"b) [NB] tăng giá $10\%$.",
         nguon=r"SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~48, Bài tập 1",
         dap=r"a) $48\,000\cdot(100\%-25\%)=48\,000\cdot75\%=36\,000$ (đồng); b) $48\,000\cdot110\%=52\,800$ (đồng)."),
    # 12/12 khung lượt 3: bỏ CTST 6 t2 tr.48 BT 2 (cafein) và BT 4 (Bác Tám, lặp ý tiền lãi với CD 7 Bài 6a)
    dict(tm=21, ma="ngoai:SGK CD 7 tập 2 tr.46 Bài 6a",
         de=r"Lãi suất ngân hàng quy định cho kì hạn $1$ năm là $r\%$/năm. Viết biểu thức đại số biểu thị số tiền lãi "
            r"khi hết kì hạn $1$ năm nếu gửi ngân hàng $A$ đồng.",
         nguon=r"SGK Toán 7 tập hai (Cánh Diều), tr.~46, Bài tập 6a",
         dap=r"$A\cdot r\%=\dfrac{A\cdot r}{100}$ (đồng)."),
]

NB_BTVN = [
    dict(tm=32, ma="tl-bpt-tr002-3",
         de=r"Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn? Xác định hệ số $a$, $b$."
            r"[[br]]a) [NB] $0x+16\le 0$" + QD + r"b) [NB] $-5x+5>0$" + QD + r"c) [NB] $x^2-4>0$"
            r"[[br]]d) [NB] $-0{,}3x+7{,}5\le 0$" + QD + r"e) [NB] $\dfrac1{x+1}>0$" + QD + r"f) [NB] $t^2+t>0$",
         nguon=TLB + r", Dạng 1, Bài 1",
         dap=r"a) Không ($a=0$); b) Có, $a=-5$, $b=5$; c) Không (có $x^2$); d) Có, $a=-0{,}3$, $b=7{,}5$; "
             r"e) Không (ẩn ở mẫu); f) Không (có $t^2$)."),
    dict(tm=33, ma="cd9-tr037-3",
         de=r"Cho bất phương trình (ẩn $x$): $5x+20>0$. Đa thức ở vế trái của bất phương trình đó có bậc bằng bao nhiêu?",
         nguon=r"SGK Toán 9 tập một (Cánh Diều), §2, Hoạt động 2", dap=r"Đa thức $5x+20$ có bậc bằng $1$."),
    dict(tm=34, ma="cd9-tr037-5", de=r"Nêu hai ví dụ về bất phương trình bậc nhất ẩn $x$.",
         nguon=r"SGK Toán 9 tập một (Cánh Diều), §2, Luyện tập 2",
         dap=r"Chẳng hạn $2x-1>0$ ($a=2$, $b=-1$) và $-x+3\le0$ ($a=-1$, $b=3$)."),
    dict(tm=35, ma="tl-bpt-tr002-5",
         de=r"$x=-2{,}5$ là nghiệm của bất phương trình nào?"
            r"[[br]]a) [NB] $3x-5>2x-8$" + QD + r"b) [NB] $x-1\le 5x+9$" + QD + r"c) [NB] $5x<12$",
         nguon=TLB + r", Dạng 1, Bài 3",
         dap=r"a) $-12{,}5>-13$ đúng: là nghiệm; b) $-3{,}5\le-3{,}5$ đúng: là nghiệm; c) $-12{,}5<12$ đúng: là nghiệm."),
    dict(tm=36, ma="tl-pbt-tr001-2", de=r"Hãy chọn câu đúng, $x=-3$ là một nghiệm của bất phương trình",
         options=[r"$2x+1>5$", r"$7-2x<10-x$", r"$2+x<2+2x$", r"$-3x>4x+3$"], answer="D",
         nguon=PBT + r", Trắc nghiệm, Câu 2",
         dap=r"D: $9>-9$ đúng. A: $-5>5$ sai; B: $13<13$ sai; C: $-1<-4$ sai."),
    dict(tm=37, ma="tl-hk1bt-tr003-7",
         de=r"Trong các giá trị sau, giá trị nào không là nghiệm của bất phương trình $2x+1>0$:",
         options=[r"$x=6$", r"$x=1$", r"$x=2$", r"$x=-1$"], answer="D", nguon=TLNT + r", Câu 6",
         dap=r"D: $2\cdot(-1)+1=-1>0$ sai. A, B, C cho $13$, $3$, $5$ đều dương."),
    dict(tm=38, ma="tl-pbt-tr036-1",
         de=r"Giải bất phương trình:"
            r"[[br]]1) [NB] $x-3>0$;" + QD + r"2) [NB] $x-4<-8$;" + QD + r"3) [NB] $x+2<0$;"
            r"[[br]]4) [NB] $x-2>4$;" + QD + r"5) [NB] $x+5<7$;" + QD + r"6) [NB] $x+3>-6$.",
         nguon=PBT + r", Bài 16",
         dap=r"1) $x>3$; 2) $x<-4$; 3) $x<-2$; 4) $x>6$; 5) $x<2$; 6) $x>-9$."),
    dict(tm=39, ma="gk1-ngo-gia-tu-2024-2/a", de=r"Giải bất phương trình: $2x+1>0$.",
         nguon=r"GK1 THCS Ngô Gia Tự, 2024--2025, Bài 2a",
         dap=r"$2x>-1$; chia hai vế cho $2>0$: $x>-\dfrac12$."),
    # 12/12 khung lượt 3: ý b (12 − 4x ≤ 0, trùng đáp số Bài 13) → ý a
    dict(tm="m40", ma="tl-cd123-tr018-7/a", de=r"Giải bất phương trình sau: $3x-6>0$.",
         nguon=r"tài liệu Chủ đề 2, Bất phương trình bậc nhất một ẩn, Bài tập tự luyện, Bài 1a",
         dap=r"$3x>6$; chia hai vế cho $3>0$: $x>2$. Vậy nghiệm của bất phương trình là $x>2$."),
    # 12/12 khung lượt 3: mua vở tl-pbt-tr002-6 (gắn tình huống) → CTST 6 t2 tr.48 BT 3 (đã mở ảnh trang)
    dict(tm="m41", ma="ngoai:SGK CTST 6 tập 2 tr.48 Bài tập 3",
         de=r"Một loại bột nêm có chứa $60\%$ bột ngọt. Tính khối lượng bột ngọt có trong gói $20$ g bột nêm loại đó.",
         nguon=r"SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~48, Bài tập 3",
         dap=r"$20\cdot60\%=12$ (g)."),
]

VIDU1 = dict(ma="tl-cd123-tr015-2",
             de=r"Giải các bất phương trình sau:[[br]]a) $2x(6x-1)>(3x-2)(4x+3)$.[[br]]"
                r"b) $\dfrac{3x-5}8+\dfrac{1-5x}4\le\dfrac12$.",
             nguon=r"tài liệu Chủ đề 2, Bất phương trình bậc nhất một ẩn, Dạng 4, Ví dụ 4",
             dap=r"a) $12x^2-2x>12x^2+x-6$, $-3x>-6$, chia cho $-3<0$ đổi chiều: $x<2$. "
                 r"b) Nhân hai vế với $8>0$: $3x-5+2(1-5x)\le4$, $-7x-3\le4$, $-7x\le7$, chia cho $-7<0$ đổi chiều: $x\ge-1$.")
VIDU2 = dict(ma="tl-bpt-tr005-2",
             de=r"Cho một khu đất có dạng hình vuông với độ dài cạnh $21$ m. Bác Lan muốn dành ra một mảnh vườn có dạng "
                r"hình chữ nhật với chiều rộng $7$ m, chiều dài $x$ (m) ở góc của khu đất để trồng rau như hình bên "
                r"($7<x<21$). Tìm giá trị nhỏ nhất của $x$ để diện tích của phần đất còn lại không quá $350$ m$^2$.",
             nguon=TLB + r", Dạng 3, Ví dụ 5",
             dap=r"Diện tích khu đất $21^2=441$ (m$^2$), mảnh vườn $7x$ (m$^2$), phần còn lại $441-7x$ (m$^2$). "
                 r"``Không quá'' là $\le$: $441-7x\le350$, $-7x\le-91$, $x\ge13$. Kết hợp $7<x<21$: giá trị nhỏ nhất $x=13$.")
VIDU3 = dict(ma="cd9-tr041-1",
             de=r"Tổng chi phí của một doanh nghiệp sản xuất áo sơ mi là $410$ triệu đồng/tháng. Giá bán của mỗi chiếc áo "
                r"sơ mi là $350$ nghìn đồng. Hỏi trung bình mỗi tháng doanh nghiệp phải bán được ít nhất bao nhiêu chiếc áo "
                r"sơ mi để thu được lợi nhuận ít nhất là $1{,}38$ tỉ đồng sau $1$ năm?",
             nguon=r"SGK Toán 9 tập một (Cánh Diều), §2, Ví dụ 8",
             dap=r"Gọi $x$ (chiếc) là số áo bán trung bình mỗi tháng ($x\in\mathbb N^*$). $350$ nghìn $=0{,}35$ triệu, "
                 r"$1{,}38$ tỉ $=1\,380$ triệu. Lợi nhuận một tháng $0{,}35x-410$ (triệu đồng), một năm $12(0{,}35x-410)$. "
                 r"$12(0{,}35x-410)\ge1\,380$, $0{,}35x-410\ge115$, $0{,}35x\ge525$, $x\ge1\,500$. Vậy ít nhất $1\,500$ chiếc áo.")

TH_LOP = [
    dict(tm=22, ma="ck1-hai-ba-trung-2024-II1", de=r"Giải bất phương trình: $5x-1>3x+3$.",
         nguon=r"HK1 Phòng GD\&ĐT Hai Bà Trưng, 2024--2025, Bài II.1",
         dap=r"$5x-3x>3+1$, $2x>4$, $x>2$."),
    dict(tm=23, ma="ck1-cau-dien-2025-2b", de=r"Giải bất phương trình sau: $1+\dfrac{x+4}5<x-\dfrac{x+3}3$.",
         nguon=r"HK1 THCS Cầu Diễn, 2025--2026, Bài 2b",
         dap=r"Nhân hai vế với $15$: $15+3(x+4)<15x-5(x+3)$, $3x+27<10x-15$, $-7x<-42$, $x>6$."),
    dict(tm=24, ma="ck1-chu-van-an-2024-II",
         de=r"Giải bất phương trình: $\dfrac{x-1}2-\dfrac{7x+3}{15}\ge\dfrac{2x+1}3+\dfrac{3-2x}5$.",
         nguon=r"HK1 THCS Chu Văn An (Tây Hồ), 2024--2025, Bài II",
         dap=r"Nhân hai vế với $30$: $15(x-1)-2(7x+3)\ge10(2x+1)+6(3-2x)$, $x-21\ge8x+28$, $-7x\ge49$, $x\le-7$."),
    dict(tm=25, ma="ck1-phuong-ba-dinh-2025-I1/b", de=r"Giải bất phương trình sau: $x(x-2)\le x^2-5$.",
         nguon=r"HK1 Phường Ba Đình, 2025--2026, Bài I.1b",
         dap=r"$x^2-2x\le x^2-5$, $-2x\le-5$, $x\ge\dfrac52$."),
    dict(tm=26, ma="gk1-luong-the-vinh-2026-2_1/a",
         de=r"Tìm các nghiệm là số tự nhiên của bất phương trình: $3x+1\le 5$.",
         nguon=r"GK1 THCS \& THPT Lương Thế Vinh, 2026--2027, Bài 2.1a",
         dap=r"$3x\le4$, $x\le\dfrac43$; $x$ là số tự nhiên nên $x\in\{0;1\}$."),
    dict(tm=27, ma="ck1-giang-bien-2025-d2-3b",
         de=r"Giải bài toán bằng cách lập bất phương trình: Một thang máy có tải trọng tối đa là $800$ kg. Một nhân viên "
            r"giao hàng nặng $60$ kg cần vận chuyển các thùng hàng bằng thang máy, mỗi thùng nặng $35$ kg. Hỏi trong một "
            r"lượt đi (bao gồm cả nhân viên giao hàng), thang máy có thể chở được nhiều nhất bao nhiêu thùng hàng?",
         nguon=r"HK1 THCS Giang Biên (Đề 02), 2025--2026, Bài 3b",
         dap=r"Gọi $x$ (thùng) là số thùng hàng ($x\in\mathbb N$). $60+35x\le800$, $35x\le740$, $x\le\dfrac{148}7\approx21{,}14$; "
             r"$x$ là số tự nhiên lớn nhất nên $x=21$. Nhiều nhất $21$ thùng hàng."),
    dict(tm=28, ma="gk1-bat-trang-2025-d1-3-2",
         de=r"Một ngân hàng đang áp dụng lãi suất gửi tiết kiệm kỳ hạn $12$ tháng là $4{,}5\%$. Hỏi nếu bác Hoàng muốn "
            r"nhận được số tiền lãi ít nhất $1{,}8$ triệu đồng sau $12$ tháng thì số tiền bác gửi tiết kiệm ít nhất là "
            r"bao nhiêu?",
         nguon=r"GK1 THCS Bát Tràng (Đề 1), 2025--2026, Bài 3.2",
         dap=r"Gọi $x$ (triệu đồng) là số tiền gửi ($x>0$). Tiền lãi $4{,}5\%\cdot x=0{,}045x$. $0{,}045x\ge1{,}8$, $x\ge40$. "
             r"Ít nhất $40$ triệu đồng."),
    dict(tm=29, ma="ck1-cum-chuyen-mon-so-14-2025-31",
         de=r"Trong một cuộc thi Olympic, ban tổ chức quy định mỗi thí sinh phải trả lời hết $20$ câu hỏi, mỗi câu trả lời "
            r"đúng được cộng $5$ điểm, mỗi câu trả lời sai bị trừ $2$ điểm. Thí sinh được ít nhất $30$ điểm mới được vào "
            r"vòng tiếp theo. Hỏi thí sinh cần trả lời đúng ít nhất bao nhiêu câu thì được vào vòng tiếp theo.",
         nguon=r"HK1 Cụm chuyên môn số 14 (Hà Nội), 2025--2026, Bài 3.1",
         dap=r"Gọi $x$ (câu) là số câu trả lời đúng ($x\in\mathbb N$, $x\le20$), số câu sai $20-x$. "
             r"$5x-2(20-x)\ge30$, $7x-40\ge30$, $7x\ge70$, $x\ge10$. Ít nhất $10$ câu."),
]

VD_LOP = [
    dict(tm=30, ma="tl-bpt-tr006-4",
         de=r"Một xí nghiệp đã sản xuất hai loại hộp giấy có dạng hình hộp chữ nhật để đựng đồ ăn. Hộp giấy loại I có "
            r"chiều rộng là $x$ (cm), chiều dài hơn chiều rộng là $9$ (cm), chiều cao là $18$ (cm) và hộp giấy loại II có "
            r"chiều rộng là $10$ (cm), chiều dài hơn chiều rộng là $5$ (cm), chiều cao là $x+1$ (cm) với $x>0$. Tổng diện "
            r"tích xung quanh của $25$ hộp giấy loại I hơn tổng diện tích xung quanh của $20$ hộp giấy loại II không dưới "
            r"$175$ dm$^2$. Tìm giá trị nhỏ nhất của $x$, biết rằng diện tích giấy dán mép hộp không đáng kể.",
         nguon=TLB + r", Dạng 3, Bài 7",
         dap=r"Loại I: chiều dài $x+9$, $S_{xq}=2(x+x+9)\cdot18=72x+324$ (cm$^2$); $25$ hộp: $1\,800x+8\,100$. "
             r"Loại II: chiều dài $15$, $S_{xq}=2(10+15)(x+1)=50x+50$; $20$ hộp: $1\,000x+1\,000$. "
             r"$175$ dm$^2=17\,500$ cm$^2$. ``Không dưới'' là $\ge$: $(1\,800x+8\,100)-(1\,000x+1\,000)\ge17\,500$, "
             r"$800x+7\,100\ge17\,500$, $800x\ge10\,400$, $x\ge13$. Giá trị nhỏ nhất $x=13$."),
    dict(tm=31, ma="sgk-2.31",
         de=r"Thanh tham dự một kì kiểm tra năng lực tiếng Anh gồm $4$ bài kiểm tra nghe, nói, đọc và viết. Mỗi bài kiểm "
            r"tra có điểm là số nguyên từ $0$ đến $10$. Điểm trung bình của ba bài kiểm tra nghe, nói, đọc của Thanh là "
            r"$6{,}7$. Hỏi bài kiểm tra viết của Thanh cần được bao nhiêu điểm để điểm trung bình cả $4$ bài kiểm tra "
            r"được từ $7{,}0$ trở lên? Biết điểm trung bình được tính gần đúng đến chữ số thập phân thứ nhất.",
         nguon=r"SGK Toán 9 tập một (Kết nối tri thức), Bài tập cuối chương II, Bài 2.31",
         dap=r"Gọi $x$ (điểm) là điểm bài viết ($x\in\mathbb N$, $0\le x\le10$). Tổng ba bài $3\cdot6{,}7=20{,}1$. "
             r"$\dfrac{20{,}1+x}4\ge7$, $20{,}1+x\ge28$, $x\ge7{,}9$. Kết hợp điều kiện: $x\in\{8;9;10\}$. "
             r"Bài viết cần được $8$, $9$ hoặc $10$ điểm."),
]

TH_BTVN = [
    dict(tm=42, ma="gk1-le-quy-don-2025-2cd",
         de=r"Giải bất phương trình:[[br]]a) [TH] $2x+4\ge 10$;" + QD + r"b) [TH] $-5x-11<13-3x$.",
         nguon=r"GK1 THCS \& THPT Lê Quý Đôn, 2025--2026, Bài 2c, 2d",
         dap=r"a) $2x\ge6$, $x\ge3$; b) $-5x+3x<13+11$, $-2x<24$, $x>-12$."),
    dict(tm=43, ma="ck1-ly-son-2025-I2b", de=r"Giải bất phương trình sau: $\dfrac{1-2x}4-2<\dfrac{1-5x}8$.",
         nguon=r"HK1 THCS Lý Sơn, 2025--2026, Bài I.2b",
         dap=r"Nhân hai vế với $8$: $2(1-2x)-16<1-5x$, $-4x-14<1-5x$, $x<15$."),
    dict(tm=44, ma="ck1-chu-van-an-2025-II2",
         de=r"Giải bất phương trình: $\dfrac{x-1}6+\dfrac{x+1}2\le\dfrac{3x-5}4+\dfrac12$.",
         nguon=r"HK1 THCS Chu Văn An, 2025--2026, Bài II.2",
         dap=r"Nhân hai vế với $12$: $2(x-1)+6(x+1)\le3(3x-5)+6$, $8x+4\le9x-9$, $-x\le-13$, $x\ge13$."),
    dict(tm=45, ma="gk1-van-yen-2026-1d", de=r"Giải bất phương trình: $\dfrac{x-2}3+x>\dfrac{2x-1}6+1$.",
         nguon=r"GK1 THCS Văn Yên, 2026--2027, Bài 1d",
         dap=r"Nhân hai vế với $6$: $2(x-2)+6x>2x-1+6$, $8x-4>2x+5$, $6x>9$, $x>\dfrac32$."),
    dict(tm=46, ma="gk1-m-v-lomonoxop-2026-7",
         de=r"Cho bất phương trình $2a-3>a-5$. Có bao nhiêu số nguyên âm $a$ thỏa mãn bất phương trình đã cho?",
         nguon=r"GK1 THCS \& THPT M.V. Lô-mô-nô-xốp, 2026--2027, Phần I, Câu 7",
         dap=r"$2a-a>-5+3$, $a>-2$; số nguyên âm lớn hơn $-2$ chỉ có $a=-1$. Có $1$ số."),
    dict(tm=47, ma="ck1-nhat-tan-2025-III2",
         de=r"Giải bài toán bằng cách lập bất phương trình. Bạn Hoa cầm $180$ nghìn đồng ra siêu thị để mua một tập giấy "
            r"kiểm tra Campus loại $20$ tờ đôi có giá $18$ nghìn đồng và một số quyển vở Campus loại $80$ trang có giá "
            r"$13$ nghìn đồng một quyển. Hỏi bạn Hoa có thể mua được nhiều nhất bao nhiêu quyển vở Campus loại $80$ trang?",
         nguon=r"HK1 THCS Nhật Tân, 2025--2026, Bài III.2",
         dap=r"Gọi $x$ (quyển) là số vở ($x\in\mathbb N^*$). $18+13x\le180$, $13x\le162$, $x\le\dfrac{162}{13}\approx12{,}46$; "
             r"nhiều nhất $12$ quyển."),
    dict(tm=48, ma="gk2-xa-dong-anh-2025-32",
         de=r"Chị Nga gửi tiền tiết kiệm kì hạn $12$ tháng ở một ngân hàng với lãi suất $6{,}2\%$ một năm. Chị Nga dự "
            r"định tổng số tiền nhận được sau kì hạn $12$ tháng ít nhất là $318\,600\,000$ đồng. Hỏi chị Nga phải gửi số "
            r"tiền tiết kiệm ít nhất là bao nhiêu để đạt được dự định đó?",
         nguon=r"GK2 xã Đông Anh, 2025--2026, Bài 3.2",
         dap=r"Gọi $x$ (đồng) là số tiền gửi ($x>0$). Tổng nhận được $x+6{,}2\%x=1{,}062x$. $1{,}062x\ge318\,600\,000$, "
             r"$x\ge300\,000\,000$. Ít nhất $300\,000\,000$ đồng."),
]

VD_BTVN = [
    dict(tm=49, ma="sgk-b6-vdg1",
         de=r"Trong một cuộc thi tuyển dụng việc làm, ban tổ chức quy định mỗi người ứng tuyển phải trả lời $25$ câu hỏi ở "
            r"vòng sơ tuyển. Mỗi câu hỏi này có sẵn bốn đáp án, trong đó chỉ có một đáp án đúng. Người ứng tuyển chọn đáp án "
            r"đúng sẽ được cộng thêm $2$ điểm, chọn đáp án sai bị trừ đi $1$ điểm. Ở vòng sơ tuyển, ban tổ chức tặng cho mỗi "
            r"người dự thi $5$ điểm và theo quy định người ứng tuyển phải trả lời hết $25$ câu hỏi; người nào có số điểm từ "
            r"$25$ trở lên mới được dự thi vòng tiếp theo. Hỏi người ứng tuyển phải trả lời chính xác ít nhất bao nhiêu câu "
            r"hỏi ở vòng sơ tuyển thì mới được vào vòng tiếp theo?",
         nguon=r"SGK Toán 9 tập một (Kết nối tri thức), Bài 6, Vận dụng",
         dap=r"Gọi $x$ (câu) là số câu trả lời đúng ($x\in\mathbb N$, $x\le25$), số câu sai $25-x$. "
             r"$5+2x-(25-x)\ge25$, $3x-20\ge25$, $3x\ge45$, $x\ge15$. Ít nhất $15$ câu."),
    dict(tm=50, ma="sgk-2.32",
         de=r"Để lập đội tuyển năng khiếu về bóng rổ của trường, thầy thể dục đưa ra quy định tuyển chọn như sau: mỗi bạn "
            r"dự tuyển sẽ được ném $15$ quả bóng vào rổ, quả bóng vào rổ được cộng $2$ điểm; quả bóng ném ra ngoài bị trừ "
            r"$1$ điểm. Nếu bạn nào có số điểm từ $15$ điểm trở lên thì sẽ được chọn vào đội tuyển. Hỏi một học sinh muốn "
            r"được chọn vào đội tuyển thì phải ném ít nhất bao nhiêu quả vào rổ?",
         nguon=r"SGK Toán 9 tập một (Kết nối tri thức), Bài tập cuối chương II, Bài 2.32",
         dap=r"Gọi $x$ (quả) là số quả vào rổ ($x\in\mathbb N$, $x\le15$), số quả ra ngoài $15-x$. "
             r"$2x-(15-x)\ge15$, $3x-15\ge15$, $3x\ge30$, $x\ge10$. Ít nhất $10$ quả."),
]

THEORY_BPT = (
    r"\textit{Định nghĩa.} Bất phương trình dạng $ax+b<0$ (hoặc $ax+b>0$, $ax+b\le0$, $ax+b\ge0$) trong đó $a$, $b$ là "
    r"hai số đã cho, $a\ne0$, được gọi là bất phương trình bậc nhất một ẩn $x$."
    r"[[br]]\textit{Nghiệm.} Số $x_0$ là một nghiệm của bất phương trình nếu thay $x=x_0$ vào ta được một khẳng định đúng."
    r"[[br]]\textit{Quy tắc chuyển vế.} Khi chuyển một hạng tử từ vế này sang vế kia của một bất phương trình, ta phải "
    r"đổi dấu hạng tử đó."
    r"[[br]]\textit{Quy tắc nhân.} Khi nhân hai vế của một bất phương trình với cùng một số khác $0$, ta phải: giữ nguyên "
    r"chiều bất phương trình nếu số đó dương; đổi chiều bất phương trình nếu số đó âm. \textit{(SGK Toán 9 tập một, Bài 6)}")

TIKZ_VIDU2 = (
    r"\begin{tikzpicture}[scale=0.22]"
    r"\draw[thick] (0,0) rectangle (21,21);"
    r"\fill[gray!25] (0,14) rectangle (13,21);\draw[thick] (0,14) rectangle (13,21);"
    r"\node at (6.5,17.5) {\small Vườn rau};"
    r"\node[left] at (0,17.5) {\small $7$ m};"
    r"\node[above] at (6.5,21) {\small $x$ (m)};"
    r"\node[below] at (10.5,0) {\small $21$ m};"
    r"\end{tikzpicture}")


def tat_ca():
    return NB_LOP + NB_BTVN + TH_LOP + VD_LOP + TH_BTVN + VD_BTVN


def gan_khoa():
    for x in tat_ca():
        x["key"] = f"TM{x['tm']}"
    for nhom, muc in ((NB_LOP + NB_BTVN, "NB"), (TH_LOP + TH_BTVN, "TH"), (VD_LOP + VD_BTVN, "VD")):
        for i, x in enumerate(nhom, 1):
            x["dang"] = f"{muc}{i}"


# ─────────────── KIỂM ĐÁP SỐ (SymPy) ───────────────
def kiem():
    import sympy as sp
    from sympy import Rational as R
    x, a = sp.symbols("x a", real=True)
    giai = lambda e: sp.solve_univariate_inequality(e, x, relational=False)  # noqa: E731
    I = sp.Interval
    oo = sp.oo
    ca = [
        ("TM9", x + 2 > -5, I.open(-7, oo)), ("TM10", 6 < x - 3, I.open(9, oo)),
        ("TM11", R(1, 2) * x > 5, I.open(10, oo)), ("TM13", 9 - 3 * x <= 0, I(3, oo)),
        ("TM22", 5 * x - 1 > 3 * x + 3, I.open(2, oo)),
        ("TM23", 1 + (x + 4) / 5 < x - (x + 3) / 3, I.open(6, oo)),
        ("TM24", (x - 1) / 2 - (7 * x + 3) / 15 >= (2 * x + 1) / 3 + (3 - 2 * x) / 5, I(-oo, -7)),
        ("TM25", x * (x - 2) <= x**2 - 5, I(R(5, 2), oo)), ("TM26", 3 * x + 1 <= 5, I(-oo, R(4, 3))),
        ("VD1a", 2 * x * (6 * x - 1) > (3 * x - 2) * (4 * x + 3), I.open(-oo, 2)),
        ("VD1b", (3 * x - 5) / 8 + (1 - 5 * x) / 4 <= R(1, 2), I(-1, oo)),
        ("VD2", 441 - 7 * x <= 350, I(13, oo)),
        ("VD3", 12 * (R(35, 100) * x - 410) >= 1380, I(1500, oo)),
        ("TM27", 60 + 35 * x <= 800, I(-oo, R(148, 7))), ("TM28", R(45, 1000) * x >= R(18, 10), I(40, oo)),
        ("TM29", 5 * x - 2 * (20 - x) >= 30, I(10, oo)),
        ("TM30", 25 * 2 * (2 * x + 9) * 18 / 1 / 1 - 20 * 2 * (10 + 15) * (x + 1) >= 17500, I(13, oo)),
        ("TM31", (R(201, 10) + x) / 4 >= 7, I(R(79, 10), oo)),
        ("TM38-1", x - 3 > 0, I.open(3, oo)), ("TM38-2", x - 4 < -8, I.open(-oo, -4)),
        ("TM38-3", x + 2 < 0, I.open(-oo, -2)), ("TM38-4", x - 2 > 4, I.open(6, oo)),
        ("TM38-5", x + 5 < 7, I.open(-oo, 2)), ("TM38-6", x + 3 > -6, I.open(-9, oo)),
        ("TM39", 2 * x + 1 > 0, I.open(R(-1, 2), oo)), ("TMm40", 3 * x - 6 > 0, I.open(2, oo)),
        ("TM42a", 2 * x + 4 >= 10, I(3, oo)), ("TM42b", -5 * x - 11 < 13 - 3 * x, I.open(-12, oo)),
        ("TM43", (1 - 2 * x) / 4 - 2 < (1 - 5 * x) / 8, I.open(-oo, 15)),
        ("TM44", (x - 1) / 6 + (x + 1) / 2 <= (3 * x - 5) / 4 + R(1, 2), I(13, oo)),
        ("TM45", (x - 2) / 3 + x > (2 * x - 1) / 6 + 1, I.open(R(3, 2), oo)),
        ("TM46", 2 * x - 3 > x - 5, I.open(-2, oo)), ("TM47", 18 + 13 * x <= 180, I(-oo, R(162, 13))),
        ("TM48", R(1062, 1000) * x >= 318600000, I(300000000, oo)),
        ("TM49", 5 + 2 * x - (25 - x) >= 25, I(15, oo)), ("TM50", 2 * x - (15 - x) >= 15, I(10, oo)),
    ]
    loi = 0
    for ten, bpt, mong in ca:
        kq = giai(bpt)
        ok = kq == mong
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {ten:7} {kq}")
    # kiểm thay số (NB)
    tv = [("TM5", 2 * -1 - 1 >= -5, True), ("TM6A", 3 * -1 + 1 < 0, True), ("TMm7-1", 3 * 1 - 4 <= 0, True),
          ("TMm7-2", 3 * 2 - 4 <= 0, False),
          ("TM35a", 3 * -2.5 - 5 > 2 * -2.5 - 8, True), ("TM35b", -2.5 - 1 <= 5 * -2.5 + 9, True),
          ("TM35c", 5 * -2.5 < 12, True), ("TM36A", 2 * -3 + 1 > 5, False), ("TM36B", 7 + 6 < 10 + 3, False),
          ("TM36C", 2 - 3 < 2 - 6, False), ("TM36D", 9 > -12 + 3, True), ("TM37D", 2 * -1 + 1 > 0, False),
          ("TM8", 4 * 0 + 5 > 0 and not (4 * -2 + 5 > 0), True)]
    for ten, v, mong in tv:
        loi += v != mong
        print(f"{'OK ' if v == mong else 'SAI'} {ten}")
    xx, y = sp.symbols("x y")
    so = [("TM14", sp.expand(2 * xx - y - (3 * xx - 5 * y)), -xx + 4 * y),
          ("TM15", sp.expand(R(1, 2) * xx * (6 * xx - 4)), 3 * xx**2 - 2 * xx),
          ("TM16a", sp.ilcm(10, 1, 12), 60), ("TM16b", sp.ilcm(5, 14), 70),
          ("TM18a", 48000 * R(75, 100), 36000), ("TM18b", 48000 * R(110, 100), 52800),
          ("TMm41", 20 * R(60, 100), 12),
          ("TM30-Sxq", sp.expand(25 * 2 * (2 * xx + 9) * 18 - 20 * 2 * 25 * (xx + 1)), 800 * xx + 7100)]
    for ten, v, mong in so:
        ok = sp.simplify(v - mong) == 0
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {ten:9} {v}")
    print("Số lỗi:", loi)
    return loi


# ─────────────── GHÉP PHIẾU ───────────────
SUA_VIDU = {
    "Ví dụ 2": [(r"$-7x\le350-441$", r"$-7x\le350-[[fill:441]]$"),
                (r"$441-7x[[fill:\le]]350$", r"$[[fill:441]]-7x[[fill:\le]]350$")],
    "Ví dụ 3": [(r"$0{,}35x-410\ge[[fill:115]]$", r"$[[fill:0{,}35x]]-410\ge[[fill:115]]$"),
                (r"$0{,}35x\ge[[fill:525]]$", r"$[[fill:0{,}35]]x\ge[[fill:525]]$")],
}


def chon_truoc(ds):
    """dan_dat_gate: trong nhóm NB, câu chọn (trắc nghiệm, Đúng/Sai) đứng trước câu tự trình bày."""
    chon = [x for x in ds if x.get("options") or "phát biểu nào đúng" in x["de"]]
    return chon + [x for x in ds if x not in chon]


def gem(id_):
    p = XONG / f"{TIEN_TO}{id_}.json"
    if not p.exists():
        return None
    g = json.loads(p.read_text(encoding="utf-8"))
    return g.get("ket_qua") or g.get("structured_output") or g


def the_nb(de):
    return de if "[NB]" in de else "[NB] " + de


def ngoac(s):
    """Claude soát: Gemini dùng nháy thẳng "…" ⇒ đổi sang nháy LaTeX ``…''."""
    return re.sub(r'"([^"]*)"', r"``\1''", s)


def nhip(s):
    s = ngoac(s)
    s = re.sub(r",?\s*suy ra\s+", r" $\\Rightarrow$ ", s)
    s = re.sub(r"(^|\]\]|\})Suy ra\s+", r"\1Từ đó ", s)
    return s


def thut(s):
    return nhip(s.strip()).replace("[[br]]", H)


def bai(muc, x, tier, sua):
    s = sua.get(x["key"], {})
    if muc == "NB":
        de = the_nb(x["de"])
    else:
        de = x["de"] if f"[{muc}]" in x["de"] else f"[{muc}] " + x["de"]
    b = {"type": "problem", "label": "", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
         "dang_id": x["dang"], "statement": f"{de} [[nguon:{x['nguon']}]]",
         "solution": thut(s.get("solution", "")), "hints": []}
    if x.get("options"):
        b["options"], b["answer"] = x["options"], x["answer"]
    return b


def main():
    gan_khoa()
    if "--kiem" in sys.argv:
        sys.exit(1 if kiem() else 0)
    sua = {}
    for id_ in ("nb", "th", "vd", "sua"):
        g = gem(id_)
        if g:
            sua.update({x["label"]: x for x in g["sua"]})
    kh = gem("khung") or {}
    for k in ("note_text", "tip_text", "opener_text"):
        if kh.get(k):
            kh[k] = ngoac(kh[k])
    for t in kh.get("theory", []):
        t["text"] = ngoac(t["text"])
    for br in (kh.get("mindmap") or {}).get("branches", []):
        for c in br["children"]:
            c["label"] = ngoac(c["label"])

    nb_lop = [bai("NB", x, "onclass", sua) for x in chon_truoc(NB_LOP)]
    th_lop = [bai("TH", x, "onclass", sua) for x in TH_LOP]
    vd_lop = [bai("VD", x, "onclass", sua) for x in VD_LOP]
    nha = ([bai("NB", x, "btvn", sua) for x in chon_truoc(NB_BTVN)] + [bai("TH", x, "btvn", sua) for x in TH_BTVN]
           + [bai("VD", x, "btvn", sua) for x in VD_BTVN])
    for so, b in enumerate(nb_lop + th_lop + vd_lop + nha, 1):
        b["label"] = f"Bài {so}."
    giai, lap = th_lop[:5], th_lop[5:]

    def so(b):
        return int(b["label"][4:-1])

    def doan(ds):
        return f"Bài {so(ds[0])}--{so(ds[-1])}" if len(ds) > 1 else f"Bài {so(ds[0])}"

    def vidu(n, v, key):
        s = dict(sua.get(key, {}))
        for cu, moi in SUA_VIDU.get(key, []):  # Claude soát vi_du_gate: số đã khoét ở trên thì dưới cũng khoét
            assert s.get("solution", "").count(cu) == 1, (key, cu)
            s["solution"] = s["solution"].replace(cu, moi)
        return {"type": "noted", "variant": "example",
                "text": rf"\textbf{{Ví dụ {n}.}} {v['de']} [[nguon:{v['nguon']}]]" + nhip(s.get("solution", ""))}

    dich = {"type": "para", "text": (
        rf"\textbf{{Đích của buổi học:}} {doan(vd_lop)} — giải bài toán bằng cách lập bất phương trình: chọn ẩn, đặt "
        r"điều kiện, dịch ``ít nhất'', ``không quá'', ``không dưới'' thành dấu $\ge$, $\le$, giải và đối chiếu điều kiện.")}
    heading = lambda t: {"type": "para", "variant": "heading", "text": t}  # noqa: E731
    # hình Ví dụ 2 (Claude tự vẽ, nguồn ghi "như hình bên"): khối riêng ngay sau ví dụ — gắn vào noted thì cả hộp
    # ví dụ không ngắt trang được (print_gate trang trắng 13,5 cm)
    hinh2 = {"type": "figure", "width": "0.24\\linewidth", "caption": "Khu đất hình vuông và mảnh vườn (Ví dụ 2)",
             "tikz": TIKZ_VIDU2}

    review_blocks = []
    if kh.get("opener_text"):
        review_blocks.append({"type": "opener", "title": kh.get("opener_title", "KIỂM TRA BÀI CŨ (3--5 phút)"),
                              "text": kh["opener_text"]})
    if kh.get("note_text"):
        review_blocks.append({"type": "noted", "variant": "note", "text": kh["note_text"]})
    concept_blocks = [{"type": "noted", "variant": "theory", "title": "Bất phương trình bậc nhất một ẩn",
                       "text": THEORY_BPT}]
    for t in kh.get("theory", []):
        concept_blocks.append({"type": "noted", "variant": "theory", "title": t["title"], "text": t["text"]})
    if kh.get("tip_text"):
        concept_blocks.append({"type": "noted", "variant": "tip", "text": kh["tip_text"]})
    refl_blocks = []
    mm = kh.get("mindmap")
    if mm:
        refl_blocks.append({"type": "mindmap", "caption": mm["caption"], "root": mm["root"], "branches": mm["branches"]})
    refl_blocks.append({"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."})

    stages = [
        {"kind": "review", "number": 1, "title": "Khám phá", "blocks": review_blocks,
         "solution": kh.get("opener_solution", ""),
         "teacher_note": ("Kiểm tra bài cũ 3--5 phút: nhắc lại bất đẳng thức, tính chất cộng một số vào hai vế, nhân hai "
                          "vế với số dương, số âm (Phiếu 2).")},
        {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "blocks": concept_blocks,
         "teacher_note": ("5 phút --- đọc định nghĩa và hai quy tắc SGK; nhấn: nhân, chia hai vế với số âm phải đổi chiều; "
                          "``ít nhất'', ``không dưới'' là $\\ge$; ``nhiều nhất'', ``không quá'' là $\\le$.")},
        {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết",
         "blocks": [dich, heading("Nhận biết"), *nb_lop],
         "teacher_note": (f"Khoảng 47 phút --- {doan(nb_lop)} là câu nhận biết, HS trả lời nhanh, chữa nhanh. "
                          f"{doan(nb_lop[:6])}: câu chọn (trắc nghiệm, Đúng/Sai) về khái niệm, nghiệm, hai quy tắc; {doan(nb_lop[6:10])}: "
                          f"nhận biết bất phương trình bậc nhất, kiểm tra nghiệm; {doan(nb_lop[10:13])}: giải một, hai bước "
                          f"(dùng ở {doan(giai)}); {doan(nb_lop[13:16])}: bỏ ngoặc, nhân đơn thức với đa thức, BCNN để "
                          f"khử mẫu; {doan(nb_lop[16:])}: viết bất đẳng thức từ câu nói (``không lớn hơn'' là $\\le$), phần trăm và tiền lãi (dùng ở "
                          f"{doan(lap)} và {doan(vd_lop)}).")},
        {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu và vận dụng",
         "blocks": [heading("Thông hiểu"), vidu(1, VIDU1, "Ví dụ 1"), *giai,
                    vidu(2, VIDU2, "Ví dụ 2"), hinh2, *lap,
                    heading("Vận dụng"), vidu(3, VIDU3, "Ví dụ 3"), *vd_lop],
         "teacher_note": ("Khoảng 72 phút --- GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
                          f"Ví dụ 1 cho {doan(giai)} (giải bất phương trình: bỏ ngoặc, khử mẫu, đổi chiều khi chia số âm); "
                          f"Ví dụ 2 cho {doan(lap)} (lập bất phương trình một bước); Ví dụ 3 cho {doan(vd_lop)} (lập bất "
                          "phương trình nhiều đại lượng, đổi đơn vị). HS tự chọn ẩn, đặt điều kiện và đối chiếu điều kiện.")},
        {"kind": "reflection", "number": 5, "title": "Tổng kết", "blocks": refl_blocks + nha,
         "teacher_note": (f"Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà {doan(nha)} in thành phiếu riêng. "
                          "Buổi sau chữa các bài lập bất phương trình trước.")},
    ]
    out = {"slug": SLUG, "title": "Bài 6. Bất phương trình bậc nhất một ẩn",
           "eyebrow": "ĐẠI SỐ — CHƯƠNG II · PHIẾU 3", "grade_label": "Lớp 9 • Ôn vào 10", "class_tier": "C",
           "chuong": "chuong-02-bat-dang-thuc-bat-phuong-trinh",
           "btvn_phieu_rieng": True, "luat_30_11": True, "don_trang": True, "stages": stages}

    probs = [b for s in stages for b in s["blocks"] if b.get("type") == "problem"]
    for b in probs:
        print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} L{b["level"]} {"OK " if b["solution"] else "-- "}'
              f'{b["statement"][:70]}')
    print("Thiếu lời giải:", [b["label"] for b in probs if not b["solution"]] or "không")
    assert not any(len(set(re.findall(r"\[(NB|TH|VD)\]", b["statement"]))) > 1 for b in probs), "bài lẫn mức"
    from gop_bai_ch2_9c import gop_bai_cung_lenh
    gop_bai_cung_lenh(out, [
        # Trên lớp — Nhận biết
        {"labels": ["Bài 11.", "Bài 12.", "Bài 13."], "lenh": "Giải các bất phương trình sau:", "per_line": 2},
        {"labels": ["Bài 14.", "Bài 15."], "lenh": "Tính:", "per_line": 2},
        # Trên lớp — Thông hiểu
        {"labels": ["Bài 20.", "Bài 21.", "Bài 22.", "Bài 23."], "lenh": "Giải các bất phương trình sau:", "per_line": 2},
        # BTVN — Nhận biết
        {"labels": ["Bài 36.", "Bài 37.", "Bài 38."], "lenh": "Giải các bất phương trình sau:", "per_line": 2},
        # BTVN — Thông hiểu
        {"labels": ["Bài 40.", "Bài 41.", "Bài 42.", "Bài 43."], "lenh": "Giải các bất phương trình sau:", "per_line": 2},
    ])
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(REPO))


if __name__ == "__main__":
    main()
