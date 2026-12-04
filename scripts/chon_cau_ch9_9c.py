#!/usr/bin/env python3
"""Chọn câu chương IX lớp 9C — bản 25/11/2026 (cân giờ thật, bỏ trùng cấu hình, đúng tiến độ).

Dạng dạy = 10 dạng Thầy tick TRUE trên tab 'Dạng Ch.IX lớp 9C' (gid 9093):
  C9-01, C9-02, C9-04, C9-05, C9-07, C9-08, C9-09, C9-10, C9-11, C9-12 (C9-12 chỉ dạy phần vuông góc).
Luật: storage/gemini/ch9-9c-2511/BRIEF.md · docs/quy-chuan-hoc-lieu.md §9–§12, §15, §16.
  NB = MỘT bước · mỗi đề gốc một bài · P1–P3 chưa có tứ giác nội tiếp.
Rate hình lớp 9 tầng C (config/tier_spec.json): Ví dụ 1,5/7/10 · Trên lớp 2,5/10/16 · BTVN 2,2/8,7/14; vẽ tiếp +2–3′.
Quỹ: ví dụ 22–28′ · trên lớp 48,4–61,6′ · BTVN 35,2–44,8′ (P6: 11–14′ · 24,2–30,8′ · 35,2–44,8′).
Bản 91 dòng 23/11: storage/gemini/ch9-9c-2511/cu/.

Chạy:  .venv/bin/python scripts/chon_cau_ch9_9c.py            (in bảng phút + kiểm trùng + câu bỏ/mới so với bản cũ)
       .venv/bin/python scripts/chon_cau_ch9_9c.py --ghi      (ghi chon-cau.json)
"""
import collections
import json
import sys
from pathlib import Path

GOC = "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09"
CU = Path("storage/gemini/ch9-9c-2511/cu/chon-cau.json")
GEM = [
    Path("storage/gemini/xong/cc-ch9-9c-01.json"),
    Path("storage/gemini/xong/cc-ch9-9c-02.json"),
    Path("storage/gemini/xong/cc-ch9-9c-03.json"),
    Path("storage/gemini/xong/cc-2511-ch9-9c.json"),
]
W = [3, 1, 2, 1, 2, 2, 2, 0]          # trọng số lớp C (T1..T8), tổng 13
NGUONG = {"NB": 5, "TH": 6, "VD": 7}
RATE = {  # phút/câu theo vai — hình lớp 9 tầng C
    "Ví dụ": {"NB": 1.5, "TH": 7.0, "VD": 10.0},
    "Trên lớp": {"NB": 2.5, "TH": 10.0, "VD": 16.0},
    "BTVN": {"NB": 2.2, "TH": 8.7, "VD": 14.0},
}
TN, DS, TLN = "Trắc nghiệm A–D", "Đúng/Sai", "Trả lời ngắn"
TL = "Tự luận, HS trình bày"
TL_D = "Tự luận + một câu dẫn"
VD_DE = "Chỉ đề, HS tự giải"
VDK = "Ví dụ điền khuyết"
# 6 câu bản 23/11 chưa được Thầy duyệt (STT 9, 14, 15, 16, 24, 37)
CHO_DUYET_CU = {"gk1-ngoc-lam-2024-T901-4.2", "tl-ck1d2-7-tr1", "tl-ck1d1-5-tr1", "sgk-b29-vd3", "sgk-9.33", "tl-btthdt-20-tr6"}

PHIEU = {
    "P1": "Phiếu 1 — Bài 27: Góc nội tiếp & Cốt lõi Bài 28 (Đường tròn ngoại tiếp tam giác vuông)",
    "P2": "Phiếu 2 — Luyện tập trước HK1: Chứng minh bốn điểm cùng thuộc một đường tròn",
    "P3": "Phiếu 3 — Sau HK1: Bốn điểm cùng thuộc một đường tròn và tam giác đồng dạng (g-g, c-g-c)",
    "P4": "Phiếu 4 — Bài 29: Tứ giác nội tiếp, chứng minh hai góc bằng nhau, tia phân giác, song song",
    "P5": "Phiếu 5 — Chứng minh hệ thức tích và hai đường thẳng vuông góc",
    "P6": "Phiếu 6 — Tổng duyệt bài hình đường tròn đề vào 10 (45′) & Kiểm tra chương IX (45′)",
}

