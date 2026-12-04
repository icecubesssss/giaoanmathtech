#!/usr/bin/env python3
"""Dựng lại phiếu 1 chương VI 9C (Bài 19 — phương trình bậc hai, biện luận số nghiệm) theo luật 30/11.

Khung: thuyết minh chương VI (scripts/tm_ch6_9c_luat_30_11.py, phiếu "1": 29 dòng lớp + 18 dòng BTVN).
Nội dung tái dùng từ seed cũ đã duyệt (sao lưu storage/thung-rac/2026-12-04-chuong-06-9c/…):
lý thuyết, 7 ví dụ, lời giải đã kiểm. Câu NB mới chép NGUYÊN VĂN (Thầy 04/12: không tự soạn) từ
  S2 = inputs/refs/tailieuthamkhao/phuongtrinhbac2vaViete.pdf tr.41–43 (Chủ đề 5),
  SGK Toán 8 tập một tr.33 (2.2, 2.4), SGK Toán 9 tập một tr.41 (2.16), SGK Toán 9 tập hai Bài 19, 20.
Đáp số đã kiểm SymPy. Lời giải câu mới: Claude viết (thợ Gemini 04/12 lỗi tài khoản Antigravity).
Script chỉ XẾP LẠI: hết NB → hết TH, mỗi bài một mức, bài TH chỉ đề (bỏ ý NB dẫn bước).

    .venv/bin/python scripts/dung_phieu_1_ch6_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_1_ch6_9c.py --ghi    # ghi seed
"""
import copy
import json
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-04-chuong-06-9c/seed-truoc-dung-lai-luat-30-11/"
          "phieu-1-phuong-trinh-bac-hai-bien-luan-so-nghiem.json")
OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
           "phieu-1-phuong-trinh-bac-hai-bien-luan-so-nghiem.json")
H = r"[[br]]\hspace*{1.4em}"
S2 = "tài liệu tham khảo Chủ đề 5"

cu = json.loads(CU.read_text(encoding="utf-8"))
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b.get("text", "")) if b.get("variant") == "example" else None
        if m:
            VIDU[m.group(1)] = b


def P(nhan, muc, tier, dang, de, giai, options=None, dung_sai=None, answer=""):
    b = {"type": "problem", "label": nhan, "level": 1 if muc == "NB" else 2, "tier": tier,
         "dang_id": dang, "statement": de, "solution": giai, "hints": []}
    if options:
        b["options"] = options
    if dung_sai:
        b["dung_sai"] = dung_sai
    if answer:
        b["answer"] = answer
    return b


def cu_bai(nhan_cu, nhan, dang, **sua):
    b = copy.deepcopy(BAI[nhan_cu])
    b.update(label=nhan, dang_id=dang, **sua)
    return b


def bo_nhan(sol):
    """Lời giải cũ chỉ còn một ý: bỏ nhãn 'a) '/'b) ' ở đầu dòng."""
    return re.sub(r"(^|\[\[br\]\])[a-d]\) ", r"\1", sol)


def doan(sol, y):
    """Lấy phần lời giải của ý `y` ('b') trong lời giải cũ nhiều ý."""
    m = re.search(rf"(?:^|\[\[br\]\]){y}\) (.*?)(?=\[\[br\]\][a-z]\) |$)", sol, re.S)
    return m.group(1)


def heading(t):
    return {"type": "para", "variant": "heading", "text": t}


MCQ_PT = ["Phương trình vô nghiệm.", "Phương trình có nghiệm kép.",
          "Phương trình có hai nghiệm phân biệt.", "Phương trình vô số nghiệm."]
QQ = r"\qquad "

