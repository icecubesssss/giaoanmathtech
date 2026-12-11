#!/usr/bin/env python3
"""Dựng phiếu 3 chương I Đại số 9C (Giải bài toán bằng cách lập hệ — làm chung, làm riêng) theo luật 30/11.

Khung: thuyết minh chương I đã duyệt (phiếu "3": 19 dòng lớp + 14 dòng BTVN), khung
outputs/…/ke-hoach-refactor-chuong-i/KHUNG-CHUONG-I-LUAT-30-11.md (scripts/khung_ch1_9c_luat_30_11.py).
Đề NGUYÊN VĂN: TH/VD từ ngân hàng inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json; NB từ SGK
CD/CTST lớp 6, 8 (đã mở ảnh trang). Chữ (lời giải, ví dụ điền khuyết, phương án NB, lý thuyết) do Gemini
viết: scripts/gemini/viec_1012_p3_ch1_9c.py → storage/gemini/xong/p3c1-<việc>.json. Đáp số do Claude tính
SymPy (scripts/kiem_phieu_3_ch1_9c.py) và nhúng vào đề việc.

Lệch khung (dữ liệu nguồn hỏng / trùng):
  TM dòng 7  tl-gbtlhpt-47-tr14 (số liệu lần 2 mâu thuẫn, nghiệm vô tỉ) → ck1-duc-giang-2025-III2 (ca nô, TH).
  TM dòng 8  tl-gbtlhpt-50-tr15 (nghiệm 23,25 và 27,75 — không đẹp, nghi lỗi in "1,5")
             → tl-gbtlhpt-44-tr13 (hai đoạn đường, TH; cùng đề GK1 Ban Mai 2024).
  TM dòng 25 tl-gbtlhpt-41-tr12 (AB = 2560/19 km) → tl-gbtlhpt-26-tr9 (dự định đến B lúc 9 giờ, TH).
  TM dòng 33 gk1-my-dinh-2-2024-III2 (cùng số liệu 18–6–8–40% với Bài 17 Đức Giang) → ck1-ngo-si-lien-2024-6a.
Sửa lỗi in rõ ràng trong nguồn: "30kn/h" → "30 km/h" (Bài 9); "bác Xuân" → "bác Hùng" (Bài 27).

    .venv/bin/python scripts/dung_phieu_3_ch1_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_3_ch1_9c.py --ghi    # ghi seed
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FOLDER = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
SLUG = "phieu-3-giai-bai-toan-bang-cach-lap-he-phuong-trinh-lam-chung-lam-rieng"
OUT = FOLDER / f"{SLUG}.json"
XONG = REPO / "storage/gemini/xong"
H = r"[[br]]\hspace*{1.4em}"
LG = r"{\sffamily\bfseries\color{brand}Lời giải}"
PT = r"{\sffamily\bfseries\color{brand}Phân tích}"

# ─────────────── ĐỀ (nguyên văn, chỉ thêm LaTeX) ───────────────
# Mỗi mục: tm = số dòng TM (stt), muc, dang = dang_id theo thứ tự dòng trong nhóm band của TM,
#          de = đề (không thẻ, không nguồn), nguon, dap = đáp số Claude đã tính (nhúng prompt Gemini),
#          huong = cách đặt ẩn gợi cho Gemini (chỉ dùng trong lời giải GV), opt = câu NB trắc nghiệm.
NB_LOP = [
    # Thầy 10/12 (lượt 5): bổ sung NB cộng, trừ phân số (phần việc); trắc nghiệm đứng đầu nhóm NB.
    dict(tm="moi5", dang="NB1",
         de=r"Phép tính nào dưới đây là đúng?",
         options=[r"$\dfrac23+\dfrac{-4}{6}=\dfrac{-2}{6}$", r"$\dfrac23\cdot\dfrac{-1}{5}=\dfrac{3-2}{5}$",
                  r"$\dfrac23-\dfrac35=\dfrac1{15}$", r"$\dfrac35:\dfrac{3}{-5}=-\dfrac{9}{25}$"],
         answer="C",
         nguon=r"SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~26, Bài tập cuối chương 5, Câu hỏi trắc nghiệm 1",
         dap=r"C đúng: $\dfrac23-\dfrac35=\dfrac{10}{15}-\dfrac9{15}=\dfrac1{15}$. A sai vì $\dfrac23+\dfrac{-4}{6}=\dfrac46-\dfrac46=0$; "
             r"B sai vì $\dfrac23\cdot\dfrac{-1}{5}=\dfrac{-2}{15}$; D sai vì $\dfrac35:\dfrac{3}{-5}=\dfrac35\cdot\dfrac{-5}{3}=-1$."),
    # Thầy 10/12 (lượt 3): bỏ NB "gọi x… viết theo x" (sơn tường CD 8 Bài 4, vòi nước CD 8 Bài 6); thay NB một bước.
    dict(tm=1, dang="NB2", opt=True,
         de=r"Người ta mở hai vòi nước cùng chảy vào một bể. Vòi thứ nhất mỗi giờ chảy được $\dfrac17$ bể, vòi thứ hai "
            r"mỗi giờ chảy được $\dfrac15$ bể. Nếu mở đồng thời cả hai vòi, mỗi giờ được mấy phần bể?",
         nguon=r"SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~18, Bài tập 3",
         dap=r"$\dfrac17+\dfrac15=\dfrac{5}{35}+\dfrac{7}{35}=\dfrac{12}{35}$ (bể)"),
    dict(tm="moi1", dang="NB3",
         de=r"Một bể nước có $2$ máy bơm để cấp và thoát nước. Nếu bể chưa có nước, máy bơm thứ nhất sẽ bơm đầy bể "
            r"trong $3$ giờ. Nếu bể đầy nước, máy bơm thứ hai sẽ hút hết nước trong bể sau $5$ giờ. Dùng phân số có tử "
            r"số là số âm hay số dương thích hợp để biểu thị lượng nước mỗi máy bơm bơm được sau $1$ giờ so với lượng "
            r"nước mà bể chứa được.",
         nguon=r"SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~9, Bài tập 3",
         dap=r"máy bơm thứ nhất: $\dfrac13$ (bể); máy bơm thứ hai: $\dfrac{-1}{5}$ (bể)"),  # dan_dat_gate: câu trắc nghiệm (vòi, CTST tr.18) đứng trước câu tự trình bày
    dict(tm="moi6", dang="NB4",
         de=r"Một xí nghiệp trong tháng Giêng đạt $\dfrac38$ kế hoạch của Quý I, tháng Hai đạt $\dfrac27$ kế hoạch của "
            r"Quý I. Tháng Ba xí nghiệp phải đạt được bao nhiêu phần kế hoạch của Quý I?",
         nguon=r"SGK Toán 6 tập hai (Cánh Diều), tr.~38, Bài tập 7",
         dap=r"$1-\dfrac38-\dfrac27=\dfrac{56}{56}-\dfrac{21}{56}-\dfrac{16}{56}=\dfrac{19}{56}$ (kế hoạch)"),
    dict(tm=4, dang="NB5",
         de=r"Dùng phân số có mẫu số dương nhỏ nhất để biểu thị xem số phút sau đây chiếm bao nhiêu phần của một giờ."
            r"[[br]]a) [NB] $45$ phút;\qquad b) [NB] $50$ phút.",
         nguon=r"SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~12, Bài tập 4c, 4d",
         dap=r"a) $\dfrac{45}{60}=\dfrac34$ (giờ); b) $\dfrac{50}{60}=\dfrac56$ (giờ)"),
    dict(tm=5, dang="NB6",
         de=r"Bạn An dành mỗi ngày $x$ phút để chạy bộ. Viết biểu thức với biến $x$ biểu thị:"
            r"[[br]]a) [NB] Quãng đường (đơn vị: m) bạn An chạy được trong $x$ phút, nếu bạn An chạy với tốc độ là "
            r"$150$ m/phút;"
            r"[[br]]b) [NB] Tốc độ của bạn An (đơn vị: m/phút), nếu trong $x$ phút bạn An chạy được quãng đường là "
            r"$1\,800$ m.",
         nguon=r"SGK Toán 8 tập hai (Cánh Diều), tr.~45, Luyện tập 1",
         dap=r"a) $150x$ (m); b) $\dfrac{1\,800}{x}$ (m/phút)"),
    dict(tm="moi2", dang="NB7",
         de=r"Thời gian $t$ (giờ) của một vật chuyển động đều trên quãng đường $20$ km tỉ lệ nghịch với tốc độ $v$ "
            r"(km/h) của nó theo công thức $t=\dfrac{20}{v}$. Tính và lập bảng các giá trị tương ứng của $t$ khi $v$ "
            r"lần lượt nhận các giá trị $10$; $20$; $40$; $80$.",
         nguon=r"SGK Toán 8 tập hai (Chân trời sáng tạo), tr.~9, Bài tập 5",
         dap=r"$v=10$: $t=2$; $v=20$: $t=1$; $v=40$: $t=\dfrac12$; $v=80$: $t=\dfrac14$ (giờ)"),
    dict(tm=6, dang="NB8",
         de=r"Một ca nô đi xuôi dòng trên một khúc sông từ A đến B dài $20$ km rồi lại đi ngược dòng từ B về A. Biết "
            r"tốc độ dòng nước là $3$ km/h. Gọi $x$ (km/h) là tốc độ của ca nô. Viết phân thức biểu thị theo $x$:"
            r"[[br]]a) [NB] Thời gian ca nô đi xuôi dòng từ A đến B;"
            r"[[br]]b) [NB] Thời gian ca nô đi ngược dòng từ B về A.",
         nguon=r"SGK Toán 8 tập một (Cánh Diều), tr.~47, Ví dụ 6a, 6b",
         dap=r"tốc độ xuôi dòng $x+3$, ngược dòng $x-3$ (km/h); a) $\dfrac{20}{x+3}$ (giờ); b) $\dfrac{20}{x-3}$ (giờ)"),
]

NB_BTVN = [
    # Thầy 10/12 (lượt 3): bỏ Bài 5a, 5b CD 8 (xí nghiệp $\frac{10\,000}{x}$, $\frac{10\,080}{x-1}$ — NB sai mức).
    dict(tm="moi3", dang="NB9",
         de=r"Viết các số đo thời gian dưới dạng hỗn số với đơn vị là giờ:"
            r"[[br]]a) [NB] $2$ giờ $15$ phút;\qquad b) [NB] $10$ giờ $20$ phút.",
         nguon=r"SGK Toán 6 tập hai (Cánh Diều), tr.~33, Bài tập 4a",
         dap=r"a) $2$ giờ $15$ phút $=2\dfrac{15}{60}=2\dfrac14$ (giờ); b) $10$ giờ $20$ phút $=10\dfrac{20}{60}=10\dfrac13$ (giờ)"),
    # Thầy 10/12 (lượt 5): bỏ CTST 8 tập 2 tr.37 Ví dụ 1 (ô tô $x$ km, $\frac{x}{40}$ — "gọi x… viết theo x"), không thay.
    dict(tm="moi4", dang="NB10",
         de=r"Một đoàn tàu lửa chuyển động đều trên quãng đường $200$ km với vận tốc $v$ (km/h) trong thời gian $t$ (h). "
            r"Hãy chứng tỏ $v$, $t$ tỉ lệ nghịch với nhau và tính $t$ theo $v$.",
         nguon=r"SGK Toán 7 tập hai (Chân trời sáng tạo), tr.~20, Bài tập 9",
         dap=r"$v\cdot t=200$ (hằng số) nên $v$, $t$ tỉ lệ nghịch với hệ số tỉ lệ $200$; $t=\dfrac{200}{v}$ (h)"),
]

TL = "tài liệu MathTech, Giải bài toán bằng cách lập hệ phương trình"
VIDU1 = dict(
    ma="cd-b3-bt4",
    de=r"Một ca nô đi xuôi dòng một quãng đường $42$ km hết $1$ giờ $30$ phút và ngược dòng quãng đường đó hết $2$ giờ "
       r"$6$ phút. Tính tốc độ của ca nô khi nước yên lặng và tốc độ của dòng nước. Biết rằng tốc độ của ca nô khi "
       r"nước yên lặng không đổi trên suốt quãng đường và tốc độ của dòng nước cũng không đổi khi ca nô chuyển động.",
    nguon=r"SGK Toán 9 tập một (Cánh Diều), §3, Bài tập 4",
    dap=r"Gọi $x$, $y$ (km/h) là tốc độ ca nô khi nước yên lặng và tốc độ dòng nước ($x>y>0$). Đổi $1$ giờ $30$ phút "
        r"$=\dfrac32$ giờ, $2$ giờ $6$ phút $=\dfrac{21}{10}$ giờ. Xuôi dòng: $\dfrac32(x+y)=42$ nên $x+y=28$; ngược "
        r"dòng: $\dfrac{21}{10}(x-y)=42$ nên $x-y=20$. Nghiệm $x=24$, $y=4$. Vậy tốc độ ca nô khi nước yên lặng "
        r"$24$ km/h, tốc độ dòng nước $4$ km/h.")
VIDU2 = dict(
    ma="tl-gbtlhpt-60-tr17",
    de=r"Hai đội công nhân cùng làm chung thì sau $8$ giờ sẽ hoàn thành công việc. Nếu đội thứ nhất làm trong $3$ giờ "
       r"rồi đội thứ hai làm tiếp trong $4$ giờ thì xong được $\dfrac{5}{12}$ công việc. Hỏi nếu mỗi đội làm riêng thì "
       r"sau bao lâu hoàn thành công việc?",
    nguon=TL + r", Dạng 6, Bài 6",
    dap=r"Gọi $x$, $y$ (giờ) là thời gian đội thứ nhất, đội thứ hai làm riêng xong công việc ($x>8$, $y>8$). "
        r"Hệ $\dfrac1x+\dfrac1y=\dfrac18$, $\dfrac3x+\dfrac4y=\dfrac{5}{12}$. Đặt $u=\dfrac1x$, $v=\dfrac1y$: "
        r"$u+v=\dfrac18$, $3u+4v=\dfrac5{12}$ ⇒ $v=\dfrac5{12}-\dfrac38=\dfrac1{24}$, $u=\dfrac18-\dfrac1{24}=\dfrac1{12}$. "
        r"$x=12$, $y=24$ (thỏa mãn). Vậy đội thứ nhất làm riêng xong trong $12$ giờ, đội thứ hai trong $24$ giờ.")

TH_LOP = [
    dict(tm=7, dang="TH1", ma="ck1-duc-giang-2025-III2",
         de=r"Một ca nô đi xuôi $1$ khúc sông AB với vận tốc $30$ km/h sau đó đi ngược lại khúc sông đó. Tính chiều dài "
            r"khúc sông AB biết thời gian đi xuôi ít hơn thời gian đi ngược là $30$ phút; vận tốc của dòng nước là "
            r"$3$ km/h và vận tốc riêng của ca nô không đổi.",
         nguon=r"HK1 THCS Đức Giang, 2025--2026",
         dap=r"Vận tốc riêng $30-3=27$, vận tốc ngược dòng $27-3=24$ (km/h). Gọi $x$ (km) là chiều dài AB, $y$ (giờ) là "
             r"thời gian đi xuôi ($x>0$, $y>0$): $x=30y$, $x=24\left(y+\dfrac12\right)$ ⇒ $y=2$, $x=60$. AB dài $60$ km."),
    dict(tm=8, dang="TH2", ma="tl-gbtlhpt-44-tr13",
         de=r"Một ô tô đi quãng đường AB với vận tốc $50$ km/h, rồi đi tiếp quãng đường BC với vận tốc $45$ km/h. Biết "
            r"tổng quãng đường dài $165$ km và thời gian ô tô đi trên quãng đường AB ít hơn thời gian đi trên quãng đường "
            r"BC là $30$ phút. Tính thời gian ô tô đi trên mỗi quãng đường.",
         nguon=TL + r", Dạng 4.3, Bài 10",
         dap=r"Gọi $x$, $y$ (giờ) là thời gian đi trên AB, BC ($x>0$, $y>\dfrac12$): $50x+45y=165$, $y-x=\dfrac12$ ⇒ "
             r"$x=\dfrac32$, $y=2$. AB: $1$ giờ $30$ phút; BC: $2$ giờ."),
    dict(tm=9, dang="TH3", ma="tl-gbtlhpt-31-tr11",
         de=r"Hai ô tô cùng khởi hành từ hai bến cách nhau $175$ km để gặp nhau. Xe thứ nhất đi sớm hơn xe thứ hai là "
            r"$1$ giờ $30$ phút với vận tốc $30$ km/h. Vận tốc của xe thứ hai là $35$ km/h. Hỏi sau mấy giờ hai xe gặp nhau?",
         nguon=TL + r", Dạng 4.2, Bài 1",
         dap=r"Gọi $x$, $y$ (giờ) là thời gian xe thứ nhất, xe thứ hai đi đến lúc gặp ($x>\dfrac32$, $y>0$): "
             r"$x-y=\dfrac32$, $30x+35y=175$ ⇒ $x=\dfrac72$, $y=2$. Hai xe gặp nhau sau $2$ giờ kể từ lúc xe thứ hai "
             r"khởi hành (xe thứ nhất đã đi $3$ giờ $30$ phút)."),
    dict(tm=10, dang="TH4", ma="tl-gbtlhpt-27-tr10",
         de=r"Lúc $6$ giờ sáng một xe tải khởi hành từ A với vận tốc $40$ km/giờ đi về B. Sau $1$ giờ $30$ phút một xe du "
            r"lịch cũng khởi hành từ A với vận tốc $60$ km/giờ và đuổi theo xe tải. Hỏi lúc mấy giờ thì hai xe gặp nhau và "
            r"chỗ gặp nhau cách A bao nhiêu ki-lô-mét? Biết rằng quãng đường AB dài $200$ km.",
         nguon=TL + r", Dạng 4.1, Bài 1",
         dap=r"Gọi $x$ (giờ) là thời gian xe du lịch đi đến lúc gặp, $y$ (km) là khoảng cách từ A đến chỗ gặp "
             r"($x>0$, $0<y\le 200$): $y=60x$, $y=40\left(x+\dfrac32\right)$ ⇒ $x=3$, $y=180$. Gặp nhau lúc $10$ giờ "
             r"$30$ phút, cách A $180$ km."),
    dict(tm=11, dang="TH5", ma="tl-gbtlhpt-29-tr10",
         de=r"Lúc $5$ giờ sáng một xe khách xuất phát từ bến A để đến bến B với vận tốc $40$ km/giờ. Lúc $7$ giờ kém "
            r"$15$ phút, $1$ ô tô con cũng xuất phát từ A đến B với vận tốc $55$ km/h. Hỏi ô tô con đuổi kịp ô tô khách "
            r"vào thời điểm nào?",
         nguon=TL + r", Dạng 4.1, Bài 3",
         dap=r"$7$ giờ kém $15$ phút là $6$ giờ $45$ phút, xe khách đi trước $1$ giờ $45$ phút $=\dfrac74$ giờ. Gọi $x$ "
             r"(giờ) là thời gian ô tô con đi đến lúc đuổi kịp, $y$ (km) là quãng đường từ A đến chỗ gặp ($x>0$, $y>0$): "
             r"$y=55x$, $y=40\left(x+\dfrac74\right)$ ⇒ $x=\dfrac{14}{3}$ (tức $4$ giờ $40$ phút), $y=\dfrac{770}{3}$. "
             r"Ô tô con đuổi kịp xe khách lúc $11$ giờ $25$ phút."),
    dict(tm=12, dang="TH6", ma="ctst-3-bt5",
         de=r"Hai tổ sản xuất cùng may một loại áo khoác xuất khẩu. Nếu tổ thứ nhất may trong $7$ ngày và tổ thứ hai may "
            r"trong $5$ ngày thì cả hai tổ may được $1\,540$ chiếc áo. Biết rằng mỗi ngày tổ thứ hai may được nhiều hơn tổ "
            r"thứ nhất $20$ chiếc áo. Hỏi trong một ngày mỗi tổ may được bao nhiêu chiếc áo? (Năng suất may áo của mỗi tổ "
            r"trong các ngày là như nhau.)",
         nguon=r"SGK Toán 9 tập một (Chân trời sáng tạo), Bài 3, Bài tập 5",
         dap=r"Gọi $x$, $y$ (chiếc áo) là số áo tổ thứ nhất, tổ thứ hai may trong một ngày ($x,y\in\mathbb N^*$): "
             r"$7x+5y=1\,540$, $y-x=20$ ⇒ $x=120$, $y=140$."),
    dict(tm=13, dang="TH7", ma="ctst-cc-tl14",
         de=r"Trong một xí nghiệp, hai tổ công nhân A và B lắp ráp cùng một loại bộ linh kiện điện tử. Nếu tổ A lắp ráp "
            r"trong $5$ ngày, tổ B lắp ráp trong $4$ ngày thì xong $1\,900$ bộ linh kiện. Biết rằng mỗi ngày tổ A lắp ráp "
            r"được nhiều hơn tổ B $20$ bộ linh kiện. Hỏi trong một ngày mỗi tổ ráp được bao nhiêu bộ linh kiện điện tử? "
            r"(Năng suất lắp ráp của mỗi tổ trong các ngày là như nhau.)",
         nguon=r"SGK Toán 9 tập một (Chân trời sáng tạo), Bài tập cuối chương 1, Bài 14",
         dap=r"Gọi $x$, $y$ (bộ) là số bộ linh kiện tổ A, tổ B lắp ráp trong một ngày ($x,y\in\mathbb N^*$): "
             r"$5x+4y=1\,900$, $x-y=20$ ⇒ $x=220$, $y=200$."),
    dict(tm=14, dang="TH8", ma="de-thi-thu-ha-noi-cau-giay-2025-III2",
         de=r"Theo kế hoạch hai tổ sản xuất được giao làm $600$ sản phẩm. Nhờ tăng năng suất lao động tổ $1$ làm vượt "
            r"mức $10\%$ và tổ hai làm vượt mức $20\%$ so với kế hoạch của mỗi tổ, nên cả hai tổ làm được $685$ sản phẩm. "
            r"Tính số sản phẩm mỗi tổ làm theo kế hoạch.",
         nguon=r"thi thử vào lớp 10 lần 1 THCS Cầu Giấy, 2025--2026",
         dap=r"Gọi $x$, $y$ (sản phẩm) là số sản phẩm tổ $1$, tổ $2$ làm theo kế hoạch ($x,y\in\mathbb N^*$, $x,y<600$): "
             r"$x+y=600$, $110\%x+120\%y=685$ (hay $1{,}1x+1{,}2y=685$) ⇒ $x=350$, $y=250$."),
    dict(tm=15, dang="TH9", ma="ck1-ngo-gia-tu-2025-III",
         de=r"Hai xí nghiệp theo kế hoạch phải làm tổng cộng $350$ dụng cụ. Nhờ sắp xếp hợp lí dây chuyền sản xuất nên xí "
            r"nghiệp I đã vượt mức $20\%$ kế hoạch, xí nghiệp II đã vượt mức $10\%$ kế hoạch, do đó cả hai xí nghiệp đã "
            r"làm thêm được $50$ dụng cụ. Tìm số dụng cụ mỗi xí nghiệp phải làm theo kế hoạch.",
         nguon=r"HK1 THCS Ngô Gia Tự, 2025--2026",
         dap=r"Gọi $x$, $y$ (dụng cụ) là số dụng cụ xí nghiệp I, II phải làm theo kế hoạch ($x,y\in\mathbb N^*$, "
             r"$x,y<350$): $x+y=350$, $20\%x+10\%y=50$ (hay $0{,}2x+0{,}1y=50$) ⇒ $x=150$, $y=200$."),
]

VD_LOP = [
    # Thầy 10/12 (lượt 3): bài vòi nước Hoàng Hoa Thám TH → VD, vẫn đứng ngay sau Ví dụ 2.
    dict(tm=16, dang="VD1", ma="gk1-hoang-hoa-tham-2025-II2",
         de=r"Hai vòi nước cùng chảy vào một bể không có nước thì sau $3$ giờ đầy bể. Nếu mở vòi $1$ chảy một mình trong "
            r"$20$ phút rồi khóa lại, mở tiếp vòi $2$ chảy trong $30$ phút thì cả hai vòi chảy được $\dfrac18$ bể. Tính "
            r"thời gian mỗi vòi chảy một mình đầy bể.",
         nguon=r"GK1 THCS Hoàng Hoa Thám, 2025--2026",
         dap=r"Gọi $x$, $y$ (giờ) là thời gian vòi $1$, vòi $2$ chảy một mình đầy bể ($x>3$, $y>3$). Đổi $20$ phút "
             r"$=\dfrac13$ giờ, $30$ phút $=\dfrac12$ giờ. Hệ $\dfrac1x+\dfrac1y=\dfrac13$, "
             r"$\dfrac13\cdot\dfrac1x+\dfrac12\cdot\dfrac1y=\dfrac18$. Đặt $u=\dfrac1x$, $v=\dfrac1y$: $u=\dfrac14$, "
             r"$v=\dfrac1{12}$ ⇒ $x=4$, $y=12$. Vòi $1$: $4$ giờ; vòi $2$: $12$ giờ."),
    dict(tm=17, dang="VD2", ma="ck1-duc-giang-2025-III1",
         de=r"Hai đội xe chở cát để san lấp một khu đất. Nếu hai đội cùng làm thì trong $18$ ngày là xong. Nếu đội I làm "
            r"trong $6$ ngày, đội II làm trong $8$ ngày thì xong được $40\%$ công việc. Hỏi nếu mỗi đội làm một mình thì "
            r"sau bao lâu xong công việc đó.",
         nguon=r"HK1 THCS Đức Giang, 2025--2026",
         dap=r"Gọi $x$, $y$ (ngày) ($x>18$, $y>18$). Hệ $\dfrac1x+\dfrac1y=\dfrac1{18}$, $\dfrac6x+\dfrac8y=\dfrac25$ "
             r"($40\%=\dfrac25$). $u=\dfrac1{45}$, $v=\dfrac1{30}$ ⇒ đội I $45$ ngày, đội II $30$ ngày."),
    dict(tm=18, dang="VD3", ma="gk1-da-tri-tue-2025-3",
         de=r"Hai vòi nước cùng chảy vào một bể cạn sau $4$ giờ $48$ phút thì đầy bể. Nếu mở vòi thứ I chảy một mình "
            r"trong $9$ giờ sau đó mở thêm vòi thứ II thì hai vòi chảy trong $\dfrac65$ giờ nữa thì đầy bể. Hỏi nếu mỗi "
            r"vòi chảy một mình trong bao nhiêu lâu thì đầy bể.",
         nguon=r"GK1 TH, THCS \& THPT Đa Trí Tuệ, 2025--2026",
         dap=r"$4$ giờ $48$ phút $=\dfrac{24}{5}$ giờ. Gọi $x$, $y$ (giờ) ($x>\dfrac{24}5$, $y>\dfrac{24}5$). Hệ "
             r"$\dfrac1x+\dfrac1y=\dfrac5{24}$, $\dfrac9x+\dfrac65\left(\dfrac1x+\dfrac1y\right)=1$ (tức "
             r"$\dfrac9x+\dfrac65\cdot\dfrac5{24}=1$ ⇒ $\dfrac9x=\dfrac34$). $u=\dfrac1{12}$, $v=\dfrac18$ ⇒ vòi I "
             r"$12$ giờ, vòi II $8$ giờ."),
    dict(tm=19, dang="VD4", ma="gk1-trung-vuong-2026-II1",
         de=r"Hai công nhân cùng làm chung một công việc thì hoàn thành trong $6$ ngày. Nếu người thứ nhất làm công việc "
            r"đó một mình trong $10$ ngày, sau đó người thứ hai đến và hai người cùng làm tiếp trong $2$ ngày nữa thì hoàn "
            r"thành công việc. Hỏi nếu tự làm một mình thì mỗi công nhân hoàn thành công việc trên trong mấy ngày?",
         nguon=r"GK1 THCS Trưng Vương, 2026--2027",
         dap=r"Gọi $x$, $y$ (ngày) ($x>6$, $y>6$). Hệ $\dfrac1x+\dfrac1y=\dfrac16$, "
             r"$\dfrac{10}x+2\left(\dfrac1x+\dfrac1y\right)=1$. $u=\dfrac1{15}$, $v=\dfrac1{10}$ ⇒ người thứ nhất "
             r"$15$ ngày, người thứ hai $10$ ngày."),
]

TH_BTVN = [
    dict(tm=23, dang="TH10", ma="tl-gbtlhpt-32-tr11",
         de=r"Lúc $7$ giờ sáng một chiếc xe con đi từ tỉnh A vào tỉnh B, quãng đường dài $200$ km. Cùng lúc đó một chiếc "
            r"xe tải đi từ tỉnh B ra tỉnh A và hai xe gặp nhau khi đã đi được $2$ giờ. Tính vận tốc mỗi xe biết vận tốc "
            r"xe con lớn hơn vận tốc xe tải là $20$ km/h.",
         nguon=TL + r", Dạng 4.2, Bài 2",
         dap=r"Gọi $x$, $y$ (km/h) là vận tốc xe con, xe tải ($x>20$, $y>0$): $2x+2y=200$, $x-y=20$ ⇒ $x=60$, $y=40$."),
    dict(tm=24, dang="TH11", ma="tl-gbtlhpt-42-tr12",
         de=r"Đường sông từ A đến B ngắn hơn đường bộ là $10$ km, ca nô đi từ A đến B mất $2$ giờ $20$ phút, ô tô đi hết "
            r"$2$ giờ. Vận tốc ca nô nhỏ hơn vận tốc ô tô là $17$ km/h. Tính vận tốc của ca nô và ô tô?",
         nguon=TL + r", Dạng 4.3, Bài 8",
         dap=r"$2$ giờ $20$ phút $=\dfrac73$ giờ. Gọi $x$, $y$ (km/h) là vận tốc ca nô, ô tô ($x>0$, $y>17$): "
             r"$y-x=17$, $2y-\dfrac73x=10$ ⇒ $x=72$, $y=89$ (đường sông $168$ km, đường bộ $178$ km)."),
    dict(tm=25, dang="TH12", ma="tl-gbtlhpt-26-tr9",
         de=r"Một ô tô đi từ A và dự định đến B lúc $9$ giờ sáng. Nếu xe chạy với vận tốc là $30$ km/h thì đến B chậm "
            r"$1$ giờ. Nếu chạy với vận tốc $60$ km/h thì tới B sớm $1$ giờ. Tính độ dài quãng đường AB, thời điểm mà "
            r"ô tô xuất phát.",
         nguon=TL + r", Dạng 4, Ví dụ 1",
         dap=r"Gọi $x$ (km) là độ dài AB, $y$ (giờ) là thời gian dự định đi từ A đến B ($x>0$, $y>1$): "
             r"$x=30(y+1)$, $x=60(y-1)$ ⇒ $y=3$, $x=120$. AB dài $120$ km, ô tô xuất phát lúc $9-3=6$ giờ sáng."),
    dict(tm=26, dang="TH13", ma="ctst-cc-tl16",
         de=r"Nhà máy luyện thép hiện có sẵn loại thép chứa $10\%$ carbon và loại thép chứa $20\%$ carbon. Giả sử trong "
            r"quá trình luyện thép các nguyên liệu không bị hao hụt. Tính khối lượng thép mỗi loại cần dùng để luyện được "
            r"$1\,000$ tấn thép chứa $16\%$ carbon từ hai loại thép trên.",
         nguon=r"SGK Toán 9 tập một (Chân trời sáng tạo), Bài tập cuối chương 1, Bài 16",
         dap=r"Gọi $x$, $y$ (tấn) là khối lượng thép loại $10\%$, $20\%$ ($0<x,y<1\,000$): $x+y=1\,000$, "
             r"$10\%x+20\%y=16\%\cdot1\,000=160$ ⇒ $x=400$, $y=600$."),
    dict(tm=27, dang="TH14", ma="gk2-ngoc-lam-2025-T901-III",
         de=r"Bác Hùng đến siêu thị mua một máy hút ẩm và một cái quạt cây với tổng số tiền theo niêm yết giá $9$ triệu "
            r"đồng. Tuy nhiên do siêu thị khuyến mại để tri ân khách hàng nên giá của máy hút ẩm và quạt cây đã lần lượt "
            r"được giảm $20\%$ và $10\%$ so với giá niêm yết. Do đó bác Hùng chỉ phải thanh toán $7{,}4$ triệu đồng khi mua "
            r"hai sản phẩm trên. Hỏi giá niêm yết của máy hút ẩm, quạt cây là bao nhiêu?",
         nguon=r"GK2 THCS Ngọc Lâm, 2025--2026",
         dap=r"Gọi $x$, $y$ (triệu đồng) là giá niêm yết máy hút ẩm, quạt cây ($0<x,y<9$): $x+y=9$, "
             r"$80\%x+90\%y=7{,}4$ ⇒ $x=7$, $y=2$."),
    dict(tm=28, dang="TH15", ma="tl-gbtlhpt-28-tr10",
         de=r"Một xe máy đi từ A lúc $8$ giờ $37$ phút với vận tốc $36$ km/h. Đến $11$ giờ $7$ phút một ô tô cũng đi từ A "
            r"đuổi theo xe máy với vận tốc $54$ km/h. Hỏi ô tô đuổi kịp xe máy lúc mấy giờ?",
         nguon=TL + r", Dạng 4.1, Bài 2",
         dap=r"Xe máy đi trước $2$ giờ $30$ phút $=\dfrac52$ giờ. Gọi $x$ (giờ) là thời gian ô tô đi đến lúc đuổi kịp, "
             r"$y$ (km) là quãng đường từ A đến chỗ gặp ($x>0$, $y>0$): $y=54x$, $y=36\left(x+\dfrac52\right)$ ⇒ "
             r"$x=5$, $y=270$. Ô tô đuổi kịp xe máy lúc $16$ giờ $7$ phút."),
    dict(tm=29, dang="TH16", ma="tl-gbtlhpt-40-tr12",
         de=r"Một ô tô đi từ Hà Nội lúc $8$ giờ sáng và dự kiến đến Hải Phòng lúc $10$ giờ $30$ phút. Nhưng mỗi giờ ô tô "
            r"đi chậm hơn so với dự kiến là $10$ km nên đến $11$ giờ $20$ phút xe mới tới Hải Phòng. Tính quãng đường Hà "
            r"Nội đến Hải Phòng.",
         nguon=TL + r", Dạng 4.3, Bài 6",
         dap=r"Thời gian dự kiến $\dfrac52$ giờ, thực tế $3$ giờ $20$ phút $=\dfrac{10}3$ giờ. Gọi $x$ (km) là quãng "
             r"đường, $y$ (km/h) là vận tốc dự kiến ($x>0$, $y>10$): $x=\dfrac52y$, $x=\dfrac{10}3(y-10)$ ⇒ $y=40$, "
             r"$x=100$. Quãng đường dài $100$ km."),
]

VD_BTVN = [
    dict(tm=30, dang="VD5", ma="ck1-ngoi-sao-2024-3",
         de=r"Hai đội công nhân cùng làm một đoạn đường trong $24$ ngày thì xong. Nếu đội I làm trong $10$ ngày và đội II "
            r"làm trong $15$ ngày thì hai đội làm được $50\%$ đoạn đường. Hỏi nếu làm một mình thì mỗi đội làm xong đoạn "
            r"đường đó trong bao lâu? (Giả sử năng suất của mỗi đội là không đổi).",
         nguon=r"HK1 Liên cấp TH, THCS Ngôi Sao Hà Nội, 2024--2025",
         dap=r"$x$, $y$ (ngày) ($x>24$, $y>24$): $\dfrac1x+\dfrac1y=\dfrac1{24}$, $\dfrac{10}x+\dfrac{15}y=\dfrac12$. "
             r"$u=\dfrac1{40}$, $v=\dfrac1{60}$ ⇒ đội I $40$ ngày, đội II $60$ ngày."),
    dict(tm=31, dang="VD6", ma="gk1-giang-vo-2024-II1",
         de=r"Hai công nhân cùng làm chung một công việc trong $4$ ngày thì xong. Nếu người thứ nhất làm một mình trong "
            r"$9$ ngày và người thứ hai đến cùng làm tiếp trong $1$ ngày nữa thì xong công việc. Tính thời gian mỗi công "
            r"nhân khi làm một mình thì bao lâu xong công việc.",
         nguon=r"GK1 THCS Giảng Võ, 2024--2025",
         dap=r"$x$, $y$ (ngày) ($x>4$, $y>4$): $\dfrac1x+\dfrac1y=\dfrac14$, $\dfrac9x+\left(\dfrac1x+\dfrac1y\right)=1$. "
             r"$u=\dfrac1{12}$, $v=\dfrac16$ ⇒ người thứ nhất $12$ ngày, người thứ hai $6$ ngày."),
    dict(tm=32, dang="VD7", ma="ck1-ai-mo-2025-III1",
         de=r"Hai người thợ quét sơn một ngôi nhà. Nếu họ cùng làm thì trong $6$ ngày xong việc. Nếu người thợ thứ nhất "
            r"làm một mình trong $5$ ngày rồi nghỉ, người thứ hai làm tiếp $4$ ngày thì cả hai làm được $\dfrac79$ công "
            r"việc. Hỏi nếu làm riêng thì mỗi người thợ phải làm trong bao nhiêu ngày để xong việc.",
         nguon=r"HK1 THCS Ái Mộ, 2025--2026",
         dap=r"$x$, $y$ (ngày) ($x>6$, $y>6$): $\dfrac1x+\dfrac1y=\dfrac16$, $\dfrac5x+\dfrac4y=\dfrac79$. "
             r"$u=\dfrac19$, $v=\dfrac1{18}$ ⇒ người thứ nhất $9$ ngày, người thứ hai $18$ ngày."),
    dict(tm=33, dang="VD8", ma="ck1-ngo-si-lien-2024-6a",
         de=r"Hai người thợ cùng làm một công việc trong $12$ giờ thì xong. Nếu người thứ nhất làm trong $5$ giờ và người "
            r"thứ hai làm trong $2$ giờ thì chỉ hoàn thành được $25\%$ công việc. Hỏi nếu làm riêng thì mỗi người hoàn "
            r"thành công việc trong bao lâu?",
         nguon=r"HK1 THCS Ngô Sĩ Liên, 2024--2025",
         dap=r"$x$, $y$ (giờ) ($x>12$, $y>12$): $\dfrac1x+\dfrac1y=\dfrac1{12}$, $\dfrac5x+\dfrac2y=\dfrac14$. "
             r"$u=\dfrac1{36}$, $v=\dfrac1{18}$ ⇒ người thứ nhất $36$ giờ, người thứ hai $18$ giờ."),
]

THEORY_BUOC = (
    r"\textit{Bước 1.} Lập hệ phương trình:"
    r"[[br]]-- Chọn ẩn số (thường chọn hai ẩn số) và đặt điều kiện thích hợp cho các ẩn số;"
    r"[[br]]-- Biểu diễn các đại lượng chưa biết theo ẩn và các đại lượng đã biết;"
    r"[[br]]-- Lập hệ phương trình biểu thị mối quan hệ giữa các đại lượng."
    r"[[br]]\textit{Bước 2.} Giải hệ phương trình."
    r"[[br]]\textit{Bước 3.} Trả lời: Kiểm tra xem trong các nghiệm tìm được của hệ phương trình, nghiệm nào thoả mãn, "
    r"nghiệm nào không thoả mãn điều kiện của ẩn, rồi kết luận. \textit{(SGK Toán 9 tập một, tr.~21)}")


# ─────────────── GHÉP PHIẾU ───────────────
def gem(id_):
    p = XONG / f"{id_}.json"
    if not p.exists():
        return None
    g = json.loads(p.read_text(encoding="utf-8"))
    return g.get("ket_qua") or g


def the_nb(de):
    return de if "[NB]" in de else "[NB] " + de


def nhip(s):
    """Claude soát: trinh_bay_gate coi "suy ra" giữa dòng là nối lời ⇒ đổi sang $\\Rightarrow$ (nhịp Thầy 24/09);
    đề nguyên văn có "làm tiếp" vấp regex mượn hình của dan_dat_gate ⇒ dấu cách không ngắt (in y hệt)."""
    s = re.sub(r",?\s*suy ra\s+", r" $\\Rightarrow$ ", s)
    s = re.sub(r"(^|\]\]|\})Suy ra\s+", r"\1Từ đó ", s)
    return s


def lam_tiep(s):
    # 10/12: đã sửa regex dan_dat_gate (chỉ bắt "làm tiếp Bài/ý/bài trên") ⇒ không cần dấu cách không ngắt nữa
    return s


def thut(s):
    """Lời giải bài tập: dòng sau thụt vào như các phiếu trước."""
    return nhip(s.strip()).replace("[[br]]", H)


def bai(muc, x, tier, sua):
    s = sua.get(x["key"], {})
    de = the_nb(x["de"]) if muc == "NB" else f"[{muc}] " + x["de"]
    b = {"type": "problem", "label": "", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
         "dang_id": x["dang"], "statement": lam_tiep(f"{de} [[nguon:{x['nguon']}]]"),
         "solution": thut(s.get("solution", "")), "hints": []}
    if x.get("options"):  # trắc nghiệm nguyên văn SGK: phương án, đáp án lấy từ dữ liệu
        b["options"], b["answer"] = x["options"], x["answer"]
    elif s.get("options"):  # chỉ câu trắc nghiệm giữ `answer` (chữ cái); câu trả lời ngắn để lời giải nói đủ
        b["options"] = s["options"]
        b["answer"] = s["answer"]
    return b


def main():
    for i, x in enumerate(NB_LOP + NB_BTVN + TH_LOP + VD_LOP + TH_BTVN + VD_BTVN):
        x["key"] = f"TM{x['tm']}"  # tm="moi…": NB thay lượt 3, lời giải ở việc p3c1-nb2
    sua = {}
    for id_ in ("p3c1-nb", "p3c1-lop", "p3c1-btvn", "p3c1-nb2", "p3c1-nb3", "p3c1-nb4"):
        g = gem(id_)
        if g:
            sua.update({x["label"]: x for x in g["sua"]})
    kh = gem("p3c1-khung") or {}
    if kh.get("opener_text"):  # Claude soát: bỏ đáp số in trên phiếu HS, bỏ lời nói "Hôm nay chúng ta"
        t = re.sub(r" \(đáp số:[^()]*(?:\([^()]*\)[^()]*)*\)", "", kh["opener_text"]).replace("?.", "?")
        kh["opener_text"] = re.sub(r"\[\[br\]\]Hôm nay chúng ta giải[^.]*\.",
                                   r"[[br]]Bài toán hai người (hai vòi) cùng làm một công việc cũng giải được bằng "
                                   r"cách lập hệ phương trình.", t)

    nb_lop = [bai("NB", x, "onclass", sua) for x in NB_LOP]
    th_lop = [bai("TH", x, "onclass", sua) for x in TH_LOP]
    # print_gate 10/12 lượt 3 (NB ngắn lại): về thứ tự khung — Ví dụ 1 + 5 bài chuyển động, rồi 4 bài năng suất
    # (HS tự làm như Phiếu 2), rồi Ví dụ 2 + bài làm chung; phiếu HS 7 trang, không trang trắng đáy.
    ns, cd = th_lop[5:9], th_lop[0:5]
    th_lop = cd + ns
    vd_lop = [bai("VD", x, "onclass", sua) for x in VD_LOP]
    voi = vd_lop[:1]  # Thầy 10/12 lượt 3: bài vòi nước Hoàng Hoa Thám TH → VD, đứng ngay sau Ví dụ 2
    nha = ([bai("NB", x, "btvn", sua) for x in NB_BTVN] + [bai("TH", x, "btvn", sua) for x in TH_BTVN]
           + [bai("VD", x, "btvn", sua) for x in VD_BTVN])
    for so, b in enumerate(nb_lop + th_lop + vd_lop + nha, 1):
        b["label"] = f"Bài {so}."

    def so(b):
        return int(b["label"][4:-1])

    def doan(ds):
        return f"Bài {so(ds[0])}--{so(ds[-1])}" if len(ds) > 1 else f"Bài {so(ds[0])}"

    def vidu(n, v, key):
        s = sua.get(key, {})
        return {"type": "noted", "variant": "example",
                "text": lam_tiep(rf"\textbf{{Ví dụ {n}.}} {v['de']} [[nguon:{v['nguon']}]]") + nhip(s.get("solution", ""))}

    dich = {"type": "para", "text": (
        rf"\textbf{{Đích của buổi học:}} {doan(vd_lop)} — bài toán làm chung, làm riêng: ẩn là thời gian, mỗi "
        r"giờ (ngày) làm được $\dfrac1x$ công việc, giải hệ bằng cách đặt ẩn phụ."
        # print_gate 10/12 lượt 3 (don_trang ≤ 5,2 cm): bỏ câu liệt kê nhóm bài để Tổng kết lên trang 7
        )}
    heading = lambda t: {"type": "para", "variant": "heading", "text": t}  # noqa: E731

    review_blocks = []
    if kh.get("opener_text"):
        review_blocks.append({"type": "opener", "title": kh.get("opener_title", "KIỂM TRA BÀI CŨ (3--5 phút)"),
                              "text": kh["opener_text"]})
    if kh.get("note_text"):
        review_blocks.append({"type": "noted", "variant": "note", "text": kh["note_text"]})
    concept_blocks = [{"type": "noted", "variant": "theory",
                       "title": "Các bước giải bài toán bằng cách lập hệ phương trình", "text": THEORY_BUOC}]
    for t in kh.get("theory", []):
        concept_blocks.append({"type": "noted", "variant": "theory", "title": t["title"], "text": t["text"]})
    if kh.get("tip_text"):
        concept_blocks.append({"type": "noted", "variant": "tip", "text": kh["tip_text"]})
    mm = kh.get("mindmap")
    refl_blocks = []
    if mm:
        refl_blocks.append({"type": "mindmap", "caption": mm["caption"], "root": mm["root"],
                            "branches": mm["branches"]})
    refl_blocks.append({"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."})

    stages = [
        {"kind": "review", "number": 1, "title": "Khám phá", "blocks": review_blocks,
         "solution": (r"1) $u=\dfrac16$, $v=\dfrac1{12}$.[[br]]2) Trong $1$ giờ làm được $\dfrac16$ công việc, "
                      r"trong $4$ giờ làm được $\dfrac46=\dfrac23$ công việc."),
         "teacher_note": ("Kiểm tra bài cũ 3--5 phút: nhắc lại phần công việc làm được trong một giờ, vận tốc xuôi "
                          "dòng, ngược dòng và cách giải hệ bằng phương pháp cộng đại số.")},
        {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "blocks": concept_blocks,
         "teacher_note": ("5 phút — đọc ba bước SGK; nhấn: ẩn là thời gian thì mỗi giờ làm được $\\dfrac1x$ công "
                          "việc, cộng phần công việc chứ không cộng thời gian; hệ có $\\dfrac1x$, $\\dfrac1y$ thì "
                          "đặt $u=\\dfrac1x$, $v=\\dfrac1y$ như Bài 3 Ví dụ 2 SGK.")},
        {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết",
         "blocks": [dich, heading("Nhận biết"), *nb_lop],
         "teacher_note": (f"Khoảng 17 phút — {doan(nb_lop)} là câu nhận biết: HS trả lời nhanh, chữa nhanh. "
                          f"{doan(nb_lop[:5])} ôn cộng, trừ phân số, phần bể (công việc) làm được trong $1$ giờ và đổi phút ra giờ, dùng ở "
                          f"{doan(vd_lop)}; {doan(nb_lop[5:])} ôn quãng đường, tốc độ, thời gian, xuôi dòng, "
                          f"ngược dòng, dùng ở {doan(cd)}.")},
        {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu và vận dụng",
         # Thầy 10/12: bài vòi nước (lượt 3 đổi sang VD, cần ẩn phụ) đứng NGAY SAU Ví dụ 2 (ví dụ ẩn phụ), là bài đầu HS làm sau ví dụ.
         "blocks": [heading("Thông hiểu"), vidu(1, VIDU1, "Ví dụ 1"), *cd, *ns,
                    heading("Làm chung, làm riêng — đặt ẩn phụ"), vidu(2, VIDU2, "Ví dụ 2"), *vd_lop],
         "teacher_note": ("Khoảng 100 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, "
                          f"không gợi ý: Ví dụ 1 cho {doan(cd)} (chuyển động); {doan(ns)} năng suất, vượt mức phần trăm "
                          f"(HS tự làm như Phiếu 2); Ví dụ 2 (đặt ẩn phụ) cho {doan(vd_lop)} (làm chung, làm riêng mức vận dụng; "
                          f"{doan(voi)} áp dụng ngay cách đặt ẩn phụ của ví dụ). HS tự chọn ẩn, đặt điều kiện, tự đặt ẩn phụ và đối chiếu điều kiện. "
                          f"{doan(vd_lop[-1:])} làm cá nhân rồi gọi lên bảng.")},
        {"kind": "reflection", "number": 5, "title": "Tổng kết", "blocks": refl_blocks + nha,
         "teacher_note": (f"Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà {doan(nha)} in thành phiếu riêng. "
                          "Buổi sau chữa các bài vận dụng trước.")},
    ]
    out = {"slug": SLUG,
           "title": "Bài 3. Giải bài toán bằng cách lập hệ phương trình (làm chung, làm riêng)",
           "eyebrow": "ĐẠI SỐ — CHƯƠNG I · PHIẾU 3", "grade_label": "Lớp 9 • Ôn vào 10", "class_tier": "C",
           "chuong": "chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an",
           "btvn_phieu_rieng": True, "luat_30_11": True, "don_trang": True, "stages": stages}

    probs = [b for s in stages for b in s["blocks"] if b.get("type") == "problem"]
    for b in probs:
        print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} L{b["level"]} {"OK " if b["solution"] else "-- "}'
              f'{b["statement"][:80]}')
    thieu = [b["label"] for b in probs if not b["solution"]]
    print("Thiếu lời giải:", thieu or "không")
    assert not any(len(set(re.findall(r"\[(NB|TH|VD)\]", b["statement"]))) > 1 for b in probs), "bài lẫn mức"
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(REPO))


if __name__ == "__main__":
    main()