# (phiếu, vai, nhãn bài, mạch, khoá dòng TM, dạng, mức, số câu, loại §4b, mã, ý, hình thức, phút vẽ tiếp)
R = [
# ======================= P1 (90′) — 40-40-20 =======================
("P1","Ví dụ","Ví dụ 1","1","NB_A","C9-01","NB",1,"NB lẻ LT","sgk-b27-vd1","",VDK,0),
("P1","Trên lớp","Bài 1","1","NB_A","C9-01","NB",2,"NB lẻ LT","sgk-9.1","a-b",DS,0),
("P1","Trên lớp","Bài 2","1","NB_A","C9-01","NB",1,"NB lẻ LT","sgk-9.37","",TN,0),
("P1","Ví dụ","Ví dụ 2","1","NB_B","C9-01","NB",1,"NB lẻ LT","sgk-b27-vd2","",VDK,0),
("P1","Trên lớp","Bài 3","1","NB_B","C9-01","NB",1,"NB lẻ LT","ck1-giang-vo-2025-IV2","b1 (góc chắn nửa đường tròn)",TN,0),
("P1","Trên lớp","Bài 4","2","NB_C","C9-02","NB",1,"NB lẻ LT","sgk-9.7","CHỈ hỏi vị trí tâm",TN,0),
("P1","Trên lớp","Bài 5","2","NB_C","C9-02","NB",1,"NB lẻ LT","gk1-ngoc-lam-2024-T901-4.2","b (CHỈ tính R khi BC = 10 cm)",TLN,0),
("P1","Ví dụ","Ví dụ 3","3","TH_A","C9-01","TH",1,"TH lẻ LT","sgk-9.2","",VDK,0),
("P1","Trên lớp","Bài 6","3","NB_D","C9-01","NB",1,"NB tách TH","sgk-9.13","câu dẫn ∠BAC",TL_D,0),
("P1","Trên lớp","Bài 6","3","TH_A","C9-01","TH",1,"TH lẻ LT","sgk-9.13","∠ACB và ∠ABC",TL_D,0),
("P1","Ví dụ","Ví dụ 4","4","TH_B","C9-02","TH",1,"TH lẻ LT","sgk-b28-lt1","",VDK,0),
("P1","Trên lớp","Bài 7","4","NB_E","C9-02","NB",1,"NB kiến thức cũ","gk1-ngoc-lam-2025-4.2-T901","câu dẫn trung tuyến ứng với cạnh huyền",TL_D,0),
("P1","Trên lớp","Bài 7","4","TH_B","C9-02","TH",1,"TH lẻ LT","gk1-ngoc-lam-2025-4.2-T901","b + tâm, bán kính",TL_D,2),
("P1","Ví dụ","Ví dụ 5","5","TH_A","C9-01","TH",1,"TH lẻ LT","sgk-b27-vdg1","",VDK,0),
("P1","Trên lớp","Bài 8","5","VD_A","C9-01","VD",1,"VD lẻ","v10-chuong-my-l4-2025-IV2","b2 (tính ∠APB)",VD_DE,2),
("P1","BTVN","Bài 9","","NB_B","C9-01","NB",1,"NB lẻ LT","tl-gnt-33-tr9","",TLN,0),
("P1","BTVN","Bài 10","","NB_A","C9-01","NB",1,"NB lẻ LT","tl-gnt-28-tr8","a (CHỈ ∠ADC)",TLN,0),
("P1","BTVN","Bài 11","","NB_C","C9-02","NB",1,"NB lẻ LT","tl-tgnt-18-tr5","b",TLN,0),
("P1","BTVN","Bài 12","","TH_A","C9-01","TH",1,"TH lẻ LT","sgk-9.3","",TL,0),
("P1","BTVN","Bài 13","","TH_B","C9-02","TH",1,"TH lẻ LT","sgk-9.22","",TL,0),
("P1","BTVN","Bài 14","","VD_A","C9-02","VD",1,"VD lẻ","sgk-b29-lt2","",VD_DE,3),

# ======================= P2 (90′) — chung_minh =======================
("P2","Ví dụ","Ví dụ 1","1","NB_A","C9-05","NB",2,"NB lẻ LT","sgk-b29-hd1","",VDK,0),
("P2","Trên lớp","Bài 1","1","NB_B","C9-02","NB",1,"NB kiến thức cũ","gk1-ngoc-lam-2024-T902-4.2","b (CHỈ đường kính)",TN,0),
("P2","Trên lớp","Bài 2","1","NB_A","C9-05","NB",1,"NB lẻ LT","sgk-b29-tt2","",DS,0),
("P2","Ví dụ","Ví dụ 2","2","TH_A","C9-05","TH",1,"TH lẻ LT","sgk-b29-lt1","a",VDK,0),
("P2","Trên lớp","Bài 3","2","NB_C","C9-05","NB",1,"NB tách TH","v10-tho-loc-l5-2025-IV2","câu dẫn OM ⊥ BC",TL_D,0),
("P2","Trên lớp","Bài 3","2","TH_A","C9-05","TH",1,"TH lẻ LT","v10-tho-loc-l5-2025-IV2","a",TL_D,2),
("P2","Ví dụ","Ví dụ 3","3","TH_B","C9-05","TH",1,"TH lẻ LT","ck1-dong-da-2025-IV2","a",VDK,0),
("P2","Trên lớp","Bài 4","3","NB_C","C9-05","NB",1,"NB tách TH","ck1-cau-giay-2024-IV2","câu dẫn ∠ABO",TL_D,0),
("P2","Trên lớp","Bài 4","3","TH_B","C9-05","TH",1,"TH lẻ LT","ck1-cau-giay-2024-IV2","a",TL_D,3),
("P2","Ví dụ","Ví dụ 4","4","TH_B","C9-05","TH",1,"TH lẻ LT","gk2-trung-vuong-2024-IV2","a",VDK,0),
("P2","Trên lớp","Bài 5","4","VD_A","C9-05","VD",1,"VD lẻ","v10-chuong-my-l5-2025-IV2","a",VD_DE,3),
("P2","BTVN","Bài 6","","NB_A","C9-05","NB",1,"NB lẻ LT","ck1-phuc-dong-2025-IV2-md901","a (CHỈ đường kính)",TN,0),
("P2","BTVN","Bài 7","","NB_A","C9-05","NB",1,"NB lẻ LT","sgk-9.31","CHỈ đường kính qua C, A, F, D",TLN,0),
("P2","BTVN","Bài 8","","TH_A","C9-05","TH",1,"TH lẻ LT","ck1-chuong-my-2024-42","a",TL,2),
("P2","BTVN","Bài 9","","TH_B","C9-05","TH",1,"TH lẻ LT","sgk-9.41","ANOP",TL,2),
("P2","BTVN","Bài 10","","VD_A","C9-05","VD",1,"VD lẻ","gk2-my-dinh-2-2025-4-2","a",VD_DE,3),

# ======================= P3 (90′) — chung_minh, chưa có tứ giác nội tiếp =======================
("P3","Trên lớp","Bài 1","1","NB_A","C9-02","NB",1,"NB kiến thức cũ","sgk-b28-vd1","CHỈ R khi biết BC = 2√5 cm",TLN,0),
("P3","Ví dụ","Ví dụ 1","1","TH_A","C9-08","TH",1,"TH lẻ LT","gk2-nguyen-truong-to-2025-4","2a",VDK,0),
("P3","Trên lớp","Bài 2","1","NB_B","C9-08","NB",1,"NB tách TH","gk2-phuc-dong-2024-IV2-902","câu dẫn MỘT cặp góc",TL_D,0),
("P3","Trên lớp","Bài 2","1","TH_A","C9-08","TH",1,"TH lẻ LT","gk2-phuc-dong-2024-IV2-902","b (△IAD ∽ △IEB)",TL_D,2),
("P3","Ví dụ","Ví dụ 2","2","TH_B","C9-10","TH",1,"TH tách VD","ck2-lomonoxop-2024-IV2","b",VDK,0),
("P3","Trên lớp","Bài 3","2","NB_C","C9-10","NB",1,"NB tách TH","gk2-le-hong-phong-2025-4-2","câu dẫn tỉ lệ thức",TL_D,0),
("P3","Trên lớp","Bài 3","2","TH_B","C9-10","TH",1,"TH tách VD","gk2-le-hong-phong-2025-4-2","b2 (△BAC ∽ △BKH, cho sẵn hệ thức b1)",TL_D,2),
("P3","Ví dụ","Ví dụ 3","3","TH_A","C9-08","TH",1,"TH lẻ LT","ck2-chu-van-an-2024-IV2","b1",VDK,0),
("P3","Trên lớp","Bài 4","3","TH_C","C9-05","TH",1,"TH ghép bài","v10-my-dinh-2-2026-IV2","a",VD_DE,0),
("P3","Trên lớp","Bài 4","3","VD_A","C9-08","VD",1,"VD lẻ","v10-my-dinh-2-2026-IV2","b1 (△FDN ∽ △FPE)",VD_DE,3),
("P3","BTVN","Bài 5","","NB_D","C9-10","NB",1,"NB kiến thức cũ","ck1-hoai-duc-2024-42","b (CHỈ đổi tích thành tỉ lệ thức)",TN,0),
("P3","BTVN","Bài 6","","NB_D","C9-01","NB",1,"NB kiến thức cũ","tl-btthdt-20-tr6","b1 (CHỈ ∠ADC)",TLN,0),
("P3","BTVN","Bài 7","","TH_A","C9-08","TH",1,"TH lẻ LT","ck2-phuc-dong-2024-901-IV2","c (△AMH ∽ △AKM)",TL,2),
("P3","BTVN","Bài 8","","TH_C","C9-08","TH",1,"TH ghép bài","ck1-nhat-tan-2024-42","3a (MA² = MC·MD)",VD_DE,0),
("P3","BTVN","Bài 8","","VD_B","C9-10","VD",1,"VD lẻ","ck1-nhat-tan-2024-42","3b (△MBD ∽ △MCB)",VD_DE,3),

# ======================= P4 (90′) — chung_minh =======================
("P4","Ví dụ","Ví dụ 1","1","NB_A","C9-04","NB",1,"NB lẻ LT","sgk-b29-vd1","",VDK,0),
("P4","Ví dụ","Ví dụ 2","1","TH_D","C9-04","TH",1,"TH lẻ LT","sgk-b29-vd2","",VDK,0),
("P4","Trên lớp","Bài 1","1","NB_A","C9-04","NB",2,"NB lẻ LT","sgk-9.18","a) ∠C, b) ∠D",TLN,0),
("P4","Ví dụ","Ví dụ 3","2","TH_A","C9-07","TH",1,"TH lẻ LT","ck1-long-bien-2024-IV2","b2 (∠KMH = ∠NMB)",VDK,0),
("P4","Trên lớp","Bài 2","2","TH_A","C9-07","TH",1,"TH lẻ LT","ck2-ngo-gia-tu-2025-d1-4-2","b (cho sẵn tứ giác CHDE nội tiếp)",TL,2),
("P4","Ví dụ","Ví dụ 4","3","TH_B","C9-11","TH",1,"TH lẻ LT","gk2-phuc-loi-2024-4-2","b2 (EF ∥ PQ)",VDK,0),
("P4","Trên lớp","Bài 3","3","NB_B","C9-11","NB",1,"NB tách TH","v10-thanh-oai-l2-2025-IV2","câu dẫn vị trí hai góc (đồng vị)",TL_D,0),
("P4","Trên lớp","Bài 3","3","TH_B","C9-11","TH",1,"TH tách VD","v10-thanh-oai-l2-2025-IV2","b1 (EH ∥ CF, cho sẵn tứ giác AHDE nội tiếp)",TL_D,2),
("P4","Trên lớp","Bài 4","4","TH_C","C9-05","TH",1,"TH ghép bài","ck2-doan-thi-diem-2025-7","a1 (BFEC nội tiếp)",VD_DE,0),
("P4","Trên lớp","Bài 4","4","VD_A","C9-07","VD",1,"VD lẻ","ck2-doan-thi-diem-2025-7","b1 (EH là tia phân giác của ∠DEF)",VD_DE,3),
("P4","BTVN","Bài 5","","NB_A","C9-04","NB",1,"NB lẻ LT","sgk-9.39","",TN,0),
("P4","BTVN","Bài 6","","NB_C","C9-04","NB",1,"NB kiến thức cũ","sgk-b29-hd2","",DS,0),
("P4","BTVN","Bài 7","","TH_A","C9-07","TH",1,"TH lẻ LT","sgk-9.21","",TL,2),
("P4","BTVN","Bài 8","","TH_C","C9-05","TH",1,"TH ghép bài","v10-son-tay-2024-IV","1",VD_DE,0),
("P4","BTVN","Bài 8","","VD_A","C9-07","VD",1,"VD lẻ","v10-son-tay-2024-IV","2a (∠KBC = ∠MEF)",VD_DE,3),

# ======================= P5 (90′) — chung_minh =======================
("P5","Ví dụ","Ví dụ 1","1","TH_A","C9-09","TH",1,"TH lẻ LT","sgk-9.19","IA·IB = IC·ID",VDK,0),
("P5","Trên lớp","Bài 1","1","NB_A","C9-09","NB",2,"NB kiến thức cũ","gk2-trung-vuong-2025-IV2","b (CHỈ đổi tích → tỉ lệ thức; gọi tên cặp tam giác)",TN,0),
("P5","Ví dụ","Ví dụ 2","1","TH_A","C9-09","TH",1,"TH tách VD","ck2-hoai-duc-2024-IV2","b (AK·AE = AI·AB)",VDK,0),
("P5","Trên lớp","Bài 2","1","NB_B","C9-09","NB",1,"NB tách TH","ck2-cau-giay-2024-IV2","b1 câu dẫn góc cùng chắn cung DT",TL_D,0),
("P5","Trên lớp","Bài 2","1","TH_A","C9-09","TH",1,"TH tách VD","ck2-cau-giay-2024-IV2","b1 (DN·DC = DE·DA)",TL_D,2),
("P5","Ví dụ","Ví dụ 3","2","TH_B","C9-12","TH",1,"TH tách VD","ck2-lomonoxop-2025-IV2","a-b2 (AK ⊥ EF)",VDK,0),
("P5","Trên lớp","Bài 3","2","TH_B","C9-12","TH",1,"TH lẻ LT","sgk-9.5","SP ⊥ AB",TL,2),
("P5","Trên lớp","Bài 4","3","TH_C","C9-09","TH",1,"TH ghép bài","v10-quoc-oai-l1-2024-C4","a2 (AH·AC = AK·AD)",VD_DE,0),
("P5","Trên lớp","Bài 4","3","VD_A","C9-07","VD",1,"VD lẻ","v10-quoc-oai-l1-2024-C4","a1 + b (ABHK nội tiếp, BD là tia phân giác của ∠CBK)",VD_DE,3),
("P5","BTVN","Bài 5","","NB_A","C9-09","NB",2,"NB kiến thức cũ","v10-quoc-oai-l2-2024-C4","a2 (CHỈ đổi tích → tỉ lệ thức; gọi tên cặp tam giác)",TN,0),
("P5","BTVN","Bài 6","","TH_A","C9-09","TH",1,"TH tách VD","ck2-dai-ang-2025-IV2","b1 (AB·AC = AD·AT)",TL,2),
("P5","BTVN","Bài 7","","TH_C","C9-05","TH",1,"TH ghép bài","ck2-ha-dong-2024-IV2","a",VD_DE,0),
("P5","BTVN","Bài 7","","VD_B","C9-12","VD",1,"VD lẻ","ck2-ha-dong-2024-IV2","b (∠CFD = ∠CBA, △DEF vuông)",VD_DE,3),

# ======================= P6 (45′ tổng duyệt + 45′ kiểm tra) =======================
("P6","Ví dụ","Ví dụ 1","1","NB_A","C9-05","NB",1,"NB tách TH","so-hn-2026-IV2","a (đọc hai góc vuông)",VDK,0),
("P6","Ví dụ","Ví dụ 1","1","VD_A","C9-09","VD",1,"VD lẻ","so-hn-2026-IV2","a + AE·BC = EH·AB (Thầy cắt ∠EMH)",VDK,0),
("P6","Trên lớp","Bài 1","2","TH_A","C9-05","TH",1,"TH ghép bài","so-hn-2025-IV2","a",VD_DE,2),
("P6","Trên lớp","Bài 1","2","VD_B","C9-07","VD",1,"VD lẻ","so-hn-2025-IV2","b1 (EA là tia phân giác của ∠CEK)",VD_DE,0),
("P6","BTVN","Bài 2","","NB_B","C9-01","NB",1,"NB kiến thức cũ","sgk-ltc30-vd1","CHỈ ∠ADB từ ∠AOB",TLN,0),
("P6","BTVN","Bài 3","","NB_B","C9-05","NB",1,"NB kiến thức cũ","v10-tho-loc-l3-2026-IV2","a (CHỈ đường kính)",TN,0),
("P6","BTVN","Bài 4","","TH_B","C9-07","TH",1,"TH tách VD","v10-chuong-my-l2-2025-IV2","b1 (∠AEI = ∠OCE)",TL,2),
("P6","BTVN","Bài 5","","TH_A","C9-05","TH",1,"TH ghép bài","so-hn-minhhoa-IV2","a",VD_DE,0),
("P6","BTVN","Bài 5","","VD_B","C9-07","VD",1,"VD lẻ","so-hn-minhhoa-IV2","b (∠MHO = ∠MNA và ME·MH = BE·HC)",VD_DE,2),
]

