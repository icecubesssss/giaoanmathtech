#!/usr/bin/env python3
"""Dựng phiếu 2 chương I Đại số 9C (Bài 3 — giải bài toán bằng cách lập hệ phương trình, quan hệ bậc nhất
trực tiếp, dạng C1-06) theo luật 30/11 (10/12/2026).

Khung: thuyết minh chương I đã duyệt (phiếu "2", 44 dòng) = PHIEU[1] của scripts/khung_ch1_9c_luat_30_11.py.
Đề NGUYÊN VĂN: ngân hàng inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json (theo mã) và SGK CD/CTST
lớp 6–8 (câu NB ngoài ngân hàng, chép từ ảnh trang, ghi ở NGOAI dưới đây). Không dùng seed cũ (thùng rác).
Chữ (LaTeX hoá đề, phương án NB, lời giải, ví dụ điền khuyết, lý thuyết) do Gemini viết:
scripts/gemini/viec_1012_p2_ch1_9c.py → storage/gemini/xong/dung-1012-p2-ch1-9c-{nb,th,bt,vd}.json.
Đáp số đúng do Claude tính bằng SymPy (DAP dưới đây, kiểm lại ở hàm kiem()).

    .venv/bin/python scripts/dung_phieu_2_ch1_9c.py          # in tóm tắt + soát
    .venv/bin/python scripts/dung_phieu_2_ch1_9c.py --ghi    # ghi seed
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BANK = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json"
SEED_DIR = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
OUT = SEED_DIR / "phieu-2-giai-bai-toan-bang-cach-lap-he-phuong-trinh.json"
XONG = REPO / "storage/gemini/xong"
ROWS = {r["ma"]: r for r in json.loads(BANK.read_text(encoding="utf-8"))["rows"]}

# ───────────── Câu NB ngoài ngân hàng: NGUYÊN VĂN từ ảnh trang SGK (Claude soi 10/12) ─────────────
NGOAI = {
    "ctst6-2-46": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~46, Thực hành 2, Vận dụng 2",
                   "Thực hành 2. Tìm số x khi biết 12% của x là 500.\n"
                   "Vận dụng 2. a) Một cái ti vi giá 9 500 000 đồng. Tìm giá mới của nó sau khi giảm giá 15%.\n"
                   "b) Giá của một chiếc điện thoại sau khi đã giảm giá 25% là 800 000 đồng. Hỏi giá gốc trước khi "
                   "giảm là bao nhiêu?"),
    # 10/12 Thầy bắt lỗi mức: bỏ ý b (tiền tháng Tết — nhiều bước), chỉ giữ ý a.
    "ctst8-2-37": ("SGK Toán 8 tập hai (Chân trời sáng tạo), tr.~37, Thực hành 1a",
                   "Tiền lương cơ bản của anh Minh mỗi tháng là x (triệu đồng). Tiền phụ cấp mỗi tháng là 3 500 000 "
                   "đồng.\na) Viết biểu thức biểu thị tiền lương mỗi tháng của anh Minh. Biết tiền lương mỗi tháng bằng "
                   "tổng tiền lương cơ bản và tiền phụ cấp."),
    "ctst6-2-47": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~47, Vận dụng 3a",
                   "Bạn Trúc đạt giải nhất cuộc thi hùng biện tiếng Anh và được thưởng 10 000 000 đồng. Ba Trúc giúp em "
                   "đem gửi số tiền đó vào ngân hàng có kì hạn 12 tháng với lãi suất 6% một năm.\na) Hỏi một năm sau "
                   "Trúc nhận được tổng cộng cả vốn lẫn lãi là bao nhiêu tiền?"),
    "ctst6-1-12": ("SGK Toán 6 tập một (Chân trời sáng tạo), tr.~12, Bài tập 3",
                   "Biểu diễn các số 1 983; 2 756; 2 053 theo mẫu 1 983 = 1 × 1 000 + 9 × 100 + 8 × 10 + 3."),
    "cd7-2-45-1": ("SGK Toán 7 tập hai (Cánh Diều), tr.~45, Bài tập 1",
                   "Một hình chữ nhật có chiều dài là 5 cm, chiều rộng là 6 cm. Biểu thức nào sau đây dùng để biểu thị "
                   "chu vi hình chữ nhật đó?\na) 2 . 5 + 6 (cm); b) 2 . (5 + 6) (cm)."),
    # 10/12 Thầy bắt lỗi mức: bỏ câu hỏi thứ hai (vận tốc để chạy 5 phút — phụ thuộc câu đầu, hai bước).
    "ctst6-2-20": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~20, Bài tập 2 (câu hỏi thứ nhất)",
                   "Một ô tô chạy hết 8 phút trên một đoạn đường với vận tốc trung bình 40 km/h. Hãy tính độ dài đoạn "
                   "đường đó."),
    "ctst6-2-12-4": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~12, Bài tập 4a, 4b",
                     "Dùng phân số có mẫu số dương nhỏ nhất để biểu thị xem số phút sau đây chiếm bao nhiêu phần của "
                     "một giờ.\na) 15 phút; b) 20 phút."),
    "cd7-2-45-4": ("SGK Toán 7 tập hai (Cánh Diều), tr.~45, Bài tập 4a",
                   "Nho là một đặc sản của Ninh Thuận. Năm 2021, giá mua nho đỏ Red Cardinal là 45 000 đồng/kg, nho "
                   "xanh NH01-48 là 70 000 đồng/kg, nho ba màu NH01-152 là 140 000 đồng/kg.\na) Viết biểu thức tính số "
                   "tiền khi mua x (kg) nho đỏ Red Cardinal, y (kg) nho xanh NH01-48 và t (kg) nho ba màu NH01-152."),
    "ctst6-2-47-4": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~47, Vận dụng 4",
                     "Nước ở Biển Chết (Dead Sea) tại Israel rất mặn. Trong 500 g nước biển tại đây có chứa 175 g muối "
                     "(theo https://vi.wikipedia.org/wiki/). Do độ mặn của Biển Chết rất cao nên người tắm có thể nổi "
                     "dễ dàng, thậm chí du khách có thể nằm đọc báo trên mặt nước. Em hãy tính tỉ số phần trăm của muối "
                     "trong nước biển ở Biển Chết."),
    "cd6-2-69": ("SGK Toán 6 tập hai (Cánh Diều), tr.~69, Bài tập 1d, 2d",
                 "1. Tính: d) 40% của 20/9.\n2. Tìm một số, biết: d) 30% của nó bằng 90."),
    # 10/12 Thầy bắt lỗi mức: bỏ ý tổng diện tích ba hình (nhiều bước, lạc chương).
    "cd7-2-47": ("SGK Toán 7 tập hai (Cánh Diều), tr.~47, Hoạt động 2a (ý thứ nhất)",
                 "a) Viết biểu thức biểu thị:\n– Quãng đường ô tô đi được trong thời gian x (h), nếu vận tốc là 60 km/h."),
    # 10/12 NB thay thế (Claude chép từ ảnh trang, không trùng câu nào trong chương):
    "ctst6-2-50-4": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~50, Bài tập cuối chương 6, Câu hỏi trắc nghiệm 4",
                     "Giá trị 25% của 80 là:\n(A) 250. (B) 25. (C) 200. (D) 20."),
    "ctst6-2-50-6": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~50, Bài tập cuối chương 6, Bài tập tự luận 6b",
                     "Một công ty đã đặt ra mục tiêu doanh thu cho năm 2020 là 150 tỉ đồng. Tuy nhiên, đến cuối năm 2020 "
                     "thì tổng mức doanh thu của công ty đạt được là 159 tỉ đồng.\nb) Công ty đã hoàn thành vượt mức đề "
                     "ra là bao nhiêu phần trăm?"),
    "cd7-2-70": ("SGK Toán 7 tập hai (Cánh Diều), tr.~70, Bài tập 10a",
                 "Nhân dịp lễ Giáng sinh, một cửa hàng bán quần áo trẻ em thông báo khi mua mỗi bộ quần áo sẽ được giảm "
                 "giá 30% so với giá niêm yết. Giả sử giá niêm yết một bộ quần áo là x (đồng). Viết biểu thức tính số "
                 "tiền phải trả khi mua loại quần áo đó với số lượng:\na) 1 bộ;"),
    "ctst6-2-12-5": ("SGK Toán 6 tập hai (Chân trời sáng tạo), tr.~12, Bài tập 5a, 5b",
                     "Dùng phân số để viết mỗi khối lượng sau theo tạ, theo tấn.\na) 20 kg; b) 55 kg."),
    "cd8-1-27": ("SGK Toán 8 tập một (Cánh Diều), tr.~27, Bài tập 5a",
                 "Bác Hoa gửi tiết kiệm a đồng kì hạn 12 tháng ở một ngân hàng với lãi suất x%/năm.\na) Viết công thức "
                 "tính số tiền bác Hoa có được sau 12 tháng dưới dạng tích, biết bác Hoa không rút tiền ra khỏi ngân "
                 "hàng trong 12 tháng đó."),
    "cd8-1-59": ("SGK Toán 8 tập một (Cánh Diều), tr.~59, Bài tập 5 (bỏ câu hỏi hàm số ở ý a)",
                 "Bác Ninh gửi tiết kiệm 10 triệu đồng ở ngân hàng với kì hạn 12 tháng và không rút tiền trước kì hạn. "
                 "Lãi suất ngân hàng quy định cho kì hạn 12 tháng là r%/năm.\na) Viết công thức biểu thị số tiền lãi y "
                 "(đồng) theo lãi suất r%/năm mà bác Ninh nhận được khi hết kì hạn 12 tháng.\nb) Tính số tiền lãi mà "
                 "bác Ninh nhận được khi hết kì hạn 12 tháng, biết r = 5,6."),
}

# ───────────── Danh sách bài: (số bài, mức, tier, dang_id, mã nguồn, hình thức, số thẻ, đáp số đúng) ─────────────
#   hình thức: "tn" trắc nghiệm (options) · "tl" trả lời ngắn / tự trình bày · "tn_goc" trắc nghiệm có sẵn trong đề
#   dang_id = mức + thứ tự dòng cùng mức trong TM phiếu 2 (spec_gate._spec_dang_ids)
BAI = [
    # Nhận biết (trên lớp)
    (1, "NB", "onclass", "NB1", "cd-b3-vd8", "tn", 1, r"$(x;y)=(-13;-5)$"),
    (2, "NB", "onclass", "NB2", "cd-b3-lt6", "tn", 1, r"$(x;y)=\left(-\dfrac79;-\dfrac53\right)$"),
    (3, "NB", "onclass", "NB3", "ctst-3-th3", "tl", 2, r"a) $(x;y)=\left(\dfrac1{13};-\dfrac{50}{13}\right)$; b) $(x;y)=(1;3)$"),
    (4, "NB", "onclass", "NB4", "ngoai:ctst6-2-46", "tl", 3,
     r"Thực hành 2: $x=500:12\%=\dfrac{12\,500}{3}\approx 4\,166{,}67$. Vận dụng 2a: $9\,500\,000\cdot(100\%-15\%)=8\,075\,000$ đồng. "
     r"Vận dụng 2b: $800\,000:(100\%-25\%)=\dfrac{3\,200\,000}{3}\approx 1\,066\,667$ đồng (SGK cho số lẻ, làm tròn đến đồng)."),
    (5, "NB", "onclass", "NB5", "ngoai:ctst8-2-37", "tl", 1,
     r"Đổi $3\,500\,000$ đồng $=3{,}5$ triệu đồng; tiền lương mỗi tháng $x+3{,}5$ (triệu đồng)."),
    (6, "NB", "onclass", "NB6", "ngoai:ctst6-2-47", "tn", 1, r"$10\,000\,000\cdot(100\%+6\%)=10\,600\,000$ đồng"),
    (7, "NB", "onclass", "NB7", "ngoai:ctst6-1-12", "tl", 1,
     r"$2\,756=2\times1\,000+7\times100+5\times10+6$; $2\,053=2\times1\,000+0\times100+5\times10+3$"),
    (8, "NB", "onclass", "NB8", "ngoai:cd7-2-45-1", "tn", 1, r"b) $2\cdot(5+6)$ (cm)"),
    (9, "NB", "onclass", "NB9", "ngoai:ctst6-2-20", "tl", 1,
     r"$8$ phút $=\dfrac{2}{15}$ giờ, độ dài đoạn đường $40\cdot\dfrac2{15}=\dfrac{16}{3}$ km"),
    (10, "NB", "onclass", "NB10", "ngoai:ctst6-2-12-4", "tl", 2, r"a) $\dfrac14$ giờ; b) $\dfrac13$ giờ"),
    (11, "NB", "onclass", "NB11", "ngoai:cd7-2-45-4", "tl", 1, r"$45\,000x+70\,000y+140\,000t$ (đồng)"),
    (12, "NB", "onclass", "NB12", "ngoai:ctst6-2-47-4", "tn", 1, r"$\dfrac{175}{500}\cdot100\%=35\%$"),
    # 10/12 NB thay ý sai mức (số nội bộ 44–46, nhãn in đánh lại): % của một số; vượt mức bao nhiêu %
    (44, "NB", "onclass", "NB13", "ngoai:ctst6-2-50-4", "tn_goc", 1, r"(D) $80\cdot 25\%=20$"),
    (45, "NB", "onclass", "NB14", "ngoai:ctst6-2-50-6", "tl", 1,
     r"vượt mức $159-150=9$ tỉ đồng, $\dfrac{9}{150}\cdot100\%=6\%$"),
    # Thông hiểu (trên lớp)
    (13, "TH", "onclass", "TH1", "gk1-thanh-cong-2024-II1", "tl", 1, "số $28$ (chữ số hàng chục $2$, hàng đơn vị $8$)"),
    (14, "TH", "onclass", "TH2", "gk1-lang-thuong-2024-III", "tl", 1, "bút chì $2\\,500$ đồng, bút bi $3\\,000$ đồng"),
    (15, "TH", "onclass", "TH3", "v10-so-hn-2026-III2", "tl", 1, "$15$ bông hoa hồng, $10$ bông hoa cúc"),
    (16, "TH", "onclass", "TH4", "gk2-kieu-ky-2025-III2", "tl", 1, "$6$ xe loại $45$ chỗ, $9$ xe loại $30$ chỗ"),
    (17, "TH", "onclass", "TH5", "gk2-nghia-tan-2025-III", "tl", 1, "bơi $25$ phút, chạy bộ $35$ phút"),
    (18, "TH", "onclass", "TH6", "v10-so-hn-minh-hoa-III1", "tl", 1, "khoản thứ nhất $250$ triệu đồng, khoản thứ hai $150$ triệu đồng"),
    # 10/12 Thầy duyệt: thay gk1-chu-van-an-2026-3.1 (đáp số 300/500 trùng Ví dụ 2 và bài vốn + lãi) bằng câu cùng dạng vượt mức.
    (19, "TH", "onclass", "TH7", "de-thi-thu-ha-noi-dong-da-tam-khuong-2025-III1", "tl", 1,
     "theo kế hoạch tổ I $1\\,400$ chiếc, tổ II $1\\,100$ chiếc khẩu trang mỗi ngày"),
    (20, "TH", "onclass", "TH8", "tl-cd1-10-tr8", "tn_goc", 1,
     r"A. $\begin{cases}1{,}5x+1{,}5y=180\\y-x=10\end{cases}$ (vận tốc hai xe $55$ km/h và $65$ km/h)"),
    (21, "TH", "onclass", "TH9", "gk1-lomonoxop-2026-IV1", "tl", 1, "chiều dài $80$ m, chiều rộng $70$ m"),
    # Vận dụng (trên lớp)
    # 10/12 Thầy chốt: % lấy một lần trên ẩn (giảm giá một lần) = TH; hai lớp (vốn + lãi) = VD.
    (22, "TH", "onclass", "TH10", "v10-so-hn-2025-III2", "tl", 1, "ba lô $365$ nghìn đồng, máy tính cầm tay $520$ nghìn đồng"),
    (23, "VD", "onclass", "VD1", "ck1-dong-da-2025-III", "tl", 1, "khoản thứ nhất $300$ triệu đồng, khoản thứ hai $500$ triệu đồng"),
    (24, "VD", "onclass", "VD2", "ck1-ha-dong-2025-3", "tl", 1, "$250$ vé loại I, $325$ vé loại II"),
    # BTVN — Nhận biết
    (25, "NB", "btvn", "NB15", "ngoai:cd6-2-69", "tl", 2, r"1d) $\dfrac{8}{9}$; 2d) $300$"),
    (26, "NB", "btvn", "NB16", "ngoai:cd7-2-47", "tl", 1, r"$60x$ (km)"),
    (46, "NB", "btvn", "NB17", "ngoai:cd7-2-70", "tl", 1, r"$x-30\%x=0{,}7x$ (đồng)"),
    (27, "NB", "btvn", "NB18", "ngoai:ctst6-2-12-5", "tl", 2,
     r"a) $20$ kg $=\dfrac15$ tạ $=\dfrac1{50}$ tấn; b) $55$ kg $=\dfrac{11}{20}$ tạ $=\dfrac{11}{200}$ tấn"),
    (28, "NB", "btvn", "NB19", "ngoai:cd8-1-27", "tl", 1, r"$a(1+x\%)=a\left(1+\dfrac{x}{100}\right)$ (đồng)"),
    (29, "NB", "btvn", "NB20", "ngoai:cd8-1-59", "tl", 2,
     r"a) $y=10\,000\,000\cdot r\%=100\,000r$ (đồng); b) $r=5{,}6$: $y=560\,000$ đồng"),
    # BTVN — Thông hiểu
    (30, "TH", "btvn", "TH13", "ck1-tan-trieu-2025-3.1", "tl", 1, "số $39$"),
    (31, "TH", "btvn", "TH14", "gk1-giang-vo-2025-II1", "tl", 1, "lớp 9A $45$ học sinh, lớp 9B $48$ học sinh"),
    (32, "TH", "btvn", "TH15", "gk1-ngoc-lam-2025-T902-3.2", "tl", 1, "$4$ kg xoài, $2$ kg cam"),
    (33, "TH", "btvn", "TH16", "de-thi-thu-ha-noi-dong-da-be-van-dan-2025-de02-III1", "tl", 1,
     "giá vé trẻ em $70$ nghìn đồng (vé người lớn $150$ nghìn đồng)"),
    (34, "TH", "btvn", "TH17", "gk2-kieu-ky-2025-III1", "tl", 1, "khoản thứ nhất $200$ triệu đồng, khoản thứ hai $300$ triệu đồng"),
    (35, "TH", "btvn", "TH18", "gk1-nghia-tan-2025-II2", "tl", 1,
     "ấm siêu tốc $0{,}7$ triệu đồng ($700$ nghìn đồng), áo len $0{,}5$ triệu đồng ($500$ nghìn đồng)"),
    (36, "TH", "btvn", "TH19", "gk2-ngoc-lam-2024-T901-III", "tl", 1, "tổ A $250$ sản phẩm, tổ B $150$ sản phẩm mỗi ngày"),
    (37, "TH", "btvn", "TH20", "tl-cd1-13-tr9", "tn_goc", 1, "A. $28$ tấn và $112$ tấn"),
    # TM dòng 41 (tl-gbtlhpt-43-tr13, ô tô 4 giờ + tàu 8 giờ = 640 km) cho nghiệm lẻ 140/3 km/h ⇒ thay câu
    # ngân hàng cùng kỹ thuật chuyển động, nghiệm đẹp (Claude 10/12, báo Thầy).
    (38, "TH", "btvn", "TH21", "ck1-chuong-my-2024-2", "tl", 1,
     "xe khách đi được $110$ km, xe tải đi được $90$ km (vận tốc $55$ km/h và $45$ km/h)"),
    (39, "TH", "btvn", "TH22", "ctst-3-bt6", "tl", 1, "năng suất lúa giống mới $7$ tấn/ha (giống cũ $6$ tấn/ha)"),
    # BTVN — Vận dụng (Bài 40 giảm giá một lần: TH từ 10/12, nằm cuối nhóm TH)
    (40, "TH", "btvn", "TH23", "gk1-ai-mo-2025-d2-III2", "tl", 1, "ti vi $24{,}4$ triệu đồng, điều hòa $5{,}6$ triệu đồng"),
    # 10/12 Thầy duyệt: BTVN 79′ < 90′ ⇒ thêm 1 TH khác khuôn (hình chữ nhật đổi kích thước — BTVN chưa có hình học).
    (47, "TH", "btvn", "TH24", "ck1-ngoc-lam-2025-902-III", "tl", 1, "chiều dài $20$ m, chiều rộng $17$ m"),
    (41, "VD", "btvn", "VD4", "ck1-giang-bien-2025-de02-3a", "tl", 1, "$7$ xe cỡ lớn, $5$ xe cỡ nhỏ"),
    # Mở rộng (tier extend, không tính giờ)
    (42, "TH", "extend", "TH12", "ctst-3-th5", "tl", 1, r"$2\text{NO}+\text{O}_2\to 2\text{NO}_2$ (hệ $x=1$, $x+2y=2$)"),
    (43, "VD", "extend", "VD3", "cd-b3-bt7", "tl", 2,
     r"a) $x=2$, $y=3$: $2\text{Fe}+3\text{Cl}_2\to 2\text{FeCl}_3$; b) $x=2$, $y=3$: $2\text{FeCl}_3+\text{Fe}\to 3\text{FeCl}_2$"),
]

VIDU = [  # (tên, đặt trước bài, mã, đáp số)
    ("Ví dụ 1", 13, "ctst-3-vd5", "ngăn thứ nhất $180$ cuốn, ngăn thứ hai $220$ cuốn (hệ $x+y=400$, $y+80=3(x-80)$)"),
    ("Ví dụ 2", 18, "tl-cd1-4-tr7", "khoản thứ nhất $300$ triệu đồng, khoản thứ hai $500$ triệu đồng "
                                    "(hệ $x+y=800$, $0{,}05x+0{,}06y=45$)"),
    ("Ví dụ 3", 22, "cd-b3-bt6", "tủ lạnh $15{,}2$ triệu đồng, máy giặt $10{,}2$ triệu đồng "
                                 "(hệ $x+y=25{,}4$, $0{,}6x+0{,}75y=16{,}77$)"),
    ("Ví dụ 4", 42, "ctst-3-vd6", "$4\\text{P}+5\\text{O}_2\\to 2\\text{P}_2\\text{O}_5$ (hệ $x=2$, $2y=5$ "
                                  "$\\Rightarrow y=\\dfrac52$, nhân hai vế với $2$)"),
]


def nguon_raw(ma: str) -> tuple[str, str]:
    """(nhãn nguồn ngắn, đề thô nguyên văn)."""
    if ma.startswith("ngoai:"):
        return NGOAI[ma[6:]]
    r = ROWS[ma]
    n = re.sub(r"\s*\((tr\.PDF|tr\.in)[^)]*\)", "", r["nguon"]).strip()
    return n, r["de"]


def kiem() -> None:
    """Đáp số then chốt tính lại bằng SymPy (không tin số gõ tay)."""
    from sympy import Rational as R, solve, symbols
    x, y = symbols("x y")
    he = {
        13: ([x + y - 10, (10 * y + x) - (10 * x + y) - 54], {x: 2, y: 8}),
        14: ([3 * x + 2 * y - 13500, 2 * x + 4 * y - 17000], {x: 2500, y: 3000}),
        15: ([x + y - 25, 8 * x + 6 * y - 180], {x: 15, y: 10}),
        16: ([x + y - 15, 45 * x + 30 * y - 540], {x: 6, y: 9}),
        17: ([x + y - 60, R(21, 2) * x + R(33, 2) * y - 840], {x: 25, y: 35}),
        18: ([x + y - 400, R(6, 100) * x + R(8, 100) * y - 27], {x: 250, y: 150}),
        19: ([x + y - 2500, R(112, 100) * x + R(108, 100) * y - 2756], {x: 1400, y: 1100}),
        47: ([x - y - 3, (x + 2) * (y + 3) - x * y - 100], {x: 20, y: 17}),
        20: ([R(3, 2) * (x + y) - 180, y - x - 10], {x: 55, y: 65}),
        21: ([2 * (x + y) - 300, 4 * x - 3 * y - 110], {x: 80, y: 70}),
        22: ([x + y - 885, R(8, 10) * x + R(75, 100) * y - 682], {x: 365, y: 520}),
        23: ([x + y - 800, R(105, 100) * x + R(106, 100) * y - 845], {x: 300, y: 500}),
        24: ([x + y - 575, 100000 * x + 70000 * y - 47750000], {x: 250, y: 325}),
        30: ([x + y - 12, (10 * y + x) - (10 * x + y) - 54], {x: 3, y: 9}),
        31: ([x + y - 93, 3 * x + 2 * y - 231], {x: 45, y: 48}),
        32: ([x + y - 6, 40 * x + 60 * y - 280], {x: 4, y: 2}),
        33: ([3 * x + 2 * y - 590, 2 * x + y - 370], {x: 150, y: 70}),
        34: ([x + y - 500, R(5, 100) * x + R(6, 100) * y - 28], {x: 200, y: 300}),
        35: ([x + y - R(12, 10), R(110, 100) * x + R(108, 100) * y - R(131, 100)], {x: R(7, 10), y: R(1, 2)}),
        36: ([4 * x + 3 * y - 1450, x - y - 100], {x: 250, y: 150}),
        37: ([x + y - 140, R(10, 100) * x + R(35, 100) * y - 42], {x: 28, y: 112}),
        38: ([2 * x + 2 * y - 200, x - y - 10], {x: 55, y: 45}),
        39: ([60 * x + 40 * y - 660, 4 * y - 3 * x - 3], {x: 7, y: 6}),
        40: ([x + y - 30, R(70, 100) * x + R(85, 100) * y - R(2184, 100)], {x: R(122, 5), y: R(28, 5)}),
        41: ([x + y - 12, 45 * x + 30 * y - 465], {x: 7, y: 5}),
        "VD1": ([x + y - 400, y + 80 - 3 * (x - 80)], {x: 180, y: 220}),
        "VD2": ([x + y - 800, R(5, 100) * x + R(6, 100) * y - 45], {x: 300, y: 500}),
        "VD3": ([x + y - R(254, 10), R(6, 10) * x + R(75, 100) * y - R(1677, 100)], {x: R(76, 5), y: R(51, 5)}),
        1: ([x - 3 * y - 2, -2 * x + 5 * y - 1], {x: -13, y: -5}),
        2: ([3 * x - 2 * y - 1, -6 * x + y - 3], {x: R(-7, 9), y: R(-5, 3)}),
        "3a": ([2 * x - y - 4, 3 * x + 5 * y + 19], {x: R(1, 13), y: R(-50, 13)}),
        "3b": ([-3 * x + 5 * y - 12, 2 * x + y - 5], {x: 1, y: 3}),
    }
    for k, (pt, dung) in he.items():
        assert solve(pt, [x, y]) == dung, (k, solve(pt, [x, y]))
    # NB sửa mức 10/12
    t = symbols("t")
    assert R(80) * R(25, 100) == 20                              # Bài 44 (in: Bài 6)
    assert (R(159) - 150) / 150 * 100 == 6                        # Bài 45 vượt mức 6%
    assert 40 * R(8, 60) == R(16, 3)                              # Bài 9 độ dài đoạn đường
    assert (t - R(30, 100) * t).expand() == R(7, 10) * t          # Bài 46 giảm giá 30%
    print(f"kiem: {len(he)} hệ + 4 câu NB khớp SymPy")


# ───────────────────────────── DỰNG SEED từ đầu ra Gemini ─────────────────────────────
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
MPT = "{\\sffamily\\bfseries\\color{brand}Phân tích}"
IND = "[[br]]\\hspace*{1.4em}"
CAC_BUOC = (  # SGK Toán 9 tập một (Chân trời sáng tạo), Bài 3, tr. 19 — nguyên văn
    "\\textit{Bước 1:} Lập hệ phương trình.[[br]]"
    "-- Chọn hai ẩn biểu thị hai đại lượng chưa biết và đặt điều kiện thích hợp cho các ẩn.[[br]]"
    "-- Biểu diễn các đại lượng liên quan theo các ẩn và các đại lượng đã biết.[[br]]"
    "-- Lập hệ hai phương trình bậc nhất hai ẩn biểu thị mối quan hệ giữa các đại lượng.[[br]]"
    "\\textit{Bước 2:} Giải hệ phương trình nhận được.[[br]]"
    "\\textit{Bước 3:} Kiểm tra nghiệm tìm được ở Bước 2 có thoả mãn điều kiện của ẩn hay không, rồi trả lời bài "
    "toán. \\textit{(SGK Toán 9 tập một, Chân trời sáng tạo, tr.~19)}")


def gem(id_: str) -> dict:
    g = json.loads((XONG / f"dung-1012-p2-ch1-9c-{id_}.json").read_text(encoding="utf-8"))
    return {x["label"].strip(): x for x in (g.get("ket_qua") or g)["sua"]}


VA = [("⇔", ""), ("Do đó, ", ""), ("Do đó ", ""), ("Mặt khác, ", ""), ("Như vậy, ", "")]


def va(s: str, de: bool = False) -> str:
    """de=True: đề nguyên văn — chỉ escape, không xoá chữ (đề Chu Văn An có "Do đó")."""
    for a, b in ([] if de else VA):
        s = s.replace(a, b)
    s = re.sub(r"(?<!\\)%", r"\\%", s)
    if not de:
        s = re.sub(r"\. ?\$\\quad\((\d)\)\$", r" $\\quad(\1)$.", s)
    s = re.sub(r"(?<!\\)&", r"\\&", s) if "\\begin{cases}" not in s and "&" in s else s
    return s.strip()


def nguon(ma: str) -> str:
    n = nguon_raw(ma)[0]
    n = re.sub(r"^Đề (KT |kiểm tra |thi )?", "", n)
    n = n.replace("&", "\\&").replace("%", "\\%")
    return f"[[nguon:{n}]]"


# Claude soát đầu ra Gemini 10/12 (đọc từng dòng): vá các chỗ thiếu bước / sai chiều trừ / "suy ra".
SUA = {
    ("Ví dụ 1", "solution"): [
        ("Từ (1) và (2) ta có hệ phương trình: $\\begin{cases}x+y=400\\\\3x-y=[[fill:320]]\\end{cases}$.",
         "Thu gọn (2) ta được $3x-y=[[fill:320]]$ (3).[[br]]Từ (1) và (3) ta có hệ phương trình "
         "$\\begin{cases}x+y=400\\\\3x-y=320\\end{cases}$."),
        ("ta được $4x=720$, suy ra $x=[[fill:180]]$.", "ta được $4x=720$[[br]]$x=[[fill:180]]$.")],
    ("Ví dụ 2", "solution"): [
        ("Từ (1) và (2) ta có hệ phương trình: $\\begin{cases}x+y=800\\\\5x+6y=[[fill:4\\,500]]\\end{cases}$.",
         "Nhân hai vế của (2) với $100$ ta được $5x+6y=[[fill:4\\,500]]$ (3).[[br]]Từ (1) và (3) ta có hệ phương trình "
         "$\\begin{cases}x+y=800\\\\5x+6y=4\\,500\\end{cases}$."),
        ("Nhân hai vế của (1) với $5$ rồi trừ từng vế cho phương trình thứ hai, ta được $y=[[fill:500]]$.",
         "Nhân hai vế của (1) với $5$ ta được $5x+5y=4\\,000$.[[br]]Trừ từng vế của (3) cho phương trình này, ta được "
         "$y=[[fill:500]]$.")],
    ("Ví dụ 3", "solution"): [
        ("Nhân hai vế của (1) với $0{,}6$ rồi trừ từng vế cho (2), ta được $0{,}15y=1{,}53$, suy ra $y=[[fill:10{,}2]]$.",
         "Nhân hai vế của (1) với $0{,}6$ ta được $0{,}6x+0{,}6y=15{,}24$.[[br]]Trừ từng vế của (2) cho phương trình này, ta "
         "được $0{,}15y=[[fill:1{,}53]]$[[br]]$y=[[fill:10{,}2]]$.")],
    ("Ví dụ 1", "solution+"): [("Điều kiện: $x,y\\in\\mathbb N^*$, $x>[[fill:80]]$.", "Điều kiện: $x,y\\in\\mathbb N^*$, $x>80$."),
                               ("\\\\3x-y=320\\end{cases}", "\\\\3x-y=[[fill:320]]\\end{cases}")],
    ("Ví dụ 2", "solution+"): [("\\\\5x+6y=4\\,500\\end{cases}", "\\\\5x+6y=[[fill:4\\,500]]\\end{cases}")],
    # Đề có lời xưng hô "em" (dan_dat_gate chặn): sửa tối thiểu, báo Thầy.
    ("Bài 6.", "statement"): [("Ba Trúc giúp em đem gửi", "Ba Trúc giúp Trúc đem gửi")],
    ("Bài 12.", "statement"): [("Em hãy tính tỉ số", "Tính tỉ số")],
    ("Bài 37.", "solution"): [("Suy ra $y=140-28=112$.", "Thay $x=28$ vào $y=140-x$ ta được $y=112$.")],
}
OPT20 = ["$\\begin{cases}1{,}5x+1{,}5y=180\\\\y-x=10\\end{cases}$",
         "$\\begin{cases}1{,}5x+1{,}5y=180\\\\x-y=10\\end{cases}$",
         "$\\begin{cases}x+y=180\\\\y-x=10\\end{cases}$",
         "$\\begin{cases}x+y=180\\\\1{,}5y-1{,}5x=10\\end{cases}$"]


def va_gem(G: dict) -> None:
    for x in G.values():
        for k in ("statement", "solution", "phan_tich"):
            if k in x:
                x[k] = x[k].replace("\n", "")
    for (lab, k), ds in SUA.items():
        k = k.rstrip("+")
        for a, b in ds:
            assert a in G[lab][k], (lab, a)
            G[lab][k] = G[lab][k].replace(a, b)
    G["Bài 20."]["options"] = OPT20


BAI_SEED: dict = {}  # số bài theo TM-khung (khoá) → block; nhãn in đã đánh lại


def dung_seed(G: dict) -> dict:
    va_gem(G)
    bai = BAI_SEED
    bai.clear()
    for so, muc, tier, dang, ma, ht, the, dap in BAI:
        g = G[f"Bài {so}."]
        st = va(g["statement"], de=True)
        if "[NB]" not in st and "[TH]" not in st and "[VD]" not in st:
            st = f"[{muc}] " + st
        b = {"type": "problem", "label": f"Bài {so}.", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
             "dang_id": dang, "statement": st + " " + nguon(ma), "solution": va(g["solution"]), "hints": []}
        if ht in ("tn", "tn_goc"):
            b["options"] = [va(o, de=True) for o in g["options"]]
            b["answer"] = g["answer"].strip()
        bai[so] = b
    vidu = {}
    for ten, truoc, ma, dap in VIDU:
        g = G[ten]
        pt = IND.join(va(x) for x in g["phan_tich"].split("[[br]]") if x.strip())
        lg = IND.join(va(x) for x in g["solution"].split("[[br]]") if x.strip())
        vidu[ten] = {"type": "noted", "variant": "example",
                     "text": f"\\textbf{{{ten}.}} {va(g['statement'], de=True)} {nguon(ma)}[[br]]{MPT}{IND}{pt}[[br]]{MLG}{IND}{lg}"}

    def H(t):
        return {"type": "para", "variant": "heading", "text": t}

    R = lambda a, b: [bai[i] for i in range(a, b + 1)]  # noqa: E731
    # dan_dat_gate: trong mạch đi trắc nghiệm → tự trình bày. Xếp lại rồi đánh số lại theo thứ tự in.
    nb_lop = [bai[i] for i in (1, 2, 6, 8, 12, 44, 3, 4, 45, 5, 7, 9, 10, 11)]
    nb_nha = [bai[25], bai[26], bai[46], *R(27, 29)]
    th_nha = [bai[37]] + [bai[i] for i in range(30, 41) if i != 37] + [bai[47]]   # Bài 40 giảm giá một lần = TH (10/12)
    thu_tu = nb_lop + [bai[20], bai[21]] + R(13, 19) + R(22, 24) + nb_nha + th_nha + R(41, 43)
    for k, b in enumerate(thu_tu, 1):
        b["label"] = f"Bài {k}."
    review = {"kind": "review", "number": 1, "title": "Khám phá", "blocks": [
        {"type": "opener", "title": "MỞ MÀN THỰC TẾ (3--5 phút)", "text": va(G["KTBC"]["statement"], de=True)},
        {"type": "noted", "variant": "note", "text": (
            "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
            "$\\bullet$\; Giải hệ hai phương trình bậc nhất hai ẩn bằng phương pháp thế hoặc phương pháp cộng đại số; "
            "thử lại nghiệm bằng máy tính cầm tay (Phiếu 1).[[br]]"
            "$\\bullet$\; Nghiệm của hệ viết $(x;y)$, giá trị của $x$ đứng trước.")}],
        "solution": va(G["KTBC"]["solution"]),
        "teacher_note": ("5 phút: HS đọc tình huống hai lớp trồng cây, trả lời miệng hai phương trình rồi giải nhanh. Dẫn "
                         "vào ba bước giải bài toán bằng cách lập hệ phương trình.")}
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "blocks": [
        {"type": "noted", "variant": "theory", "title": "Các bước giải bài toán bằng cách lập hệ phương trình",
         "text": CAC_BUOC},
        {"type": "noted", "variant": "theory", "title": "Các công thức thường dùng", "text": va(G["LT2"]["solution"])}],
        "teacher_note": "5 phút — đọc to ba bước, nhấn Bước 3 đối chiếu nghiệm với điều kiện của ẩn; lướt thẻ công thức."}
    p1 = [{"type": "para", "text": (
              "\\textbf{Đích của buổi học:} Bài 25 — bài toán vốn và lãi hai khoản đầu tư, lập hệ có hệ số thập phân.[[br]]"
              "Bài 1--14 ôn máy tính cầm tay giải hệ, phần trăm, vượt mức, lãi suất, cấu tạo số, chuyển động, đổi phút ra "
              "giờ, viết biểu thức; Bài 15--24 giải trọn bài toán số, đơn giá, phần trăm (giảm giá, lãi, vượt mức), chuyển "
              "động, hình chữ nhật; Bài 25--26 vận dụng.")},
          H("Nhận biết"), *nb_lop]
    p2 = [H("Thông hiểu"),
          {"type": "para", "text": "Giải các bài toán sau bằng cách lập hệ phương trình."},
          # Căn trang 10/12: hai bài ngắn (trắc nghiệm chuyển động, hình chữ nhật) lên trước Ví dụ 1 để lấp đáy trang.
          bai[20], bai[21], vidu["Ví dụ 1"], *R(13, 17), vidu["Ví dụ 2"], bai[18], bai[19],
          vidu["Ví dụ 3"], bai[22],          # 10/12: giảm giá một lần = TH
          H("Vận dụng"), bai[23], bai[24]]
    mind = {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học",
            "root": "Giải bài toán[[br]]bằng cách lập hệ phương trình",
            "branches": [
                {"label": "Bước 1. Lập hệ phương trình", "children": [
                    {"label": "Chọn hai ẩn, đặt [[blank:1.8cm]] cho các ẩn"},
                    {"label": "Giá sau khi giảm $a\\%$ $=$ giá gốc $\\cdot$ [[blank:1.8cm]]"}]},
                {"label": "Bước 2. Giải hệ phương trình", "children": [
                    {"label": "Phương pháp thế hoặc phương pháp [[blank:1.8cm]]"},
                    {"label": "Thử lại nghiệm bằng [[blank:1.8cm]]"}]},
                {"label": "Bước 3. Trả lời", "children": [
                    {"label": "Đối chiếu nghiệm với [[blank:1.8cm]] rồi kết luận"}]}]}
    refl = {"kind": "reflection", "number": 5, "title": "Tổng kết", "blocks": [
        mind, {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}, *nb_nha, *th_nha,
        bai[41],
        {"type": "para", "text": "\\textbf{Bài tập mở rộng} — cân bằng phương trình hoá học (liên môn Hoá học)."},
        vidu["Ví dụ 4"], bai[42], bai[43]],
        "solution": ("Đáp án sơ đồ tư duy: điều kiện thích hợp · $(100\\%-a\\%)$ · cộng đại số · máy tính cầm tay · "
                     "điều kiện của ẩn."),
        "teacher_note": ("Sơ đồ tư duy 3 phút cuối buổi. Bài tập về nhà Bài 27--45 in thành phiếu riêng, khoảng 85 phút. "
                         "Bài tập mở rộng (Ví dụ 4, Bài 46--47) không tính vào giờ chính: GV thích thì dạy khi lớp còn giờ.")}
    st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1, "teacher_note": (
        "Khoảng 27 phút — Bài 1--14 là câu nhận biết, hỏi riêng từng kiến thức: HS khoanh hoặc viết nhanh, GV chữa miệng. "
        "Bài 1, 2, 7 ôn máy tính cầm tay (dùng thử lại nghiệm mọi bài sau); Bài 3, 5, 6, 8 phần trăm, lãi suất (cho Bài 22, 24, 25); "
        "Bài 9 vượt mức (cho Bài 23); Bài 4 chu vi (cho Bài 16); Bài 11 cấu tạo số (cho Bài 17); Bài 12--13 chuyển động, đổi "
        "phút ra giờ (cho Bài 15); Bài 10, 14 viết biểu thức theo ẩn.")}
    st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu và vận dụng", "blocks": p2,
           "teacher_note": (
               "Khoảng 100 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
               "Bài 15 (trắc nghiệm) chọn hệ cho bài chuyển động, Bài 16 hình chữ nhật (HS tự làm ngay); Ví dụ 1 cho Bài 17--21 "
               "(số, đơn giá); Ví dụ 2 cho Bài 22--23 (lãi suất, vượt mức); Ví dụ 3 cho Bài 24 (giảm giá một lần). "
               "Vận dụng: Bài 25 (vốn và lãi — hai lớp phần trăm, đề đích) làm cá nhân rồi gọi lên bảng; Bài 26 đơn giá vé. "
               "HS tự chọn ẩn, đặt điều kiện, giải hệ và đối chiếu.")}
    return {
        "slug": OUT.stem,
        "title": "Bài 3. Giải bài toán bằng cách lập hệ phương trình",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG I · PHIẾU 2",
        "grade_label": "Lớp 9 • Ôn vào 10", "class_tier": "C",
        "chuong": "chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an",
        "btvn_phieu_rieng": True, "luat_30_11": True, "don_trang": True,
        "stages": [review, concept, st1, st2, refl],
    }


def soat(seed: dict) -> list[str]:
    """Soát đầu ra: thẻ đủ số ý, không văn nói, ví dụ đủ ô, đề khớp nguyên văn (so chữ thường)."""
    loi = []
    for so, muc, tier, dang, ma, ht, the, dap in BAI:
        b = BAI_SEED[so]
        n = len(re.findall(r"\[(?:NB|TH|VD)\]", b["statement"]))
        if n != the:
            loi.append(f"Bài {so}: {n} thẻ, cần {the}")
        for k in ("statement", "solution"):
            for cam in ("⇔", "Do đó", "Mặt khác", "Như vậy", "Suy ra gì", "viết lại", "Ta thấy", "[[fill", "TODO"):
                if cam in b[k]:
                    loi.append(f"Bài {so}.{k}: có '{cam}'")
        if "Vậy" not in b["solution"]:
            loi.append(f"Bài {so}: lời giải thiếu 'Vậy'")
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("variant") == "example":
                t = b["text"]
                ten = re.search(r"Ví dụ \d", t).group(0)
                if t.count("[[fill:") < 6 or "Vậy" not in t:
                    loi.append(f"{ten}: {t.count('[[fill:')} ô / thiếu Vậy")
    return loi


if __name__ == "__main__":
    if "--kiem" in sys.argv:
        kiem()
        sys.exit()
    G = {}
    for k in ("nb", "th", "bt", "vd", "nb2", "th2"):  # nb2 (10/12) đè Bài 5, 9, 26 đã cắt ý; th2 đè Bài 19, thêm 47
        G.update(gem(k))
    seed = dung_seed(G)
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:5} opt={'options' in b} "
                      f"{b['statement'][:70]}")
            elif b.get("variant") == "example":
                print("   ", re.search(r"Ví dụ \d", b["text"]).group(0), "ô:", b["text"].count("[[fill:"))
    for x in soat(seed):
        print("SOÁT:", x)
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
