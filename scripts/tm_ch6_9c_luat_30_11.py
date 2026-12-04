#!/usr/bin/env python3
"""Thuyết minh chương VI 9C (Đại số) — dựng lại theo luật 30/11 (Thầy duyệt khung + bảng nguồn NB 04/12/2026).

Khung:  outputs/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/ke-hoach-refactor-chuong-vi/KHUNG-CHUONG-VI-LUAT-30-11.md
Nguồn NB: cùng thư mục, NGUON-NB-CHUONG-VI.md (thang 4 bậc: nguyên văn → có nguồn → [ĐỔI SỐ] → [TỰ SOẠN]).

- Thứ tự dòng, mức, số thẻ: lấy từ scripts/khung_ch6_9c_luat_30_11.py (một bài một dòng; ví dụ đi chung dòng
  với bài đứng sau nó; ví dụ "cho dạng VD" đi với bài VD đầu tiên).
- Mô tả dòng: đề bài cũ trong seed (bỏ ý mức thấp), hoặc câu mới theo bảng nguồn (OVR).
- Mã nguồn: REFS (đã soát tay với chon-cau.json; scripts/noi_ma_khung_ch6_9c.py để tra).

  .venv/bin/python scripts/tm_ch6_9c_luat_30_11.py [--ghi]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from khung_ch6_9c_luat_30_11 import PHIEU as KHUNG, V  # noqa: E402
from noi_ma_khung_ch6_9c import bai_cu  # noqa: E402

OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/thuyet-minh.json")
CU = Path("storage/thung-rac/2026-12-04-chuong-06-9c/seed-truoc-dung-lai-luat-30-11/thuyet-minh.json")

DS = r"\textbf{[ĐỔI SỐ]}"
TS = r"\textbf{[TỰ SOẠN]}"

# Ví dụ: (phiếu, thứ tự ví dụ trong khung) -> (số ví dụ tính giờ, mã, gắn với bài số mấy)
VIDU = {
    1: [(2, ["sgk-b19-vd1"], 1), (2, ["sgk-b19-vd2", "sgk-b19-vd3"], 6), (4, ["sgk-b19-vd5", "sgk-b19-vd6"], 21),
        (2, ["gk1-giang-vo-2024-Ia", "gk1-nguyen-du-2025-1-3"], 25), (2, ["tl-ptb2-07-tr5"], 25),
        (1, ["tl-ptb2-14-tr6"], 28), (1, ["ck2-hai-ba-trung-2024-III2"], 29)],
    2: [(2, ["sgk-b20-vd1"], 1), (2, ["sgk-ltc2-vd1", "sgk-6.35"], 23), (2, ["v10-ly-thuong-kiet-2025-III3"], 25),
        (1, ["v10-nguyen-truong-to-2025-III3"], 27), (2, ["v10-quang-trung-2025-III3"], 28),
        (1, ["ck2-phuc-dong-2024-902-III2"], 29), (1, ["v10-be-van-dan-2025-III3"], 31)],
    # Phiếu 3: ví dụ mức VD (theo chon-cau) tính giờ ở dòng VD, dù đứng trước nhóm bài TH của nó.
    3: [[(1, ["tl-viete-40-tr6"], 22), (1, ["tl-viete-35-tr6"], 31)], (1, ["tl-viete-38-tr6"], 31),
        (1, ["ck2-van-dien-2024-III2"], 30), (1, ["tl-viete-67-tr11"], 30), (1, ["v10-tho-loc-l5-2025-III3"], 30)],
    4: [(1, ["sgk-b21-vd1"], 19), (1, ["v10-thai-thinh-2025-III2"], 20), (1, ["sgk-b21-lt1"], 21),
        (1, ["sgk-b21-vd2"], 22), (1, ["gk1-nguyen-binh-khiem-2025-II2-md902"], 24), (1, ["ck1-cau-dien-2025-3b"], 27),
        (1, ["gk2-le-ngoc-han-2025-III1"], 28)],
    5: [(1, ["v10-dong-da-de18-2025-III3"], 14), (1, ["ck2-nghia-tan-2025-III2"], 15), (2, ["sgk-b21-hd1"], 16),
        (1, ["ck2-le-hong-phong-2025-IV"], 17)],
}

# Mã nguồn từng bài (số bài MỚI theo khung). NB được để trống (luật 30/11), TH/VD bắt buộc có.
REFS = {
    1: {1: ["sgk-b19-tl1"], 2: ["sgk-b19-tt1"], 3: ["sgk-6.41"], 4: ["sgk-6.8"], 5: ["sgk-6.10"], 6: ["ck2-phan-dinh-phung-2025-TN2"],
        7: ["gk1-thach-ban-2024-IIa", "sgk-b19-lt3", "gk1-nghia-tan-2025-I1b"], 15: ["sgk-6.24", "tl-viete-47-tr8"],
        21: ["ck2-hat-mon-2025-II1"], 22: ["ck2-ba-dinh-2024-II2"], 23: ["gk2-phan-dinh-giot-2024-2"],
        24: ["gk2-dong-anh-2025-12"], 25: ["ck2-cau-dien-2025-III2"], 26: ["v10-tam-khuong-2025-III3"],
        27: ["tl-ptb2-16-tr6"], 28: ["gk2-phan-dinh-giot-2024-33"], 29: ["ck2-xuan-dinh-2025-III2"],
        30: ["gk2-nguyen-truong-to-2025-2"],
        31: ["sgk-b19-lt1"], 32: ["sgk-b20-hd3"], 33: ["sgk-b19-lt2", "sgk-6.9"], 34: ["sgk-b20-vd2"],
        38: ["gk1-thanh-cong-2025-II2"], 39: ["gk2-ban-mai-2025-6a"], 40: ["gk2-tay-mo-3-2025-II"],
        41: ["ck2-be-van-dan-2025-III2"], 42: ["gk2-ban-mai-2025-6b"], 43: ["gk1-thach-ban-2024-IIc"],
        44: ["gk1-giang-vo-2024-Ib"], 45: ["tl-ptb2-08-tr6"], 46: ["tl-ptb2-18-tr6"], 47: ["gk2-cau-dien-2025-32"],
        48: ["v10-thanh-oai-l1-2024-III2"]},
    2: {1: ["sgk-b20-tl1"], 3: ["sgk-6.23"], 4: ["ck2-gia-lam-2024-III2"], 5: ["tl-viete-58-tr11"], 18: ["sgk-b20-vd3"],
        23: ["gk2-co-dong-2024-III2"], 24: ["ck2-thang-long-2025-III3"], 25: ["v10-cau-giay-lan1-2026-III3"],
        26: ["ck2-ba-dinh-2024-II3"], 27: ["v10-thai-thinh-2025-III3"], 28: ["v10-thai-thinh-2025-III3-md2"],
        29: ["so-hn-minhhoa-III3"], 30: ["ck2-thai-thinh-2025-III2"], 31: ["ck2-hoai-duc-2024-III2"],
        32: ["ck2-lomonoxop-2024-III2"],
        35: ["sgk-b20-lt1"], 36: ["tl-viete-01-tr1"], 37: ["sgk-6.34"], 38: ["tl-viete-60-tr11"],
        45: ["ck2-chu-van-an-dn-2025-2"], 46: ["v10-thai-thinh-2026-III3"], 47: ["gk2-nguyen-du-2024-32"],
        48: ["v10-to-vinh-dien-2025-III3"], 49: ["ck2-phuc-loi-2024-3-2"], 50: ["v10-tho-loc-l3-2025-III3"],
        51: ["ck2-dai-ang-2025-III2"], 52: ["gk2-dong-anh-2025-33"], 53: ["gk2-mai-dich-2024-32"],
        54: ["v10-thanh-oai-l2-2025-III3"]},
    3: {13: ["sgk-b20-hd4"], 15: ["sgk-b19-lt5"],
        22: ["gk2-ba-dinh-2024-III2"], 23: ["gk2-mai-dich-2025-32"], 24: ["v10-quoc-oai-l1-2024-3.2"],
        25: ["gk2-cau-giay-2024-II3"], 26: ["ck2-phuc-dong-2025-III2"], 27: ["gk2-trung-vuong-2025-III2"],
        28: ["v10-cum-thcs-cong-lap-2026-III3"], 29: ["v10-luyen-de-8-2025-III3"], 30: ["so-hn-2025-III3"],
        31: ["so-hn-2026-III3"],
        39: ["v10-luyen-de-17-2025-III3"], 40: ["ck2-phuc-dong-2024-901-III2"], 41: ["v10-luyen-de-20-2025-III3"],
        42: ["ck2-trung-vuong-2025-III3"], 43: ["tl-viete-24-tr4"], 44: ["tl-viete-37-tr6"], 45: ["tl-viete-21-tr4"]},
    4: {19: ["sgk-6.15"], 20: ["so-hn-minhhoa-III2"], 21: ["gk2-ba-dinh-2024-III1"], 22: ["v10-dong-da-de18-2025-III2"],
        23: ["sgk-6.31"], 24: ["gk2-nguyen-du-2024-22"], 25: ["ck2-lomonoxop-2025-III2"],
        26: ["v10-ung-hoa-lan3-2025-III2"], 27: ["v10-quoc-oai-l2-2024-2.1"], 28: ["v10-tu-lap-2026-III2"],
        36: ["sgk-6.13"], 37: ["sgk-6.28"], 38: ["v10-cat-linh-2025-III1"], 39: ["gk1-son-dong-2024-22"],
        40: ["v10-phuong-mai-2025-III2"], 41: ["ck2-thai-thinh-2025-III1"], 42: ["v10-thai-thinh-2025-III2-md2"],
        43: ["gk2-tay-mo-3-2025-III1"], 44: ["v10-tho-loc-l5-2025-III2"], 45: ["v10-khuong-thuong-2025-III2"]},
    5: {1: ["sgk-6.42"], 5: ["sgk-6.44"],
        14: ["gk2-duc-giang-2025-III2"], 15: ["gk2-le-ngoc-han-2024-III2"], 16: ["sgk-6.51"], 17: ["ck2-ha-dong-2024-III2"],
        26: ["gk2-cau-dien-2025-31"], 27: ["gk1-ngo-sy-lien-2024-I1a"], 28: ["v10-thinh-quang-2025-III3"],
        29: ["v10-luyen-de-23-2025-III3"], 30: ["ck2-nguyen-du-2025-III3"], 31: ["v10-phuong-mai-2025-III3"],
        32: ["v10-luyen-de-5-2025-III3"], 33: ["gk2-nghia-tan-2024-II"], 34: ["sgk-6.52"],
        35: ["gk2-nghia-tan-2024-III2"], 36: ["gk2-tay-mo-3-2025-III2"]},
}

# Câu NB theo bảng nguồn 04/12 (đè mô tả lấy từ seed cũ). (phiếu, bài) -> (mô tả, số thẻ mới hoặc None)
S1 = "S1 (Chủ đề 4)"
S2 = "S2 (Chủ đề 5)"
OVR = {
    # ---- Phiếu 1
    (1, 1): (r"Tròn nói: ``Phương trình (ẩn $x$) $mx^2+2x+1=0$ ($m$ là một số cho trước) là một phương trình bậc hai "
             r"với $a=m$, $b=2$, $c=1$''. Ý kiến của em thế nào? (nguyên văn SGK Bài 19, Tranh luận; Thầy chốt 04/12 "
             r"thay câu tự soạn)", None),
    (1, 2): (r"Anh Pi hỏi: có thể nói gì về nghiệm của phương trình bậc hai nếu $a$ và $c$ trái dấu? "
             r"(nguyên văn SGK Bài 19, Tranh luận)", None),
    (1, 5): (r"Không cần giải phương trình, xác định hệ số, tính biệt thức rồi cho biết số nghiệm "
             r"(trả lại đúng lời SGK 6.10)", None),
    (1, 8): (r"Trắc nghiệm: công thức hai nghiệm phân biệt khi $\Delta>0$ là: " + TS, None),
    (1, 9): (r"Trắc nghiệm: công thức nghiệm kép khi $\Delta=0$ là: " + TS, None),
    (1, 10): (r"Cho phương trình $4x^2-4x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho? "
              r"" + DS + r" (câu mẫu: " + S2 + r", trắc nghiệm Câu 1)", None),
    (1, 11): (r"Phương trình $x^2-7x+m=0$ ($m$ là tham số) nhận $x=2$ là nghiệm thì giá trị $m$ là: "
              + DS + r" (câu mẫu: " + S2 + r", trắc nghiệm Câu 2)", None),
    (1, 12): (r"Cho phương trình $x^2-2(m+1)x+m^2-3=0$. Giải phương trình với $m=0$. "
              + DS + r" (câu mẫu: GK2 Nguyễn Trường Tộ 2025--2026, ý a)", None),
    (1, 13): (r"Trắc nghiệm: phương trình nào luôn có hai nghiệm phân biệt với mọi giá trị của $m$? " + TS, None),
    (1, 14): (r"Cho phương trình $x^2-(m+1)x+m=0$ ($m$ là tham số). Chứng tỏ phương trình luôn có hai nghiệm "
              r"$x_1$; $x_2$ với mọi $m$. " + DS + r" (câu mẫu: " + S2 + r", Bài 7a)", None),
    (1, 16): (r"Trắc nghiệm: điều kiện của $m$ để phương trình có hai nghiệm phân biệt; các giá trị của $m$ để phương "
              r"trình có nghiệm kép (nguyên văn " + S2 + r", trắc nghiệm Câu 3, Câu 4)", None),
    (1, 17): (r"Điền vào chỗ trống để được hằng đẳng thức (nguyên văn SGK Toán 8 tập một, 2.2c, 2.2d)", None),
    (1, 18): (r"Giải bất phương trình bậc nhất một ẩn (nguyên văn SGK Toán 9 tập một, 2.16c, 2.16d)", None),
    (1, 19): (r"Cho phương trình $x^2-(m-1)x-m=0$. Chứng tỏ phương trình luôn có nghiệm với mọi $m$ "
              r"(nguyên văn " + S2 + r", Bài 7a)", None),
    (1, 20): (r"Viết $x^2+4x+4$ dưới dạng bình phương của một tổng (nguyên văn SGK Toán 8 tập một, 2.4a)", None),
    (1, 24): (r"Giải các phương trình: (1) $6x^2-4x-1=0$, (2) $x^2-\sqrt{3}\,x+\sqrt{3}-1=0$ "
              r"(giữ hai ý giải phương trình; bỏ câu dẫn tính $a+b+c$)", None),
    (1, 34): (r"Bằng cách nhẩm nghiệm, hãy giải các phương trình: ý a, b nguyên văn SGK Bài 20, Ví dụ 2; "
              r"ý c, d, e " + DS + " (cùng lời SGK)", None),
    (1, 36): (r"Cho phương trình $x^2+x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho? "
              + DS + r" (câu mẫu: " + S2 + r", trắc nghiệm Câu 1)", None),
    (1, 37): (r"Các giá trị của $m$ để $x^2-2mx+m+2=0$ có nghiệm kép là: \ldots; điều kiện của $m$ để "
              r"$x^2-2x+m=0$ có hai nghiệm phân biệt là: \ldots " + DS
              + r" (câu mẫu: " + S2 + r", trắc nghiệm Câu 4, Câu 3)", None),
    # ---- Phiếu 2
    (2, 1): (r"Bạn nói: ``Không cần giải, tớ biết ngay tổng và tích hai nghiệm của phương trình $x^2-x+1=0$''. "
             r"Ý kiến của em thế nào? (nguyên văn SGK Bài 20, Thử thách nhỏ)", None),
    (2, 2): (r"Trắc nghiệm: $x_1^2+x_2^2$ viết theo $x_1+x_2$ và $x_1x_2$ là: " + TS, None),
    (2, 4): (r"Cho phương trình $x^2+3x-5=0$. Chứng minh rằng phương trình có hai nghiệm phân biệt $x_1$, $x_2$. "
             r"Tính $x_1+x_2-x_1x_2$ (về đúng đề gốc HK2 Gia Lâm 2024--2025, bỏ 3 ý dẫn)", None),
    (2, 5): (r"Tìm $m$ để phương trình $x^2+4x+m=0$ có hai nghiệm trái dấu (nguyên văn tài liệu Viète)", None),
    (2, 6): (r"Cho phương trình $x^2-6x+m=0$. Biết phương trình có một nghiệm $x=3-\sqrt2$. Tìm nghiệm còn lại. "
             + DS + r" (câu mẫu: GK2 Lê Ngọc Hân 2024--2025, ý a)", 1),
    (2, 11): (r"Quy đồng mẫu rồi cộng: $\dfrac1{x_1-4}+\dfrac1{x_2-4}$ " + TS, None),
    (2, 12): (r"Viết bốn biểu thức theo $x_1+x_2$ và $x_1x_2$ " + TS, None),
    (2, 13): (r"Không giải phương trình, chứng minh phương trình $3x^2-5x-1=0$ có hai nghiệm phân biệt và tính tổng, "
              r"tích các nghiệm đó. " + DS + r" (câu mẫu: tài liệu Viète, Dạng 1)", None),
    (2, 14): (r"Trắc nghiệm: tổng hai nghiệm của phương trình (nguyên văn " + S2 + r", trắc nghiệm Câu 5, Câu 6)", None),
    (2, 15): (r"Cho phương trình $x^2-7x+5=0$, tính $\dfrac1{x_1}+\dfrac1{x_2}$ (nguyên văn " + S2 + r", Bài 3b)", None),
    (2, 16): (r"Trắc nghiệm: tích hai nghiệm của phương trình (nguyên văn " + S2 + r", trắc nghiệm Câu 7)", None),
    (2, 17): (r"Giải phương trình bậc hai (nguyên văn " + S2 + r", Bài 1b)", None),
    (2, 18): (r"Phương trình $x^2-7x+12=0$ có một nghiệm $x_1=3$, tìm nghiệm còn lại (nguyên văn SGK Bài 20, Ví dụ 3)", None),
    (2, 19): (r"Biết một nghiệm của phương trình, tìm $m$ và nghiệm còn lại (nguyên văn " + S2 + r", Ví dụ 3)", None),
    (2, 20): (r"Cho phương trình $x^2-4x-3=0$, tính $x_1^2+x_2^2$ (nguyên văn " + S1 + r", Bài 7a)", None),
    (2, 21): (r"Trắc nghiệm: phương trình nhận một số cho trước là nghiệm thì giá trị $m$ là (nguyên văn "
              + S2 + r", trắc nghiệm Câu 2)", None),
    (2, 22): (r"Nhẩm nghiệm phương trình $7x^2-12x+5=0$ (nguyên văn " + S2 + r", Bài 4a)", None),
    (2, 33): (r"Trắc nghiệm: $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ viết theo $x_1+x_2$ và $x_1x_2$ là: " + TS, None),
    (2, 35): (r"Không giải phương trình, tính biệt thức để kiểm tra điều kiện có nghiệm rồi tính tổng và tích các "
              r"nghiệm (trả lại đúng lời SGK Bài 20, Luyện tập 1)", None),
    (2, 39): (r"Không giải phương trình, chứng minh phương trình $x^2-3x-2=0$ có hai nghiệm phân biệt và tính tổng, "
              r"tích các nghiệm đó. " + DS + r" (câu mẫu: tài liệu Viète, Dạng 1)", None),
    (2, 40): (r"Quy đồng mẫu hai biểu thức chứa $x_1$, $x_2$ " + TS, None),
    (2, 41): (r"Khai triển rồi viết hai biểu thức theo $x_1+x_2$ và $x_1x_2$ " + TS, None),
    (2, 42): (r"Cho phương trình $x^2-4x+m=0$. Biết phương trình có một nghiệm $x=2-\sqrt5$. Tìm nghiệm còn lại. "
              + DS + r" (câu mẫu: GK2 Lê Ngọc Hân 2024--2025, ý a)", 1),
    (2, 43): (r"Cho phương trình $x^2+6x+m=0$. Biết phương trình có một nghiệm $x=-3+\sqrt2$. Tìm nghiệm còn lại. "
              + DS + r" (câu mẫu: GK2 Lê Ngọc Hân 2024--2025, ý a)", None),
    (2, 44): (r"Nhẩm nghiệm hai phương trình (nguyên văn " + S2 + r", Bài 4b, 4c)", None),
    # ---- Phiếu 3
    (3, 1): (r"Giải hệ phương trình (nguyên văn SGK Toán 9 tập một, 1.23b, 1.24a)", None),
    (3, 2): (r"Điều kiện của tham số $m$ để phương trình $x^2-5x+m=0$ có hai nghiệm phân biệt là: "
             + DS + r" (câu mẫu: " + S2 + r", trắc nghiệm Câu 3)", None),
    (3, 4): (r"Giải hệ phương trình (nguyên văn SGK Toán 9 tập một, 1.24b)", None),
    (3, 5): (r"Trắc nghiệm nghiệm của hệ phương trình (nguyên văn SGK Toán 9 tập một, 1.19); ý thứ hai về "
             r"$x_1=kx_2$ " + TS, None),
    (3, 7): (r"Định nghĩa giá trị tuyệt đối $|a|$ (hai trường hợp) " + TS, None),
    (3, 11): (r"Dùng định lí Viète viết các hệ số theo tổng, tích hai nghiệm (4 ý; đổi số vì đang trùng phương trình "
              r"với Bài 9, Bài 10 --- chọn câu mẫu khi dựng phiếu 6.3)", None),
    (3, 13): (r"Cho phương trình $3x^2+5x+2=0$: tính $a-b+c$, chỉ ra một nghiệm (nguyên văn SGK Bài 20, HĐ4 ý a, b)", None),
    (3, 14): (r"Cho phương trình $x^2-7x+5=0$, tính $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ (nguyên văn " + S2 + r", Bài 3d)",
              None),
    (3, 15): (r"Giải phương trình bậc hai (nguyên văn SGK Bài 19, Luyện tập 5 ý a, b)", None),
    (3, 16): (r"Nhận biết hệ thức đối xứng và không đối xứng " + TS, None),
    (3, 17): (r"Phân tích $x^2+xy$ thành nhân tử (nguyên văn SGK Toán 8 tập một, 2.22a)", None),
    (3, 18): (r"Viết $x_1+x_2$ và $x_1x_2$ theo $m$ " + TS, None),
    (3, 19): (r"Cho phương trình $x^2-4x-3=0$, tính $|x_1-x_2|$ (nguyên văn " + S1 + r", Bài 7b)", None),
    (3, 20): (r"Cho phương trình $x^2-7x+5=0$, tính $(x_1+1)(x_2+1)$ (nguyên văn " + S2 + r", Bài 3a)", None),
    (3, 21): (r"Phân tích $6a^2b-18ab$ thành nhân tử (nguyên văn SGK Toán 8 tập một, 2.22b)", None),
    (3, 43): (r"Cho phương trình $x^2-2(m-2)x+(m^2+2m-3)=0$ (ẩn $x$, tham số $m$). Tìm các giá trị của $m$ để phương "
              r"trình có hai nghiệm phân biệt $x_1$; $x_2$ thỏa mãn $\dfrac1{x_1}+\dfrac1{x_2}=\dfrac{x_1+x_2}5$ "
              r"(thay đề Hà Đông trùng phiếu 5; đáp số $m=-4$)", None),
    # ---- Phiếu 4
    (4, 2): (r"Chọn ẩn, đặt điều kiện, lập phương trình: ý 1 nguyên văn " + S2 + r", trắc nghiệm Câu 11; ý 2 " + TS, None),
    (4, 3): (r"Biểu thị đại lượng theo ẩn: ý 1 nguyên văn SGK Toán 8 tập một, 2.25a; ý 2 " + TS, None),
    (4, 8): (r"Điều kiện xác định của phương trình chứa ẩn ở mẫu (nguyên văn SGK Toán 9 tập một, HĐ ``Cách giải "
             r"phương trình chứa ẩn ở mẫu'' ý a, tr.~29)", None),
    (4, 10): (r"Giải phương trình bậc hai thu được rồi loại nghiệm không thoả điều kiện " + TS, None),
    (4, 13): (r"Thời gian đi $+$ thời gian nghỉ $+$ thời gian về $=$ tổng thời gian " + TS, None),
    (4, 15): (r"Làm chung, làm riêng: biểu thị phần việc làm trong 1 giờ (nguyên văn SGK Toán 9 tập một, 2.5a)", None),
    # ---- Phiếu 5
    (5, 2): (r"Trắc nghiệm: khai triển $(x_1+x_2)^2$ " + TS, None),
    (5, 4): (r"Cho phương trình $-6x^2-mx+m^2=0$: tìm $m$ để phương trình nhận một số cho trước là nghiệm; "
             r"tìm $m$ để phương trình có nghiệm kép (nguyên văn " + S2 + r", Bài 2a, 2b)", None),
    (5, 8): (r"Trắc nghiệm: kết luận về số nghiệm của phương trình (nguyên văn " + S2 + r", trắc nghiệm Câu 1)", None),
    (5, 9): (r"Cho phương trình $x^2-7x+5=0$, tính $x_1^2+x_2^2$ (nguyên văn " + S2 + r", Bài 3c)", None),
    (5, 10): (r"Giải phương trình (vô nghiệm) (nguyên văn " + S2 + r", Bài 1a)", None),
    (5, 11): (r"Giải phương trình (hai nghiệm phân biệt) (nguyên văn " + S2 + r", Bài 1c)", None),
    (5, 12): (r"Giải phương trình (nghiệm kép) (nguyên văn " + S2 + r", Bài 1d)", None),
    (5, 13): (r"Giải phương trình (nghiệm kép, hệ số chứa căn) (nguyên văn " + S2 + r", Bài 1e)", None),
}

# Ghi chú treo theo dòng (hiện ở cuối mô tả): việc phải làm khi dựng phiếu.
TREO = {
    (3, 34): "viết lại tổng quát khi dựng 6.3, theo thang 4 bậc",
    (3, 35): "viết lại tổng quát khi dựng 6.3, theo thang 4 bậc",
    (3, 36): "viết lại, đổi phương trình khi dựng 6.3, theo thang 4 bậc",
    (3, 37): "đổi số khi dựng 6.3 (trùng phương trình với Bài 11)",
    (3, 38): "viết lại tổng quát khi dựng 6.3, theo thang 4 bậc",
    (5, 21): "viết lại tổng quát khi dựng 6.5", (5, 22): "viết lại tổng quát khi dựng 6.5",
    (5, 23): "viết lại tổng quát khi dựng 6.5", (5, 24): "rút còn 2 ý đổi phút ra giờ khi dựng 6.5",
    (5, 25): "rút còn 2 ý khi dựng 6.5",
}

# Phiếu 4 Bài 1 (các bước giải bài toán bằng cách lập phương trình): bảng nguồn 04/12 bỏ khỏi bài,
# đưa nguyên văn "Nhận xét" SGK Bài 21 tr.25 vào thẻ lý thuyết ⇒ không còn là một dòng bài.
# Phiếu 1 Bài 14 (ĐỔI SỐ từ S2 Bài 7a) trùng ý Bài 19 (nguyên văn S2 Bài 7a) ⇒ Thầy chốt 04/12: bỏ.
BO = {(4, 1), (1, 14)}
LT = {(1, 1): 1, (1, 6): 1, (1, 15): 1, (2, 1): 1, (2, 2): 1, (3, 1): 1, (4, 19): 1}

LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}
NGUON = re.compile(r"\[\[nguon:.*?\]\]")
THE = re.compile(r"\[(NB|TH|VD|VDC)\]\s*")


def mo_ta_cu(b, muc):
    """Đề cũ → một dòng: bỏ ý mức thấp hơn `muc` (bài TH/VD chỉ giữ đề + ý cùng mức)."""
    s = NGUON.sub("", b["statement"]).replace(r"\qquad", " ").replace(r"\quad", " ")
    parts = [x.strip() for x in s.split("[[br]]") if x.strip()]
    keep = []
    for i, x in enumerate(parts):
        m = THE.search(x)
        if muc in ("TH", "VD") and m and m.group(1) != muc and i > 0:
            continue
        keep.append(THE.sub("", x))
    if muc in ("TH", "VD") and len(keep) == 2 and re.match(r"[a-e]\)\s", keep[1]):
        keep[1] = keep[1][3:]
    txt = " ".join(keep)
    if b.get("dung_sai"):
        txt += " " + " ".join(THE.sub("", x) for x in b["dung_sai"])
    if b.get("options"):
        txt = "Trắc nghiệm: " + txt
    txt = re.sub(r"\s+", " ", txt).strip()
    if len(txt) > 420:      # cắt ở ranh giới ý để không vỡ công thức
        acc = keep[0]      # luôn giữ trọn phần đề chính
        for x in keep[1:]:
            if len(acc) + len(x) > 380:
                break
            acc += " " + x
        txt = acc.strip() + r" \ldots"
    return txt


def dung_phieu(n, kh):
    cu = bai_cu(n)
    vd = list(VIDU[n])
    vd_by_bai = {}
    vi = 0
    rows = []
    stt = 0
    nhan_so = 0   # số bài in trong phiếu mới (sau khi bỏ dòng BO)
    for seg in ("lop", "btvn"):
        for muc, the, nguon, xl in kh[seg]:
            if muc == V:
                for so, ma, gan in (vd[vi] if isinstance(vd[vi], list) else [vd[vi]]):
                    vd_by_bai.setdefault(gan, []).append((so, ma))
                vi += 1
                continue
            stt += 1
            key = (n, stt)
            if key in BO:
                continue
            m = re.search(r"cũ (?:lớp |BTVN )?B(\d+)", nguon)
            if key in OVR:
                txt, the2 = OVR[key]
                the = the2 or the
            elif m:
                txt = mo_ta_cu(cu[int(m.group(1))], muc)
            else:
                raise SystemExit(f"Phiếu {n} Bài {stt}: câu mới chưa có mô tả")
            nhan_so += 1
            refs = REFS[n].get(stt, [])
            if muc in ("TH", "VD") and not refs:
                raise SystemExit(f"Phiếu {n} Bài {stt} ({muc}) thiếu mã nguồn")
            ghi = []
            if xl and not xl.startswith("giữ") and muc in ("TH", "VD"):
                ghi.append(xl.replace("[NB]", "NB").replace("`", "").replace(" — tra nguồn khi dựng", ""))
            if key in TREO:
                ghi.append("treo: " + TREO[key])
            nhan = f"Bài {nhan_so}" + (" (BTVN)" if seg == "btvn" else "")
            dang = f"\\textbf{{{nhan}.}} {txt}" + (f" \\textit{{({'; '.join(ghi)})}}" if ghi else "")
            rows.append({"_bai": stt, "dang": dang, "band": muc, "loai": LOAI[muc], "decompose": "none",
                         "vidu": 0, "onclass": the if seg == "lop" else 0, "btvn": the if seg == "btvn" else 0,
                         "lythuyet": LT.get(key, 0), "source_refs": list(refs), "gian_giao": ""})
    assert vi == len(vd), f"Phiếu {n}: {vi} ví dụ trong khung, {len(vd)} trong VIDU"
    for r in rows:
        for so, ma in vd_by_bai.get(r["_bai"], []):
            r["vidu"] += so
            r["source_refs"] = list(dict.fromkeys(ma + r["source_refs"]))
            r["gian_giao"] = "dien-khuyet"
            if "(có ví dụ mẫu)" not in r["dang"]:
                r["dang"] = r["dang"].replace(".}", ".} \\textit{(có ví dụ mẫu)}", 1)
    for i, r in enumerate(rows, 1):
        r.pop("_bai")
        r["stt"] = i
    return rows


TEN = {
    1: "Phiếu 1 — Bài 19: Phương trình bậc hai một ẩn, biện luận số nghiệm theo $\\Delta$",
    2: "Phiếu 2 — Bài 20: Định lí Viète, biểu thức đối xứng, tìm $m$ theo hệ thức đối xứng",
    3: "Phiếu 3 — Bài 20 (tiếp): Biểu thức không đối xứng, tìm $m$ theo hệ thức không đối xứng",
    4: "Phiếu 4 — Bài 21: Giải bài toán bằng cách lập phương trình",
    5: "Phiếu 5 — Luyện tập chung, bài tập cuối chương VI \\& kiểm tra chương (90 phút)",
}

THOILUONG = [
    "Mỗi phiếu 1 ca (buổi) $=$ 180 phút; năm phiếu đánh số theo thứ tự dạy.",
    "Trên lớp: luyện tập 120 phút (phiếu 5: 57 phút vì có kiểm tra chương 90 phút); ví dụ GV làm mẫu không quá 45 phút.",
    "BTVN khoảng 90 phút mỗi phiếu.",
    "Phiếu 1 (dạy tuần 26, 07--13/12/2026): Bài 19 --- phương trình bậc hai, biện luận số nghiệm theo $\\Delta$ "
    "(khuôn không VD: 40-60-0).",
    "Phiếu 2: Bài 20 --- định lí Viète, biểu thức đối xứng.",
    "Phiếu 3: Bài 20 (tiếp) --- biểu thức không đối xứng.",
    "Phiếu 4: Bài 21 --- giải bài toán bằng cách lập phương trình.",
    "Phiếu 5: luyện tập chung, bài tập cuối chương $+$ kiểm tra chương 90 phút (đề kiểm tra giữ nguyên).",
    "\\textbf{Luật soạn (Thầy chốt 30/11 và 01/12/2026):} hết NB rồi hết TH rồi VD; mỗi bài một mức; "
    "bài TH, VD chỉ có đề; điền khuyết chỉ ở ví dụ.",
    "Mỗi đề gốc chỉ dùng một lần trong cả chương; ý mức thấp của đề gốc bỏ hoặc đưa vào giả thiết.",
    "\\textbf{Câu NB (Thầy dặn 04/12/2026):} không tự soạn; lấy nguyên văn SGK, sách tham khảo, đề thi.",
    "Chỗ không có câu nguyên văn: \\textbf{[ĐỔI SỐ]} là chép lời câu mẫu có nguồn, chỉ đổi số; "
    "\\textbf{[TỰ SOẠN]} là không có câu mẫu. Thầy soát kĩ hai loại này khi duyệt từng phiếu.",
    "\\textbf{Viết tắt nguồn:} S1 là tài liệu tham khảo ``Phương trình bậc hai và Viète'', Chủ đề 4 (tr.~27--36); "
    "S2 là Chủ đề 5 (tr.~37--44) cùng tài liệu.",
    "Mỗi dòng bảng là một bài, ghi số bài trong phiếu mới; bài TH, VD ghi đề gốc và phần ý mức thấp đã bỏ.",
]


def dung():
    cu = json.loads(CU.read_text(encoding="utf-8"))
    phieu = []
    for n, kh in enumerate(KHUNG, 1):
        ph = {"code": str(n), "title": TEN[n], "so_ca": 1, "rows": dung_phieu(n, kh)}
        old = cu["phieu"][n - 1]
        for f in ("khuon", "kiem_tra_phut", "mien_sgk"):
            if old.get(f):
                ph[f] = old[f]
        phieu.append(ph)
    keep = ("kien_thuc_nen", "lythuyet", "vidu", "dang_vd", "loisai", "kienthuc_nb")
    return {"slug": cu["slug"],
            "title": "Chương VI. Phương trình bậc hai một ẩn (Bài 19 – Bài 21 SGK) — bản luật 30/11",
            "grade": "lop-9", "subject": "dai-so", "tier": "C", "tuan": "từ 26", "chuong": "chuong-06",
            "luat_16_11": True, "luat_30_11": True, "thoiluong": THOILUONG,
            **{f: cu[f] for f in keep}, "phieu": phieu}


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        oc = sum(r["onclass"] for r in p["rows"])
        bt = sum(r["btvn"] for r in p["rows"])
        vd = sum(r["vidu"] for r in p["rows"])
        print(p["code"], p["title"][:50], f"| dòng {len(p['rows'])} · ví dụ {vd} · lớp {oc} thẻ · BTVN {bt} thẻ")
        if "-v" in sys.argv:
            for r in p["rows"]:
                print(f"  {r['stt']:2} {r['band']} vd={r['vidu']} oc={r['onclass']} bt={r['btvn']} "
                      f"{','.join(r['source_refs'])[:40]:40} {r['dang'][:110]}")
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