# Câu dành cho đề KIỂM TRA CHƯƠNG IX (không nằm trong phiếu nào) — ma trận 4–4–2, TN 2đ + trả lời ngắn 1đ + tự luận 7đ
KT = [
    ("Câu 1", "NB", 0.5, "tl-gnt-32-tr9", "a (CHỈ ∠BCA từ ∠AOB = 50°)", TN),
    ("Câu 2", "NB", 0.5, "tl-tk3-11-tr2", "", TN),
    ("Câu 3", "NB", 0.5, "tl-dtnt-19-tr5", "a (CHỈ tâm của đường tròn ngoại tiếp △ABC vuông tại A)", TN),
    ("Câu 4", "NB", 0.5, "tl-tgnt-4-tr2", "CHỈ ∠C khi ∠A = 83°", TN),
    ("Câu 5", "NB", 0.5, "gk2-mai-dich-2025-4-2", "a (CHỈ đường kính của đường tròn qua P, D, E, C)", TLN),
    ("Câu 6", "NB", 0.5, "tl-tgnt-41-tr9", "a (CHỈ góc bằng ∠ABD)", TLN),
    ("Câu 7a", "NB", 1.0, "sgk-ltc28-vd1", "CHỈ ∠AOB", TL),
    ("Câu 7b", "TH", 1.0, "sgk-ltc28-vd1", "∠ACB và ∠ABC", TL),
    ("Câu 8", "TH", 1.0, "sgk-9.20", "", TL),
    ("Câu 9a", "TH", 2.0, "gk2-ban-mai-2024-4", "a", TL),
    ("Câu 9b", "VD", 2.0, "gk2-ban-mai-2024-4", "b", TL),
]

