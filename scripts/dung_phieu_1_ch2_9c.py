#!/usr/bin/env python3
"""Dựng PHIẾU 1 chương II Đại số 9C theo luật 30/11 (Thầy duyệt khung 11/12/2026, bản kéo NB sát 40%):
Bài 4. Phương trình quy về phương trình bậc nhất một ẩn — PT tích, PT chứa ẩn ở mẫu, giải bài toán bằng cách lập PT.

Khung = scripts/khung_ch2_9c_luat_30_11.py PHIEU[0] (lớp 30 bài + BTVN 26 bài, 4 ví dụ). Đề chép NGUYÊN VĂN từ ngân hàng
inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json và các câu SGK lớp 8 ngoài ngân hàng (đã mở ảnh trang:
CTST 8-1 PDF tr.25, 26; CD 8-1 PDF tr.29, 34, 38; CD 8-2 PDF tr.44; CTST 8-2 PDF tr.37).
Đáp số: Claude kiểm bằng SymPy (kiem()). Chữ (lời giải, ví dụ điền khuyết, thẻ lý thuyết, ghi chú GV): Gemini —
scripts/gemini/viec_1112_p1_ch2_9c.py → storage/gemini/xong/p1ch2-1112-{a,b,c}.json.

    .venv/bin/python scripts/dung_phieu_1_ch2_9c.py --kiem    # SymPy kiểm mọi đáp số
    .venv/bin/python scripts/dung_phieu_1_ch2_9c.py --ghi     # ráp seed từ kết quả Gemini
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED_DIR = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
OUT = SEED_DIR / "phieu-1-phuong-trinh-quy-ve-phuong-trinh-bac-nhat-mot-an.json"
GEM = REPO / "storage/gemini/xong"
H = r"[[br]]\hspace*{1.4em}"
MLG = r"{\sffamily\bfseries\color{brand}Lời giải}"

CTST9 = "SGK Toán 9 Chân trời sáng tạo tập một"
CD9 = "SGK Toán 9 Cánh Diều tập một"
CTST81 = "SGK Toán 8 Chân trời sáng tạo tập một"
CD81 = "SGK Toán 8 Cánh Diều tập một"
CD1 = "Tài liệu ôn theo chủ đề, Chủ đề 1, Bài tập tự luyện"
TLQV = "Tài liệu MathTech `Phương trình quy về phương trình bậc nhất một ẩn'"


def d(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


K: list[dict] = []
_dem = {"NB": 0, "TH": 0, "VD": 0}


def bai(nhan, muc, kieu, ma, nguon, de, dap, tier="onclass", options=None, yc=""):
    """`nhan` = nhãn lượt 2 (11/12, khoá lời giải Gemini p1ch2-1112-b/c); câu mới lượt 3 ghi "" ⇒ lời giải ở việc sửa.
    Nhãn in được đánh lại tự động theo thứ tự."""
    _dem[muc] += 1
    so = sum(1 for k in K if k["kieu"] in ("tn", "tl")) + 1
    K.append(dict(nhan=f"Bài {so}.", nhan_cu=nhan, muc=muc, kieu=kieu, ma=ma, nguon=nguon, de=de,
                  options=options or [], dap=dap, dang=f"{muc}{_dem[muc]}", tier=tier, yc=yc))


def vidu(nhan, muc, ma, nguon, de, dap, yc=""):
    K.append(dict(nhan=nhan, muc=muc, kieu="vd", ma=ma, nguon=nguon, de=de, options=[], dap=dap, dang="",
                  tier="", yc=yc))


def heading(t, tier="onclass"):
    K.append(dict(kieu="heading", text=t, tier=tier))


# ═════════════════════ LUYỆN TẬP 1 — NHẬN BIẾT (trên lớp) ═════════════════════
# Trong một mạch (giữa hai tiêu đề): trắc nghiệm trước, tự trình bày sau (dan_dat_gate).
heading("Nhận biết — phương trình bậc nhất, phương trình tích")
bai("Bài 1.", "NB", "tn", "gk1-m-v-lomonoxop-2026-2", "GK1 THCS và THPT M.V. Lô-mô-nô-xốp 2026--2027, Đề số 03, Phần I Câu 2",
    r"[NB] Phương trình $(x+1)(2-3x)=0$ có nghiệm là:", "B",
    options=[r"$x=-1$", rf"$x=-1$; $x={d(2, 3)}$", r"$x=-1$; $x=2$", rf"$x=-1$; $x=-{d(2, 3)}$"],
    yc="Mỗi nhân tử bằng 0: $x+1=0$ nên $x=-1$; $2-3x=0$ nên $x=\\dfrac23$.")
bai("Bài 2.", "NB", "tl", "ctst9-tr008-2/a", f"{CTST9}, Bài 1, Hoạt động khám phá 1a",
    rf"Cho phương trình $(x+3)(2x-5)=0$.[[br]][NB] Các giá trị $x=-3$, $x={d(5, 2)}$ có phải là nghiệm của phương trình "
    r"không? Tại sao?",
    rf"Có. Thay $x=-3$ thì nhân tử $x+3=0$, tích bằng $0$; thay $x={d(5, 2)}$ thì $2x-5=0$, tích bằng $0$.",
    yc="Thay từng giá trị vào vế trái, chỉ ra nhân tử bằng 0 nên vế trái bằng 0 = vế phải; kết luận là nghiệm.")
bai("Bài 3.", "NB", "tl", "ngoai:CD8-2-tr44-3abc", "SGK Toán 8 Cánh Diều tập hai, tr.44, Bài tập 3a, 3b, 3c",
    r"Giải các phương trình:[[br]]a) [NB] $6x+4=0$;\qquad b) [NB] $-14x-28=0$;\qquad c) [NB] $" + d(1, 3) + "x-5=0$.",
    rf"a) $x=-{d(2, 3)}$ · b) $x=-2$ · c) $x=15$")
bai("Bài 4.", "NB", "tl", "ngoai:CTST8-2-tr36-3ab", "SGK Toán 8 Chân trời sáng tạo tập hai, tr.36, Bài tập 3a, 3b",
    r"Giải các phương trình sau:[[br]]a) [NB] $5x-30=0$;\qquad b) [NB] $4-3x=11$.",
    rf"a) $x=6$ · b) $x=-{d(7, 3)}$")
bai("Bài 5.", "NB", "tl", "ctst9-tr011-4", f"{CTST9}, Bài 1, Bài tập 1",
    r"Giải các phương trình:[[br]]a) [NB] $5x(2x-3)=0$;\qquad b) [NB] $(2x-5)(3x+6)=0$;[[br]]c) [NB] $\left("
    + d(2, 3) + r"x-1\right)\left(" + d(1, 2) + r"x+3\right)=0$;\qquad d) [NB] $(2{,}5t-7{,}5)(0{,}2t+5)=0$.",
    rf"a) $x=0$; $x={d(3, 2)}$ · b) $x={d(5, 2)}$; $x=-2$ · c) $x={d(3, 2)}$; $x=-6$ · d) $t=3$; $t=-25$")
bai("Bài 6.", "NB", "tl", "ck1-cum-chuyen-mon-so-14-2025-11/b", "CK1 Cụm chuyên môn số 14 (Hà Nội) 2025--2026, Bài 1.1b",
    r"[NB] Giải phương trình $(x-\sqrt{3})(2x-4)=0$.", r"$x=\sqrt{3}$; $x=2$")

# Khung lượt 3 (12/12, NB = một bước tư duy): thay Phan Đình Phùng (x^2 - 2x = 0) bằng 3 PT tích dạng sẵn
bai("", "NB", "tl", "tl-cd123-tr001-1/a", "Tài liệu ôn theo chủ đề, Chủ đề 1, Dạng 1, Ví dụ 1a",
    r"[NB] Giải phương trình $3x(x-1)=0$.", r"$x=0$; $x=1$")
bai("", "NB", "tl", "gk1-kim-son-2024-1ab/a", "GK1 THCS Kim Sơn (Sơn Tây, Hà Nội) 2024--2025, Bài 1a",
    r"[NB] Giải phương trình $(x+3)(x-8)=0$.", r"$x=-3$; $x=8$")
bai("", "NB", "tl", "gk1-ththcs-le-quy-don-2026-I1ab/a", r"GK1 TH\&THCS Lê Quý Đôn (Sóc Sơn, Hà Nội) 2026--2027, Câu I.1a",
    r"[NB] Giải phương trình $(x-2)(2x+6)=0$.", r"$x=2$; $x=-3$")

heading("Nhận biết — phân tích đa thức thành nhân tử")
bai("", "NB", "tl", "ngoai:CTST8-1-tr24-TH1abc", f"{CTST81}, tr.24, Thực hành 1a, 1b, 1c",
    r"Phân tích các đa thức sau thành nhân tử:[[br]]a) [NB] $P=6x-2x^3$;\qquad b) [NB] $Q=5x^3-15x^2y$;\qquad "
    r"c) [NB] $R=3x^3y^3-6xy^3z+xy$.",
    r"a) $P=2x(3-x^2)$ · b) $Q=5x^2(x-3y)$ · c) $R=xy(3x^2y^2-6y^2z+1)$")
bai("Bài 9.", "NB", "tl", "ngoai:CTST8-1-tr25-1b", f"{CTST81}, tr.25, Bài tập 1b",
    r"[NB] Phân tích đa thức sau thành nhân tử: $6ab-9ab^2$.", r"$3ab(2-3b)$")
bai("Bài 10.", "NB", "tl", "ngoai:CD8-1-tr28-5c", f"{CD81}, tr.28, Bài tập cuối chương I, Bài 5c",
    r"[NB] Phân tích đa thức sau thành nhân tử: $(2y-3)x+4y(2y-3)$.", r"$(2y-3)(x+4y)$")
bai("Bài 11.", "NB", "tl", "ngoai:CTST8-1-tr24-TH2ab", f"{CTST81}, tr.24, Thực hành 2a, 2b",
    r"Phân tích các đa thức sau thành nhân tử:[[br]]a) [NB] $9x^2-16$;\qquad b) [NB] $4x^2-12xy+9y^2$.",
    r"a) $(3x-4)(3x+4)$ · b) $(2x-3y)^2$")
bai("Bài 12.", "NB", "tl", "ngoai:CTST8-1-tr25-2b", f"{CTST81}, tr.25, Bài tập 2b",
    r"[NB] Phân tích đa thức sau thành nhân tử: $(x+2)^2-9$.", r"$(x-1)(x+5)$")
bai("Bài 13.", "NB", "tl", "ngoai:CTST8-1-tr25-3a", f"{CTST81}, tr.25, Bài tập 3a",
    r"[NB] Phân tích đa thức sau thành nhân tử: $4a^2+4a+1$.", r"$(2a+1)^2$")

heading("Nhận biết — điều kiện xác định, mẫu thức chung")
bai("Bài 14.", "NB", "tn", "ctst9-tr024-2", f"{CTST9}, Bài tập cuối chương 1, Câu 2",
    r"[NB] Điều kiện xác định của phương trình $" + d("2x+3", "x-4") + "+2=" + d(1, "x-3") + "$ là", "C",
    options=[r"$x\ne 4$", r"$x\ne 3$", r"$x\ne 4$ và $x\ne 3$", r"$x=4$ và $x=3$"],
    yc="Hai mẫu $x-4\\ne0$ và $x-3\\ne0$.")
bai("", "NB", "tl", "ngoai:CD8-1-tr34-HD8", f"{CD81}, tr.34, Hoạt động 8",
    r"Cho phân thức $" + d("2x^2-x+1", "x-2") + r"$.[[br]][NB] Tìm giá trị của $x$ sao cho mẫu $x-2\ne 0$.",
    r"$x\ne 2$")
bai("Bài 16.", "NB", "tl", "ctst9-tr010-2", f"{CTST9}, Bài 1, Thực hành 3",
    r"Tìm điều kiện xác định của mỗi phương trình sau:[[br]]a) [NB] $" + d(5, "x+7") + "=" + d(-14, "x-5")
    + r"$;\qquad b) [NB] $" + d(3, "3x-2") + "=" + d("x", "x+2") + "-1$.",
    rf"a) $x\ne -7$ và $x\ne 5$ · b) $x\ne {d(2, 3)}$ và $x\ne -2$")
bai("Bài 17.", "NB", "tl", "ctst9-tr009-5/c", f"{CTST9}, Bài 1, Hoạt động khám phá 2c",
    r"Xét hai phương trình $2x+" + d(1, "x-2") + "-4=" + d(1, "x-2") + r"$ (1) và $2x-4=0$ (2).[[br]]"
    r"[NB] $x=2$ có là nghiệm của phương trình (1) không? Tại sao?",
    r"Không, vì tại $x=2$ mẫu $x-2=0$, phương trình (1) không xác định.",
    yc="Điều kiện xác định của (1) là $x\\ne2$; $x=2$ không thoả mãn nên không là nghiệm của (1) (dù là nghiệm của (2)).")
bai("Bài 18.", "NB", "tl", "ngoai:CD8-1-tr33-HD6", f"{CD81}, tr.33, Hoạt động 6",
    r"[NB] Tìm MTC của hai phân thức $" + d(5, "2x+6") + "$ và $" + d(3, "x^2-9") + "$.", r"$2(x-3)(x+3)$",
    yc="Phân tích mẫu: $2x+6=2(x+3)$; $x^2-9=(x-3)(x+3)$.")

# ═════════════════════ LUYỆN TẬP 2 — THÔNG HIỂU, VẬN DỤNG ═════════════════════
heading("Thông hiểu — đưa về phương trình tích")
vidu("Ví dụ 1", "TH", "cd9-tr007-3", f"{CD9}, §1, Ví dụ 2",
     r"Giải các phương trình:[[br]]a) $(2x-3)^2=(x+7)^2$;\qquad b) $x^2-9=3(x+3)$.",
     rf"a) chuyển vế, hiệu hai bình phương: $(x-10)(3x+4)=0$, $x=10$; $x=-{d(4, 3)}$ · "
     r"b) $(x+3)(x-3)-3(x+3)=0$, $(x+3)(x-6)=0$, $x=-3$; $x=6$")
bai("Bài 21.", "TH", "tl", "ck1-giang-vo-2025-I1/a", "CK1 phường Giảng Võ (Hà Nội) 2025--2026, Bài I.1a",
    r"[TH] Giải phương trình $x(x-6)+2(x-6)=0$.", r"$x=6$; $x=-2$", yc="$(x-6)(x+2)=0$.")
bai("Bài 22.", "TH", "tl", "ck1-hai-ba-trung-2024-I1a", r"CK1 Phòng GD\&ĐT Hai Bà Trưng (Hà Nội) 2024--2025, Bài I.1a",
    r"[TH] Giải phương trình: $x^2-4+(x-2)(2x+1)=0$.", r"$x=2$; $x=-1$", yc="$(x-2)(x+2)+(x-2)(2x+1)=0$ nên $(x-2)(3x+3)=0$.")
bai("Bài 23.", "TH", "tl", "ck1-hat-mon-2025-III1a", "CK1 THCS Hát Môn 2025--2026, Bài III.1a",
    r"[TH] Giải phương trình $(3x-4)^2-(x+2)^2=0$.", rf"$x=3$; $x={d(1, 2)}$",
    yc="$(3x-4-x-2)(3x-4+x+2)=0$ nên $(2x-6)(4x-2)=0$.")
bai("Bài 24.", "TH", "tl", "ck1-cau-giay-2024-IIIb", r"CK1 Phòng GD\&ĐT Cầu Giấy (Hà Nội) 2024--2025, Câu III.b",
    r"[TH] Giải phương trình: $x^2(x-3)+4(3-x)=0$.", r"$x=3$; $x=2$; $x=-2$",
    yc="Đổi dấu $4(3-x)=-4(x-3)$: $(x-3)(x^2-4)=0$ nên $(x-3)(x-2)(x+2)=0$.")
heading("Thông hiểu — phương trình chứa ẩn ở mẫu")
vidu("Ví dụ 2", "TH", "ctst9-tr011-1", f"{CTST9}, Bài 1, Ví dụ 4",
     r"Giải các phương trình:[[br]]a) $" + d("x+3", "x-3") + "+" + d("x-2", "x") + r"=2$;\qquad b) $"
     + d(3, "x-2") + "+" + d(2, "x+1") + "=" + d("2x+5", "(x-2)(x+1)") + "$.",
     rf"a) ĐKXĐ $x\ne3$, $x\ne0$; MTC $x(x-3)$; $x(x+3)+(x-2)(x-3)=2x(x-3)$; $4x+6=0$; $x=-{d(3, 2)}$ (thoả mãn) · "
     r"b) ĐKXĐ $x\ne2$, $x\ne-1$; $3(x+1)+2(x-2)=2x+5$; $3x=6$; $x=2$ không thoả mãn ĐKXĐ; phương trình vô nghiệm")
bai("Bài 25.", "TH", "tl", "ck1-ai-mo-2025-I2", "CK1 THCS Ái Mộ 2025--2026, mã đề 902, Bài I.2",
    r"[TH] Giải phương trình $" + d(60, "x") + "=" + d(90, "x+20") + "$.", r"$x=40$",
    yc="ĐKXĐ $x\\ne0$, $x\\ne-20$; $60(x+20)=90x$.")
bai("Bài 26.", "TH", "tl", "ck1-ba-dinh-2024-I1/b", r"CK1 Phòng GD\&ĐT Ba Đình (Hà Nội) 2024--2025, Bài I.1b",
    r"[TH] Giải phương trình $" + d("x-1", "x-2") + "+3=" + d("x-8", "2-x") + "$.", r"$x=3$",
    yc="ĐKXĐ $x\\ne2$; đổi dấu $\\dfrac{x-8}{2-x}=\\dfrac{8-x}{x-2}$; $x-1+3(x-2)=8-x$; $5x=15$.")
bai("Bài 27.", "TH", "tl", "gk1-chu-van-an-2026-1/2", "Kiểm tra tháng 10 THCS Chu Văn An 2026--2027, Đề 2, Bài 1.2",
    r"[TH] Giải phương trình $" + d("x+3", "x-3") + "-" + d(3, "x") + "=" + d(18, "x^2-3x") + "$.",
    r"$x=-3$ (loại $x=3$)",
    yc="ĐKXĐ $x\\ne0$, $x\\ne3$; MTC $x(x-3)$; $x(x+3)-3(x-3)=18$; $x^2+9=18$; $x^2=9$; $(x-3)(x+3)=0$; "
       "$x=3$ không thoả mãn, $x=-3$ thoả mãn.")
bai("Bài 28.", "TH", "tl", "ck1-ngoc-lam-2025-I3", "CK1 THCS Ngọc Lâm (Hà Nội) 2025--2026, mã đề 901, Bài I.3",
    r"[TH] Giải phương trình: $" + d("2x", "2x-1") + "-" + d("3-x", "(2x-1)(x+2)") + "=" + d(3, "x+2") + "$.",
    rf"$x=0$ (loại $x={d(1, 2)}$)",
    yc="ĐKXĐ $x\\ne\\dfrac12$, $x\\ne-2$; $2x(x+2)-(3-x)=3(2x-1)$; $2x^2-x=0$; $x(2x-1)=0$.")
heading("Vận dụng — giải bài toán bằng cách lập phương trình")
# 11/12 Claude: đổi chỗ hai ví dụ của khung để mỗi ví dụ đứng sát bài cùng kiểu (vi_du_gate)
vidu("Ví dụ 3", "VD", "tl-ptqv-tr006-2", f"{TLQV}, Dạng 3, Ví dụ 5",
     "Một công nhân dự định làm 14 sản phẩm trong thời gian đã định. Nhưng trên thực tế công ty đã giao 21 sản phẩm "
     "nên để hoàn thành đúng thời gian đã định, người đó phải làm mỗi giờ thêm 3 sản phẩm. Tính năng suất dự định "
     "của công nhân đó.",
     r"Gọi năng suất dự định là $x$ (sản phẩm/giờ, $x>0$); năng suất thực tế $x+3$; thời gian bằng nhau: "
     rf"${d(14, 'x')}={d(21, 'x+3')}$; $14(x+3)=21x$; $7x=42$; $x=6$ (thoả mãn). Năng suất dự định 6 sản phẩm/giờ")
bai("Bài 29.", "VD", "tl", "so-hn-2026-tr001-1", "Đề tuyển sinh vào 10 THPT Hà Nội 2026--2027, Câu III.1",
    "[VD] Một tổ sản xuất lập kế hoạch may áo với số lượng áo mỗi ngày may được là như nhau. Trong 3 ngày đầu, mỗi "
    "ngày tổ đã may theo đúng kế hoạch. Trong 7 ngày tiếp theo, nhờ cải tiến kĩ thuật nên mỗi ngày tổ đã may được "
    "nhiều hơn 5 chiếc áo so với kế hoạch. Vì vậy sau 10 ngày, tổ đã may được tổng số 335 chiếc áo. Hỏi theo kế "
    "hoạch, mỗi ngày tổ sản xuất may bao nhiêu chiếc áo?",
    "30 chiếc áo", yc="Gọi $x$ (chiếc, $x\\in\\mathbb{N}^*$) là số áo mỗi ngày theo kế hoạch: $3x+7(x+5)=335$; $10x=300$; $x=30$.")
vidu("Ví dụ 4", "VD", "cd9-tr010-3", f"{CD9}, §1, Ví dụ 6",
     "Hai bạn Phong và Khang cùng hẹn nhau đạp xe đến một địa điểm cách vị trí bạn Phong 6 km và cách vị trí bạn "
     "Khang 7 km. Hai bạn cùng xuất phát và đến địa điểm đã hẹn cùng một lúc. Tính tốc độ của mỗi bạn, biết tốc độ "
     "của bạn Khang hơn tốc độ của bạn Phong là 2 km/h.",
     r"Gọi tốc độ của Phong là $x$ (km/h, $x>0$), của Khang là $x+2$ (km/h); thời gian bằng nhau: "
     rf"${d(6, 'x')}={d(7, 'x+2')}$; $6(x+2)=7x$; $x=12$ (thoả mãn). Phong 12 km/h, Khang 14 km/h")
bai("Bài 30.", "VD", "tl", "de-thi-thu-ha-noi-dong-da-2025-d6-III1",
    r"Đề minh hoạ vào 10 Phòng GD\&ĐT Đống Đa 2025--2026, Đề 06, Bài III.1",
    "[VD] Một ô tô phải đi quãng đường $AB$ dài 120 km trong một thời gian nhất định. Ô tô đi nửa quãng đường đầu "
    "với vận tốc lớn hơn vận tốc dự định là 5 km/h và đi nửa quãng đường sau với vận tốc kém vận tốc dự định là "
    "4 km/h. Biết ô tô đến $B$ đúng thời gian dự định. Tính thời gian ô tô dự định đi quãng đường $AB$.",
    "3 giờ",
    yc="Gọi vận tốc dự định là $x$ (km/h, $x>4$); mỗi nửa quãng đường 60 km: $\\dfrac{60}{x+5}+\\dfrac{60}{x-4}=\\dfrac{120}{x}$; "
       "nhân hai vế với $x(x+5)(x-4)$: $60x(x-4)+60x(x+5)=120(x+5)(x-4)$; $120x^2+60x=120x^2+120x-2400$; $60x=2400$; "
       "$x=40$ (thoả mãn); thời gian dự định $\\dfrac{120}{40}=3$ (giờ).")

# ═════════════════════ BÀI TẬP VỀ NHÀ ═════════════════════
B = "btvn"
# (không tiêu đề ở đầu BTVN: dan_dat_gate — tiêu đề rơi lại trang sơ đồ tư duy)
bai("Bài 31.", "NB", "tn", "tl-cd123-tr006-1", f"{CD1}, Trắc nghiệm Câu 1",
    r"[NB] Phương trình $(6-2x)(x+1)=0$ có nghiệm là:", "B", B,
    [r"$x=1$ và $x=3$", r"$x=-1$ và $x=3$", r"$x=1$ và $x=-3$", rf"$x=-1$ và $x={d(1, 3)}$"])
bai("Bài 32.", "NB", "tl", "ck1-ai-mo-2025-I1", "CK1 THCS Ái Mộ 2025--2026, mã đề 902, Bài I.1",
    r"[NB] Giải phương trình $(-x+5)(x-7)=0$.", r"$x=5$; $x=7$", B)
bai("Bài 33.", "NB", "tl", "gk1-ly-nam-de-2024-I/a", "GK1 THCS Lý Nam Đế (Hà Nội) 2024--2025, Bài Ia",
    r"[NB] Giải phương trình $(3-x)\left(" + d(1, 2) + r"x+1\right)=0$.", r"$x=3$; $x=-2$", B)
bai("Bài 34.", "NB", "tl", "cd9-tr012-1/b", f"{CD9}, §1, Bài tập 1b",
    r"[NB] Giải phương trình $(1{,}3x+0{,}26)(0{,}2x-4)=0$.", r"$x=-0{,}2$; $x=20$", B)
bai("Bài 35.", "NB", "tl", "ck1-ngo-si-lien-2024-2a", "CK1 THCS Ngô Sĩ Liên (Hoàn Kiếm, Hà Nội) 2024--2025, Bài 2a",
    r"[NB] Giải phương trình $(2x+4)(x-\sqrt{2})=0$.", r"$x=-2$; $x=\sqrt{2}$", B)
bai("Bài 36.", "NB", "tl", "tl-cd123-tr008-1/d", f"{CD1}, Tự luận Bài 1d",
    r"[NB] Giải phương trình $(x-1)(3-2x)(3x+7)=0$.", rf"$x=1$; $x={d(3, 2)}$; $x=-{d(7, 3)}$", B)
bai("Bài 37.", "NB", "tl", "ngoai:CTST8-1-tr25-1a", f"{CTST81}, tr.25, Bài tập 1a",
    r"[NB] Phân tích đa thức sau thành nhân tử: $x^3+4x$.", r"$x(x^2+4)$", B)
bai("Bài 38.", "NB", "tl", "ngoai:CTST8-1-tr25-2a", f"{CTST81}, tr.25, Bài tập 2a",
    r"[NB] Phân tích đa thức sau thành nhân tử: $4x^2-1$.", r"$(2x-1)(2x+1)$", B)
heading("Nhận biết — điều kiện xác định, kiểm tra nghiệm", B)
bai("Bài 39.", "NB", "tl", "tl-ptqv-tr001-2", f"{TLQV}, mục I.2, Ví dụ 1",
    r"[NB] Tìm điều kiện xác định của phương trình: $1+" + d(2, "x-3") + "=" + d(3, "x+1") + "$.",
    r"$x\ne 3$ và $x\ne -1$", B)
bai("Bài 40.", "NB", "tl", "cd9-tr008-3", f"{CD9}, §1, Hoạt động 2",
    r"Cho phương trình: $" + d("x+2", "x") + "=" + d("x-3", "x-2") + r"$ (1).[[br]][NB] Tìm điều kiện của $x$ để cả hai "
    r"mẫu thức có trong phương trình (1) là khác $0$.", r"$x\ne 0$ và $x\ne 2$", B)
bai("Bài 41.", "NB", "tl", "cd9-tr009-2", f"{CD9}, §1, Luyện tập 3",
    r"[NB] Tìm điều kiện xác định của phương trình sau: $" + d("x-8", "x-7") + "=8+" + d(1, "1-x") + "$.",
    r"$x\ne 7$ và $x\ne 1$", B)
bai("Bài 43.", "NB", "tl", "ctst9-tr010-3/c", f"{CTST9}, Bài 1, Hoạt động khám phá 3c",
    r"Cho phương trình $" + d("x", "x-2") + "=" + d(1, "x+1") + r"+1$.[[br]][NB] $x=-4$ có là nghiệm của phương trình "
    r"đã cho không?",
    rf"Có: $x=-4$ thoả mãn ĐKXĐ ($x\ne2$, $x\ne-1$), hai vế đều bằng ${d(2, 3)}$", B,
    yc="Nêu ĐKXĐ, $x=-4$ thoả mãn; vế trái $\\dfrac{-4}{-6}=\\dfrac23$; vế phải $\\dfrac{1}{-3}+1=\\dfrac23$.")
heading("Nhận biết — phương trình tích", B)
bai("", "NB", "tl", "tl-ptqv-tr002-1/a", f"{TLQV}, Dạng 1, Ví dụ 1a",
    r"[NB] Giải phương trình $(2x+1)(3x-1)=0$.", rf"$x=-{d(1, 2)}$; $x={d(1, 3)}$", B)
heading("Thông hiểu — đưa về phương trình tích", B)
bai("Bài 45.", "TH", "tl", "gk1-chuyen-my-2025-1a", "GK1 THCS Chuyên Mỹ 2025--2026, Bài 1a",
    r"[TH] Giải phương trình $3x(x+1)-5(x+1)=0$.", rf"$x=-1$; $x={d(5, 3)}$", B)
bai("Bài 46.", "TH", "tl", "gk1-giang-vo-2025-I2", "GK1 THCS Giảng Võ 2025--2026, Bài I.2",
    r"[TH] Giải phương trình: $(3x-1)^2-(x+3)(3x-1)=0$.", rf"$x={d(1, 3)}$; $x=2$", B,
    yc="$(3x-1)(3x-1-x-3)=0$ nên $(3x-1)(2x-4)=0$.")
bai("Bài 47.", "TH", "tl", "gk1-den-lu-2025-I/b", "GK1 THCS Đền Lừ 2025--2026, Bài Ib",
    r"[TH] Giải phương trình $3x(x+4)+x^2-16=0$.", r"$x=-4$; $x=1$", B,
    yc="$3x(x+4)+(x-4)(x+4)=0$ nên $(x+4)(4x-4)=0$.")
bai("Bài 48.", "TH", "tl", "gk1-giang-vo-2-2026-I1", "GK1 THCS Giảng Võ 2 2026--2027, Bài I.1",
    r"[TH] Giải phương trình: $(3x-2)^2-(2x+5)^2=0$.", rf"$x=7$; $x=-{d(3, 5)}$", B,
    yc="$(3x-2-2x-5)(3x-2+2x+5)=0$ nên $(x-7)(5x+3)=0$.")
bai("Bài 49.", "TH", "tl", "gk1-chu-van-an-2024-1/a", "GK1 THCS Chu Văn An (Hà Nội) 2024--2025, Bài 1a",
    r"[TH] Giải phương trình $(3x-2)(x+1)=x^2-1$.", rf"$x=-1$; $x={d(1, 2)}$", B,
    yc="Chuyển vế, $x^2-1=(x-1)(x+1)$: $(x+1)(3x-2-x+1)=0$ nên $(x+1)(2x-1)=0$.")
heading("Thông hiểu — phương trình chứa ẩn ở mẫu", B)
bai("Bài 50.", "TH", "tl", "ck1-nguyen-binh-khiem-2025-1-3", "CK1 THCS Nguyễn Bỉnh Khiêm (Hà Nội) 2025--2026, mã đề 901, Câu 1.3",
    r"[TH] Giải phương trình: $" + d("x", "2x-1") + "=" + d("x-2", "2x+5") + "$.", rf"$x={d(1, 5)}$", B,
    yc="ĐKXĐ $x\\ne\\dfrac12$, $x\\ne-\\dfrac52$; $x(2x+5)=(x-2)(2x-1)$; $10x=2$.")
bai("Bài 51.", "TH", "tl", "gk1-co-nhue-2-2025-I/b", "GK1 THCS Cổ Nhuế 2 2025--2026, Bài Ib",
    r"[TH] Giải phương trình $" + d(2, "x+2") + "-" + d(5, "x-2") + "=" + d("x+6", "x^2-4") + "$.", r"$x=-5$", B,
    yc="ĐKXĐ $x\\ne\\pm2$; $2(x-2)-5(x+2)=x+6$; $-3x-14=x+6$; $-4x=20$.")
bai("Bài 52.", "TH", "tl", "gk1-ai-mo-2025-d1-I/b", "GK1 THCS Ái Mộ 2025--2026, Đề số 1, Bài Ib",
    r"[TH] Giải phương trình $" + d("x+2", "x-2") + "-" + d("x-2", "2+x") + "=" + d("x^2+16", "x^2-4") + "$.", r"$x=4$", B,
    yc="ĐKXĐ $x\\ne\\pm2$; $(x+2)^2-(x-2)^2=x^2+16$; $8x=x^2+16$; $x^2-8x+16=0$; $(x-4)^2=0$; $x=4$ (thoả mãn).")
bai("Bài 53.", "TH", "tl", "ck1-tan-trieu-2025-1/1", "CK1 THCS Tân Triều (Hà Nội) 2025--2026, Câu 1.1",
    r"[TH] Giải phương trình $" + d("x", "x-5") + "-" + d(2, "x+5") + "=" + d("x^2", "x^2-25") + "$.",
    rf"$x=-{d(10, 3)}$", B, yc="ĐKXĐ $x\\ne\\pm5$; $x(x+5)-2(x-5)=x^2$; $3x+10=0$.")
bai("Bài 54.", "TH", "tl", "ck1-gia-lam-2024-2a", r"CK1 Phòng GD\&ĐT Gia Lâm (Hà Nội) 2024--2025, Bài 2a",
    r"[TH] Giải phương trình: $1+" + d("2x-5", "x-2") + "-" + d("3x-5", "x-1") + r"=0$ (với $x\ne 1$; $x\ne 2$).",
    r"$x=3$", B, yc="MTC $(x-1)(x-2)$; $(x-1)(x-2)+(2x-5)(x-1)-(3x-5)(x-2)=0$; $x-3=0$.")
heading("Vận dụng — giải bài toán bằng cách lập phương trình", B)
bai("Bài 55.", "VD", "tl", "gk1-giang-vo-2-2026-II2", "GK1 THCS Giảng Võ 2 2026--2027, Bài II.2",
    "[VD] Một tổ sản xuất dự định hoàn thành một số sản phẩm trong một thời gian nhất định. Theo kế hoạch, mỗi ngày "
    "tổ phải sản xuất 40 sản phẩm. Khi thực hiện, nhờ cải tiến kĩ thuật, mỗi ngày tổ đã sản xuất được nhiều hơn kế "
    "hoạch 10 sản phẩm. Vì vậy, tổ đã hoàn thành công việc sớm hơn kế hoạch 3 ngày và sản xuất thêm được 30 sản phẩm "
    "so với kế hoạch. Hỏi theo kế hoạch, tổ phải sản xuất bao nhiêu sản phẩm?",
    "720 sản phẩm", B,
    yc="Gọi $x$ (sản phẩm, $x\\in\\mathbb{N}^*$) là số sản phẩm theo kế hoạch: thời gian kế hoạch $\\dfrac{x}{40}$, thực tế làm "
       "$x+30$ sản phẩm, mỗi ngày 50 nên $\\dfrac{x+30}{50}$; $\\dfrac{x}{40}-\\dfrac{x+30}{50}=3$; $5x-4(x+30)=600$; $x=720$.")
bai("Bài 56.", "VD", "tl", "ck2-trung-vuong-2025-III2", "CK2 THCS Trưng Vương 2025--2026, Bài III.2",
    "[VD] Để chuẩn bị cho chuyến đi du lịch xuyên Việt, anh Nam dự định dùng 1,8 triệu đồng để đổ xăng. Nhưng do giá "
    "xăng tăng thêm 6 nghìn đồng/lít nên với số tiền trên, anh Nam chỉ đổ được số lít xăng bằng $0{,}8$ lần so với "
    "số lượng dự kiến. Tính giá tiền mỗi lít xăng trước khi tăng giá?",
    "24 nghìn đồng/lít", B,
    yc="Đổi 1,8 triệu đồng $=1800$ nghìn đồng. Gọi $x$ (nghìn đồng, $x>0$) là giá mỗi lít trước khi tăng: "
       "$\\dfrac{1800}{x+6}=0{,}8\\cdot\\dfrac{1800}{x}$; $x=0{,}8(x+6)$; $0{,}2x=4{,}8$; $x=24$.")

BAI = [k for k in K if k["kieu"] in ("tn", "tl")]
VIDU = [k for k in K if k["kieu"] == "vd"]


# ───────────────────────── kiểm đáp số bằng SymPy ─────────────────────────
def kiem() -> int:
    import sympy as sp
    x, t, y, a, b = sp.symbols("x t y a b")
    R, S = sp.Rational, sp.sqrt

    def nghiem(lhs, rhs=0, bien=x):
        return set(sp.solveset(sp.Eq(lhs, rhs), bien, domain=sp.S.Reals))

    pt = {  # nhãn: (vế trái, vế phải, biến, tập nghiệm khung)
        "Bài 1": ((x + 1) * (2 - 3 * x), 0, x, {-1, R(2, 3)}),
        "Bài 3a": (6 * x + 4, 0, x, {R(-2, 3)}), "Bài 3b": (-14 * x - 28, 0, x, {-2}), "Bài 3c": (x / 3 - 5, 0, x, {15}),
        "Bài 4a": (5 * x - 30, 0, x, {6}), "Bài 4b": (4 - 3 * x, 11, x, {R(-7, 3)}),
        "Bài 5a": (5 * x * (2 * x - 3), 0, x, {0, R(3, 2)}), "Bài 5b": ((2 * x - 5) * (3 * x + 6), 0, x, {R(5, 2), -2}),
        "Bài 5c": ((R(2, 3) * x - 1) * (x / 2 + 3), 0, x, {R(3, 2), -6}),
        "Bài 5d": ((R(5, 2) * t - R(15, 2)) * (t / 5 + 5), 0, t, {3, -25}),
        "Bài 6": ((x - S(3)) * (2 * x - 4), 0, x, {S(3), 2}),
        "PT 3x(x-1)": (3 * x * (x - 1), 0, x, {0, 1}), "PT (x+3)(x-8)": ((x + 3) * (x - 8), 0, x, {-3, 8}),
        "PT (x-2)(2x+6)": ((x - 2) * (2 * x + 6), 0, x, {2, -3}),
        "PT (2x+1)(3x-1)": ((2 * x + 1) * (3 * x - 1), 0, x, {R(-1, 2), R(1, 3)}),
        "Ví dụ 1a": ((2 * x - 3)**2, (x + 7)**2, x, {10, R(-4, 3)}), "Ví dụ 1b": (x**2 - 9, 3 * (x + 3), x, {-3, 6}),
        "Bài 21": (x * (x - 6) + 2 * (x - 6), 0, x, {6, -2}),
        "Bài 22": (x**2 - 4 + (x - 2) * (2 * x + 1), 0, x, {2, -1}),
        "Bài 23": ((3 * x - 4)**2 - (x + 2)**2, 0, x, {3, R(1, 2)}),
        "Bài 24": (x**2 * (x - 3) + 4 * (3 - x), 0, x, {3, 2, -2}),
        "Ví dụ 2a": ((x + 3) / (x - 3) + (x - 2) / x, 2, x, {R(-3, 2)}),
        "Ví dụ 2b": (3 / (x - 2) + 2 / (x + 1), (2 * x + 5) / ((x - 2) * (x + 1)), x, set()),
        "Bài 25": (60 / x, 90 / (x + 20), x, {40}),
        "Bài 26": ((x - 1) / (x - 2) + 3, (x - 8) / (2 - x), x, {3}),
        "Bài 27": ((x + 3) / (x - 3) - 3 / x, 18 / (x**2 - 3 * x), x, {-3}),
        "Bài 28": (2 * x / (2 * x - 1) - (3 - x) / ((2 * x - 1) * (x + 2)), 3 / (x + 2), x, {0}),
        "Ví dụ 4": (6 / x, 7 / (x + 2), x, {12}), "Ví dụ 3": (14 / x, 21 / (x + 3), x, {6}),
        "Bài 29": (3 * x + 7 * (x + 5), 335, x, {30}),
        "Bài 30 (vận tốc)": (60 / (x + 5) + 60 / (x - 4), 120 / x, x, {40}),
        "Bài 31": ((6 - 2 * x) * (x + 1), 0, x, {3, -1}), "Bài 32": ((-x + 5) * (x - 7), 0, x, {5, 7}),
        "Bài 33": ((3 - x) * (x / 2 + 1), 0, x, {3, -2}),
        "Bài 34": ((R(13, 10) * x + R(26, 100)) * (R(2, 10) * x - 4), 0, x, {R(-1, 5), 20}),
        "Bài 35": ((2 * x + 4) * (x - S(2)), 0, x, {-2, S(2)}),
        "Bài 36": ((x - 1) * (3 - 2 * x) * (3 * x + 7), 0, x, {1, R(3, 2), R(-7, 3)}),
        "Bài 45": (3 * x * (x + 1) - 5 * (x + 1), 0, x, {-1, R(5, 3)}),
        "Bài 46": ((3 * x - 1)**2 - (x + 3) * (3 * x - 1), 0, x, {R(1, 3), 2}),
        "Bài 47": (3 * x * (x + 4) + x**2 - 16, 0, x, {-4, 1}),
        "Bài 48": ((3 * x - 2)**2 - (2 * x + 5)**2, 0, x, {7, R(-3, 5)}),
        "Bài 49": ((3 * x - 2) * (x + 1), x**2 - 1, x, {-1, R(1, 2)}),
        "Bài 50": (x / (2 * x - 1), (x - 2) / (2 * x + 5), x, {R(1, 5)}),
        "Bài 51": (2 / (x + 2) - 5 / (x - 2), (x + 6) / (x**2 - 4), x, {-5}),
        "Bài 52": ((x + 2) / (x - 2) - (x - 2) / (2 + x), (x**2 + 16) / (x**2 - 4), x, {4}),
        "Bài 53": (x / (x - 5) - 2 / (x + 5), x**2 / (x**2 - 25), x, {R(-10, 3)}),
        "Bài 54": (1 + (2 * x - 5) / (x - 2) - (3 * x - 5) / (x - 1), 0, x, {3}),
        "Bài 55": (x / 40 - (x + 30) / 50, 3, x, {720}),
        "Bài 56": (1800 / (x + 6), R(8, 10) * 1800 / x, x, {24}),
    }
    loi = 0
    for nhan, (l, r, bien, dap) in pt.items():
        g = nghiem(l, r, bien)
        ok = {sp.nsimplify(v) for v in g} == {sp.nsimplify(v) for v in dap}
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {nhan:22} {sorted(g, key=lambda v: float(v))}")

    def bang(nhan, bt, kq):
        nonlocal loi
        ok = sp.expand(bt - kq) == 0
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {nhan:22} {kq}")

    bang("Bài 8a", 6 * x - 2 * x**3, 2 * x * (3 - x**2))
    bang("Bài 8b", 5 * x**3 - 15 * x**2 * y, 5 * x**2 * (x - 3 * y))
    z = sp.Symbol("z")
    bang("TH1c R", 3 * x**3 * y**3 - 6 * x * y**3 * z + x * y, x * y * (3 * x**2 * y**2 - 6 * y**2 * z + 1))
    bang("Bài 9", 6 * a * b - 9 * a * b**2, 3 * a * b * (2 - 3 * b))
    bang("Bài 10", (2 * y - 3) * x + 4 * y * (2 * y - 3), (2 * y - 3) * (x + 4 * y))
    bang("Bài 11a", 9 * x**2 - 16, (3 * x - 4) * (3 * x + 4))
    bang("Bài 11b", 4 * x**2 - 12 * x * y + 9 * y**2, (2 * x - 3 * y)**2)
    bang("Bài 12", (x + 2)**2 - 9, (x - 1) * (x + 5))
    bang("Bài 13", 4 * a**2 + 4 * a + 1, (2 * a + 1)**2)
    bang("Bài 18 MTC", sp.lcm(2 * x + 6, x**2 - 9), 2 * (x - 3) * (x + 3))
    bang("Bài 37", x**3 + 4 * x, x * (x**2 + 4))
    bang("Bài 38", 4 * x**2 - 1, (2 * x - 1) * (2 * x + 1))
    # thay số
    chk = {
        "Bài 2": all(((x + 3) * (2 * x - 5)).subs(x, v) == 0 for v in (-3, R(5, 2))),
        "Bài 15b": sp.solveset(x**2 + 16, x, sp.S.Reals) == sp.S.EmptySet,
        "Bài 43": (x / (x - 2)).subs(x, -4) == (1 / (x + 1) + 1).subs(x, -4) == R(2, 3),
        "Bài 30 thời gian": R(120, 40) == 3,
    }
    for nhan, ok in chk.items():
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {nhan:22}")
    print("Lỗi:", loi)
    return loi


# ───────────────────────── ráp seed từ kết quả Gemini ─────────────────────────
def doc_gem(id_):
    g = json.loads((GEM / f"{id_}.json").read_text(encoding="utf-8"))
    return g.get("ket_qua") or g


# Claude soát đầu ra Gemini 11/12: tách "nên" thành dòng, thêm dòng khai triển (nhịp bài thi HS chép theo)
SUA_VD: dict[str, list[tuple[str, str]]] = {
    "Ví dụ 1": [("ta được $[[fill:(x-10)]][[fill:(3x+4)]]=0$.",
                 "ta được[[br]]$(2x-3-x-7)(2x-3+x+7)=0$[[br]]$[[fill:(x-10)]][[fill:(3x+4)]]=0$."),
                ("Ta giải hai phương trình sau: $", "Ta giải hai phương trình sau:[[br]]$"),
                ("[[br]]Và $", "[[br]]$")],
    "Ví dụ 2": [("Rút gọn và chuyển vế, ta được $[[fill:4x+6]]=0$ nên $x=",
                 "Khai triển, ta được $x^2+3x+x^2-5x+6=2x^2-6x$.[[br]]Rút gọn và chuyển vế, ta được $[[fill:4x+6]]=0$"
                 "[[br]]$x="),
                ("Rút gọn và chuyển vế, ta được $[[fill:3x]]=6$ nên $x=",
                 "Khai triển, ta được $3x+3+2x-4=2x+5$.[[br]]Rút gọn và chuyển vế, ta được $[[fill:3x]]=6$[[br]]$x="),
                ("$x=2$ [[fill:không thoả mãn]]", "$x=[[fill:2]]$ [[fill:không thoả mãn]]")],
    "Ví dụ 4": [("$12+2=[[fill:14]]$", "$[[fill:12]]+2=[[fill:14]]$"),
                ("Thời gian bạn Phong đi là $[[fill:\\dfrac{6}{x}]]$ (giờ).[[br]]Thời gian bạn Khang đi là $[[fill:\\dfrac{7}{x+2}]]$ (giờ).",
                 "Thời gian bạn Phong đi là $[[fill:\\dfrac{6}{x}]]$ (giờ); thời gian bạn Khang đi là $[[fill:\\dfrac{7}{x+2}]]$ (giờ).")],
}
SUA_LG: dict[str, list[tuple[str, str]]] = {
    "Bài 43.": [("Hai vế có giá trị bằng nhau nên $x=-4$ là nghiệm",
                 "Hai vế có giá trị bằng nhau.[[br]]Vậy $x=-4$ là nghiệm")],
}
SUA_GV = [("concept", "không dùng dấu tương đương", "mỗi phép biến đổi viết một dòng"),
          # khung lượt 3 (12/12) đổi số bài
          ("practice1", "Bài 7–13 ôn phân tích nhân tử phục vụ Bài 21–24; Bài 14–18 ôn ĐKXĐ",
           "Bài 1, 2, 5–9 ôn phương trình tích dạng sẵn; Bài 10–15 ôn phân tích nhân tử phục vụ Bài 21–24; Bài 16–20 ôn ĐKXĐ"),
          ("reflection", "Bài 31–56 in phiếu riêng (khoảng 91 phút); buổi sau chữa Bài 52, 54, 56",
           "Bài 31–55 in phiếu riêng (khoảng 90 phút); buổi sau chữa Bài 51, 53, 55")]


def sua_gem(s: str) -> str:
    s = (s or "").replace("[[br}}", "[[br]]")
    s = s.replace("\\\\end{cases}", "\\end{cases}")
    s = re.sub(r"(^|\[\[br\]\])Vậy ([^\[]*?)\[\[br\]\]Vậy chọn", lambda m: f"{m.group(1)}{m.group(2)[0].upper()}"
               f"{m.group(2)[1:]}[[br]]Vậy chọn", s)
    return s


def _va(dong: str) -> str:
    """Câu "Vậy … $x=a$; $x=b$." ⇒ "$x=a$ và $x=b$" (SGK Cánh Diều viết "và"; dấu ";" giữa hai đẳng thức
    bị trinh_bay_gate coi là dồn hai bước một dòng)."""
    if not dong.lstrip().startswith("Vậy") or "$; $" not in dong:
        return dong
    p = dong.split("$; $")
    return "$, $".join(p[:-1]) + "$ và $" + p[-1]


def sach(s: str) -> str:
    s = sua_gem(s)
    s = "[[br]]".join(_va(d) for d in re.split(r"\[\[br\]\]", s or ""))
    s = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", (s or "").strip())
    s = re.sub(r"^(\[\[br\]\])+", "", s)
    return s.replace("[[br]]", H)


def build_seed():
    ga, gb, gc = (doc_gem(f"p1ch2-1112-{c}") for c in "abc")
    LG_CU = {x["label"].strip(): x["solution"] for x in gb["bai"] + gc["bai"]}   # nhãn lượt 2
    for nhan, cap in SUA_LG.items():
        for a_, b_ in cap:
            assert a_ in LG_CU[nhan], (nhan, a_)
            LG_CU[nhan] = LG_CU[nhan].replace(a_, b_)
    LG = {k["nhan"]: LG_CU[k["nhan_cu"]] for k in BAI if k["nhan_cu"]}
    for f in sorted(GEM.glob("p1ch2-1212-sua*.json")):   # câu mới lượt 3, khoá theo nhãn mới
        g = doc_gem(f.stem)
        LG.update({x["label"].strip(): x["solution"] for x in g.get("bai", [])})
    VG = {x["label"].strip(): x["solution"] for x in ga["vi_du"]}
    if "Phong" in VG.get("Ví dụ 3", "") or "tốc độ" in VG.get("Ví dụ 3", ""):   # nhãn cũ của việc a 11/12
        VG["Ví dụ 3"], VG["Ví dụ 4"] = VG["Ví dụ 4"], VG["Ví dụ 3"]
    for f in sorted(GEM.glob("p1ch2-1112-suavd*.json")):
        g = doc_gem(f.stem)
        VG.update({x["label"].strip(): x["solution"] for x in g.get("vi_du", [])})
    for nhan_vd, cap in SUA_VD.items():
        for a_, b_ in cap:
            assert a_ in VG[nhan_vd], (nhan_vd, a_)
            VG[nhan_vd] = VG[nhan_vd].replace(a_, b_)
    thieu = [k["nhan"] for k in BAI if k["nhan"] not in LG] + [v["nhan"] for v in VIDU if v["nhan"] not in VG]
    assert not thieu, f"Gemini thiếu: {thieu}"

    def problem(k):
        b = {"type": "problem", "label": k["nhan"], "level": {"NB": 1, "TH": 2, "VD": 3}[k["muc"]], "tier": k["tier"],
             "dang_id": k["dang"], "statement": f"{k['de']} [[nguon:{k['nguon']}]]", "solution": sach(LG[k["nhan"]]),
             "hints": []}
        if k["kieu"] == "tn":
            b["options"] = k["options"]
        if k["muc"] == "NB":
            b["answer"] = k["dap"]
        return b

    def example(k):
        so = k["nhan"].split()[-1]
        text = rf"\textbf{{Ví dụ {so}.}} {k['de']} [[nguon:{k['nguon']}]][[br]]{MLG}{H}" + sach(VG[k["nhan"]])
        return {"type": "noted", "variant": "example", "text": text}

    def head(t):
        return {"type": "para", "variant": "heading", "text": t}

    p1, p2, bt = [], [], []
    cur = p1
    for k in K:
        if k["kieu"] == "heading":
            if k["tier"] == "btvn":
                bt.append(head(k["text"]))
                continue
            cur = p1 if k["text"].startswith("Nhận biết") else p2
            cur.append(head(k["text"]))
        elif k["kieu"] == "vd":
            p2.append(example(k))
        elif k["tier"] == "btvn":
            bt.append(problem(k))
        else:
            cur.append(problem(k))
    p1.insert(0, {"type": "para", "text": ga["dich"].strip()})

    # 11/12 print_gate: tiêu đề "2. Kiến thức cần nhớ" mồ côi cuối trang 1 ⇒ gọn hộp nhắc lại + gộp hai ý đầu thẻ 1
    for a_, b_ in [("Tìm mẫu thức chung: phân tích các mẫu thành nhân tử rồi lấy tích các nhân tử, ví dụ ",
                    "Mẫu thức chung: phân tích các mẫu thành nhân tử, ví dụ "),
                   (" và $x^2-9=(x-3)(x+3)$ có MTC là $2(x-3)(x+3)$", ", $x^2-9=(x-3)(x+3)$ có MTC $2(x-3)(x+3)$")]:
        assert a_ in ga["nhac_lai"], a_
        ga["nhac_lai"] = ga["nhac_lai"].replace(a_, b_)
    a_ = ("Dạng tổng quát: $(ax+b)(cx+d)=0$ ($a\\ne0$, $c\\ne0$).[[br]]$\\bullet$\\; Ý chính: tích bằng $0$ khi có "
          "một nhân tử bằng $0$.")
    assert a_ in ga["the"][0]["text"], a_
    ga["the"][0]["text"] = ga["the"][0]["text"].replace(
        a_, "Dạng $(ax+b)(cx+d)=0$ ($a\\ne0$, $c\\ne0$): tích bằng $0$ khi có một nhân tử bằng $0$.")
    gv = ga["gv"]
    for ch, a_, b_ in SUA_GV:
        assert a_ in gv[ch], a_
        gv[ch] = gv[ch].replace(a_, b_)
    opener = {"type": "opener", "title": "MỞ MÀN THỰC TẾ (3--5 phút)", "text": sach(ga["mo_man"]).replace(H, "[[br]]")}
    review = {"kind": "review", "number": 1, "title": "Khám phá", "teacher_note": gv["review"], "blocks": [
        opener, {"type": "para", "text": r"\textbf{Nhắc lại kiến thức đã học.}"},
        {"type": "noted", "variant": "note", "text": sach(ga["nhac_lai"]).replace(H, "[[br]]")}]}
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": gv["concept"],
               "blocks": [{"type": "noted", "variant": "theory", "title": t_["title"].strip(),
                           "text": sach(t_["text"]).replace(H, "[[br]]")} for t_ in ga["the"]]}
    st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "teacher_note": gv["practice1"],
           "blocks": p1}
    st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng",
           "teacher_note": gv["practice2"], "blocks": p2}
    mm = ga["so_do"]
    refl = {"kind": "reflection", "number": 5, "title": "Tổng kết", "teacher_note": gv["reflection"],
            "solution": mm["dap_an"].strip(),
            "blocks": [{"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": mm["root"],
                        "branches": [{"label": br["label"], "children": [{"label": c} for c in br["children"]]}
                                     for br in mm["branches"]]},
                       {"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}] + bt}
    seed = {
        "slug": OUT.stem,
        "title": "Bài 4. Phương trình quy về phương trình bậc nhất một ẩn, giải bài toán bằng cách lập phương trình",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG II · PHIẾU 1",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-02-bat-dang-thuc-bat-phuong-trinh",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "stages": [review, concept, st1, st2, refl],
    }
    nhan = [b_["label"] for s in seed["stages"] for b_ in s["blocks"] if b_.get("type") == "problem"]
    assert nhan == [f"Bài {i}." for i in range(1, 56)], nhan
    from gop_bai_ch2_9c import gop_bai_cung_lenh
    gop_bai_cung_lenh(seed, [
        # Trên lớp — Nhận biết
        {"labels": ["Bài 3.", "Bài 4."], "lenh": "Giải các phương trình:", "per_line": 2},
        {"labels": ["Bài 5.", "Bài 6.", "Bài 7.", "Bài 8.", "Bài 9."], "lenh": "Giải các phương trình:", "per_line": 2},
        {"labels": ["Bài 10.", "Bài 11.", "Bài 12.", "Bài 13.", "Bài 14.", "Bài 15."],
         "lenh": "Phân tích các đa thức sau thành nhân tử:", "per_line": 2},
        # Trên lớp — Thông hiểu
        {"labels": ["Bài 21.", "Bài 22.", "Bài 23.", "Bài 24."], "lenh": "Giải các phương trình:", "per_line": 2},
        {"labels": ["Bài 25.", "Bài 26.", "Bài 27.", "Bài 28."], "lenh": "Giải các phương trình:", "per_line": 2},
        # BTVN — Nhận biết
        {"labels": ["Bài 32.", "Bài 33.", "Bài 34.", "Bài 35.", "Bài 36."], "lenh": "Giải các phương trình:", "per_line": 2},
        {"labels": ["Bài 37.", "Bài 38."], "lenh": "Phân tích các đa thức sau thành nhân tử:", "per_line": 2},
        # BTVN — Thông hiểu
        {"labels": ["Bài 44.", "Bài 45.", "Bài 46.", "Bài 47.", "Bài 48."], "lenh": "Giải các phương trình:", "per_line": 2},
        {"labels": ["Bài 49.", "Bài 50.", "Bài 51.", "Bài 52.", "Bài 53."], "lenh": "Giải các phương trình:", "per_line": 2},
    ])
    return seed


def main():
    if "--kiem" in sys.argv:
        sys.exit(1 if kiem() else 0)
    if "--ghi" in sys.argv:
        seed = build_seed()
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(REPO))
        return
    for k in K:
        if k["kieu"] == "heading":
            print("##", k["text"], k["tier"])
        else:
            print(f'{k["nhan"]:9} {k["muc"]} {k["kieu"]} {k["dang"]:5} {k["tier"]:7} {k["de"][:70]}')


if __name__ == "__main__":
    main()
