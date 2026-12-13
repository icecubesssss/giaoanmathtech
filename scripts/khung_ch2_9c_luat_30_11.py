#!/usr/bin/env python3
"""Khung chương II 9C (Đại số: BĐT, BPT bậc nhất một ẩn) theo luật 30/11 — mỗi bài một dòng, chờ Thầy duyệt.

Thầy tick 11/12/2026: dạy C2-01..05, C2-08..10; bỏ C2-06, C2-07. 4 phiếu = P1 PT quy về bậc nhất (đích VD lập PT)
· P2 BĐT (đích VD xét hiệu) · P3 BPT (đích lập BPT) · P4 ôn tập + kiểm tra chương 90′.
Gemini chọn câu (scripts/gemini/viec_khung_ch2_9c.py), script này kiểm máy rồi sinh .md.

Chạy:  python3 scripts/khung_ch2_9c_luat_30_11.py [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json"
YFILE = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/phan-dang-y.json"
OUT = (ROOT / "outputs/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
       / "ke-hoach-refactor-chuong-ii/KHUNG-CHUONG-II-LUAT-30-11.md")

RATE = {"lop": {"NB": 1.5, "TH": 6.0, "VD": 12.0}, "btvn": {"NB": 1.3, "TH": 5.2, "VD": 10.4},
        "vidu": {"NB": 1.0, "TH": 4.0, "VD": 8.0}}
MUC_TIEU = {"NB": 40, "TH": 40, "VD": 20}

# Khung do Gemini chọn (scripts/gemini/viec_khung_ch2_9c.py), Claude soát, sửa tay ở SUA bên dưới.
KG = ROOT / "storage/preview/khung-ch2-9c/khung-gemini.json"
TEN = {1: "Phương trình quy về phương trình bậc nhất một ẩn (PT tích, PT chứa ẩn ở mẫu, giải bài toán bằng cách lập PT)",
       2: "Bất đẳng thức và tính chất; chứng minh bất đẳng thức",
       3: "Bất phương trình bậc nhất một ẩn (giải, quy về, lập bất phương trình)",
       4: "Ôn tập chương II + kiểm tra chương"}
DANG = {1: "C2-01 PT tích · C2-02 PT chứa ẩn ở mẫu · C2-03 lập PT (đích VD)",
        2: "C2-04 BĐT khái niệm, tính chất · C2-05 chứng minh BĐT (đích VD xét hiệu)",
        3: "C2-08 BPT khái niệm, nghiệm · C2-09 giải BPT · C2-10 lập BPT (đích)",
        4: "ôn C2-01 → C2-05, C2-08 → C2-10"}
# Sửa tay của Claude sau khi soát (11/12): {phiếu: {đoạn: {mã cũ: [dòng mới…] (rỗng = bỏ)}}}
#   - tl-bdtsgk / tl-bptsgk là bản chép bài tập SGK KNTT ⇒ cấm ở NB, thay bằng CTST / tài liệu khác
#   - P3: một buổi một dạng VD ⇒ VD chỉ lập BPT (C2-10); bỏ BPT mẹo "cộng/trừ 1" (II-19, C2-09)
#   - ck1-tan-trieu-2025-1 đã dùng ý 1 ở P1 ⇒ P3 không lấy ý 2
SUA: dict = {
    # 11/12 sau duyệt: lớp bớt 3 TH trùng kiểu (nhường giờ cho NB lớp 8): Đông Anh (trùng kiểu Giảng Võ, đặt nhân tử chung
    # cơ bản), Đức Giang (triệt tiêu còn bậc nhất, không ra PT tích), Hoài Đức (MTC số lớn, trùng kiểu Nhật Tân/Chu Văn An)
    1: {"lop": {"ck1-dong-anh-2024-I1a": [], "ck1-duc-giang-2025-I1": [], "ck1-hoai-duc-2024-1/b": [],
                # 11/12 lượt 2: bớt thêm Nhật Tân (MTC hiệu hai bình phương, trùng kiểu Chu Văn An / Ba Đình) nhường giờ NB
                "ck1-nhat-tan-2024-Ia": [],
                # 11/12 lượt 3 (chuẩn tư duy): x² − 2x = 0 là kỹ thuật đưa về PT tích (dạng TH) ⇒ thay PT tích dạng sẵn;
                # TN giải PT chứa ẩn ở mẫu (giải đủ là kỹ thuật dạng TH) ⇒ bỏ
                "ck2-phan-dinh-phung-2025-I2": [
                    ("bai", "tl-cd123-tr001-1/a", "NB", 1, "giải PT tích dạng sẵn 3x(x − 1) = 0 — đáp số: x = 0 hoặc x = 1"),
                    ("bai", "gk1-kim-son-2024-1ab/a", "NB", 1, "giải PT tích dạng sẵn (x + 3)(x − 8) = 0 (đề thi) — đáp số: x = −3 hoặc x = 8"),
                    ("bai", "gk1-ththcs-le-quy-don-2026-I1ab/a", "NB", 1, "giải PT tích dạng sẵn (x − 2)(2x + 6) = 0 (đề thi) — đáp số: x = 2 hoặc x = −3")],
                "cd9-tr027-1": [], "ctst9-tr024-3": []},
        "btvn": {"tl-bptsgk-tr003-2": [("bai", "tl-ptqv-tr001-2", "NB", 1, "tìm ĐKXĐ, hai mẫu nhị thức — đáp số: x ≠ 3; x ≠ −1")],
                 # 11/12 lượt 3: TN giải PT chứa ẩn ở mẫu là TH ⇒ PT tích dạng sẵn
                 "tl-cd123-tr007-2": [("bai", "tl-ptqv-tr002-1/a", "NB", 1, "giải PT tích dạng sẵn (2x + 1)(3x − 1) = 0 — đáp số: x = −1/2 hoặc x = 1/3")]}},
    2: {"lop": {"tl-bdtsgk-tr003-6": [("bai", "ctst9-tr031-1", "NB", 4, "viết BĐT: lớn hơn, nhỏ hơn, ≤, ≥, 4 ý — đáp số: m > 8; n < 21; x ≤ 4; y ≥ 0")],
                # 11/12 lượt 3 (chuẩn tư duy): cd9-tr033-4 ý a phải phát hiện tách (a − b) + (b − c); tl-bdt-tr004-8/a band TH, nối x² ≥ 0 với nhân số âm
                "cd9-tr033-4": [("bai", "cd9-tr030-4", "NB", 3, "cặp BĐT nào cùng chiều: 3 < 4 và 11 < 23; √50 > 7 và 6 > √34; √17 > √13 và √82 < √97 — đáp số: a) cùng chiều; b) cùng chiều; c) không cùng chiều")],
                "tl-bdt-tr004-8/a": []},
        "btvn": {"tl-bdtsgk-tr003-7": [("bai", "tl-pbt-tr035-13", "NB", 4, "viết BĐT không lớn hơn, không nhỏ hơn, 4 ý — đáp số: a ≤ 8; b ≥ 7; t ≤ 5; …")],
                 # 11/12 lượt 2: tl-pbt-tr033-2 (cộng hai BĐT cùng chiều rồi chuyển vế) là hai bước ⇒ thay câu một bước
                 "tl-bptsgk-tr003-5": [("bai", "tl-pbt-tr035-2/b", "NB", 1, "Cho biết 25a ≥ 25b, so sánh a và b (chia hai vế cho số dương) — đáp số: a ≥ b")],
                 # 11/12: bỏ tl-hk1bt-tr004-3 — đề hỏi "BĐT tương đương", SGV tr.48 không dùng khái niệm tương đương
                 "tl-bdtsgk-tr002-7": [("bai", "ctst9-tr029-1", "NB", 1, "cộng cùng một số vào hai vế — đáp số: 2023 > 2022 nên đúng")],
                 "tl-bdtsgk-tr003-4": [("bai", "ctst9-tr030-1", "NB", 1, "nhân hai vế với số dương — đáp số: 1962·12 < 1963·12"),
                                       ("bai", "ctst9-tr030-2", "NB", 1, "nhân hai vế với số âm — đáp số: 47·(−19) > 50·(−19)")],
                 "tl-bdtsgk-tr003-10": [],
                 # 11/12 lượt 3 (chuẩn tư duy): ctst9-tr028-3 band TH; cd9-tr032-3/a và tl-cd123-tr017-3 nối hai kiến thức
                 "ctst9-tr028-3": [("bai", "ctst9-tr028-4", "NB", 1, "so sánh x và y biết x > 3,4 và y < 3,4 (bắc cầu) — đáp số: x > y")],
                 "cd9-tr032-3/a": [],   # tl-bdt-tr006-1/b gần y hệt ctst9-tr029-3 (lớp) ⇒ bỏ, không còn NB chung hợp lệ để thay
                 "tl-cd123-tr017-3": []}},
    # 11/12 sau duyệt: lớp bớt TH Chuyên Mỹ 1c (x < 3/2, trùng kiểu Hai Bà Trưng / Hoàng Liệt) nhường giờ cho NB;
    # BTVN thay Bát Tràng đề 2 (cùng bài đề 1 ở lớp, khác số) bằng xã Đông Anh GK2 (vốn + lãi ≥ 318,6 triệu)
    # 11/12 lượt 2: bớt Hoàng Liệt (trùng kiểu Hai Bà Trưng, ẩn hai vế)
    3: {"lop": {"gk1-chuyen-my-2025-1c": [], "ck1-hoang-liet-2025-1-3": [], "tl-bpt-tr007-1": [],
                # 11/12 lượt 3: Bài 7 ngân hàng band TH (không hạ xuống NB); ông Trí gắn tình huống đề (luật 05/12)
                "tl-pbt-tr002-7": [("bai", "ctst9-tr033-4", "NB", 1, "trong x = 1 và x = 2, giá trị nào là nghiệm của 3x − 4 ≤ 0 — đáp số: x = 1")],
                # chuẩn tư duy 12/12: giải ax + b ? c dạng chuẩn là một kiến thức ⇒ giữ NB (sửa ghi chú "hai bước")
                "gk1-ly-nam-de-2024-II1/a": [("bai", "gk1-ly-nam-de-2024-II1/a", "NB", 1, "giải BPT bậc nhất dạng chuẩn 9 − 3x ≤ 0 (chia số âm đổi chiều) — đáp số: x ≥ 3")],
                "ctst9-tr032-2": [("bai", "tl-pbt-tr035-10", "NB", 4, "chỉ ra BĐT diễn tả khẳng định (lớn hơn, không lớn hơn, không nhỏ hơn, nhỏ hơn hoặc bằng), 4 ý — đáp số: x > 10; x ≤ y; p ≥ q; x ≤ −7")],
                "tl-bpt-tr008-2/b": [("bai", "tl-bpt-tr006-4", "VD", 1, "lập BPT diện tích xung quanh hộp giấy — đáp số: x nhỏ nhất 13")]},
        "btvn": {# 11/12 lượt 3: 12 − 4x ≤ 0 (x ≥ 3) trùng đáp số Bài 13 lớp ⇒ ý a cùng bài (3x − 6 > 0); mua vở gắn tình huống đề
                 "gk1-ngo-gia-tu-2024-2/a": [("bai", "gk1-ngo-gia-tu-2024-2/a", "NB", 1, "giải BPT bậc nhất dạng chuẩn 2x + 1 > 0 — đáp số: x > −1/2")],
                 "tl-cd123-tr018-7/b": [("bai", "tl-cd123-tr018-7/a", "NB", 1, "giải BPT bậc nhất dạng chuẩn 3x − 6 > 0 — đáp số: x > 2")],
                 "tl-pbt-tr002-6": [("bai", "ngoai:SGK CTST 6 tập 2 tr.48 Bài tập 3", "NB", 1, "Một loại bột nêm có chứa 60% bột ngọt. Tính khối lượng bột ngọt có trong gói 20 g bột nêm loại đó — đáp số: 12 g")],
                 "ck1-tan-trieu-2025-1/2": [("bai", "gk1-van-yen-2026-1d", "TH", 1, "giải BPT chứa phân thức mẫu 3 và 6 — đáp số: x > 3/2")],
                 "tl-cd123-tr019-2/a": [("bai", "sgk-b6-vdg1", "VD", 1, "lập BPT thi tuyển dụng 25 câu (+2/−1, tặng 5) — đáp số: ít nhất 15 câu")],
                 "gk1-bat-trang-2025-d2-3-2": [("bai", "gk2-xa-dong-anh-2025-32", "TH", 1, "Lập BPT gửi tiết kiệm 6,2%/năm, vốn + lãi ít nhất 318 600 000 đồng — đáp số: ít nhất 300 000 000 đồng")]}},
    4: {"lop": {"tl-bdt-tr003-4": [("bai", "tl-pbt-tr035-11", "NB", 4, "viết BĐT: số âm, số dương, ≥, >, 4 ý — đáp số: a < 0; b > 0; t ≥ 20; m > 50")],
                # 11/12 lượt 2 (subagent P4 báo): Thanh Trì −2x + 6 ≥ 0 là hai bước (ngân hàng band TH) ⇒ BPT một bước chuyển vế
                # 11/12 lượt 3: tl-pbt-tr045-7 trùng nguyên văn tl-pbt-tr036-1 (BTVN P3); tl-pbt-tr005-7 là bản chép KNTT 2.16 ⇒
                # trả lại Thanh Trì ý 2 (−2x + 6 ≥ 0: giải BPT bậc nhất dạng chuẩn = một kiến thức theo chuẩn tư duy 12/12; ý này mức NB)
                "tl-pbt-tr005-7/a": [("bai", "ck1-thanh-tri-2024-I/2", "NB", 1, "giải BPT bậc nhất dạng chuẩn −2x + 6 ≥ 0 (đề thi) — đáp số: x ≤ 3")],
                # Lương Thế Vinh 2.2 (tính cước rồi so sánh) nhiều bước ⇒ so sánh một bước khi nhân số âm
                "gk1-luong-the-vinh-2026-2_2": [("bai", "gk1-ththcs-le-quy-don-2026-I3/c", "NB", 1, "Cho a < b, so sánh −2a và −2b (nhân hai vế với số âm) — đáp số: −2a > −2b")],
                "tl-pbt-tr009-5": []},   # trùng nguyên đề tl-pbt-tr002-6 (mua vở) ở BTVN P3
        "btvn": {"tl-bdt-tr005-1/c": [("bai", "cd9-tr034-1", "VD", 1, "đánh giá chỉ số BMI của bác Dũng bằng tính chất chia BĐT cho số dương — đáp số: BMI ≥ 30,12 > 30 (bị béo phì độ II hoặc độ III)")],
                 # 11/12: Bát Tràng đề 2 cùng bài đề 1 (Bài 18) khác số ⇒ thay PT tích khác trong ngân hàng
                 # 11/12 lượt 2: trồng cây (lập BPT rồi giải) nhiều bước ⇒ viết BĐT từ biển báo tối đa / tối thiểu, một bước mỗi ý
                 "tl-pbt-tr026-2": [("bai", "tl-bdt-tr003-6", "NB", 2, "viết BĐT cho tốc độ v theo biển tối đa 50 km/h và biển tối thiểu 30 km/h — đáp số: v ≤ 50; v ≥ 30")],
                 "gk1-bat-trang-2025-d2-2/a": [("bai", "gk1-son-dong-2024-d2-1/a", "NB", 1, "C2-01 (II-01): giải PT tích (x + 5)(x − 4) = 0 từ đề thi. — đáp số: x = −5 hoặc x = 4")]}},
}
# 11/12 sau duyệt (câu 1 "Câu cần Thầy soi"): bù NB P1, P3 bằng SGK Cánh Diều / Chân trời sáng tạo lớp 6–8, chép nguyên văn
# từ ảnh trang (đã soi ảnh; số trang là trang in). {phiếu: {đoạn: {mã đứng trước: [dòng chèn ngay sau mã đó]}}}
CHEN: dict = {
    1: {"lop": {
        # 11/12 lượt 2: giải PT bậc nhất ax + b = 0 dạng chuẩn (một kiến thức; chuẩn tư duy Thầy 12/12 giữ NB)
        "ctst9-tr008-2/a": [
            ("bai", "ngoai:SGK CD 8 tập 2 tr.44 Bài 3a, 3b, 3c", "NB", 3,
             "Giải các phương trình: $6x + 4 = 0$; $-14x - 28 = 0$; $\\frac{1}{3}x - 5 = 0$ — đáp số: $x = -\\frac{2}{3}$; $x = -2$; $x = 15$"),
            ("bai", "ngoai:SGK CTST 8 tập 2 tr.36 Bài 3a, 3b", "NB", 2,
             "Giải các phương trình sau: $5x - 30 = 0$; $4 - 3x = 11$ — đáp số: $x = 6$; $x = -\\frac{7}{3}$")],
        "ck2-phan-dinh-phung-2025-I2": [
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.24 Thực hành 1a, 1b, 1c", "NB", 3,
             "Phân tích các đa thức sau thành nhân tử: $P = 6x - 2x^3$; $Q = 5x^3 - 15x^2y$; $R = 3x^3y^3 - 6xy^3z + xy$ (đặt nhân tử chung) — đáp số: $2x(3 - x^2)$; $5x^2(x - 3y)$; $xy(3x^2y^2 - 6y^2z + 1)$"),
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.25 Bài 1b", "NB", 1,
             "Phân tích thành nhân tử: $6ab - 9ab^2$ (đặt nhân tử chung) — đáp số: $3ab(2 - 3b)$"),
            ("bai", "ngoai:SGK CD 8 tập 1 tr.28 Bài tập cuối chương I, Bài 5c", "NB", 1,
             "Phân tích thành nhân tử: $(2y - 3)x + 4y(2y - 3)$ (nhân tử chung là nhị thức) — đáp số: $(2y - 3)(x + 4y)$"),
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.24 Thực hành 2a, 2b", "NB", 2,
             "Phân tích thành nhân tử: $9x^2 - 16$; $4x^2 - 12xy + 9y^2$ (hằng đẳng thức) — đáp số: $(3x - 4)(3x + 4)$; $(2x - 3y)^2$"),
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.25 Bài 2b", "NB", 1,
             "Phân tích thành nhân tử: $(x + 2)^2 - 9$ — đáp số: $(x - 1)(x + 5)$"),
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.25 Bài 3a", "NB", 1,
             "Phân tích thành nhân tử: $4a^2 + 4a + 1$ — đáp số: $(2a + 1)^2$")],
        "ctst9-tr024-2": [
            ("bai", "ngoai:SGK CD 8 tập 1 tr.34 Hoạt động 8", "NB", 1,
             "Cho phân thức $\\frac{2x^2 - x + 1}{x - 2}$. Tìm giá trị của $x$ sao cho mẫu $x - 2 \\ne 0$ — đáp số: $x \\ne 2$")],
        "ctst9-tr009-5/c": [
            ("bai", "ngoai:SGK CD 8 tập 1 tr.33 Hoạt động 6", "NB", 1,
             "Tìm MTC của hai phân thức $\\frac{5}{2x+6}$ và $\\frac{3}{x^2-9}$ — đáp số: $2(x - 3)(x + 3)$")]},
        "btvn": {
        "tl-cd123-tr008-1/d": [
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.25 Bài 1a", "NB", 1, "Phân tích thành nhân tử: $x^3 + 4x$ — đáp số: $x(x^2 + 4)$"),
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.25 Bài 2a", "NB", 1, "Phân tích thành nhân tử: $4x^2 - 1$ — đáp số: $(2x - 1)(2x + 1)$")]}},
    3: {"lop": {
        "gk1-ly-nam-de-2024-II1/a": [
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.17 Bài 1b", "NB", 1,
             "Tính $2x - y - (3x - 5y)$ (bỏ dấu ngoặc có dấu trừ đằng trước) — đáp số: $-x + 4y$"),
            ("bai", "ngoai:SGK CD 7 tập 2 tr.61 Luyện tập 2a", "NB", 1,
             "Tính $\\frac{1}{2}x(6x - 4)$ (nhân đơn thức với đa thức) — đáp số: $3x^2 - 2x$"),
            ("bai", "ngoai:SGK CTST 6 tập 1 tr.43 Bài tập 1d, 1e", "NB", 2,
             "Tìm BCNN$(10, 1, 12)$; BCNN$(5, 14)$ (mẫu số chung để khử mẫu) — đáp số: $60$; $70$"),
            ],
        "ctst9-tr032-2": [
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.48 Bài tập 1a, 1b", "NB", 2,
             "Một quyển sách có giá 48 000 đồng. Tìm giá mới của quyển sách sau khi: giảm giá 25%; tăng giá 10% — đáp số: 36 000 đồng; 52 800 đồng"),
            ("bai", "ngoai:SGK CD 7 tập 2 tr.46 Bài 6a", "NB", 1,
             "Lãi suất kì hạn 1 năm là $r\\%$/năm: viết biểu thức tiền lãi khi hết kì hạn nếu gửi $A$ đồng (cho bài gửi tiết kiệm) — đáp số: $A \\cdot \\frac{r}{100}$ (đồng)")]}},
}
# Đề KT: {câu: dòng mới}. tl-bdt-tr003-3 = bản chép KNTT 2.6; ck1-ngo-si-lien-2024-6b/i cắt một ý của bài lập BPT;
# Cầu Giấy III1 trùng nguyên đề sgk-2.32 (bóng rổ) ở BTVN P3.
SUA_KT: dict = {
    "Câu 3": ("Câu 3", "tl-pbt-tr035-14", "NB", 1.0, 6, "viết BĐT diễn tả khẳng định, 4 ý (0,25đ/ý) — đáp số: n < 36; x ≤ 3; y ≥ 0; a ≤ 13"),
    "Câu 6": ("Câu 6", "tl-hk1bt-tr003-2", "NB", 0.5, 3, "trắc nghiệm: phát biểu sai khi a < b — đáp số: D"),
    "Câu 11": ("Câu 11", "ck1-tan-trieu-2025-3_2", "TH", 1.0, 9, "lập BPT: chiến dịch quảng cáo ít nhất 50 000 lượt — đáp số: ít nhất 9 tuần"),
    # 12/12: ck1-duc-giang-2025-III2 (ca nô) đã dùng ở P3 chương I ⇒ thay bài lập PT chuyển động cùng dạng, mẫu hằng
    # 12/12 Thầy chốt: bỏ Câu 13 (không có trong đề thi) ⇒ dồn 1 điểm vào Câu 12 (bài lập PT 2 điểm như đề thi HN), giữ VD 2
    "Câu 12": ("Câu 12", "ck1-phuc-dong-2025-d901-III1", "VD", 2.0, 15,
               "C2-03 (II-05) | Đề thi | Lập PT chuyển động đi – về, thời gian chênh 45 phút (x/12 − x/15 = 3/4), bậc nhất — đáp số: 45 km"),
    "Câu 13": None,   # 12/12 Thầy: bỏ tl-bdt-tr008-3 (mục Mở rộng của tài liệu, không có trong đề thi), không thay
}
SOI: list[str] = [   # 11/12: Thầy "Oke làm nốt chương II" = duyệt khung; năm câu soi chốt theo tiền lệ chương I
    "**NB P1, P3 dưới mốc 40% ⇒ ĐÃ BÙ** bằng câu SGK Cánh Diều / Chân trời sáng tạo lớp 6–8, chép nguyên văn từ ảnh trang "
    "(ghi sách, tập, trang in, số bài; không KNTT; không trùng chương I). P1 lớp: giải PT bậc nhất (CD 8 tập 2 tr.44 Bài 3a, 3b, 3c; CTST 8 tập 2 tr.36 Bài 3a, 3b), "
    "đặt nhân tử chung (CTST 8 tập 1 tr.24 Thực hành 1a, 1b, 1c; tr.25 Bài 1b; CD 8 tập 1 tr.28 Bài 5c), hằng đẳng thức (CTST 8 tập 1 tr.24 Thực hành 2a, 2b; tr.25 Bài 2b, 3a), "
    "điều kiện xác định (CD 8 tập 1 tr.34 Hoạt động 8), MTC (CD 8 tập 1 tr.33 Hoạt động 6); BTVN: CTST 8 tập 1 tr.25 Bài 1a, 2a. "
    "P1 lớp bớt 4 TH trùng kiểu: `ck1-dong-anh-2024-I1a`, `ck1-duc-giang-2025-I1`, `ck1-hoai-duc-2024-1/b`, `ck1-nhat-tan-2024-Ia`. "
    "P3 lớp: bỏ dấu ngoặc (CTST 8 tập 1 tr.17 Bài 1b), nhân đơn thức với đa thức (CD 7 tập 2 tr.61 Luyện tập 2a), BCNN (CTST 6 tập 1 tr.43 Bài tập 1d, 1e), "
    "tỉ số phần trăm (CTST 6 tập 2 tr.48 Bài tập 1a, 1b), biểu thức tiền lãi (CD 7 tập 2 tr.46 Bài 6a); BTVN: CTST 6 tập 2 tr.48 Bài tập 3. "
    "P3 lớp bớt 2 TH trùng kiểu `gk1-chuyen-my-2025-1c`, `ck1-hoang-liet-2025-1-3`. Biểu diễn tập nghiệm trên trục số: SGK lớp 9 CD/CTST/KNTT không dạy ⇒ không đưa.",
    "**Soi lại mức NB (lượt 2)** ⇒ bỏ các câu NB nhiều bước đã thêm ở lượt 1: CTST 8 tập 1 tr.25 Bài 1c, CD 8 tập 1 tr.28 Bài 5a, "
    "CD 8 tập 1 tr.37 Bài 4b và tr.33 Hoạt động 7 (quy đồng trọn vẹn), CTST 6 tập 1 tr.43 Bài tập 3b; BTVN P2 `tl-pbt-tr033-2` → `tl-pbt-tr035-2/b`.",
    "**Soi lại mức NB (lượt 3, chuẩn tư duy Thầy 12/12)**: NB = nhớ/áp MỘT kiến thức, phép tính theo sau làm theo thói quen; không NB nếu nối hai kiến thức, "
    "phải phát hiện cách biến đổi, hoặc chính là kỹ thuật của dạng TH (đưa về PT tích, giải PT chứa ẩn ở mẫu, giải BPT quy về bậc nhất); "
    "câu ngân hàng band TH (cả câu) không hạ xuống NB; nguồn đã dùng ở chương I cũng tính là trùng. "
    "P1: bỏ `ck2-phan-dinh-phung-2025-I2` (x² − 2x = 0), `cd9-tr027-1`, `ctst9-tr024-3`, BTVN `tl-cd123-tr007-2` (giải PT chứa ẩn ở mẫu), "
    "CD 8 tập 1 tr.37 Bài 1a, 1b, 1c (trùng P1 chương I; 1b phải nhận ra x² + 16 > 0) ⇒ thêm PT tích dạng sẵn `tl-cd123-tr001-1/a`, `gk1-kim-son-2024-1ab/a`, "
    "`gk1-ththcs-le-quy-don-2026-I1ab/a`, BTVN `tl-ptqv-tr002-1/a`, CD 8 tập 1 tr.34 Hoạt động 8 (ĐKXĐ), CTST 8 tập 1 tr.24 Thực hành 1c. "
    "P2: bỏ `cd9-tr033-4` (phải tách (a − b) + (b − c)), `tl-bdt-tr004-8/a`, BTVN `ctst9-tr028-3` (band TH), `cd9-tr032-3/a`, `tl-cd123-tr017-3` "
    "⇒ thêm `cd9-tr030-4` (cặp BĐT cùng chiều), BTVN `ctst9-tr028-4`. "
    "P3: bỏ `tl-pbt-tr002-7` (band TH), `ctst9-tr032-2` (ông Trí) và BTVN `tl-pbt-tr002-6` (mua vở) gắn tình huống đề, CTST 6 tập 2 tr.48 Bài tập 4 (lặp ý tiền lãi với CD 7 Bài 6a) "
    "⇒ thêm `ctst9-tr033-4`, `tl-pbt-tr035-10`, BTVN CTST 6 tập 2 tr.48 Bài tập 3; BTVN `tl-cd123-tr018-7/b` (x ≥ 3 trùng đáp số Bài 13) → ý a. "
    "P4: `tl-pbt-tr045-7/2` trùng nguyên văn `tl-pbt-tr036-1` (BTVN P3) → trả lại `ck1-thanh-tri-2024-I/2` (−2x + 6 ≥ 0, dạng chuẩn giữ NB). Sửa lỗi SUA P3 `tl-bpt-tr007-1` nằm sau dấu # (ví dụ BPT mẹo cộng 1 nay đã bỏ thật).",
    "**Ví dụ P3 ⇒ GIỮ** (không thêm): dạng VD lập BPT (C2-10) đã có ví dụ mẫu `cd9-tr041-1` (lợi nhuận, đủ đặt ẩn – điều kiện – lập – giải – đối chiếu – kết luận) "
    "cùng ví dụ TH `tl-bpt-tr005-2`; thêm ví dụ nữa đẩy phần ví dụ quá 18′.",
    "**Bài KNTT ở mức VD ⇒ GIỮ** `sgk-2.31` (lớp P3), `sgk-2.32`, `sgk-b6-vdg1` (BTVN P3): luật chỉ cấm KNTT ở NB; kho thiếu bài lập BPT mức VD.",
    "**Bát Tràng đề 1 / đề 2 cùng bài khác số ⇒ ĐÃ THAY bản ở BTVN** (luật trùng thì thay): BTVN P3 `gk1-bat-trang-2025-d2-3-2` → "
    "`gk2-xa-dong-anh-2025-32` (gửi tiết kiệm 6,2%, vốn + lãi ≥ 318,6 triệu ⇒ ít nhất 300 triệu); BTVN P4 `gk1-bat-trang-2025-d2-2/a` → "
    "`gk1-son-dong-2024-d2-1/a` ((x + 5)(x − 4) = 0).",
    "**KT Câu 13** `tl-bdt-tr008-3` (mục *Mở rộng* của tài liệu) ⇒ 12/12 Thầy chốt BỎ (không có trong đề thi, đề cho lớp C), không thay; Câu 12 nâng lên 2 điểm.",
    "**Ví dụ mẫu P1** (CD Phong – Khang, tài liệu năng suất; `cd9-tr007-3`, `ctst9-tr011-1`) ⇒ GIỮ.",
    "**Soát thêm khi dựng thuyết minh:** BTVN P2 bỏ `tl-hk1bt-tr004-3` (đề hỏi \"bất đẳng thức tương đương\", SGV tr.48 không dùng khái niệm tương đương).",
]


def _nap():
    kg = json.loads(KG.read_text())
    ph, kt = [], []
    for so in sorted(kg, key=int):
        g = kg[so]
        p = {"so": int(so), "ten": TEN[int(so)], "dang": DANG[int(so)],
             "quy": {"lop": 57 if so == "4" else 120, "btvn": 90}, "kt": so == "4"}
        for doan in ("lop", "btvn"):
            sua = SUA.get(int(so), {}).get(doan, {})
            p[doan] = []
            chen = CHEN.get(int(so), {}).get(doan, {})
            for d in g[doan]:
                if d["ma"] in sua:
                    p[doan].extend(sua[d["ma"]])
                else:
                    p[doan].append((d["loai"], d["ma"], d["muc"], d["n_the"],
                                    d["ghi_chu"] + (f" — đáp số: {d['dap_so']}" if d.get("dap_so") else "")))
                p[doan].extend(chen.get(d["ma"], []))
            thieu = (set(sua) | set(chen)) - {d["ma"] for d in g[doan]}
            assert not thieu, f"SUA/CHEN P{so} {doan}: không thấy {thieu}"
        ph.append(p)
        for c in g.get("de_kt", []):
            if c["cau"] in SUA_KT:
                if SUA_KT[c["cau"]] is not None:   # None = bỏ câu
                    kt.append(SUA_KT[c["cau"]])
                continue
            kt.append((c["cau"], c["ma"], c["muc"], c["diem"], c["phut"], c["ghi_chu"] + f" — đáp số: {c['dap_so']}"))
    return ph, kt


PHIEU, DE_KT = _nap()


def norm(s: str) -> str:
    return re.sub(r"[\s.,;:()]+", "", s.lower())


def main() -> int:
    rows = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}
    yrows = json.loads(YFILE.read_text())["y"]
    y_by = {}
    for y in yrows:
        y_by.setdefault(y["id"], []).append(y)
    loi: list[str] = []
    canh_bao: list[str] = []

    def base(ma: str) -> str:
        return ma.split("/")[0]

    def nguon_ngan(ma: str) -> str:
        r = rows[base(ma)]
        n = re.sub(r"\s*\(tr\.PDF[^)]*\)", "", r["nguon"])
        n = re.sub(r"Đề (KT|kiểm tra) ", "", n)
        return n[:90]

    def la_kntt(ma: str) -> bool:
        n = rows[base(ma)]["nguon"]
        return "Kết nối" in n or "KNTT" in n

    # chỉ mục chống chép: đề nguyên văn (chuẩn hoá) của mọi câu ngân hàng
    de_norm = {}
    for ma, r in rows.items():
        de_norm.setdefault(norm(r["de"])[:160], []).append(ma)

    dung: dict[str, str] = {}
    md: list[str] = []
    tong: list[tuple] = []
    for p in PHIEU:
        md.append(f"## Phiếu {p['so']} — {p['ten']}\n")
        md.append(f"Dạng: {p['dang']}.\n")
        thong_ke = {}
        bang = {}
        stt = 0
        vd_stt = 0
        for doan in ("lop", "btvn"):
            muc_truoc = 0
            the = {"NB": 0, "TH": 0, "VD": 0}
            phut_vidu = 0.0
            cho_nguon = 0
            dong = []
            for loai, ma, muc, n_the, ghi in p[doan]:
                thu = {"NB": 1, "TH": 2, "VD": 3}[muc]
                if loai == "bai":
                    if thu < muc_truoc:
                        loi.append(f"P{p['so']} {doan}: {ma or ghi} mức {muc} đứng sau mức cao hơn")
                    muc_truoc = max(muc_truoc, thu)
                if ma is not None and ma.startswith("ngoai:"):
                    if ma in dung:
                        loi.append(f"P{p['so']}: {ma} đã dùng ở {dung[ma]}")
                    dung[ma] = f"P{p['so']} {doan}"
                elif ma is not None:
                    if base(ma) not in rows:
                        loi.append(f"P{p['so']}: mã {ma} không có trong ngân hàng")
                        continue
                    if ma in dung or base(ma) in dung:
                        loi.append(f"P{p['so']}: {ma} đã dùng ở {dung.get(ma) or dung.get(base(ma))}")
                    dung[ma] = dung[base(ma)] = f"P{p['so']} {doan}"
                    if loai == "bai" and muc == "NB" and la_kntt(ma):
                        loi.append(f"P{p['so']}: NB {ma} lấy SGK KNTT (cấm)")
                    band = rows[base(ma)]["band"]
                    ys = [y for y in y_by.get(base(ma), []) if ("/" not in ma or y["y"] == ma.split("/")[1])]
                    muc_ng = {y["muc"] for y in ys} or {band}
                    if loai != "mr" and muc not in muc_ng and not (muc == "TH" and muc_ng == {"NB"}):
                        canh_bao.append(f"P{p['so']} {ma}: khung {muc}, ngân hàng {'/'.join(sorted(muc_ng))}")
                    # chép nguyên văn câu khác (đề trường chép SGK, hai mã cùng đề)
                    trung = [m for m in de_norm.get(norm(rows[base(ma)]["de"])[:160], []) if m != base(ma)]
                    if trung:
                        canh_bao.append(f"P{p['so']} {ma}: cùng nguyên văn với {', '.join(trung)}")
                if loai == "vd":
                    vd_stt += 1
                    vi = f"Ví dụ {vd_stt}"
                    phut_vidu += RATE["vidu"][muc]
                    the_txt = "–"
                    muc_txt = f"mẫu ({muc})"
                elif loai == "mr":
                    vi = "Mở rộng"
                    the_txt = str(n_the) if n_the else "–"
                    muc_txt = f"{muc}, ngoài giờ"
                else:
                    stt += 1
                    vi = f"Bài {stt}"
                    the[muc] += n_the
                    the_txt = str(n_the)
                    muc_txt = muc
                if ma is None:
                    cho_nguon += n_the
                    nguon = "⚠️ CHỜ NGUỒN"
                elif ma.startswith("ngoai:"):
                    nguon = ma[6:] + " (nguyên văn, ngoài ngân hàng)"
                else:
                    nguon = f"`{ma}` — {nguon_ngan(ma)}"
                dong.append(f"| {vi} | {muc_txt} | {the_txt} | {nguon} | {ghi} |")
            rate = RATE[doan]
            ph = {k: the[k] * rate[k] for k in the}
            tp = sum(ph.values())
            tl = {k: round(100 * ph[k] / tp) if tp else 0 for k in ph}
            thong_ke[doan] = (the, tp, tl, cho_nguon, phut_vidu)
            bang[doan] = dong
            lech = [k for k in tl if abs(tl[k] - MUC_TIEU[k]) > 10]
            if doan == "lop" and lech and not p.get("kt"):
                canh_bao.append(f"P{p['so']} lớp: tỉ lệ phút {tl['NB']}-{tl['TH']}-{tl['VD']} lệch mốc 40-40-20 ở {', '.join(lech)}")
            if abs(tp - p["quy"][doan]) > 0.1 * p["quy"][doan]:
                canh_bao.append(f"P{p['so']} {doan}: {tp:.1f}′ lệch quỹ {p['quy'][doan]}′ quá 10%")
        (tl_, tpl, tll, cnl, pvd), (tb, tpb, tlb, cnb, _) = thong_ke["lop"], thong_ke["btvn"]
        dong_kt = " + kiểm tra chương 90′" if p.get("kt") else ""
        md.append(
            f"**Lớp {tpl:.1f}′ / {p['quy']['lop']}′**{dong_kt} (NB {tl_['NB']} thẻ, TH {tl_['TH']}, VD {tl_['VD']}; "
            f"tỉ lệ phút {tll['NB']}-{tll['TH']}-{tll['VD']}; ví dụ {pvd:.0f}′) · "
            f"**BTVN {tpb:.1f}′ / {p['quy']['btvn']}′** (NB {tb['NB']}, TH {tb['TH']}, VD {tb['VD']}) · "
            f"NB chờ nguồn: lớp {cnl} thẻ, BTVN {cnb} thẻ\n")
        for doan, ten in (("lop", "Trên lớp"), ("btvn", "BTVN")):
            md.append(f"**{ten}**\n")
            md.append("| Vị trí | Mức | Thẻ | Đề gốc (mã ngân hàng — nguồn) | Ghi chú |")
            md.append("|---|---|---|---|---|")
            md.extend(bang[doan])
            md.append("")
        tong.append((p["so"], tpl, p["quy"]["lop"], tll, tpb, cnl + cnb, tl_, tb))

    # nguồn TH/VD trên lớp + BTVN theo loại
    def loai_nguon(ma):
        if ma.startswith("ngoai:"):
            return "SGK CD/CTST lớp 6–8"
        n = rows[base(ma)]["nguon"]; u = rows[base(ma)]["uu"]
        if "Cánh" in n: return "CD"
        if "Chân trời" in n or "CTST" in n: return "CTST"
        if la_kntt(ma): return "SGK KNTT"
        return "đề thi" if u.startswith("Ưu tiên 1") else "tài liệu"

    dem = {}
    for p in PHIEU:
        for doan in ("lop", "btvn"):
            for loai, ma, muc, n_the, _ in p[doan]:
                if loai != "bai":
                    continue
                k = (p["so"], muc)
                dem.setdefault(k, {})
                src = loai_nguon(ma) if ma else "chờ nguồn"
                dem[k][src] = dem[k].get(src, 0) + n_the

    head = [
        "# Khung chương II 9C (Đại số) theo luật 30/11 — Thầy duyệt 11/12/2026 (bản sửa theo năm câu đã chốt)\n",
        "Sinh bởi `scripts/khung_ch2_9c_luat_30_11.py`. Thầy tick 11/12: dạy 8 dạng, bỏ C2-06 (GTLN/GTNN biểu thức) và "
        "C2-07 (cực trị thực tế). 4 phiếu = P1 PT quy về bậc nhất (đích VD lập PT) · P2 BĐT (đích VD chứng minh bằng xét hiệu) · "
        "P3 BPT bậc nhất một ẩn (đích lập BPT) · P4 ôn tập + kiểm tra chương. Bài lập PT dẫn tới PT bậc hai (chương VI) đã loại.\n",
        "Luật áp: hết NB → hết TH → VD; mỗi bài một mức; TH và VD chỉ có đề; điền khuyết chỉ ở ví dụ; NB nhắc kiến thức "
        "chung, không cắt bước của bài sau, **không lấy SGK KNTT**; không tự soạn (câu NB ngoài ngân hàng ghi sách, trang, số bài; đã soi ảnh trang); mỗi đề gốc một lần trong cả chương (máy kiểm). "
        "Phút/thẻ: lớp NB 1,5 · TH 6 · VD 12; BTVN NB 1,3 · TH 5,2 · VD 10,4. Quỹ: lớp 120′ (P4: 57′ vì kiểm tra 90′ "
        "như ch.VI), BTVN 90′, ví dụ ≤ 45′.\n",
        "Mã câu là mã ngân hàng `inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json` (tab \"Phân dạng Ch.II lớp 9C\"); "
        "`/a` là ý a của đề gốc. Đề có nhiều ý mà khung chỉ lấy một ý thì ghi ở cột Ghi chú.\n",
    ]
    tk = ["## Tổng hợp\n", "| Phiếu | Lớp | Tỉ lệ phút lớp | Thẻ lớp NB/TH/VD | BTVN | Thẻ BTVN NB/TH/VD | NB chờ nguồn |",
          "|---|---|---|---|---|---|---|"]
    for so, tpl, ql, tll, tpb, cn, tl_, tb in tong:
        tk.append(f"| P{so} | {tpl:.1f}′ / {ql}′ | {tll['NB']}-{tll['TH']}-{tll['VD']} | {tl_['NB']}/{tl_['TH']}/{tl_['VD']} | "
                  f"{tpb:.1f}′ | {tb['NB']}/{tb['TH']}/{tb['VD']} | {cn} thẻ |")
    tk.append("")
    tk.append("**Nguồn theo mức (thẻ, lớp + BTVN):**\n")
    tk.append("| Phiếu | NB | TH | VD |")
    tk.append("|---|---|---|---|")
    for p in PHIEU:
        cells = []
        for muc in ("NB", "TH", "VD"):
            d = dem.get((p["so"], muc), {})
            cells.append(", ".join(f"{k} {v}" for k, v in sorted(d.items(), key=lambda x: -x[1])) or "–")
        tk.append(f"| P{p['so']} | " + " | ".join(cells) + " |")
    tk.append("")
    tk.append("**Máy soát:** " + ("không lỗi" if not loi else f"{len(loi)} lỗi") + f", {len(canh_bao)} cảnh báo.\n")
    for c in canh_bao:
        tk.append(f"- {c}")
    tk.append("")
    kt = ["## Đề kiểm tra chương II (90′, `theme: de_thi`)\n",
          "| Câu | Mức | Điểm | Phút | Đề gốc (mã ngân hàng — nguồn) | Ghi chú |", "|---|---|---|---|---|---|"]
    diem = {"NB": 0.0, "TH": 0.0, "VD": 0.0}
    phut_kt = 0
    for cau, ma, muc, d, ph, ghi in DE_KT:
        if ma.startswith("ngoai:"):          # 10/12: câu SGK ngoài ngân hàng (đã chép từ ảnh trang)
            if ma in dung:
                loi.append(f"KT {cau}: {ma} trùng câu đã dùng ở {dung[ma]}")
            dung[ma] = "KT"
            diem[muc] += d
            phut_kt += ph
            kt.append(f"| {cau} | {muc} | {d} | {ph} | {ma[6:]} | {ghi} |")
            continue
        if base(ma) not in rows:
            loi.append(f"KT: mã {ma} không có trong ngân hàng")
            continue
        if ma in dung or base(ma) in dung:
            loi.append(f"KT {cau}: {ma} trùng câu đã dùng ở {dung.get(ma) or dung.get(base(ma))}")
        dung[ma] = dung[base(ma)] = "KT"
        trung = [m for m in de_norm.get(norm(rows[base(ma)]["de"])[:160], []) if m != base(ma) and m in dung]
        if trung:
            loi.append(f"KT {cau}: {ma} cùng nguyên văn câu đã dùng {trung}")
        diem[muc] += d
        phut_kt += ph
        kt.append(f"| {cau} | {muc} | {d} | {ph} | `{ma}` — {nguon_ngan(ma)} | {ghi} |")
    kt.append(f"\nTổng: NB {diem['NB']} · TH {diem['TH']} · VD {diem['VD']} điểm; HS làm ước {phut_kt}′ / 90′.\n")
    print(f"KT: NB {diem['NB']} TH {diem['TH']} VD {diem['VD']} — {phut_kt}′")
    soi = ["## Đã chốt (11/12/2026, Thầy duyệt khung: \"Oke làm nốt chương II\")\n"] + [f"- {x}" for x in SOI] + [""]
    text = "\n".join(head + tk + md + kt + soi)
    for l in loi:
        print("LỖI:", l)
    for c in canh_bao:
        print("CẢNH BÁO:", c)
    for so, tpl, ql, tll, tpb, cn, tl_, tb in tong:
        print(f"P{so}: lớp {tpl:.1f}/{ql} ({tll['NB']}-{tll['TH']}-{tll['VD']}) BTVN {tpb:.1f} chờ nguồn {cn}")
    if "--ghi" in sys.argv and not loi:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(text)
        print("Đã ghi", OUT.relative_to(ROOT))
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
