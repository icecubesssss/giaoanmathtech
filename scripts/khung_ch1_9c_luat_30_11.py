#!/usr/bin/env python3
"""Khung chương I 9C (Đại số) theo luật 30/11 — mỗi bài một dòng, chờ Thầy duyệt.

Thầy chốt 10/12/2026: 4 phiếu = P1 giải hệ (C1-01→03, đích VD C1-04 ẩn phụ) · P2 lập hệ trực tiếp C1-06
(+ bài mở rộng cân bằng PT hoá học ở cuối, không tính giờ) · P3 làm chung – làm riêng C1-07 · P4 ôn tập +
kiểm tra chương. Câu BIÊN "lập PT hoặc hệ" giải được một ẩn: nhận nếu giải được theo kiểu lập hệ cơ bản.

Nguồn câu: ngân hàng `inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json` (671 câu quét lại 09/12).
Luật: NB không lấy SGK KNTT (Thầy 05/12), TH/VD ưu tiên đề thi, không tự soạn (chỗ chưa có nguồn ghi
"⚠️ CHỜ NGUỒN" + chủ đề, tìm nguyên văn ở bước bảng nguồn NB), mỗi đề gốc một lần trong cả chương.

Chạy:  .venv/bin/python scripts/khung_ch1_9c_luat_30_11.py [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json"
YFILE = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/phan-dang-y.json"
OUT = (ROOT / "outputs/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
       / "ke-hoach-refactor-chuong-i/KHUNG-CHUONG-I-LUAT-30-11.md")

RATE = {"lop": {"NB": 1.5, "TH": 6.0, "VD": 12.0}, "btvn": {"NB": 1.3, "TH": 5.2, "VD": 10.4},
        "vidu": {"NB": 1.0, "TH": 4.0, "VD": 8.0}}
MUC_TIEU = {"NB": 40, "TH": 40, "VD": 20}

# Mỗi dòng: (loại, mã câu hoặc None, mức, số thẻ, ghi chú)
#   loại "bai" = bài HS làm · "vd" = ví dụ mẫu (giàn giáo) · "mr" = bài mở rộng (không tính giờ)
#   mã None = chưa có câu nguyên văn ⇒ ghi chủ đề, cờ ⚠️ CHỜ NGUỒN
PHIEU = [
    {
        "so": 1,
        "ten": "Giải hệ phương trình: khái niệm, thế, cộng đại số, quy về bậc nhất, đặt ẩn phụ",
        "dang": "C1-01, C1-02, C1-03 (NB, TH) → đích VD C1-04 (đặt ẩn phụ)",
        "quy": {"lop": 120, "btvn": 90},
        "lop": [
            ("bai", "tl-pthpt2-6-tr3", "NB", 1, "trắc nghiệm: hệ thức nào không là PT bậc nhất hai ẩn"),
            ("bai", "ctst-2-th1", "NB", 4, "xác định hệ số $a$, $b$, $c$ (4 ý, có hệ số 0, $\\sqrt3$)"),
            ("bai", "cd-b2-vd2", "NB", 3, "cặp số nào là nghiệm của $2x-3y=5$"),
            ("bai", "tl-pthpt2-19-tr4", "NB", 1, "tìm $y_0$ để cặp số là nghiệm"),
            ("bai", "tl-pthpt2-17-tr4", "NB", 1, "tập nghiệm của $5x+0y=2$ biểu diễn bởi đường nào"),
            ("bai", "ctst-2-th3", "NB", 3, "hệ nào là hệ hai PT bậc nhất hai ẩn"),
            ("bai", "cd-b2-lt4", "NB", 2, "kiểm tra cặp số là nghiệm của hệ"),
            ("bai", "ctst-cc-tn6", "NB", 1, "cặp số là nghiệm của hệ nào (chiều ngược)"),
            ("bai", "gk1-lomonoxop-2024-C2", "NB", 1, "nhân hai vế một PT để cộng đại số"),
            ("bai", "ngoai:SGK CTST 7 tập 2 tr.40 Bài 1a", "NB", 1, "Thực hiện phép nhân $(4x-3)(x+2)$ — ôn nhân đa thức cho bài phá ngoặc"),
            ("bai", "ctst-3-vd4", "NB", 1, "dùng MTCT tìm nghiệm của hệ (để thử lại)"),
            ("bai", "ngoai:SGK CD 8 tập 1 tr.37 Bài 1a, 1c", "NB", 2, "Viết điều kiện xác định của phân thức $\\frac{y}{3y+3}$; $\\frac{x+y}{x-y}$ — cho bài ẩn phụ ở mẫu"),
            ("vd", "tl-cd1-1-tr5", "TH", 0, "Dạng 4 tài liệu chủ đề 1: phương pháp thế"),
            ("vd", "tl-cd1-2-tr5", "TH", 0, "Dạng 5 tài liệu chủ đề 1: phương pháp cộng"),
            ("bai", "ck1-ngo-gia-tu-2025-I1", "TH", 1, "thế: hệ đã rút sẵn $x=2y-1$"),
            ("bai", "gk1-ngo-gia-tu-2025-1.2", "TH", 1, "thế"),
            ("bai", "gk1-thuc-nghiem-khgd-2026-I1", "TH", 1, "cộng: hệ số $y$ đối nhau"),
            ("bai", "gk1-ngoc-lam-2025-T902-2", "TH", 1, "cộng"),
            ("bai", "gk1-hoang-hoa-tham-2025-I4", "TH", 1, "cộng: phải nhân một PT"),
            ("vd", "tl-cd1-15-tr10/a", "TH", 0, "tài liệu Bài 7a: phá ngoặc, khử $xy$"),
            ("bai", "ck1-ai-mo-2025-II1", "TH", 1, "phá ngoặc khử $xy$"),
            ("bai", "gk1-phan-dinh-giot-2024-1c", "TH", 1, "phá ngoặc khử $xy$ (ý c)"),
            ("bai", "gk1-nghia-tan-2026-d1-I2", "TH", 1, "phá ngoặc, thu gọn"),
            ("bai", "gk1-ai-mo-2025-d3-II/b", "TH", 1, "phá ngoặc (thay Nguyễn Trường Tộ 1.1b nghiệm 13/18; 17/18, 10/12)"),
            ("bai", "ck1-hoang-liet-2025-1-2", "TH", 1, "bỏ mẫu hằng"),
            ("vd", "tl-cd1-3-tr6/a", "VD", 0, "Dạng 6 tài liệu chủ đề 1: đặt ẩn phụ $u=\\frac1x$, $v=\\frac1y$ (ví dụ cho dạng VD)"),
            ("bai", "gk1-ban-mai-2024-6T", "VD", 1, "ẩn phụ ở mẫu $\\frac1{x-1}$, $\\frac1{y+2}$; HS tự đặt ĐKXĐ"),
            ("bai", "gk1-nguyen-truong-to-2024-I5", "VD", 1, "ẩn phụ ở mẫu"),
        ],
        "btvn": [
            ("bai", "tl-pthpt2-7-tr3", "NB", 1, "hệ số của $-2x=13$"),
            ("bai", "tl-pthpt2-8-tr3", "NB", 1, "hệ số của $-y-1=0$"),
            ("bai", "tl-pthpt2-9-tr3", "NB", 1, "hệ số của $x-y+5=0$"),
            ("bai", "tl-pthpt2-10-tr3", "NB", 1, "cặp số là nghiệm của PT nào"),
            ("bai", "tl-pthpt2-11-tr3", "NB", 1, "cặp số không là nghiệm"),
            ("bai", "tl-pthpt2-12-tr3", "NB", 1, "cặp số là nghiệm"),
            ("bai", "tl-pthpt2-20-tr4", "NB", 1, "tìm $x_0$"),
            ("bai", "ctst-2-bt2", "NB", 2, "cặp số nào là nghiệm của mỗi PT"),
            ("bai", "cd-b2-vd7", "NB", 4, "chỉ ra hệ hai PT bậc nhất hai ẩn"),
            ("bai", "ctst-2-bt4", "NB", 1, "cặp số là nghiệm của hệ"),
            ("bai", "tl-pthpt2-15-tr3", "NB", 1, "cặp số là nghiệm của hệ (trắc nghiệm)"),
            ("bai", "tl-pthpt2-14-tr3", "NB", 1, "hệ số $a,b,c,a',b',c'$ của hệ"),
            ("bai", "gk1-lomonoxop-2026-C1", "NB", 1, "nhân hai vế một PT (đổi số so với lớp)"),
            ("bai", "cd-b2-bt2", "NB", 2, "kiểm tra nghiệm của hệ"),
            ("bai", "tl-cd1-5-tr8", "NB", 1, "trắc nghiệm nhận biết PT bậc nhất hai ẩn"),
            ("bai", "tl-cd1-6-tr8", "NB", 1, "trắc nghiệm nghiệm của PT"),
            ("bai", "ngoai:SGK CTST 8 tập 1 tr.30 Bài 2a, 2b", "NB", 2, "Viết điều kiện xác định của $\\frac{4x-1}{2x-6}$; $\\frac{x-10}{x+3y}$"),
            ("bai", "gk1-van-phuc-2024-1a", "TH", 1, "cộng"),
            ("bai", "ck1-hai-ba-trung-2024-I1b", "TH", 1, "cộng"),
            ("bai", "gk1-ngoc-lam-2025-T901-2", "TH", 1, "cộng"),
            ("bai", "ck1-hoai-duc-2024-1c", "TH", 1, "phá ngoặc khử $xy$"),
            ("bai", "gk1-den-lu-2025-II", "TH", 1, "phá ngoặc (ý b; ý a giải hệ cơ bản bỏ)"),
            ("bai", "gk1-ngo-sy-lien-2024-I2", "TH", 1, "bỏ mẫu (ý b)"),
            ("bai", "ck1-dong-da-2025-I2", "TH", 1, "phá ngoặc theo $x+y$, $x-y$"),
            ("bai", "gk1-ly-nam-de-2024-Id", "VD", 1, "ẩn phụ ở mẫu (ý d)"),
            ("bai", "gk1-da-tri-tue-2025-2", "VD", 1, "ẩn phụ ở mẫu (ý b)"),
        ],
    },
    {
        "so": 2,
        "ten": "Giải bài toán bằng cách lập hệ phương trình — quan hệ bậc nhất trực tiếp",
        "dang": "C1-06 (VD); kỹ thuật: số, đơn giá, phần trăm (giảm giá, lãi suất, vượt mức), hình học, chuyển động, liên môn",
        "quy": {"lop": 120, "btvn": 90},
        "lop": [
            ("bai", "cd-b3-vd8", "NB", 1, "MTCT tìm nghiệm của hệ (để giải nhanh hệ vừa lập)"),
            ("bai", "cd-b3-lt6", "NB", 1, "MTCT"),
            ("bai", "ctst-3-th3", "NB", 2, "MTCT (2 ý)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.46 Thực hành 2, Vận dụng 2a, 2b", "NB", 3, "12% của $x$ là 500; giá tivi sau khi giảm 15%; giá gốc điện thoại biết giá sau giảm 25%"),
            ("bai", "ngoai:SGK CTST 8 tập 2 tr.37 Thực hành 1a", "NB", 1, "lương cơ bản $x$ triệu, phụ cấp 3,5 triệu: lương mỗi tháng (bỏ ý b tháng Tết — nhiều bước, Thầy 10/12)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.47 Vận dụng 3a", "NB", 1, "gửi 10 000 000 đồng kì hạn 12 tháng lãi 6%: cả vốn lẫn lãi"),
            ("bai", "ngoai:SGK CTST 6 tập 1 tr.12 Bài 3", "NB", 1, "biểu diễn 1983; 2756; 2053 theo hàng (cấu tạo số, cho bài tìm số)"),
            ("bai", "ngoai:SGK CD 7 tập 2 tr.45 Bài 1", "NB", 1, "biểu thức nào biểu thị chu vi hình chữ nhật dài 5 cm, rộng 6 cm"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.20 Bài 2 (câu hỏi thứ nhất)", "NB", 1, "ô tô chạy 8 phút với 40 km/h: độ dài đoạn đường (bỏ câu vận tốc 5 phút — phụ thuộc câu đầu, Thầy 10/12)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.12 Bài 4a, 4b", "NB", 2, "15 phút, 20 phút chiếm bao nhiêu phần của một giờ"),
            ("bai", "ngoai:SGK CD 7 tập 2 tr.45 Bài 4a", "NB", 1, "biểu thức tiền mua $x$ kg, $y$ kg, $z$ kg nho theo đơn giá"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.47 Vận dụng 4", "NB", 1, "tỉ số phần trăm muối trong nước Biển Chết (175 g trong 500 g)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.50 Bài tập cuối chương 6, Câu hỏi trắc nghiệm 4", "NB", 1, "trắc nghiệm: giá trị $25\\%$ của $80$ (tính phần trăm của một số)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.50 Bài tập cuối chương 6, Bài tập tự luận 6b", "NB", 1, "mục tiêu 150 tỉ, đạt 159 tỉ: hoàn thành vượt mức bao nhiêu phần trăm (cho bài vượt mức $15\\%$)"),
            ("vd", "ctst-3-vd5", "TH", 0, "CTST: chọn ẩn, lập hệ, đối chiếu điều kiện (bài số lượng)"),
            ("bai", "gk1-thanh-cong-2024-II1", "TH", 1, "số có hai chữ số"),
            ("bai", "gk1-lang-thuong-2024-III", "TH", 1, "đơn giá bút chì, bút bi"),
            ("bai", "v10-so-hn-2026-III2", "TH", 1, "đề vào 10 Hà Nội 2026: hoa hồng, hoa cúc"),
            ("bai", "gk2-kieu-ky-2025-III2", "TH", 1, "thuê xe theo số chỗ"),
            ("bai", "gk2-nghia-tan-2025-III", "TH", 1, "calo bơi, chạy bộ (liên môn)"),
            ("vd", "tl-cd1-4-tr7", "TH", 0, "Dạng 7 tài liệu chủ đề 1: lãi suất hai khoản đầu tư"),
            ("bai", "v10-so-hn-minh-hoa-III1", "TH", 1, "đề minh hoạ Sở: lãi hai khoản đầu tư"),
            ("bai", "de-thi-thu-ha-noi-dong-da-tam-khuong-2025-III1", "TH", 1, "vượt mức: hai tổ may khẩu trang vượt $12\\%$, $8\\%$ (thay câu Chu Văn An đáp số 300/500 trùng Ví dụ 2 và bài vốn + lãi, Thầy 10/12)"),
            ("bai", "tl-cd1-10-tr8", "TH", 1, "chuyển động ngược chiều gặp nhau (trắc nghiệm)"),
            ("bai", "gk1-lomonoxop-2026-IV1", "TH", 1, "hình chữ nhật, chu vi"),
            ("vd", "cd-b3-bt6", "TH", 0, "CD: giảm giá hai mặt hàng (ví dụ cho bài giảm giá một lần — TH, Thầy 10/12)"),
            ("bai", "v10-so-hn-2025-III2", "TH", 1, "đề vào 10 Hà Nội 2025: giảm giá ba lô, máy tính (giảm giá một lần = TH, Thầy 10/12)"),
            ("bai", "ck1-dong-da-2025-III", "VD", 1, "vốn và lãi hai khoản đầu tư"),
            ("bai", "ck1-ha-dong-2025-3", "VD", 1, "đơn giá: vé biểu diễn gây quỹ"),
            ("mr", "ctst-3-vd6", "TH", 0, "MỞ RỘNG (ví dụ): cân bằng $P+O_2\\to P_2O_5$ bằng lập hệ — GV thích thì dạy"),
            ("mr", "ctst-3-th5", "TH", 1, "MỞ RỘNG: cân bằng $NO+O_2\\to NO_2$"),
            ("mr", "cd-b3-bt7", "VD", 1, "MỞ RỘNG: tìm $x$, $y$ cân bằng hai phản ứng của sắt"),
        ],
        "btvn": [
            ("bai", "ngoai:SGK CD 6 tập 2 tr.69 Bài 1d, 2d", "NB", 2, "40% của $\\frac{20}{9}$; tìm một số biết 30% của nó bằng 90"),
            ("bai", "ngoai:SGK CD 7 tập 2 tr.47 HĐ2a (ý thứ nhất)", "NB", 1, "biểu thức quãng đường ô tô đi trong $x$ giờ với 60 km/h (bỏ ý tổng diện tích — nhiều bước, lạc chương, Thầy 10/12)"),
            ("bai", "ngoai:SGK CD 7 tập 2 tr.70 Bài 10a", "NB", 1, "giảm giá $30\\%$, giá niêm yết $x$ đồng: biểu thức số tiền mua 1 bộ quần áo (cho bài giảm giá)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.12 Bài 5a, 5b", "NB", 2, "20 kg, 55 kg viết theo tạ, theo tấn"),
            ("bai", "ngoai:SGK CD 8 tập 1 tr.27 Bài 5a", "NB", 1, "số tiền sau 12 tháng gửi $a$ đồng lãi suất $x\\%$/năm"),
            ("bai", "ngoai:SGK CD 8 tập 1 tr.59 Bài 5", "NB", 2, "tiền lãi $y$ theo lãi suất $r\\%$/năm khi gửi 10 triệu; tính khi $r=5,6$"),
            ("bai", "ck1-tan-trieu-2025-3.1", "TH", 1, "số có hai chữ số"),
            ("bai", "gk1-giang-vo-2025-II1", "TH", 1, "kế hoạch nhỏ: hai lớp thu gom giấy"),
            ("bai", "gk1-ngoc-lam-2025-T902-3.2", "TH", 1, "đơn giá xoài, cam"),
            ("bai", "de-thi-thu-ha-noi-dong-da-be-van-dan-2025-de02-III1", "TH", 1, "vé xiếc người lớn, trẻ em"),
            ("bai", "gk2-kieu-ky-2025-III1", "TH", 1, "lãi hai khoản đầu tư"),
            ("bai", "gk1-nghia-tan-2025-II2", "TH", 1, "giảm giá mua online"),
            ("bai", "gk2-ngoc-lam-2024-T901-III", "TH", 1, "năng suất hai tổ sản xuất"),
            ("bai", "tl-cd1-13-tr9", "TH", 1, "luyện thép chứa niken (trắc nghiệm)"),
            ("bai", "ck1-chuong-my-2024-2", "TH", 1, "hai xe ngược chiều gặp nhau (ngân hàng gắn VD; thay tl-gbtlhpt-43 đáp số 140/3, 10/12)"),
            ("bai", "ctst-3-bt6", "TH", 1, "năng suất lúa giống mới, cũ"),
            ("bai", "gk1-ai-mo-2025-d2-III2", "TH", 1, "siêu thị điện máy giảm giá (giảm giá một lần = TH, Thầy 10/12)"),
            ("bai", "ck1-ngoc-lam-2025-902-III", "TH", 1, "hình chữ nhật đổi kích thước, diện tích tăng (thêm cho đủ quỹ BTVN, khác khuôn, Thầy 10/12)"),
            ("bai", "ck1-giang-bien-2025-de02-3a", "VD", 1, "thuê xe chở đại biểu"),
        ],
    },
    {
        "so": 3,
        "ten": "Giải bài toán bằng cách lập hệ phương trình — làm chung, làm riêng",
        "dang": "C1-07 (VD, ẩn là thời gian, đặt ẩn phụ $\\frac1x$); TH ôn năng suất, chuyển động của C1-06",
        "quy": {"lop": 120, "btvn": 90},
        "lop": [
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.26 Câu hỏi trắc nghiệm 1", "NB", 1, "phép tính phân số nào đúng (cộng, trừ khác mẫu; nhân; chia)"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.18 Bài 3", "NB", 1, "vòi I mỗi giờ chảy $\\frac17$ bể, vòi II $\\frac15$ bể: cả hai vòi mỗi giờ được mấy phần bể"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.9 Bài 3", "NB", 1, "máy bơm I bơm đầy bể trong 3 giờ, máy bơm II hút hết nước trong 5 giờ: phân số biểu thị lượng nước mỗi máy bơm được sau 1 giờ"),
            ("bai", "ngoai:SGK CD 6 tập 2 tr.38 Bài 7", "NB", 1, "tháng Giêng đạt $\\frac38$, tháng Hai $\\frac27$ kế hoạch Quý I: tháng Ba phải đạt mấy phần kế hoạch"),
            ("bai", "ngoai:SGK CTST 6 tập 2 tr.12 Bài 4c, 4d", "NB", 2, "45 phút, 50 phút chiếm bao nhiêu phần của một giờ"),
            ("bai", "ngoai:SGK CD 8 tập 2 tr.45 Luyện tập 1", "NB", 2, "chạy $x$ phút với 150 m/phút: quãng đường; chạy 1 800 m trong $x$ phút: tốc độ"),
            ("bai", "ngoai:SGK CTST 8 tập 2 tr.9 Bài 5", "NB", 1, "$t=\\frac{20}{v}$ (quãng đường 20 km): tính $t$ khi $v$ bằng 10; 20; 40; 80"),
            ("bai", "ngoai:SGK CD 8 tập 1 tr.47 Ví dụ 6a, 6b", "NB", 2, "ca nô xuôi 20 km, dòng nước 3 km/h: thời gian xuôi dòng, ngược dòng theo $x$"),
            ("vd", "cd-b3-bt4", "VD", 0, "CD: ca nô xuôi dòng, ngược dòng (ngân hàng gắn VD; làm ví dụ mở nhóm TH chuyển động)"),
            ("bai", "ck1-duc-giang-2025-III2", "TH", 1, "ca nô xuôi, ngược khúc sông AB (thay tl-gbtlhpt-47 số liệu mâu thuẫn, 10/12)"),
            ("bai", "tl-gbtlhpt-44-tr13", "TH", 1, "ô tô đi hai đoạn đường (thay tl-gbtlhpt-50 nghiệm lẻ, 10/12)"),
            ("bai", "tl-gbtlhpt-31-tr11", "TH", 1, "hai ô tô gặp nhau, một xe đi sớm"),
            ("bai", "tl-gbtlhpt-27-tr10", "TH", 1, "xe tải và xe du lịch, xuất phát lệch giờ"),
            ("bai", "tl-gbtlhpt-29-tr10", "TH", 1, "xe khách và ô tô con đuổi kịp"),
            ("bai", "ctst-3-bt5", "TH", 1, "năng suất hai tổ may áo (bậc nhất trực tiếp)"),
            ("bai", "ctst-cc-tl14", "TH", 1, "năng suất hai tổ lắp ráp"),
            ("bai", "de-thi-thu-ha-noi-cau-giay-2025-III2", "TH", 1, "kế hoạch 600 sản phẩm, vượt mức"),
            ("bai", "ck1-ngo-gia-tu-2025-III", "TH", 1, "kế hoạch 350 dụng cụ, vượt mức"),
            ("vd", "tl-gbtlhpt-60-tr17", "VD", 0, "tài liệu: hai đội làm chung 8 giờ (ví dụ cho dạng VD)"),
            ("bai", "gk1-hoang-hoa-tham-2025-II2", "VD", 1, "vòi nước, đặt ẩn phụ (Thầy 10/12: TH đổi thành VD, làm ngay sau ví dụ 2)"),
            ("bai", "ck1-duc-giang-2025-III1", "VD", 1, "hai đội xe chở cát"),
            ("bai", "gk1-da-tri-tue-2025-3", "VD", 1, "hai vòi nước, 4 giờ 48 phút"),
            ("bai", "gk1-trung-vuong-2026-II1", "VD", 1, "làm chung 6 ngày, người thứ nhất làm trước"),
        ],
        "btvn": [
            ("bai", "ngoai:SGK CD 6 tập 2 tr.33 Bài 4a", "NB", 2, "2 giờ 15 phút, 10 giờ 20 phút viết dưới dạng hỗn số với đơn vị là giờ"),
            ("bai", "ngoai:SGK CTST 7 tập 2 tr.20 Bài 9", "NB", 1, "tàu lửa đi 200 km với vận tốc $v$ trong thời gian $t$: chứng tỏ $v$, $t$ tỉ lệ nghịch, tính $t$ theo $v$"),
            ("bai", "tl-gbtlhpt-32-tr11", "TH", 1, "xe con và xe tải đi ngược chiều"),
            ("bai", "tl-gbtlhpt-42-tr12", "TH", 1, "đường sông và đường bộ"),
            ("bai", "tl-gbtlhpt-26-tr9", "TH", 1, "vận tốc dự định, đến sớm, đến muộn (thay tl-gbtlhpt-41 AB = 2560/19, 10/12)"),
            ("bai", "ctst-cc-tl16", "TH", 1, "luyện thép chứa carbon"),
            ("bai", "gk2-ngoc-lam-2025-T901-III", "TH", 1, "mua máy hút ẩm và quạt (giảm giá)"),
            ("bai", "tl-gbtlhpt-28-tr10", "TH", 1, "ô tô đuổi theo xe máy"),
            ("bai", "tl-gbtlhpt-40-tr12", "TH", 1, "ô tô đến chậm so với dự kiến"),
            ("bai", "ck1-ngoi-sao-2024-3", "VD", 1, "hai đội làm đường 24 ngày"),
            ("bai", "gk1-giang-vo-2024-II1", "VD", 1, "hai công nhân làm chung 4 ngày"),
            ("bai", "ck1-ai-mo-2025-III1", "VD", 1, "hai người thợ quét sơn"),
            ("bai", "ck1-ngo-si-lien-2024-6a", "VD", 1, "hai người thợ làm chung 12 giờ (thay Mỹ Đình 2 trùng số liệu Bài 17, 10/12)"),
        ],
    },
    {
        "so": 4,
        "ten": "Ôn tập chương I + kiểm tra chương",
        "dang": "ôn C1-01 → C1-07",
        "quy": {"lop": 57, "btvn": 90},
        "kt": True,
        "lop": [
            ("bai", "tl-pthpt2-13-tr3", "NB", 1, "hệ nào không phải hệ bậc nhất hai ẩn"),
            ("bai", "ctst-cc-tn4", "NB", 1, "PT nào không phải bậc nhất hai ẩn"),
            ("bai", "ctst-2-th2", "NB", 2, "nghiệm của PT; tìm $y_0$ (ý a, b)"),
            ("bai", "cd-b2-bt1", "NB", 2, "cặp số nào là nghiệm của mỗi PT"),
            ("bai", "tl-pthpt2-3-tr1", "NB", 1, "chỉ ra hệ hai PT bậc nhất hai ẩn"),
            ("bai", "gk1-thach-ban-2024-I", "NB", 2, "kiểm tra cặp số là nghiệm của PT (1), của hệ"),
            ("bai", "cd-b2-vd8", "NB", 2, "cặp số nào là nghiệm của hệ"),
            ("bai", "ngoai:SGK CD 8 tập 1 tr.37 Bài 1b", "NB", 1, "Viết điều kiện xác định của $\\frac{4x}{x^2+16}$"),
            ("bai", "gk1-nguyen-cong-tru-2024-1c", "TH", 1, "giải hệ (ý c)"),
            ("bai", "gk1-tung-thien-2026-2", "TH", 1, "phá ngoặc (ý b)"),
            ("bai", "gk1-xuan-phuong-2024-3", "TH", 1, "lập hệ: hai lớp trồng cây"),
            ("bai", "gk2-nam-tu-liem-2025-III", "TH", 1, "lập hệ: trái phiếu và tiết kiệm"),
            ("bai", "gk1-thanh-cong-2025-III1", "VD", 1, "làm chung: hai vòi nước 12 giờ"),
        ],
        "btvn": [
            ("bai", "ctst-2-bt1", "NB", 4, "PT nào bậc nhất hai ẩn, hệ số"),
            ("bai", "cd-b2-vd4/a", "NB", 1, "chứng tỏ cặp số là nghiệm của $x+0y=2$"),
            ("bai", "cd-b2-vd5/a", "NB", 1, "chứng tỏ cặp số là nghiệm của $0x+2y=4$"),
            ("bai", "cd-b2-vd6/a", "NB", 1, "chứng tỏ cặp số là nghiệm của $2x+y=4$"),
            ("bai", "ctst-2-vd2", "NB", 1, "cặp số nào là nghiệm"),
            ("bai", "ctst-2-vd4", "NB", 3, "hệ nào là hệ bậc nhất hai ẩn"),
            ("bai", "tl-pthpt2-1-tr1", "NB", 1, "chỉ ra PT bậc nhất hai ẩn"),
            ("bai", "cd-b2-lt2", "NB", 1, "nêu hai nghiệm của PT"),
            ("bai", "cd-b2-lt3", "NB", 1, "cho ví dụ về hệ hai PT bậc nhất hai ẩn"),
            ("bai", "gk1-le-quy-don-duong-noi-2026-II", "TH", 1, "phá ngoặc (ý b)"),
            ("bai", "gk1-ngoc-thuy-2025-II", "TH", 1, "phá ngoặc (ý 2)"),
            ("bai", "ck1-giang-vo-2025-III", "TH", 1, "lập hệ: ủng hộ miền Trung"),
            ("bai", "ck1-hai-ba-trung-2024-I2", "TH", 1, "lập hệ: vé bóng đá"),
            ("bai", "gk1-dich-vong-hau-2025-II1", "TH", 1, "lập hệ: sách giảm giá"),
            ("bai", "gk1-ba-dinh-2026-III", "TH", 1, "lập hệ: phần thưởng chi đội"),
            ("bai", "gk1-le-quy-don-2024-III1", "TH", 1, "lập hệ: tỉ lệ đỗ tuyển sinh"),
            ("bai", "ck2-pgd-ha-dong-2024-III1", "TH", 1, "lập hệ: giảm giá quạt trần, tivi"),
            ("bai", "gk2-nhat-tan-2025-III1", "TH", 1, "lập hệ: vượt mức $15\\%$"),
            ("bai", "gk1-le-quy-don-2025-1", "VD", 1, "ẩn phụ $\\frac1x$, $\\frac1y$ (ý b)"),
            ("bai", "gk1-tam-hiep-2025-3.2", "VD", 1, "làm chung: hai đội kỹ thuật 6 giờ"),
        ],
    },
]

# Đề kiểm tra chương 90′ (Thầy 10/12: dựng lại thay đề 45′ cũ tự soạn). Khuôn ch.VI: NB 4 · TH 4 · VD 2 điểm,
# xếp dễ → khó, 100% câu ngân hàng, không trùng câu của 4 phiếu. (câu, mã, mức, điểm, phút, ghi chú)
DE_KT = [
    ("Câu 1", "sgk-1.20", "NB", 0.5, 2, "trắc nghiệm: đường thẳng $4x-3y=-1$ đi qua hai điểm nào (thay câu trùng ý Câu 5, 10/12)"),
    ("Câu 2", "tl-pthpt2-18-tr4", "NB", 0.5, 2, "trắc nghiệm: tập nghiệm của $0x-4y=3$ biểu diễn bởi đường nào"),
    ("Câu 3", "ngoai:SGK CTST 8 tập 1 tr.27 Thực hành 2a, 2b", "NB", 0.5, 2, "trả lời ngắn: điều kiện xác định của phân thức (cho Câu 9 ẩn ở mẫu; thay câu cùng chủ đề Câu 2, 10/12)"),
    ("Câu 4", "cd-bt-c1-2", "NB", 0.5, 2, "trắc nghiệm: nghiệm của hệ"),
    ("Câu 5", "gk1-phuc-loi-2024-1.1", "NB", 1.0, 5, "PT nào là bậc nhất hai ẩn $x$, $y$ (6 ý; thay Ví dụ SGK, 10/12)"),
    ("Câu 6a", "tl-pthpt2-26-tr6", "NB", 0.5, 3, "cặp số nào là nghiệm của hệ $x+2y=1$, $3x-2y=3$ (thay Ví dụ SGK, 10/12)"),
    ("Câu 6b", "gk1-ngo-gia-tu-2024-1d", "TH", 0.5, 5, "giải hệ $x+y=2$, $x+3y=6$ (ý d)"),
    ("Câu 7a", "ck1-quoc-oai-2024-1.1a", "TH", 1.0, 8, "phá ngoặc khử $xy$"),
    ("Câu 7b", "gk1-nguyen-truong-to-2026-1.1a", "TH", 1.0, 8, "bỏ mẫu hằng"),
    ("Câu 8", "gk1-tung-thien-2026-3.2", "TH", 2.0, 16, "lập hệ: từ điển và máy tính cầm tay"),
    ("Câu 9", "gk1-dich-vong-hau-2025-I4", "VD", 1.0, 12, "ẩn phụ ở mẫu (thay Ngô Sỹ Liên nghiệm 19/7; −2/3, 10/12)"),
    ("Câu 10", "gk1-dong-ngac-2026-II2", "VD", 1.0, 15, "làm chung: làm chung 4 ngày rồi đội I đi làm việc khác"),
]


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
        "# Khung chương I 9C (Đại số) theo luật 30/11 — bản 10/12/2026, chờ Thầy duyệt\n",
        "Sinh bởi `scripts/khung_ch1_9c_luat_30_11.py`. Thầy chốt 10/12: 4 phiếu = P1 giải hệ (đích VD đặt ẩn phụ) · "
        "P2 lập hệ trực tiếp (+ mở rộng cân bằng PT hoá học, không tính giờ) · P3 làm chung – làm riêng · "
        "P4 ôn tập + kiểm tra chương. Câu \"lập PT hoặc hệ\" giải được một ẩn: nhận nếu giải được theo kiểu lập hệ.\n",
        "Luật áp: hết NB → hết TH → VD; mỗi bài một mức; TH và VD chỉ có đề; điền khuyết chỉ ở ví dụ; NB nhắc kiến thức "
        "chung, không cắt bước của bài sau, **không lấy SGK KNTT**; không tự soạn (câu NB ngoài ngân hàng ghi sách, trang, số bài; đã soi ảnh trang); mỗi đề gốc một lần trong cả chương (máy kiểm). "
        "Phút/thẻ: lớp NB 1,5 · TH 6 · VD 12; BTVN NB 1,3 · TH 5,2 · VD 10,4. Quỹ: lớp 120′ (P4: 57′ vì kiểm tra 90′ "
        "như ch.VI), BTVN 90′, ví dụ ≤ 45′.\n",
        "Mã câu là mã ngân hàng `inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json` (tab \"Phân dạng Ch.I lớp 9C\"); "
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
    kt = ["## Đề kiểm tra chương I (90′, `theme: de_thi`, thay đề 45′ cũ tự soạn)\n",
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
    soi = ["## Câu cần Thầy soi cách đặt câu hỏi\n",
           "Khung **không còn câu tự soạn**: mọi câu có nguồn (ngân hàng hoặc SGK CD/CTST lớp 6–8, đã mở ảnh trang). "
           "Những câu dưới đây có nguồn nhưng thuộc kiểu Thầy từng dặn cần cân nhắc, em đưa lên để Thầy soi:\n",
           "1. **Kiểu \"gọi $x$ … viết biểu thức theo $x$\"** (luật NB 05/12 cấm khi cắt từ một đề lập phương trình; ở đây là "
           "bài SGK lớp 8 đứng riêng, ch.VI đã dùng SGK9-1 2.5a cùng kiểu): CD 8-1 tr.43 Bài 5, 6, 7 · CD 8-1 tr.49 Bài 4 · "
           "CD 8-1 tr.47 Ví dụ 6 · CD 8-2 tr.45 Luyện tập 1 · CTST 8-2 tr.37 Ví dụ 1, Thực hành 1 · CD 7-2 tr.47 HĐ2a · CD 8-1 tr.27 Bài 5a, tr.59 Bài 5.",
           "2. **Ví dụ, hoạt động SGK dùng làm câu NB** (HS có thể đã gặp ở lớp 8): CD 8-1 tr.47 Ví dụ 6 · CTST 8-2 tr.37 Ví dụ 1 · CD 7-2 tr.47 HĐ2a.",
           "3. **Gần kiến thức, không trúng hẳn:** CTST 6-1 tr.12 Bài 3 (cấu tạo số 4 chữ số, cho bài tìm số có hai chữ số) · "
           "CTST 7-2 tr.40 Bài 1a (nhân đa thức một biến, cho bài phá ngoặc hai ẩn).",
           "4. **Ngân hàng gắn mức khác khung:** ví dụ ca nô `cd-b3-bt4` (ngân hàng VD) dùng làm ví dụ mở nhóm TH chuyển động P3; "
           "các câu giải hệ cơ bản đề thi gắn NB, khung xếp TH (đủ bước, không phải một bước).",
           "5. **Ô bỏ vì không có câu nguyên văn** (ví dụ mẫu đã dạy): rút một ẩn (P1), khử mẫu hằng (P1), chọn cách đặt ẩn phụ (P1), "
           "khối lượng riêng (P2), điều kiện của ẩn thời gian (P3). Vì vậy NB P2, P3 dưới mốc 40.\n"]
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