# ───────────────────────── NHẬN BIẾT (trên lớp) ─────────────────────────
NB = [
    P("Bài 1.", "NB", "onclass", "NB1",
      r"[NB] Tròn nói: ``Phương trình (ẩn $x$) $mx^2+2x+1=0$ ($m$ là một số cho trước) là một phương trình "
      r"bậc hai với $a=m$, $b=2$, $c=1$''. Tròn nói như vậy có đúng không? Vì sao? [[nguon:SGK Toán 9 tập hai, Bài 19, Tranh luận]]",
      r"Ý kiến của Tròn chưa đúng." + H + r"Phương trình $mx^2+2x+1=0$ chỉ là phương trình bậc hai khi $m\ne 0$, "
      r"khi đó $a=m$, $b=2$, $c=1$." + H + r"Khi $m=0$, phương trình trở thành $2x+1=0$, không phải là phương trình bậc hai."
      + H + r"Vậy phương trình đã cho là phương trình bậc hai khi $m\ne 0$.",
      answer=r"Chưa đúng: cần thêm $m\ne 0$"),
    P("Bài 2.", "NB", "onclass", "NB2",
      r"[NB] Anh Pi hỏi: ``Có thể nói gì về nghiệm của phương trình bậc hai $ax^2+bx+c=0$ nếu $a$ và $c$ trái dấu?'' "
      r"[[nguon:SGK Toán 9 tập hai, Bài 19, Thử thách nhỏ]]",
      r"Vì $a$ và $c$ trái dấu nên $ac<0$, tức là $-4ac>0$." + H + r"Mà $b^2\ge 0$ nên $\Delta=b^2-4ac>0$."
      + H + r"Vậy phương trình có hai nghiệm phân biệt.",
      answer="Có hai nghiệm phân biệt"),
    P("Bài 3.", "NB", "onclass", "NB3",
      r"[NB] Các nghiệm của phương trình $x^2+7x+12=0$ là [[nguon:SGK Toán 9 tập hai, Bài tập 6{.}41]]",
      r"Ta có $a=1$, $b=7$, $c=12$." + H + r"$\Delta=7^2-4\cdot 1\cdot 12=49-48=1>0$ nên phương trình có hai nghiệm phân biệt"
      + H + r"$x_1=\dfrac{-7+1}{2}=-3$ và $x_2=\dfrac{-7-1}{2}=-4$." + H + "Vậy chọn B.",
      options=[r"$x_1=3$; $x_2=4$.", r"$x_1=-3$; $x_2=-4$.", r"$x_1=3$; $x_2=-4$.", r"$x_1=-3$; $x_2=4$."], answer="B"),
    cu_bai("Bài 4.", "Bài 4.", "NB4",
           statement=r"Đưa các phương trình sau về dạng $ax^2+bx+c=0$ và xác định các hệ số $a$, $b$, $c$ của phương trình đó. "
                     r"[[nguon:SGK Toán 9 tập hai, Bài tập 6{.}8]][[br]]a) [NB] $3x^2+2x-1=x^2-x$;[[br]]b) [NB] $(2x+1)^2=x^2+1$."),
    P("Bài 5.", "NB", "onclass", "NB5",
      r"Không cần giải phương trình, hãy xác định các hệ số $a$, $b$, $c$, tính $\Delta$ và xác định số nghiệm "
      r"của mỗi phương trình sau: [[nguon:SGK Toán 9 tập hai, Bài tập 6{.}10]][[br]]a) [NB] $11x^2+13x-1=0$;"
      r"[[br]]b) [NB] $9x^2+42x+49=0$;[[br]]c) [NB] $x^2-2x+3=0$.",
      r"a) Ta có $a=11$, $b=13$, $c=-1$." + H + r"$\Delta=13^2-4\cdot 11\cdot(-1)=169+44=213>0$."
      + H + "Vậy phương trình có hai nghiệm phân biệt."
      + r"[[br]]b) Ta có $a=9$, $b=42$, $c=49$." + H + r"$\Delta=42^2-4\cdot 9\cdot 49=1764-1764=0$."
      + H + "Vậy phương trình có nghiệm kép."
      + r"[[br]]c) Ta có $a=1$, $b=-2$, $c=3$." + H + r"$\Delta=(-2)^2-4\cdot 1\cdot 3=4-12=-8<0$."
      + H + "Vậy phương trình vô nghiệm."),
    cu_bai("Bài 6.", "Bài 6.", "NB6"),
    cu_bai("Bài 7.", "Bài 7.", "NB7"),
    cu_bai("Bài 8.", "Bài 8.", "NB8", statement=BAI["Bài 8."]["statement"] + ":"),
    cu_bai("Bài 9.", "Bài 9.", "NB9", statement=BAI["Bài 9."]["statement"] + ":"),
    P("Bài 10.", "NB", "onclass", "NB10",
      r"[NB] Cho phương trình $4x^2-4x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho?",
      r"Ta có $a=4$, $b=-4$, $c=1$." + H + r"$\Delta=(-4)^2-4\cdot 4\cdot 1=16-16=0$ nên phương trình có nghiệm kép."
      + H + "Vậy chọn B.", options=MCQ_PT, answer="B"),
    P("Bài 11.", "NB", "onclass", "NB11",
      r"[NB] Phương trình $x^2-7x+m=0$ ($m$ là tham số) nhận $x=2$ là nghiệm thì giá trị $m$ là:",
      r"Thay $x=2$ vào phương trình, ta được $2^2-7\cdot 2+m=0$" + H + r"$-10+m=0$" + H + r"$m=10$." + H + "Vậy chọn C.",
      options=[r"$m=-10$.", r"$m=18$.", r"$m=10$.", r"$m=-18$."], answer="C"),
    P("Bài 12.", "NB", "onclass", "NB12",
      r"[NB] Cho phương trình $x^2-2(m+1)x+m^2-3=0$. Giải phương trình với $m=0$.",
      r"Thay $m=0$ vào phương trình, ta được $x^2-2x-3=0$." + H + r"Ta có $a=1$, $b=-2$, $c=-3$."
      + H + r"$\Delta=(-2)^2-4\cdot 1\cdot(-3)=4+12=16>0$ nên phương trình có hai nghiệm phân biệt"
      + H + r"$x_1=\dfrac{2+\sqrt{16}}{2}=3$ và $x_2=\dfrac{2-\sqrt{16}}{2}=-1$."
      + H + r"Vậy với $m=0$, phương trình có hai nghiệm $x_1=3$ và $x_2=-1$."),
    cu_bai("Bài 13.", "Bài 13.", "NB13"),
    cu_bai("Bài 15.", "Bài 14.", "NB14",
           statement=r"Tính nhẩm nghiệm của các phương trình sau:[[br]]a) [NB] $2x^2-9x+7=0$ [[nguon:SGK 6{.}24]]"
                     r"[[br]]b) [NB] $3x^2-x-2=0$ [[nguon:tài liệu Mathtech, Dạng 3, Bài 1]]"
                     r"[[br]]c) [NB] $3x^2+11x+8=0$ [[nguon:SGK 6{.}24]]"
                     r"[[br]]d) [NB] $-4x^2+x+5=0$ [[nguon:tài liệu Mathtech, Dạng 3, Bài 1]]"),
    P("Bài 15.", "NB", "onclass", "NB15",
      r"Chọn phương án đúng.[[br]]a) [NB] Điều kiện của tham số $m$ để phương trình $x^2+2mx+m^2-m=0$ có hai nghiệm phân biệt là: "
      rf"[[nguon:{S2}, trắc nghiệm Câu 3]]" + H + r"A. $m\ge 0$." + QQ + r"B. $m\le 0$." + QQ + r"C. $m>0$." + QQ + r"D. $m<0$."
      + r"[[br]]b) [NB] Các giá trị của tham số $m$ để phương trình $x^2-mx+m=0$ có nghiệm kép là: "
      rf"[[nguon:{S2}, trắc nghiệm Câu 4]]" + H + r"A. $m=0$; $m=-4$." + QQ + r"B. $m=0$." + QQ + r"C. $m=4$." + QQ
      + r"D. $m=0$; $m=4$.",
      r"a) Ta có $a=1$, $b=2m$, $c=m^2-m$." + H + r"$\Delta=(2m)^2-4\cdot 1\cdot(m^2-m)=4m^2-4m^2+4m=4m$."
      + H + r"Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $4m>0$ hay $m>0$." + H + "Vậy chọn C."
      + r"[[br]]b) Ta có $a=1$, $b=-m$, $c=m$." + H + r"$\Delta=(-m)^2-4\cdot 1\cdot m=m^2-4m=m(m-4)$."
      + H + r"Phương trình có nghiệm kép khi $\Delta=0$, tức là $m(m-4)=0$ hay $m=0$ hoặc $m=4$." + H + "Vậy chọn D.",
      answer="a) C · b) D"),
    P("Bài 16.", "NB", "onclass", "NB16",
      r"Thay $\fbox{?}$ bằng biểu thức thích hợp. [[nguon:SGK Toán 8 tập một, Bài tập 2{.}2c, d]]"
      r"[[br]]a) [NB] $x^2+8xy+\fbox{?}=(\fbox{?}+4y)^2$;[[br]]b) [NB] $\fbox{?}-12xy+9y^2=(2x-\fbox{?})^2$.",
      r"a) Ta có $8xy=2\cdot x\cdot 4y$ nên $x^2+8xy+16y^2=(x+4y)^2$." + H + r"Vậy hai ô cần điền là $16y^2$ và $x$."
      + r"[[br]]b) Ta có $9y^2=(3y)^2$ và $12xy=2\cdot 2x\cdot 3y$ nên $4x^2-12xy+9y^2=(2x-3y)^2$."
      + H + r"Vậy hai ô cần điền là $4x^2$ và $3y$.",
      answer=r"a) $16y^2$; $x$ · b) $4x^2$; $3y$"),
    P("Bài 17.", "NB", "onclass", "NB17",
      r"Giải các bất phương trình sau: [[nguon:SGK Toán 9 tập một, Bài tập 2{.}16c, d]][[br]]a) [NB] $-2x-6>0$;"
      r"[[br]]b) [NB] $4x-12<0$.",
      r"a) Ta có $-2x-6>0$" + H + r"$-2x>6$" + H + r"$x<-3$." + H + r"Vậy nghiệm của bất phương trình là $x<-3$."
      + r"[[br]]b) Ta có $4x-12<0$" + H + r"$4x<12$" + H + r"$x<3$." + H + r"Vậy nghiệm của bất phương trình là $x<3$.",
      answer=r"a) $x<-3$ · b) $x<3$"),
    P("Bài 18.", "NB", "onclass", "NB18",
      r"[NB] Cho phương trình: $x^2-(m-1)x-m=0$ ($m$ là tham số) (1). Chứng tỏ phương trình (1) luôn có hai nghiệm "
      rf"$x_1$; $x_2$ với mọi $m$. [[nguon:{S2}, Bài 7a]]",
      r"Ta có $a=1$, $b=-(m-1)$, $c=-m$."
      + H + r"$\Delta=\left[-(m-1)\right]^2-4\cdot 1\cdot(-m)=m^2-2m+1+4m=m^2+2m+1=(m+1)^2$."
      + H + r"Vì $(m+1)^2\ge 0$ với mọi $m$ nên $\Delta\ge 0$ với mọi $m$."
      + H + r"Vậy phương trình (1) luôn có hai nghiệm $x_1$; $x_2$ với mọi $m$."),
    P("Bài 19.", "NB", "onclass", "NB19",
      r"[NB] Viết biểu thức sau dưới dạng bình phương của một tổng hoặc một hiệu: ${x^2+4x+4}$. "
      r"[[nguon:SGK Toán 8 tập một, Bài tập 2{.}4a]]",
      r"Ta có $x^2+4x+4=x^2+2\cdot x\cdot 2+2^2=(x+2)^2$." + H + r"Vậy $x^2+4x+4=(x+2)^2$.",
      answer=r"$(x+2)^2$"),
]