# Nhóm đề trùng nguyên văn / gần trùng / cùng cấu hình — mỗi nhóm chỉ được dùng một mã trong cả chương (phiếu + KT)
TRUNG = [
    {"so-hn-minhhoa-IV2", "tl-btthdt-12-tr4", "ck2-cau-dien-2025-IV2"},
    {"v10-chuong-my-l4-2025-IV2", "v10-tho-loc-l3-2025-IV2", "tl-btthdt-13-tr4"},
    {"v10-chuong-my-l5-2025-IV2", "tl-btthdt-2-tr1"},
    {"ck1-dong-da-2025-IV2", "ck1-ba-dinh-2024-IV2"},
    {"ck1-ngoc-lam-2025-901-IV2", "ck1-ngoc-lam-2025-902-IV2"},
    {"ck1-tan-trieu-2025-C42", "ck1-hai-ba-trung-2024-IV3"},
    {"ck1-dong-anh-2024-IV2", "ck1-ngoc-thuy-2025-III2"},
    {"ck1-phan-dinh-giot-2024-IV2", "ck1-phuc-dong-2025-IV2-md903"},
    {"ck2-phuc-dong-2025-IV2", "ck2-be-van-dan-2025-IV2"},
    {"ck1-long-bien-2024-IV2", "gk2-mai-dich-2024-4-2", "tl-btthdt-6-tr2"},
    {"ck2-phuc-dong-2024-901-IV2", "tl-btthdt-14-tr4"},
    {"gk2-nguyen-truong-to-2025-4", "ck2-hat-mon-2025-IV2"},
    {"ck1-nhat-tan-2024-42", "ck1-thanh-tri-2024-IV2"},
    {"so-hn-2026-IV2", "ck2-hai-ba-trung-2024-IV2"},
    {"gk2-ban-mai-2024-4", "v10-cum-thcs-cong-lap-2026-IV2"},
    {"gk2-phuc-dong-2024-IV2-902", "sgk-9.4", "sgk-b27-lt1"},
    {"ck2-lomonoxop-2025-IV2", "gk2-phan-dinh-giot-2024-4-2"},
    {"v10-chuong-my-l2-2025-IV2", "sgk-9.40"},
    {"ck2-gia-lam-2024-IV2", "sgk-9.5"},
    {"ck2-hoai-duc-2024-IV2", "gk2-thanh-my-2024-4-3"},
]


