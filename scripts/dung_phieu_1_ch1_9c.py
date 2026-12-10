#!/usr/bin/env python3
"""Dựng PHIẾU 1 chương I Đại số 9C theo luật 30/11 (Thầy duyệt TM 10/12/2026):
Giải hệ phương trình — khái niệm, thế, cộng đại số, quy về bậc nhất, đặt ẩn phụ (Bài 1, Bài 2).

Khung = thuyet-minh.json phiếu "1" (50 dòng: lớp 24 bài + BTVN 26 bài), mã câu ở
scripts/khung_ch1_9c_luat_30_11.py. Đề chép NGUYÊN VĂN từ ngân hàng
inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json (đã đối chiếu ảnh/pdftotext các đề có nghiệm lẻ)
và 3 câu SGK ngoài ngân hàng (đã mở ảnh trang: CTST 7-2 PDF tr.41, CD 8-1 PDF tr.38, CTST 8-1 PDF tr.31).
Đáp số: Claude tính bằng SymPy (hàm kiem()). Chữ (lời giải, ví dụ điền khuyết, thẻ lý thuyết, ghi chú GV):
Gemini — scripts/gemini/viec_1012_p1_ch1_9c.py → storage/gemini/xong/p1ch1-1012-{a,b,c}.json.

    .venv/bin/python scripts/dung_phieu_1_ch1_9c.py --kiem    # SymPy kiểm mọi đáp số trong khung
    .venv/bin/python scripts/dung_phieu_1_ch1_9c.py --ghi     # ráp seed từ kết quả Gemini
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED_DIR = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
OUT = SEED_DIR / "phieu-1-giai-he-phuong-trinh-the-cong-dat-an-phu.json"
GEM = REPO / "storage/gemini/xong"
H = r"[[br]]\hspace*{1.4em}"
MLG = r"{\sffamily\bfseries\color{brand}Lời giải}"


def he(a: str, b: str) -> str:
    return rf"$\begin{{cases}}{a}\\{b}\end{{cases}}$"


def he12(a: str, b: str) -> str:
    return rf"$\begin{{cases}}{a} & (1)\\{b} & (2)\end{{cases}}$"


TL = "Tài liệu MathTech `Phương trình và hệ phương trình bậc nhất hai ẩn', Trắc nghiệm"
CD1 = "Tài liệu ôn theo chủ đề, Chủ đề 1"
CTST9 = "SGK Toán 9 Chân trời sáng tạo tập một"
CD9 = "SGK Toán 9 Cánh Diều tập một"

# Mỗi mục: nhãn, mức, kiểu (tn = trắc nghiệm có options · tl = tự trình bày · vd = ví dụ mẫu), mã ngân hàng,
# nguồn hiển thị (Sổ tay GV), đề (LaTeX, đã có thẻ mức), options, đáp án gọn, dang_id, tier, ghi chú cho Gemini.
# Thứ tự trong danh sách = thứ tự in. NB trong mỗi mạch: trắc nghiệm trước, tự trình bày sau (dan_dat_gate).
K: list[dict] = []


def bai(nhan, muc, kieu, ma, nguon, de, dap, dang, tier="onclass", options=None, yc=""):
    K.append(dict(nhan=nhan, muc=muc, kieu=kieu, ma=ma, nguon=nguon, de=de, options=options or [],
                  dap=dap, dang=dang, tier=tier, yc=yc))


def vidu(nhan, muc, ma, nguon, de, dap, yc=""):
    K.append(dict(nhan=nhan, muc=muc, kieu="vd", ma=ma, nguon=nguon, de=de, options=[], dap=dap, dang="",
                  tier="", yc=yc))


def heading(t):
    K.append(dict(kieu="heading", text=t))


# ═════════════════════ LUYỆN TẬP 1 — NHẬN BIẾT (trên lớp) ═════════════════════
heading("Nhận biết — phương trình bậc nhất hai ẩn")
bai("Bài 1.", "NB", "tn", "tl-pthpt2-6-tr3", f"{TL}, Câu 1",
    r"[NB] Trong các hệ thức sau, hệ thức nào không phải là phương trình bậc nhất hai ẩn?",
    "B", "NB1", options=[r"$x-2y=3$", r"$0x-0y=5$", r"$0x+3y=1$", r"$-3x+0y=3$"],
    yc="$0x-0y=5$ có $a=b=0$ nên không phải phương trình bậc nhất hai ẩn.")
bai("Bài 2.", "NB", "tn", "tl-pthpt2-19-tr4", f"{TL}, Câu 14",
    r"[NB] Giá trị nào của $y_0$ để cặp số $(0{,}5;y_0)$ là nghiệm của phương trình $-2x+2y=3$?",
    "C", "NB4", options=[r"$y_0=-1$", r"$y_0=-2$", r"$y_0=2$", r"$y_0=3$"],
    yc="Thay $x=0{,}5$: $-1+2y_0=3$ nên $y_0=2$.")
bai("Bài 3.", "NB", "tn", "tl-pthpt2-17-tr4", f"{TL}, Câu 12",
    r"[NB] Tập nghiệm của phương trình $5x+0y=2$ được biểu diễn bởi",
    "C", "NB5", options=[r"đường thẳng $y=5x+2$", r"đường thẳng $y=\dfrac{2}{5}$", r"đường thẳng $x=\dfrac{2}{5}$",
                         r"đường thẳng $y=2-5x$"],
    yc="$5x+0y=2$ viết gọn là $x=\\dfrac25$, nghiệm $(\\dfrac25;y)$ với $y$ tuỳ ý: đường thẳng $x=\\dfrac25$ song song trục tung.")
bai("Bài 4.", "NB", "tl", "ctst-2-th1", f"{CTST9}, Bài 2, Thực hành 1",
    r"Xác định các hệ số $a$, $b$, $c$ của mỗi phương trình bậc nhất hai ẩn sau:[[br]]a) [NB] $x+5y=-4$;"
    r"[[br]]b) [NB] $\sqrt{3}x+y=0$;[[br]]c) [NB] $0x-\dfrac{3}{2}y=6$;[[br]]d) [NB] $2x+0y=-1{,}5$.",
    r"a) $a=1$, $b=5$, $c=-4$ · b) $a=\sqrt3$, $b=1$, $c=0$ · c) $a=0$, $b=-\dfrac32$, $c=6$ · d) $a=2$, $b=0$, $c=-1{,}5$",
    "NB2")
bai("Bài 5.", "NB", "tl", "cd-b2-vd2", f"{CD9}, §2, Ví dụ 2",
    r"Trong các cặp số sau, cặp số nào là nghiệm của phương trình $2x-3y=5$?[[br]]a) [NB] $(1;-1)$;"
    r"[[br]]b) [NB] $(0;5)$;[[br]]c) [NB] $(-2;-3)$.",
    r"a) là nghiệm ($2+3=5$) · b) không ($0-15=-15\ne5$) · c) là nghiệm ($-4+9=5$)", "NB3")

heading("Nhận biết — hệ hai phương trình bậc nhất hai ẩn")
bai("Bài 6.", "NB", "tn", "ctst-cc-tn6", f"{CTST9}, Bài tập cuối chương 1, Câu hỏi trắc nghiệm 6",
    r"[NB] Cặp số $(-2;-3)$ là nghiệm của hệ phương trình nào sau đây?",
    "C", "NB8", options=[he("x-2y=3", "2x+y=4"), he("2x-y=-1", "x-3y=8"), he("2x-y=-1", "x-3y=7"),
                         he("4x-2y=0", "x-3y=5")],
    yc="A: $-2+6=4\\ne3$; B: phương trình thứ hai $-2+9=7\\ne8$; C: $-4+3=-1$ và $-2+9=7$ đúng cả hai; D: $-8+6=-2\\ne0$.")
bai("Bài 7.", "NB", "tn", "gk1-lomonoxop-2024-C2", "GK1 THCS và THPT M.V. Lômônôxốp 2024--2025, Đề 2, Phần I Câu 2",
    "[NB] Cho hệ phương trình " + he12("2x-y=3", "3x+4y=-1")
    + r". Khi nhân hai vế của phương trình (1) với $4$ ta nhận được hệ phương trình:",
    "B", "NB9", options=[he("8x-4y=3", "3x+4y=-1"), he("8x-4y=12", "3x+4y=-1"), he("8x-4y=-12", "3x+4y=-1"),
                         he("8x+4y=12", "3x+4y=-1")])
bai("Bài 8.", "NB", "tl", "ctst-2-th3", f"{CTST9}, Bài 2, Thực hành 3",
    r"Trong các hệ phương trình sau, hệ phương trình nào là hệ hai phương trình bậc nhất hai ẩn?[[br]]a) [NB] "
    + he("x+3y=0", "4x-3y=-4") + r";\qquad b) [NB] " + he(r"\sqrt{3}x+0y=-5", r"0x+\dfrac{4}{5}y=3")
    + r";\qquad c) [NB] " + he("7x+2y=-5", "0x+0y=9") + ".",
    "a), b) là hệ hai phương trình bậc nhất hai ẩn; c) không phải ($0x+0y=9$ có $a=b=0$)", "NB6")
bai("Bài 9.", "NB", "tl", "cd-b2-lt4", f"{CD9}, §2, Luyện tập 4",
    "Cho hệ phương trình " + he("2x-5y=-2", "x+y=6")
    + r". Kiểm tra xem cặp số nào sau đây là nghiệm của hệ phương trình đã cho:[[br]]a) [NB] $(3;3)$;\qquad b) [NB] $(4;2)$.",
    r"a) không ($6-15=-9\ne-2$) · b) là nghiệm ($8-10=-2$ và $4+2=6$)", "NB7")
bai("Bài 10.", "NB", "tl", "ctst-3-vd4", f"{CTST9}, Bài 3, Ví dụ 4",
    "[NB] Tìm nghiệm của hệ phương trình sau bằng máy tính cầm tay[[br]]" + he("2x+5y=-4", "-3x+y=-11") + ".",
    r"$(x;y)=(3;-2)$", "NB11",
    yc="Lời giải nêu thao tác máy tính chung (chọn chương trình giải hệ hai phương trình bậc nhất hai ẩn, nhập lần lượt "
       "các hệ số $a_1=2$, $b_1=5$, $c_1=-4$, $a_2=-3$, $b_2=1$, $c_2=-11$, máy hiện $x=3$, $y=-2$), không ghi tên phím "
       "của một hãng máy cụ thể; rồi thử lại vào hai phương trình.")

heading("Nhận biết — kiến thức cũ dùng trong bài")
bai("Bài 11.", "NB", "tl", "ngoai:CTST7-2-tr40-1a", "SGK Toán 7 Chân trời sáng tạo tập hai, tr.40, Bài tập 1a",
    r"[NB] Thực hiện phép nhân $(4x-3)(x+2)$.", r"$4x^2+5x-6$", "NB10")
bai("Bài 12.", "NB", "tl", "ngoai:CD8-1-tr37-1ac", "SGK Toán 8 Cánh Diều tập một, tr.37, Bài tập 1a, 1c",
    r"Viết điều kiện xác định của mỗi phân thức sau:[[br]]a) [NB] $\dfrac{y}{3y+3}$;\qquad b) [NB] $\dfrac{x+y}{x-y}$.",
    r"a) $y\ne-1$ · b) $x\ne y$", "NB12")

# ═════════════════════ LUYỆN TẬP 2 — THÔNG HIỂU, VẬN DỤNG ═════════════════════
heading("Thông hiểu — phương pháp thế")
vidu("Ví dụ 1", "TH", "tl-cd1-1-tr5", f"{CD1}, Dạng 4, Ví dụ 4",
     r"Giải các hệ phương trình sau bằng phương pháp thế:[[br]]a) " + he("x-y=7", "3x+2y=1")
     + r";\qquad b) " + he("2x-5y=2", "3x-y=3") + ".",
     r"a) $(x;y)=(3;-4)$ (rút $x=y+7$) · b) $(x;y)=(1;0)$ (rút $y=3x-3$)")
bai("Bài 13.", "TH", "tl", "ck1-ngo-gia-tu-2025-I1", "CK1 THCS Ngô Gia Tự (Hà Nội) 2025--2026, mã đề 01, Câu I.1",
    "[TH] Giải hệ phương trình " + he("x=2y-1", "y=6-5x") + ".", r"$(x;y)=(1;1)$", "TH1")
bai("Bài 14.", "TH", "tl", "gk1-ngo-gia-tu-2025-1.2", "GK1 THCS Ngô Gia Tự 2025--2026, Bài 1.2",
    "[TH] Giải hệ phương trình " + he("-2x+3y=1", "x+5y=32") + ".", r"$(x;y)=(7;5)$", "TH2")
heading("Thông hiểu — phương pháp cộng đại số")
vidu("Ví dụ 2", "TH", "tl-cd1-2-tr5", f"{CD1}, Dạng 5, Ví dụ 5",
     r"Giải các hệ phương trình sau bằng phương pháp cộng:[[br]]a) " + he("4x+2y=8", "x+2y=5")
     + r";\qquad b) " + he("2x-3y=6", "x+4y=3") + ".",
     r"a) $(x;y)=(1;2)$ (trừ từng vế) · b) $(x;y)=(3;0)$ (nhân phương trình thứ hai với 2 rồi trừ từng vế)")
bai("Bài 15.", "TH", "tl", "gk1-thuc-nghiem-khgd-2026-I1", "GK1 Trường Thực nghiệm KHGD 2026--2027, Đề số 2, Bài I.1",
    "[TH] Giải hệ phương trình " + he("x+5y=11", "2x-5y=-8") + ".", r"$(x;y)=(1;2)$", "TH3")
bai("Bài 16.", "TH", "tl", "gk1-ngoc-lam-2025-T902-2", "GK1 THCS Ngọc Lâm 2025--2026, mã đề T902, Bài 2",
    "[TH] Giải hệ phương trình sau: " + he("7x+4y=18", "3x-4y=2") + ".", r"$(x;y)=(2;1)$", "TH4")
bai("Bài 17.", "TH", "tl", "gk1-hoang-hoa-tham-2025-I4", "GK1 THCS Hoàng Hoa Thám 2025--2026, Bài I.4",
    "[TH] Giải hệ phương trình " + he("3x-y=5", "5x+2y=23") + ".", r"$(x;y)=(3;4)$", "TH5")
heading("Thông hiểu — hệ quy về hệ bậc nhất hai ẩn")
vidu("Ví dụ 3", "TH", "tl-cd1-15-tr10", f"{CD1}, Bài 7a",
     "Giải hệ phương trình " + he("(x+1)(y-1)=xy-1", "(x-3)(y-3)=xy-3") + ".",
     r"$(x;y)=(2;2)$ (thu gọn: $-x+y=0$ và $x+y=4$)")
bai("Bài 18.", "TH", "tl", "ck1-ai-mo-2025-II1", "CK1 THCS Ái Mộ 2025--2026, mã đề 902, Bài II.1",
    "[TH] Giải hệ phương trình " + he("(3x+2)(2y-3)=6xy", "(4x+5)(y-5)=4xy") + ".", r"$(x;y)=(-2;-3)$", "TH6")
bai("Bài 19.", "TH", "tl", "gk1-phan-dinh-giot-2024-1c", "GK1 THCS Phan Đình Giót 2024--2025, Bài 1c",
    "[TH] Giải hệ phương trình " + he("(x+2)(y-5)=xy-50", "(x+4)(y+4)=xy+216") + ".", r"$(x;y)=(20;30)$", "TH7")
bai("Bài 20.", "TH", "tl", "gk1-nghia-tan-2026-d1-I2", "Đề minh hoạ GK1 THCS Nghĩa Tân 2026--2027, Đề số 01, Bài I.2",
    "[TH] Giải hệ phương trình sau: " + he("4(x-1)+3(y+1)=9", "3(x+2)-(y-4)=24") + ".", r"$(x;y)=(4;-2)$", "TH8")
# Thầy duyệt 10/12: thay gk1-nguyen-truong-to-2026-1.1b (nghiệm 13/18; 17/18) bằng câu cùng dạng nghiệm nguyên
bai("Bài 21.", "TH", "tl", "gk1-ai-mo-2025-d3-II", "GK1 THCS Ái Mộ 2025--2026, Đề số 3, Bài IIb",
    "[TH] Giải hệ phương trình " + he("5(x+2y)-3(x-y)=99", "x-3y=7x-4y-17") + ".",
    r"$(x;y)=(4;7)$", "TH9",
    yc="Phá ngoặc, chuyển vế thu gọn: $2x+13y=99$ và $-6x+y=-17$ (rút $y=6x-17$ rồi thế).")
bai("Bài 22.", "TH", "tl", "ck1-hoang-liet-2025-1-2", "CK1 THCS Hoàng Liệt 2025--2026, Bài 1.2",
    "[TH] Giải hệ phương trình " + he(r"3x-\dfrac{y}{2}=-1", r"\dfrac{x}{4}-\dfrac{y}{3}=-\dfrac{2}{3}") + ".",
    r"$(x;y)=(0;2)$", "TH10", yc="Bỏ mẫu: nhân phương trình thứ nhất với 2, phương trình thứ hai với 12: $6x-y=-2$ và $3x-4y=-8$.")
heading("Vận dụng — hệ đặt ẩn phụ")
vidu("Ví dụ 4", "VD", "tl-cd1-3-tr6", f"{CD1}, Dạng 6, Ví dụ 6a",
     "Giải hệ phương trình sau bằng phương pháp đặt ẩn phụ: "
     + he(r"\dfrac{1}{x}+\dfrac{1}{y}=\dfrac{1}{6}", r"\dfrac{3}{x}+\dfrac{4}{y}=\dfrac{3}{5}") + ".",
     r"ĐKXĐ $x\ne0$, $y\ne0$; $u=\dfrac1x$, $v=\dfrac1y$: $u+v=\dfrac16$, $3u+4v=\dfrac35$ nên $u=\dfrac1{15}$, $v=\dfrac1{10}$; "
     r"$(x;y)=(15;10)$ (thoả mãn)")
bai("Bài 23.", "VD", "tl", "gk1-ban-mai-2024-6T", "GK1 Ban Mai School 2024--2025, Mã đề 001, Phần riêng 2.2 Bài 6",
    "[VD] Giải hệ phương trình " + he(r"\dfrac{3}{x-1}+\dfrac{1}{y+2}=4", r"\dfrac{2}{x-1}-\dfrac{1}{y+2}=1") + ".",
    r"$(x;y)=(2;-1)$", "VD1", yc="ĐKXĐ $x\\ne1$, $y\\ne-2$; $u=1$, $v=1$.")
bai("Bài 24.", "VD", "tl", "gk1-nguyen-truong-to-2024-I5", "GK1 THCS Nguyễn Trường Tộ 2024--2025, Bài I.5",
    "[VD] Giải hệ phương trình " + he(r"\dfrac{1}{x-1}-\dfrac{3}{y-4}=-2", r"\dfrac{2}{x-1}+\dfrac{1}{y-4}=3") + ".",
    r"$(x;y)=(2;5)$", "VD2", yc="ĐKXĐ $x\\ne1$, $y\\ne4$; $u=1$, $v=1$.")

# ═════════════════════ BÀI TẬP VỀ NHÀ ═════════════════════
B = "btvn"
abc = lambda a, b, c: rf"$a={a}$; $b={b}$ và $c={c}$"  # noqa: E731
bai("Bài 25.", "NB", "tn", "tl-pthpt2-7-tr3", f"{TL}, Câu 2",
    r"[NB] Hệ số $a$, $b$ và $c$ tương ứng của phương trình bậc nhất hai ẩn $-2x=13$ là:", "A", "NB13", B,
    [abc(-2, 0, 13), abc(-2, 13, 0), abc(0, -2, 13), abc(13, 0, -2)])
bai("Bài 26.", "NB", "tn", "tl-pthpt2-8-tr3", f"{TL}, Câu 3",
    r"[NB] Hệ số $a$, $b$ và $c$ tương ứng của phương trình bậc nhất hai ẩn $-y-1=0$ là:", "B", "NB14", B,
    [abc(-1, 0, 1), abc(0, -1, 1), abc(1, -1, 1), abc(-1, -1, 0)], yc="Viết về dạng $0x-y=1$.")
bai("Bài 27.", "NB", "tn", "tl-pthpt2-9-tr3", f"{TL}, Câu 4",
    r"[NB] Hệ số $a$, $b$ và $c$ tương ứng của phương trình bậc nhất hai ẩn $x-y+5=0$ là:", "C", "NB15", B,
    [abc(1, 1, 0), abc(1, 1, -5), abc(1, -1, -5), abc(1, -1, 5)], yc="Viết về dạng $x-y=-5$.")
bai("Bài 28.", "NB", "tn", "tl-pthpt2-10-tr3", f"{TL}, Câu 5",
    r"[NB] Cặp số $(-2;3)$ là nghiệm của phương trình nào dưới đây?", "B", "NB16", B,
    [r"$x-y=1$", r"$2x-y=-7$", r"$2x+y=2$", r"$x-3y=-10$"])
bai("Bài 29.", "NB", "tn", "tl-pthpt2-11-tr3", f"{TL}, Câu 6",
    r"[NB] Cặp số nào không là nghiệm của phương trình $x+2y=-3$?", "C", "NB17", B,
    [r"$(1;-2)$", r"$(-2;-0{,}5)$", r"$(3;3)$", r"$(-5;1)$"])
bai("Bài 30.", "NB", "tn", "tl-pthpt2-12-tr3", f"{TL}, Câu 7",
    r"[NB] Cặp số nào là nghiệm của phương trình $3x-2y+1=0$?", "C", "NB18", B,
    [r"$(0;1)$", r"$(-1;1)$", r"$(-1;-1)$", r"$(5;3)$"])
bai("Bài 31.", "NB", "tn", "tl-pthpt2-20-tr4", f"{TL}, Câu 15",
    r"[NB] Giá trị nào của $x_0$ để cặp số $(x_0;-1)$ là nghiệm của phương trình $3x+y=2$?", "B", "NB19", B,
    [r"$x_0=-1$", r"$x_0=1$", r"$x_0=2$", r"$x_0=3$"])
bai("Bài 32.", "NB", "tn", "tl-pthpt2-15-tr3", f"{TL}, Câu 10",
    "[NB] Cho hệ phương trình " + he("x+3y=6", "-x-y=0") + ", cặp số nào sau đây là nghiệm của hệ phương trình?",
    "D", "NB23", B, [r"$(2;1)$", r"$(3;2)$", r"$(6;0)$", r"$(-3;3)$"])
abc2 = lambda a, b, c, d, e, f: rf"$a={a}$; $b={b}$; $c={c}$ và $a'={d}$; $b'={e}$; $c'={f}$"  # noqa: E731
bai("Bài 33.", "NB", "tn", "tl-pthpt2-14-tr3", f"{TL}, Câu 9",
    "[NB] Cho hệ phương trình " + he("x+3y=6", "-2x-y=-5")
    + r", hệ số $a$, $b$, $c$ và $a'$, $b'$, $c'$ của hệ phương trình là:", "B", "NB24", B,
    [abc2(3, 1, 6, -2, -1, -5), abc2(1, 3, 6, -2, -1, -5), abc2(1, 3, 6, -2, -1, 5), abc2(1, 3, 6, -1, -2, 5)],
    yc="Nguồn in nhầm hệ số thứ sáu là c (thay vì c'); phiếu đã sửa thành $c'$.")
bai("Bài 34.", "NB", "tn", "gk1-lomonoxop-2026-C1", "GK1 THCS và THPT M.V. Lô-mô-nô-xốp 2026--2027, Đề số 03, Phần I Câu 1",
    "[NB] Cho hệ phương trình " + he12("3x-y=5", "x+2y=4")
    + r". Khi nhân hai vế của phương trình (2) với $3$ ta được hệ phương trình nào sau đây?", "C", "NB25", B,
    [he("3x-y=5", "3x+2y=12"), he("3x-y=5", "3x+6y=4"), he("3x-y=5", "3x+6y=12"), he("3x-y=5", "3x+2y=4")])
bai("Bài 35.", "NB", "tn", "tl-cd1-5-tr8", f"{CD1}, Trắc nghiệm, Câu 4",
    r"[NB] Phương trình nào sau đây là phương trình bậc nhất hai ẩn?", "C", "NB27", B,
    [r"$3x^2+1=0$", r"$2y-1=5(y-3)$", r"$3x+\dfrac{y}{2}-5=0$", r"$5\sqrt{x}-y^2=0$"],
    yc="B chỉ có một ẩn $y$; A, D có bậc hai/căn.")
bai("Bài 36.", "NB", "tn", "tl-cd1-6-tr8", f"{CD1}, Trắc nghiệm, Câu 5",
    r"[NB] Trong các cặp số sau đây, cặp số nào là một nghiệm của phương trình $3x+2y=-1$?", "C", "NB28", B,
    [r"$(-1;2)$", r"$(0;-1)$", r"$(-1;1)$", r"$(1;-1)$"])
bai("Bài 37.", "NB", "tl", "ctst-2-bt2", f"{CTST9}, Bài 2, Bài tập 2",
    r"Trong các cặp số $(1;1)$, $(-2;5)$, $(0;2)$, cặp số nào là nghiệm của mỗi phương trình sau?[[br]]a) [NB] $4x+3y=7$;"
    r"\qquad b) [NB] $3x-4y=-1$.",
    r"a) $(1;1)$ và $(-2;5)$ · b) $(1;1)$", "NB20", B)
bai("Bài 38.", "NB", "tl", "cd-b2-vd7", f"{CD9}, §2, Ví dụ 7",
    r"Trong những trường hợp sau, hãy chỉ ra các hệ hai phương trình bậc nhất hai ẩn:[[br]]a) [NB] "
    + he("2x-3y=5", "x+3y=-11") + r";\qquad b) [NB] " + he("2x-3y=5", "3x=-6") + r";[[br]]c) [NB] "
    + he("9y=-27", "x+3y=-11") + r";\qquad d) [NB] " + he("x^2+y^2=121", "x+3y=-11") + ".",
    "a), b), c) là hệ hai phương trình bậc nhất hai ẩn; d) không phải ($x^2+y^2=121$ không là phương trình bậc nhất hai ẩn)",
    "NB21", B, yc="b) $3x=-6$ là $3x+0y=-6$; c) $9y=-27$ là $0x+9y=-27$.")
bai("Bài 39.", "NB", "tl", "ctst-2-bt4", f"{CTST9}, Bài 2, Bài tập 4",
    "[NB] Cho hệ phương trình " + he("4x-y=2", "x+3y=7")
    + r". Cặp số nào dưới đây là nghiệm của hệ phương trình đã cho?[[br]]\textbf{a)} $(2;2)$;\qquad \textbf{b)} $(1;2)$;"
    r"\qquad \textbf{c)} $(-1;-2)$.",
    r"b) $(1;2)$", "NB22", B)
bai("Bài 40.", "NB", "tl", "cd-b2-bt2", f"{CD9}, §2, Bài tập 2",
    "Cho hệ phương trình " + he("x+2y=1", "3x-2y=3")
    + r". Trong các cặp số sau, cặp số nào là nghiệm của hệ phương trình đã cho?[[br]]a) [NB] $(3;-1)$;\qquad b) [NB] $(1;0)$.",
    r"a) không ($9+2=11\ne3$) · b) là nghiệm", "NB26", B)
bai("Bài 41.", "NB", "tl", "ngoai:CTST8-1-tr30-2ab", "SGK Toán 8 Chân trời sáng tạo tập một, tr.30, Bài tập 2a, 2b",
    r"Viết điều kiện xác định của các phân thức sau:[[br]]a) [NB] $\dfrac{4x-1}{2x-6}$;\qquad b) [NB] $\dfrac{x-10}{x+3y}$.",
    r"a) $x\ne3$ · b) $x+3y\ne0$", "NB29", B)
bai("Bài 42.", "TH", "tl", "gk1-van-phuc-2024-1a", "GK1 THCS Vạn Phúc 2024--2025, Câu 1a",
    "[TH] Giải hệ phương trình " + he("3x+2y=1", "x+2y=-1") + ".", r"$(x;y)=(1;-1)$", "TH11", B)
bai("Bài 43.", "TH", "tl", "ck1-hai-ba-trung-2024-I1b", r"CK1 Phòng GD\&ĐT Hai Bà Trưng 2024--2025, Bài I.1b",
    "[TH] Giải hệ phương trình " + he("3x-y=8", "x+y=4") + ".", r"$(x;y)=(3;1)$", "TH12", B)
bai("Bài 44.", "TH", "tl", "gk1-ngoc-lam-2025-T901-2", "GK1 THCS Ngọc Lâm 2025--2026, mã đề T901, Bài 2",
    "[TH] Giải hệ phương trình sau: " + he("2x+y=6", "x-y=12") + ".", r"$(x;y)=(6;-6)$", "TH13", B)
bai("Bài 45.", "TH", "tl", "ck1-hoai-duc-2024-1c", "CK1 Phòng GDĐT Hoài Đức 2024--2025, Bài 1c",
    "[TH] Giải hệ phương trình " + he("(x+2)(y-3)=xy", "(x-1)(y-2)=xy") + ".",
    r"$(x;y)=\left(-\dfrac{2}{7};\dfrac{18}{7}\right)$", "TH14", B,
    yc="Thu gọn: $-3x+2y=6$ và $2x+y=2$. Nghiệm lẻ nhưng đúng đề gốc (đã đối chiếu PDF).")
bai("Bài 46.", "TH", "tl", "gk1-den-lu-2025-II", "GK1 THCS Đền Lừ 2025--2026, Bài IIb",
    "[TH] Giải hệ phương trình " + he("5(x-2)+3y=9", "3x-4(4-y)=2") + ".", r"$(x;y)=(2;3)$", "TH15", B,
    yc="Thu gọn: $5x+3y=19$ và $3x+4y=18$.")
bai("Bài 47.", "TH", "tl", "gk1-ngo-sy-lien-2024-I2", "GK1 THCS Ngô Sỹ Liên 2024--2025, Bài I.2b",
    "[TH] Giải hệ phương trình " + he(r"\dfrac{x-y}{4}=\dfrac{x+y}{2}", r"\dfrac{x}{3}=\dfrac{y}{5}+1") + ".",
    r"$(x;y)=\left(\dfrac{5}{2};-\dfrac{5}{6}\right)$", "TH16", B,
    yc="Bỏ mẫu: $x-y=2(x+y)$ nên $x+3y=0$; $5x=3y+15$ nên $5x-3y=15$. Nghiệm lẻ nhưng đúng đề gốc (đã xem ảnh đề).")
bai("Bài 48.", "TH", "tl", "ck1-dong-da-2025-I2", "CK1 THCS Đống Đa 2025--2026, Bài I.2",
    "[TH] Giải hệ phương trình " + he("x+y+2(x-y)=0", "2(x+y)+3(x-y)=2") + ".", r"$(x;y)=(1;3)$", "TH17", B,
    yc="Thu gọn: $3x-y=0$ và $5x-y=2$.")
bai("Bài 49.", "VD", "tl", "gk1-ly-nam-de-2024-Id", "GK1 THCS Lý Nam Đế 2024--2025, Bài I.d",
    "[VD] Giải hệ phương trình " + he(r"\dfrac{2}{x-1}+\dfrac{2}{y+1}=1", r"\dfrac{1}{x-1}-\dfrac{1}{y+1}=0") + ".",
    r"$(x;y)=(5;3)$", "VD3", B, yc="ĐKXĐ $x\\ne1$, $y\\ne-1$; $u=v=\\dfrac14$.")
bai("Bài 50.", "VD", "tl", "gk1-da-tri-tue-2025-2", r"GK1 TH, THCS \& THPT Đa Trí Tuệ 2025--2026, Đề 02, Bài 2b",
    "[VD] Giải hệ phương trình " + he(r"\dfrac{3}{x+1}+\dfrac{2}{y-1}=5", r"\dfrac{2}{x+1}-\dfrac{1}{y-1}=1") + ".",
    r"$(x;y)=(0;2)$", "VD4", B, yc="ĐKXĐ $x\\ne-1$, $y\\ne1$; $u=1$, $v=1$.")

BAI = [k for k in K if k["kieu"] in ("tn", "tl")]
VIDU = [k for k in K if k["kieu"] == "vd"]


# ───────────────────────── kiểm đáp số bằng SymPy ─────────────────────────
def kiem() -> int:
    import sympy as sp
    x, y = sp.symbols("x y")
    R = sp.Rational

    def giai(e1, e2):
        s = sp.solve([e1, e2], [x, y], dict=True)
        assert len(s) == 1, (e1, e2, s)
        return (s[0][x], s[0][y])

    he_ = {  # nhãn: (pt1, pt2, đáp số khung)
        "Ví dụ 1a": (x - y - 7, 3 * x + 2 * y - 1, (3, -4)), "Ví dụ 1b": (2 * x - 5 * y - 2, 3 * x - y - 3, (1, 0)),
        "Ví dụ 2a": (4 * x + 2 * y - 8, x + 2 * y - 5, (1, 2)), "Ví dụ 2b": (2 * x - 3 * y - 6, x + 4 * y - 3, (3, 0)),
        "Ví dụ 3": ((x + 1) * (y - 1) - (x * y - 1), (x - 3) * (y - 3) - (x * y - 3), (2, 2)),
        "Ví dụ 4": (1 / x + 1 / y - R(1, 6), 3 / x + 4 / y - R(3, 5), (15, 10)),
        "Bài 10.": (2 * x + 5 * y + 4, -3 * x + y + 11, (3, -2)),
        "Bài 13.": (x - (2 * y - 1), y - (6 - 5 * x), (1, 1)), "Bài 14.": (-2 * x + 3 * y - 1, x + 5 * y - 32, (7, 5)),
        "Bài 15.": (x + 5 * y - 11, 2 * x - 5 * y + 8, (1, 2)), "Bài 16.": (7 * x + 4 * y - 18, 3 * x - 4 * y - 2, (2, 1)),
        "Bài 17.": (3 * x - y - 5, 5 * x + 2 * y - 23, (3, 4)),
        "Bài 18.": ((3 * x + 2) * (2 * y - 3) - 6 * x * y, (4 * x + 5) * (y - 5) - 4 * x * y, (-2, -3)),
        "Bài 19.": ((x + 2) * (y - 5) - (x * y - 50), (x + 4) * (y + 4) - (x * y + 216), (20, 30)),
        "Bài 20.": (4 * (x - 1) + 3 * (y + 1) - 9, 3 * (x + 2) - (y - 4) - 24, (4, -2)),
        "Bài 21.": (5 * (x + 2 * y) - 3 * (x - y) - 99, x - 3 * y - (7 * x - 4 * y - 17), (4, 7)),
        "Bài 22.": (3 * x - y / 2 + 1, x / 4 - y / 3 + R(2, 3), (0, 2)),
        "Bài 23.": (3 / (x - 1) + 1 / (y + 2) - 4, 2 / (x - 1) - 1 / (y + 2) - 1, (2, -1)),
        "Bài 24.": (1 / (x - 1) - 3 / (y - 4) + 2, 2 / (x - 1) + 1 / (y - 4) - 3, (2, 5)),
        "Bài 42.": (3 * x + 2 * y - 1, x + 2 * y + 1, (1, -1)), "Bài 43.": (3 * x - y - 8, x + y - 4, (3, 1)),
        "Bài 44.": (2 * x + y - 6, x - y - 12, (6, -6)),
        "Bài 45.": ((x + 2) * (y - 3) - x * y, (x - 1) * (y - 2) - x * y, (R(-2, 7), R(18, 7))),
        "Bài 46.": (5 * (x - 2) + 3 * y - 9, 3 * x - 4 * (4 - y) - 2, (2, 3)),
        "Bài 47.": ((x - y) / 4 - (x + y) / 2, x / 3 - y / 5 - 1, (R(5, 2), R(-5, 6))),
        "Bài 48.": (x + y + 2 * (x - y), 2 * (x + y) + 3 * (x - y) - 2, (1, 3)),
        "Bài 49.": (2 / (x - 1) + 2 / (y + 1) - 1, 1 / (x - 1) - 1 / (y + 1), (5, 3)),
        "Bài 50.": (3 / (x + 1) + 2 / (y - 1) - 5, 2 / (x + 1) - 1 / (y - 1) - 1, (0, 2)),
        "Mở màn (cam x, quýt y)": (x + y - 17, 10 * x + 3 * y - 100, (7, 10)),
    }
    loi = 0
    for nhan, (a, b, dap) in he_.items():
        g = giai(a, b)
        ok = tuple(sp.nsimplify(v) for v in g) == tuple(sp.nsimplify(v) for v in dap)
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {nhan:24} {g}")

    def la_nghiem(pt, p):
        return sp.simplify(pt.subs({x: p[0], y: p[1]})) == 0

    tn = {  # trắc nghiệm / cặp số: nhãn → (danh sách kiểm, đáp án khung)
        "Bài 2.": ([sp.solve(-2 * R(1, 2) + 2 * sp.Symbol("t") - 3)[0]], [2]),
        "Bài 31.": ([sp.solve(3 * sp.Symbol("t") - 1 - 2)[0]], [1]),
    }
    for nhan, (got, want) in tn.items():
        ok = got == want
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {nhan:24} {got}")
    cap = {  # nhãn: (các phương trình, các cặp, kỳ vọng nghiệm-đúng theo thứ tự)
        "Bài 5.": ([2 * x - 3 * y - 5], [(1, -1), (0, 5), (-2, -3)], [True, False, True]),
        "Bài 6.": (None, None, None),
        "Bài 9.": ([2 * x - 5 * y + 2, x + y - 6], [(3, 3), (4, 2)], [False, True]),
        "Bài 28.": (None, None, None),
        "Bài 29.": ([x + 2 * y + 3], [(1, -2), (-2, R(-1, 2)), (3, 3), (-5, 1)], [True, True, False, True]),
        "Bài 30.": ([3 * x - 2 * y + 1], [(0, 1), (-1, 1), (-1, -1), (5, 3)], [False, False, True, False]),
        "Bài 32.": ([x + 3 * y - 6, -x - y], [(2, 1), (3, 2), (6, 0), (-3, 3)], [False, False, False, True]),
        "Bài 36.": ([3 * x + 2 * y + 1], [(-1, 2), (0, -1), (-1, 1), (1, -1)], [False, False, True, False]),
        "Bài 37a": ([4 * x + 3 * y - 7], [(1, 1), (-2, 5), (0, 2)], [True, True, False]),
        "Bài 37b": ([3 * x - 4 * y + 1], [(1, 1), (-2, 5), (0, 2)], [True, False, False]),
        "Bài 39.": ([4 * x - y - 2, x + 3 * y - 7], [(2, 2), (1, 2), (-1, -2)], [False, True, False]),
        "Bài 40.": ([x + 2 * y - 1, 3 * x - 2 * y - 3], [(3, -1), (1, 0)], [False, True]),
    }
    p = (-2, -3)
    cap["Bài 6."] = ([None], None, None)
    he6 = [[x - 2 * y - 3, 2 * x + y - 4], [2 * x - y + 1, x - 3 * y - 8], [2 * x - y + 1, x - 3 * y - 7],
           [4 * x - 2 * y, x - 3 * y - 5]]
    got6 = [all(la_nghiem(e, p) for e in h) for h in he6]
    ok = got6 == [False, False, True, False]
    loi += not ok
    print(f"{'OK ' if ok else 'SAI'} {'Bài 6. (C)':24} {got6}")
    pt28 = [x - y - 1, 2 * x - y + 7, 2 * x + y - 2, x - 3 * y + 10]
    got28 = [la_nghiem(e, (-2, 3)) for e in pt28]
    ok = got28 == [False, True, False, False]
    loi += not ok
    print(f"{'OK ' if ok else 'SAI'} {'Bài 28. (B)':24} {got28}")
    for nhan, (pts, caps, want) in cap.items():
        if nhan in ("Bài 6.", "Bài 28."):
            continue
        got = [all(la_nghiem(e, c) for e in pts) for c in caps]
        ok = got == want
        loi += not ok
        print(f"{'OK ' if ok else 'SAI'} {nhan:24} {got}")
    nhan_da_thuc = sp.expand((4 * x - 3) * (x + 2))
    ok = nhan_da_thuc == 4 * x**2 + 5 * x - 6
    loi += not ok
    print(f"{'OK ' if ok else 'SAI'} {'Bài 11.':24} {nhan_da_thuc}")
    print("Lỗi:", loi)
    return loi


# ───────────────────────── ráp seed từ kết quả Gemini ─────────────────────────
def doc_gem(id_):
    f = GEM / f"{id_}.json"
    g = json.loads(f.read_text(encoding="utf-8"))
    return g.get("ket_qua") or g


def sua_gem(s: str) -> str:
    """Claude soát đầu ra Gemini 10/12: vá lỗi gõ máy móc (không đổi nội dung toán)."""
    s = (s or "").replace("[[br}}", "[[br]]")                       # Gemini gõ sai token xuống dòng
    s = s.replace("\\\\end{cases}", "\\end{cases}")                  # Bài 23: '\\end{cases}' làm vỡ hệ
    # Câu trắc nghiệm: "Vậy cặp số … ." rồi "Vậy chọn X." ⇒ chỉ giữ một chữ "Vậy"
    s = re.sub(r"(^|\[\[br\]\])Vậy ([^\[]*?)\[\[br\]\]Vậy chọn", lambda m: f"{m.group(1)}{m.group(2)[0].upper()}"
               f"{m.group(2)[1:]}[[br]]Vậy chọn", s)
    return s


# Ví dụ 1: tách bước "5y+21=1 nên y=-4" thành từng dòng (nhịp bài thi, HS chép theo)
SUA_VD = {
    "Ví dụ 1": [("Ta có $[[fill:5y]]+21=1$, nên $y=[[fill:-4]]$.",
                 "Ta có $[[fill:5y]]+21=1$[[br]]$5y=[[fill:-20]]$[[br]]$y=[[fill:-4]]$."),
                ("Ta có $[[fill:-13x]]+15=2$, nên $x=[[fill:1]]$.",
                 "Ta có $[[fill:-13x]]+15=2$[[br]]$-13x=[[fill:-13]]$[[br]]$x=[[fill:1]]$."),
                ("Thay $y=-4$ vào", "Thay $y=[[fill:-4]]$ vào"), ("Thay $x=1$ vào", "Thay $x=[[fill:1]]$ vào")],
    "Ví dụ 2": [("Thay $y=0$ vào", "Thay $y=[[fill:0]]$ vào")],
    "Ví dụ 3": [("$[[fill:2y]]=4$", "$[[fill:2y]]=[[fill:4]]$"),
                ("Thay $y=2$ vào phương trình $-x+y=0$", "Thay $y=[[fill:2]]$ vào phương trình $-x+y=[[fill:0]]$")],
    # Ví dụ 4: dòng dưới in lại giá trị ô trên ⇒ khoét luôn
    "Ví dụ 4": [("Thay $v=\\dfrac{1}{10}$ vào", "Thay $v=[[fill:\\dfrac{1}{10}]]$ vào"),
                ("Với $u=\\dfrac{1}{15}$ ta có $\\dfrac{1}{x}=\\dfrac{1}{15}$",
                 "Với $u=[[fill:\\dfrac{1}{15}]]$ ta có $\\dfrac{1}{x}=[[fill:\\dfrac{1}{15}]]$"),
                ("Với $v=\\dfrac{1}{10}$ ta có $\\dfrac{1}{y}=\\dfrac{1}{10}$",
                 "Với $v=[[fill:\\dfrac{1}{10}]]$ ta có $\\dfrac{1}{y}=[[fill:\\dfrac{1}{10}]]$")],
}


def sach(s: str) -> str:
    s = sua_gem(s)
    s = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", (s or "").strip())
    s = re.sub(r"^(\[\[br\]\])+", "", s)
    # thụt đầu dòng như các phiếu đã duyệt
    return s.replace("[[br]]", H)


def build_seed():
    ga, gb, gc = (doc_gem(f"p1ch1-1012-{c}") for c in "abc")
    LG = {x["label"].strip(): x["solution"] for x in gb["bai"] + gc["bai"]}
    # Thầy duyệt 10/12: Bài 21 thay câu ⇒ lời giải mới ở việc p1ch1-1012-d (đè lời giải cũ của việc b)
    gd = doc_gem("p1ch1-1012-d")
    LG.update({x["label"].strip(): x["solution"] for x in gd["bai"]})
    VG = {x["label"].strip(): x["solution"] for x in ga["vi_du"]}
    for nhan_vd, cap in SUA_VD.items():
        for a, b in cap:
            assert a in VG[nhan_vd], (nhan_vd, a)
            VG[nhan_vd] = VG[nhan_vd].replace(a, b)
    a = "$(x+1)(y-1)=xy-x+y-1$ (Toán 7)"
    assert a in ga["nhac_lai"]
    ga["nhac_lai"] = ga["nhac_lai"].replace(a, "$(x+1)(y-1)=xy-x+y-1$ (Toán 8)")
    for br in ga["so_do"]["branches"]:
        br["children"] = [c.replace("u, v", "$u$, $v$") for c in br["children"]]
    thieu = [k["nhan"] for k in BAI if k["nhan"] not in LG] + [v["nhan"] for v in VIDU if v["nhan"] not in VG]
    assert not thieu, f"Gemini thiếu: {thieu}"

    def problem(k):
        b = {"type": "problem", "label": k["nhan"], "level": {"NB": 1, "TH": 2, "VD": 3}[k["muc"]], "tier": k["tier"],
             "dang_id": k["dang"], "statement": f"{k['de']} [[nguon:{k['nguon']}]]", "solution": sach(LG[k["nhan"]]),
             "hints": []}
        if k["kieu"] == "tn":
            b["options"] = k["options"]
        if k["muc"] == "NB":  # TH/VD: lời giải đã có câu "Vậy", answer gọn thì trinh_bay_gate đòi "Vậy"
            b["answer"] = k["dap"]
        return b

    def example(k):
        so = k["nhan"].split()[-1]
        text = (rf"\textbf{{Ví dụ {so}.}} {k['de']} [[nguon:{k['nguon']}]][[br]]{MLG}{H}" + sach(VG[k["nhan"]]))
        return {"type": "noted", "variant": "example", "text": text}

    def head(t):
        return {"type": "para", "variant": "heading", "text": t}

    p1, p2, bt = [], [], []
    dich = {"type": "para", "text": ga["dich"].strip()}
    cur = p1
    for k in K:
        if k["kieu"] == "heading":
            cur = p1 if k["text"].startswith("Nhận biết") else p2
            cur.append(head(k["text"]))
        elif k["kieu"] == "vd":
            p2.append(example(k))
        elif k["tier"] == "btvn":
            bt.append(problem(k))
        else:
            cur.append(problem(k))
    p1.insert(0, dich)

    gv = ga["gv"]
    opener = {"type": "opener", "title": "MỞ MÀN THỰC TẾ (3--5 phút)", "text": sach(ga["mo_man"]).replace(H, "[[br]]")}
    review = {"kind": "review", "number": 1, "title": "Khám phá", "teacher_note": gv["review"], "blocks": [
        opener, {"type": "para", "text": r"\textbf{Nhắc lại kiến thức đã học.}"},
        {"type": "noted", "variant": "note", "text": sach(ga["nhac_lai"]).replace(H, "[[br]]")}]}
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": gv["concept"],
               "blocks": [{"type": "noted", "variant": "theory", "title": t["title"].strip(),
                           "text": sach(t["text"]).replace(H, "[[br]]")} for t in ga["the"]]}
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
        "title": "Bài 1, Bài 2. Giải hệ phương trình: thế, cộng đại số, quy về bậc nhất, đặt ẩn phụ",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG I · PHIẾU 1",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "stages": [review, concept, st1, st2, refl],
    }
    nhan = [b["label"] for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"]
    assert nhan == [f"Bài {i}." for i in range(1, 51)], nhan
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
            print("##", k["text"])
        else:
            print(f'{k["nhan"]:9} {k["muc"]} {k["kieu"]} {k["dang"]:5} {k["tier"]:7} {k["de"][:70]}')


if __name__ == "__main__":
    main()