# ───────────────────────── THÔNG HIỂU (trên lớp) ─────────────────────────
s21, s22, s23, s25 = (BAI[k]["solution"] for k in ("Bài 21.", "Bài 22.", "Bài 23.", "Bài 25."))
TH = [
    P("Bài 20.", "TH", "onclass", "TH1",
      r"[TH] Chỉ rõ các hệ số $a$, $b$, $c$ và giải phương trình bậc hai $3x^2-4x+5=0$. [[nguon:CK2 THCS Hát Môn, 2025--2026]]",
      r"Ta có $a=3$, $b=-4$, $c=5$." + H + r"$\Delta=(-4)^2-4\cdot 3\cdot 5=16-60=-44<0$." + H + "Vậy phương trình vô nghiệm."),
    cu_bai("Bài 17.", "Bài 21.", "TH2",
           statement=r"[TH] Sử dụng công thức nghiệm để giải phương trình $x^2-6x-14=0$. "
                     r"[[nguon:HK2 Phòng GD\&ĐT Ba Đình, 2024--2025]]",
           solution=r"Ta có $a=1$, $b=-6$, $c=-14$." + H + r"$\Delta=(-6)^2-4\cdot 1\cdot(-14)=36+56=92>0$ nên phương trình "
                    r"có hai nghiệm phân biệt." + H + r"Ta có $\sqrt{\Delta}=\sqrt{92}=2\sqrt{23}$."
                    + H + r"$x_1=\dfrac{6+2\sqrt{23}}{2}=3+\sqrt{23}$ và $x_2=\dfrac{6-2\sqrt{23}}{2}=3-\sqrt{23}$."
                    + H + r"Vậy phương trình có hai nghiệm $x_1=3+\sqrt{23}$ và $x_2=3-\sqrt{23}$."),
    cu_bai("Bài 18.", "Bài 22.", "TH3",
           statement=r"[TH] Giải phương trình $5x^2+2\sqrt{10}\,x+2=0$. [[nguon:GK2 THCS Phan Đình Giót, 2024--2025]]",
           solution=r"Ta có $a=5$, $b=2\sqrt{10}$, $c=2$." + H + r"$\Delta=(2\sqrt{10})^2-4\cdot 5\cdot 2=40-40=0$ nên phương "
                    r"trình có nghiệm kép" + H + r"$x_1=x_2=-\dfrac{2\sqrt{10}}{2\cdot 5}=-\dfrac{\sqrt{10}}{5}$."
                    + H + r"Vậy phương trình có nghiệm kép $x_1=x_2=-\dfrac{\sqrt{10}}{5}$."),
    cu_bai("Bài 19.", "Bài 23.", "TH4",
           statement=r"Giải phương trình. [[nguon:GK2 xã Đông Anh, 2025--2026]][[br]]a) [TH] $6x^2-4x-1=0$"
                     r"[[br]]b) [TH] $x^2-\sqrt{3}\,x+\sqrt{3}-1=0$",
           solution=BAI["Bài 19."]["solution"].replace("phương trình (1)", "phương trình").replace("phương trình (2)", "phương trình")
           .replace(r"b) Phương trình (2) có", r"b) Phương trình $x^2-\sqrt{3}\,x+\sqrt{3}-1=0$ có")),
    cu_bai("Bài 21.", "Bài 24.", "TH5",
           statement=r"[TH] Cho phương trình $x^2-(2m-1)x+m^2-1=0$. Tìm $m$ để phương trình có hai nghiệm phân biệt. "
                     r"[[nguon:CK2 THCS Cầu Diễn, 2025--2026]]",
           solution=r"Ta có $a=1$, $b=-(2m-1)$, $c=m^2-1$." + H + doan(s21, "b").replace("Ta có ", "")
           + H + doan(s21, "c")),
    cu_bai("Bài 22.", "Bài 25.", "TH6",
           statement=r"[TH] Cho phương trình (ẩn $x$): $x^2-(2m-1)x+m^2-2=0$. Tìm $m$ để phương trình vô nghiệm. "
                     r"[[nguon:đề minh hoạ tuyển sinh 10, THCS Tam Khương, 2025--2026]]",
           solution=r"Ta có $a=1$, $b=-(2m-1)$, $c=m^2-2$." + H + doan(s22, "b").replace("Ta có ", "")),
    cu_bai("Bài 23.", "Bài 26.", "TH7",
           statement=r"[TH] Cho phương trình $x^2+(m-5)x-3(m-2)=0$ ($m$ là tham số). Tìm $m$ để phương trình có nghiệm kép. "
                     r"[[nguon:tài liệu Mathtech `Phương trình bậc hai một ẩn', Dạng 2, Bài 9]]",
           solution=doan(s23, "b")),
    cu_bai("Bài 24.", "Bài 27.", "TH8"),
    cu_bai("Bài 25.", "Bài 28.", "TH9",
           statement=r"[TH] Cho phương trình $x^2-2mx-1=0$ ($m$ là tham số). Chứng minh rằng phương trình luôn có hai nghiệm "
                     r"phân biệt với mọi $m$. [[nguon:HK2 THCS Xuân Đỉnh, 2025--2026]]",
           solution=r"Phương trình có $a=1$, $c=-1$ nên $a\cdot c=1\cdot(-1)=-1<0$." + H
           + r"Vì $a\cdot c<0$ nên $a$ và $c$ trái dấu với mọi $m$." + H
           + r"Vậy phương trình luôn có hai nghiệm phân biệt với mọi $m$."),
    cu_bai("Bài 26.", "Bài 29.", "TH10"),
]