def _bank():
    b = {r["ma"]: r for r in json.load(open(f"{GOC}.json"))["rows"]}
    for r in json.load(open(f"{GOC}/bo-sung-so.json"))["rows"]:
        b[r["ma"]] = r
    return b


def _ma_cu():
    return {r["ma"] for r in json.loads(CU.read_text(encoding="utf-8"))} if CU.exists() else set()


def loai_nguon(uu, ma):
    if ma.startswith("sgk-"):
        return "SGK"
    if ma.startswith("so-hn-") or uu.startswith("Ưu tiên 1"):
        return "Đề thi"
    return "Sách tham khảo"


def _gem():
    out = {}
    for f in GEM:
        if f.exists():
            g = json.loads(f.read_text())
            g = g.get("ket_qua") or g.get("structured_output") or g.get("json") or g
            out.update({x["ma"]: x for x in g.get("dong", [])})
    return out


def dung():
    bank, gem, cu = _bank(), _gem(), _ma_cu()
    out, loi = [], []
    for (p, vai, nhan, mach, dong, dang, muc, n, loai, ma, y, ht, ve) in R:
        if ma not in bank:
            loi.append(f"thiếu mã trong ngân hàng: {ma}")
            continue
        q, g = bank[ma], gem.get(ma, {})
        T8 = list(g.get("T", [0] * 7)) + [0]
        diem = round(sum(t * w for t, w in zip(T8, W)) / (2 * sum(W)) * 10, 1) if any(T8) else 0.0
        ng = NGUONG[muc]
        duyet = "Hay" if ma in cu and ma not in CHO_DUYET_CU else "Chờ duyệt"
        out.append({
            "phieu": p, "vai": vai, "bai": nhan, "mach": mach, "dong_tm": dong, "dang": dang, "muc": muc,
            "so_y": n if muc != "NB" else 0, "so_nb": n if muc == "NB" else 0,
            "phut": round(n * RATE[vai][muc] + ve, 2), "ve_tiep": ve, "loai": loai, "ma": ma, "y": y, "hinh_thuc": ht,
            "de": q["de"], "nguon": q["nguon"], "loai_nguon": loai_nguon(q["uu"], ma),
            "T": T8, "diem": diem, "nguong": ng,
            "ket_luan": ("Đạt" if diem >= ng else "Dưới ngưỡng") if any(T8) else "Chưa chấm",
            "ly_do": g.get("ly_do", ""),
            "thay_duyet": duyet,
            "ghi_chu_thay": "" if ma in cu else "Câu mới 25/11/2026, thay câu trùng cấu hình",
            "de_xuat": g.get("de_xuat", ""),
            "nghi_ngo": g.get("nghi_ngo", ""),
        })
    for (_c, _m, _d, ma, _y, _h) in KT:
        if ma not in bank:
            loi.append(f"KT thiếu mã: {ma}")
    return out, loi