# ───────────────────────── BTVN ─────────────────────────
BT_NB = [
    cu_bai("Bài 27.", "Bài 30.", "NB20",
           statement=r"Trong các phương trình sau, những phương trình nào là phương trình bậc hai ẩn $x$? Chỉ rõ các hệ số $a$, $b$, "
                     r"$c$ của mỗi phương trình bậc hai đó. [[nguon:SGK Toán 9 tập hai, Bài 19, Luyện tập 1]]"
                     r"[[br]]a) [NB] $x^2+5=0$;[[br]]b) [NB] $2x^2+7x=0$;[[br]]c) [NB] $\dfrac{x^2-2x+5}{x}=0$;"
                     r"[[br]]d) [NB] $0{,}5x^2=0$."),
    cu_bai("Bài 28.", "Bài 31.", "NB21",
           statement=r"Cho phương trình $2x^2-7x+5=0$. [[nguon:SGK Toán 9 tập hai, Bài 20, HĐ3]]"
                     r"[[br]]a) [NB] Xác định các hệ số $a$, $b$, $c$ rồi tính $a+b+c$."
                     r"[[br]]b) [NB] Chứng tỏ rằng $x_1=1$ là một nghiệm của phương trình.",
           solution=BAI["Bài 28."]["solution"].replace("Vậy $x=1$", "Vậy $x_1=1$")),
    cu_bai("Bài 29.", "Bài 32.", "NB22",
           statement=r"Giải các phương trình sau: [[nguon:SGK Toán 9 tập hai, Bài 19, Luyện tập 2 và Bài tập 6{.}9]]"
                     r"[[br]]a) [NB] $2x^2+6x=0$;[[br]]b) [NB] $5x^2+11x=0$;[[br]]c) [NB] $2x^2+\dfrac{1}{3}x=0$;"
                     r"[[br]]d) [NB] $(3x+2)^2=5$."),
    cu_bai("Bài 30.", "Bài 33.", "NB23",
           statement=r"Bằng cách nhẩm nghiệm, hãy giải các phương trình sau: [[nguon:SGK Toán 9 tập hai, Bài 20, Ví dụ 2 (ý a, b)]]"
                     r"[[br]]a) [NB] $x^2-6x+5=0$;[[br]]b) [NB] $5x^2+14x+9=0$;[[br]]c) [NB] $2x^2+7x+5=0$;"
                     r"[[br]]d) [NB] $7x^2-9x+2=0$;[[br]]e) [NB] $x^2-(1+\sqrt{2})x+\sqrt{2}=0$."),
    cu_bai("Bài 31.", "Bài 34.", "NB24"),
    P("Bài 35.", "NB", "btvn", "NB25",
      r"[NB] Cho phương trình $x^2+x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho?",
      r"Ta có $a=1$, $b=1$, $c=1$." + H + r"$\Delta=1^2-4\cdot 1\cdot 1=1-4=-3<0$ nên phương trình vô nghiệm."
      + H + "Vậy chọn A.", options=MCQ_PT, answer="A"),
    P("Bài 36.", "NB", "btvn", "NB26",
      r"Chọn phương án đúng.[[br]]a) [NB] Các giá trị của tham số $m$ để phương trình $x^2-2mx+m+2=0$ có nghiệm kép là:"
      + H + r"A. $m=1$; $m=-2$." + QQ + r"B. $m=2$." + QQ + r"C. $m=-1$." + QQ + r"D. $m=2$; $m=-1$."
      + r"[[br]]b) [NB] Điều kiện của tham số $m$ để phương trình $x^2-2x+m=0$ có hai nghiệm phân biệt là:"
      + H + r"A. $m<1$." + QQ + r"B. $m\le 1$." + QQ + r"C. $m>1$." + QQ + r"D. $m\ge 1$.",
      r"a) Ta có $a=1$, $b=-2m$, $c=m+2$." + H + r"$\Delta=(-2m)^2-4\cdot 1\cdot(m+2)=4m^2-4m-8=4(m-2)(m+1)$."
      + H + r"Phương trình có nghiệm kép khi $\Delta=0$, tức là $(m-2)(m+1)=0$ hay $m=2$ hoặc $m=-1$." + H + "Vậy chọn D."
      + r"[[br]]b) Ta có $a=1$, $b=-2$, $c=m$." + H + r"$\Delta=(-2)^2-4\cdot 1\cdot m=4-4m$."
      + H + r"Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $4-4m>0$ hay $m<1$." + H + "Vậy chọn A.",
      answer="a) D · b) A"),
]
BT_TH = [cu_bai("Bài 20.", "Bài 37.", "TH11")]
for i, k in enumerate(range(34, 44)):
    sua = {}
    if k == 40:
        sua["statement"] = BAI["Bài 40."]["statement"] + r" [[nguon:tài liệu Mathtech `Phương trình bậc hai một ẩn', Dạng 2, Bài 1]]"
    if k == 41:
        sua["statement"] = BAI["Bài 41."]["statement"] + r" [[nguon:tài liệu Mathtech `Phương trình bậc hai một ẩn', Dạng 2, Bài 11c]]"
    BT_TH.append(cu_bai(f"Bài {k}.", f"Bài {38 + i}.", f"TH{12 + i}", **sua))
for b in BT_NB + BT_TH:
    b["tier"] = "btvn"

# ───────────────────────── GHÉP PHIẾU ─────────────────────────
st = {s["kind"]: copy.deepcopy(s) for s in cu["stages"]}
# Nhắc thêm bất phương trình bậc nhất (Bài 15, 17 và phần tìm m cần) — cũng lấp đáy trang 1 (print_gate).
nhac = next(b for b in st["review"]["blocks"] if b.get("variant") == "note")
if "Bất phương trình bậc nhất" not in nhac["text"]:
    nhac["text"] += (r"[[br]]$\bullet$\; Bất phương trình bậc nhất (Toán 9 tập một, Chương II): nhân hoặc chia hai vế "
                     r"với cùng một số âm thì phải đổi chiều bất đẳng thức, ví dụ $-2x>6$ khi $x<-3$.")
dich = copy.deepcopy(next(b for b in cu["stages"][2]["blocks"] if "Đích của buổi học" in b.get("text", "")))
dich["text"] = dich["text"].replace("Bài 26", "Bài 29")
# Trong mỗi mạch: trắc nghiệm trước, tự trình bày sau (dan_dat_gate). dang_id vẫn trỏ đúng dòng TM.
nb = {b["dang_id"]: b for b in NB}
mach1 = [nb[f"NB{i}"] for i in (3, 8, 9, 10, 11, 13, 1, 2, 4, 5, 12)]
mach2 = [nb[f"NB{i}"] for i in (6, 7, 14, 15, 16, 17, 18, 19)]
for i, b in enumerate(mach1 + mach2, 1):
    b["label"] = f"Bài {i}."