def kiem(rows):
    loi = []
    noi = collections.defaultdict(set)       # mỗi mã chỉ ở MỘT bài của MỘT phiếu
    for r in rows:
        noi[r["ma"]].add((r["phieu"], r["bai"]))
    for m, s in noi.items():
        if len(s) > 1:
            loi.append(f"mã {m} dùng ở nhiều bài: {sorted(s)}")
    kt = {k[3] for k in KT}
    if kt & set(noi):
        loi.append(f"KT trùng mã phiếu: {sorted(kt & set(noi))}")
    mas = set(noi) | kt
    for grp in TRUNG:
        hit = sorted(mas & grp)
        if len(hit) > 1:
            loi.append(f"bốc nhiều câu cùng nhóm trùng: {hit}")
    approved = {"C9-01", "C9-02", "C9-04", "C9-05", "C9-07", "C9-08", "C9-09", "C9-10", "C9-11", "C9-12"}
    co = {r["dang"] for r in rows}
    if approved - co:
        loi.append(f"thiếu dạng Thầy chốt: {sorted(approved - co)}")
    if co - approved:
        loi.append(f"chứa dạng ngoài 10 dạng chốt: {sorted(co - approved)}")
    return loi


def main():
    rows, loi = dung()
    loi += kiem(rows)
    for p in PHIEU:
        sub = [r for r in rows if r["phieu"] == p]
        vd = sum(r["phut"] for r in sub if r["vai"] == "Ví dụ")
        on = [r for r in sub if r["vai"] == "Trên lớp"]
        bt = sum(r["phut"] for r in sub if r["vai"] == "BTVN")
        m = {b: sum(r["phut"] for r in on if r["muc"] == b) for b in ("NB", "TH", "VD")}
        tot = sum(m.values())
        nguon = collections.Counter(x[1] for x in {(r["ma"], r["loai_nguon"]) for r in on})
        print(f"{p}: {len(sub):2d} dòng | VD={vd:4.1f}′ | Lớp={tot:4.1f}′ "
              f"(NB {m['NB']/tot*100:2.0f}% · TH {m['TH']/tot*100:2.0f}% · VD {m['VD']/tot*100:2.0f}%) "
              f"| BTVN={bt:4.1f}′ | nguồn lớp {dict(nguon)}")
    cu, nay = _ma_cu(), {r["ma"] for r in rows}
    print("MỚI:", sorted(nay - cu))
    print("BỎ :", sorted(cu - nay))
    d = {b: sum(k[2] for k in KT if k[1] == b) for b in ("NB", "TH", "VD")}
    print("KT điểm:", d, "tổng", sum(d.values()))
    print(f"Tổng: {len(rows)} dòng, {len(nay)} mã | Lỗi: {len(loi)}")
    for e in loi:
        print("  ✗", e)
    if "--ghi" in sys.argv:
        assert not loi, "Còn lỗi — không ghi."
        out = Path(f"{GOC}/chon-cau.json")
        out.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", out)


if __name__ == "__main__":
    main()