luyen1 = [dich, heading("Nhận biết — phương trình bậc hai, công thức nghiệm"), VIDU["Ví dụ 1"], *mach1,
          heading("Nhận biết — phương trình khuyết, nhẩm nghiệm, kiến thức cho phần tìm $m$"),
          VIDU["Ví dụ 2"], *mach2]
luyen2 = [heading("Thông hiểu"), VIDU["Ví dụ 3"], *TH[:4], VIDU["Ví dụ 4"], VIDU["Ví dụ 5"], *TH[4:7],
          VIDU["Ví dụ 6"], TH[7], VIDU["Ví dụ 7"], *TH[8:]]
st["practice1"].update(title="Luyện tập 1 — Nhận biết", blocks=luyen1, teacher_note=(
    "Khoảng 50 phút — Bài 1--19 là câu nhận biết, ôn kiến thức vừa học và kiến thức lớp 8: HS trả lời miệng hoặc viết nhanh "
    "đáp số, chữa nhanh. Ví dụ 1 làm mẫu cho Bài 7, 9, 10; Ví dụ 2 cho Bài 12--13. Bài 15--19 nhắc trước kiến thức cần cho "
    "phần tìm $m$ (tính $\\Delta$ có tham số, hằng đẳng thức, bất phương trình bậc nhất)."))
st["practice2"].update(title="Luyện tập 2 — Thông hiểu", blocks=luyen2, teacher_note=(
    "Khoảng 72 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
    "Ví dụ 3 cho Bài 20--23; Ví dụ 4 (đưa về dạng chuẩn) cho BTVN Bài 37, 41--43; Ví dụ 5 cho Bài 24--26; "
    "Ví dụ 6 cho Bài 27; Ví dụ 7 cho Bài 28--29. Bài 29 (đề đích) làm cá nhân rồi gọi lên bảng."))
refl = st["reflection"]
mind = [b for b in refl["blocks"] if b.get("type") != "problem"]
bt_nb = [BT_NB[5]] + BT_NB[:5] + BT_NB[6:]  # trắc nghiệm lên đầu
for i, b in enumerate(bt_nb, 30):
    b["label"] = f"Bài {i}."
refl.update(blocks=mind + bt_nb + BT_TH, teacher_note=(
    "Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà Bài 30--47 in thành phiếu riêng, khoảng 85 phút. "
    "Buổi sau chữa Bài 44, Bài 45 trước."))

out = {k: v for k, v in cu.items() if k != "stages"}
out.update(luat_30_11=True, don_trang=True)
out["stages"] = [st[k] for k in ("review", "concept", "practice1", "practice2", "reflection")]

probs = [b for s in out["stages"] for b in s["blocks"] if b.get("type") == "problem"]
for b in probs:
    print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} {b["statement"][:80]}')
assert [int(b["label"][4:-1]) for b in probs] == list(range(1, 48)), "đánh số lệch"
if "--ghi" in sys.argv:
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT)
