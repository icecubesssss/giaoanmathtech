#!/usr/bin/env python3
"""Dựng lại phiếu 2 chương VI 9C (Bài 20 — định lí Viète, biểu thức đối xứng, tìm m) theo luật 30/11.

Khung: thuyết minh chương VI (scripts/tm_ch6_9c_luat_30_11.py, phiếu "2": 32 dòng lớp + 22 dòng BTVN).
Nội dung tái dùng từ seed cũ (bản sửa 30/11, sao lưu storage/thung-rac/2026-12-04-chuong-06-9c/…):
lý thuyết, 7 ví dụ, lời giải đã kiểm. Câu NB mới chép NGUYÊN VĂN (Thầy 04/12: không tự soạn) từ
  S1 = inputs/refs/tailieuthamkhao/phuongtrinhbac2vaViete.pdf Chủ đề 4 (PDF tr.4, Bài 7a),
  S2 = cùng file, Chủ đề 5 (sách tr.38 Ví dụ 3; tr.41–43 TN Câu 2, 5, 6, 7; Bài 1b, 3b, 4),
  SGK Toán 9 tập hai Bài 20 (Tranh luận, Ví dụ 3, Luyện tập 1, 6.23, 6.34), tài liệu Viète Mathtech.
Đáp số đã kiểm SymPy. Lời giải câu mới: Claude viết (thợ Gemini lỗi tài khoản Antigravity từ 04/12).
Script chỉ XẾP LẠI: hết NB → hết TH → VD, mỗi bài một mức, bài TH/VD chỉ đề (bỏ ý NB dẫn bước).

    .venv/bin/python scripts/dung_phieu_2_ch6_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_2_ch6_9c.py --ghi    # ghi seed
"""
import copy
import json
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-04-chuong-06-9c/seed-truoc-dung-lai-luat-30-11/"
          "phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json")
OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
           "phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json")
H = r"[[br]]\hspace*{1.4em}"
S1 = "tài liệu tham khảo Chủ đề 4"
S2 = "tài liệu tham khảo Chủ đề 5"
VIETE = "tài liệu Mathtech `Định lí Viète và ứng dụng'"
QQ = r"\qquad "

cu = json.loads(CU.read_text(encoding="utf-8"))
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b.get("text", "")) if b.get("variant") == "example" else None
        if m:
            VIDU[m.group(1)] = b


def P(nhan, muc, tier, dang, de, giai, options=None, answer=""):
    b = {"type": "problem", "label": nhan, "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
         "dang_id": dang, "statement": de, "solution": giai, "hints": []}
    if options:
        b["options"] = options
    if answer:
        b["answer"] = answer
    return b


def cu_bai(nhan_cu, dang, **sua):
    b = copy.deepcopy(BAI[nhan_cu])
    b.update(dang_id=dang, **sua)
    b.pop("dung_sai", None) if "options" in sua else None
    return b


def heading(t):
    return {"type": "para", "variant": "heading", "text": t}


def gop_y(sol):
    """Lời giải cũ 'a) … [[br]]b) Theo câu a), … nên theo định lí Viète' → một mạch, bỏ nhãn ý."""
    sol = re.sub(r"^a\) ", "", sol)
    sol = re.sub(r"\[\[br\]\]b\) Theo câu a\), (với [^,]+, )?phương trình (luôn )?có hai nghiệm( phân biệt)? "
                 r"\$x_1\$, \$x_2\$( với mọi \$m\$)? nên theo định lí Viète, ta có",
                 lambda _m: H + "Theo định lí Viète, ta có", sol)
    assert "[[br]]b)" not in sol, sol[:200]
    return sol


# ───────────────────────── NHẬN BIẾT (trên lớp), khoá = số dòng TM ─────────────────────────
NB = {
    1: P("", "NB", "onclass", "NB1",
         r"[NB] Bạn nói: ``Không cần giải, tớ biết ngay tổng và tích hai nghiệm của phương trình $x^2-x+1=0$ "
         r"đều bằng $1$''. Bạn nói như vậy có đúng không? Vì sao? [[nguon:SGK Toán 9 tập hai, Bài 20, Tranh luận]]",
         r"Ý kiến của bạn không đúng." + H + r"Ta có $\Delta=(-1)^2-4\cdot 1\cdot 1=-3<0$ nên phương trình vô nghiệm."
         + H + r"Vì vậy phương trình không có tổng và tích các nghiệm, không thể dùng định lí Viète.",
         answer="Không đúng: phương trình vô nghiệm"),
    2: cu_bai("Bài 2.", "NB2", statement=r"[NB] Biểu thức $x_1^2+x_2^2$ viết theo $x_1+x_2$ và $x_1x_2$ là:"),
    3: P("", "NB", "onclass", "NB3",
         r"Không giải phương trình, hãy tính tổng và tích các nghiệm (nếu có) của các phương trình sau: "
         r"[[nguon:SGK Toán 9 tập hai, Bài tập 6{.}23]][[br]]a) [NB] $x^2-12x+8=0$;" + QQ + r"b) [NB] $2x^2+11x-5=0$;"
         + QQ + r"c) [NB] $3x^2-10=0$.",
         r"a) Ta có $\Delta=(-12)^2-4\cdot 1\cdot 8=144-32=112>0$ nên phương trình có hai nghiệm phân biệt."
         + H + r"Theo định lí Viète, ta có $x_1+x_2=12$ và $x_1x_2=8$."
         + r"[[br]]b) Vì $a\cdot c=2\cdot(-5)=-10<0$ nên phương trình có hai nghiệm phân biệt."
         + H + r"Theo định lí Viète, ta có $x_1+x_2=-\dfrac{11}{2}$ và $x_1x_2=-\dfrac{5}{2}$."
         + r"[[br]]c) Vì $a\cdot c=3\cdot(-10)=-30<0$ nên phương trình có hai nghiệm phân biệt."
         + H + r"Theo định lí Viète, ta có $x_1+x_2=0$ và $x_1x_2=-\dfrac{10}{3}$."),
    4: P("", "NB", "onclass", "NB4",
         r"Cho phương trình bậc hai: $x^2+3x-5=0$. [[nguon:HK2 Phòng GD\&ĐT Gia Lâm, 2024--2025]]"
         r"[[br]]a) [NB] Chứng minh rằng phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]b) [NB] Tính $x_1+x_2-x_1x_2$.",
         r"a) Vì $a\cdot c=1\cdot(-5)=-5<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
         + r"[[br]]b) Theo định lí Viète, ta có $x_1+x_2=-3$ và $x_1x_2=-5$."
         + H + r"Ta có $x_1+x_2-x_1x_2=-3-(-5)=2$." + H + r"Vậy $x_1+x_2-x_1x_2=2$.",
         answer="$2$"),
    5: P("", "NB", "onclass", "NB5",
         rf"[NB] Tìm $m$ để phương trình $x^2+4x+m=0$ có hai nghiệm trái dấu. [[nguon:{VIETE}, Dạng 5, Bài 1a]]",
         r"Phương trình có $a=1$, $c=m$." + H + r"Phương trình có hai nghiệm trái dấu khi $a\cdot c<0$, tức là $1\cdot m<0$ hay $m<0$."
         + H + r"Vậy $m<0$.", answer="$m<0$"),
    6: P("", "NB", "onclass", "NB6",
         r"[NB] Cho phương trình $x^2-6x+m=0$. Biết phương trình có một nghiệm $x=3-\sqrt2$. Tìm nghiệm còn lại.",
         r"Gọi $x_1=3-\sqrt2$ và $x_2$ là nghiệm còn lại của phương trình."
         + H + r"Theo định lí Viète, ta có $x_1+x_2=6$." + H + r"Khi đó $x_2=6-(3-\sqrt2)=3+\sqrt2$."
         + H + r"Vậy nghiệm còn lại là $x_2=3+\sqrt2$.", answer=r"$3+\sqrt2$"),
    7: cu_bai("Bài 7.", "NB7", statement=r"[NB] Biểu thức $(x_1-x_2)^2$ viết theo $x_1+x_2$ và $x_1x_2$ là:"),
    8: cu_bai("Bài 8.", "NB8", statement=r"[NB] Biểu thức $x_1^3+x_2^3$ viết theo $x_1+x_2$ và $x_1x_2$ là:"),
    9: cu_bai("Bài 9.", "NB9", statement=r"[NB] Với $x_1\ne 0$, $x_2\ne 0$, quy đồng $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ ta được:"),
    10: cu_bai("Bài 10.", "NB10", statement=r"[NB] Đề bài yêu cầu tìm $m$ để phương trình bậc hai có hai nghiệm $x_1$, $x_2$. "
                                             r"Điều kiện cần đặt là:"),
    11: cu_bai("Bài 11.", "NB11"),
    12: cu_bai("Bài 12.", "NB12"),
    13: P("", "NB", "onclass", "NB13",
          r"[NB] Không giải phương trình, chứng minh phương trình $3x^2-5x-1=0$ có hai nghiệm phân biệt và tính tổng, "
          r"tích của các nghiệm đó.",
          r"Vì $a\cdot c=3\cdot(-1)=-3<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=\dfrac{5}{3}$ và $x_1x_2=-\dfrac{1}{3}$.",
          answer=r"$x_1+x_2=\dfrac53$; $x_1x_2=-\dfrac13$"),
    14: P("", "NB", "onclass", "NB14",
          rf"[NB] Tổng các nghiệm của phương trình $2x^2-3x=0$ bằng: [[nguon:{S2}, trắc nghiệm Câu 5]]",
          r"Ta có $\Delta=(-3)^2-4\cdot 2\cdot 0=9>0$ nên phương trình có hai nghiệm phân biệt."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=\dfrac{3}{2}$." + H + "Vậy chọn B.",
          options=[r"$-\dfrac{3}{2}$.", r"$\dfrac{3}{2}$.", r"$-\dfrac{2}{3}$.", r"$\dfrac{2}{3}$."], answer="B"),
    "14b": P("", "NB", "onclass", "NB14",
          rf"[NB] Tổng các nghiệm của phương trình $5x^2-7x+1=0$ bằng: [[nguon:{S2}, trắc nghiệm Câu 6]]",
          r"Ta có $\Delta=(-7)^2-4\cdot 5\cdot 1=29>0$ nên phương trình có hai nghiệm phân biệt."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=\dfrac{7}{5}$." + H + "Vậy chọn B.",
          options=[r"$-\dfrac{7}{5}$.", r"$\dfrac{7}{5}$.", r"$\dfrac{1}{5}$.", r"$-\dfrac{1}{5}$."], answer="B"),
    15: P("", "NB", "onclass", "NB15",
          r"[NB] Cho phương trình $x^2-7x+5=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
          rf"hãy tính $\dfrac{{1}}{{x_1}}+\dfrac{{1}}{{x_2}}$. [[nguon:{S2}, Bài 3b]]",
          r"Ta có $\Delta=(-7)^2-4\cdot 1\cdot 5=29>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=7$ và $x_1x_2=5\ne 0$."
          + H + r"Ta có $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{x_1x_2}=\dfrac{7}{5}$."
          + H + r"Vậy $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{7}{5}$.", answer=r"$\dfrac75$"),
    16: P("", "NB", "onclass", "NB16",
          rf"[NB] Tích các nghiệm của phương trình $2x^2-5x+3=0$ bằng: [[nguon:{S2}, trắc nghiệm Câu 7]]",
          r"Ta có $\Delta=(-5)^2-4\cdot 2\cdot 3=1>0$ nên phương trình có hai nghiệm phân biệt."
          + H + r"Theo định lí Viète, ta có $x_1x_2=\dfrac{3}{2}$." + H + "Vậy chọn C.",
          options=["$3$.", r"$\dfrac{5}{2}$.", r"$\dfrac{3}{2}$.", r"$\dfrac{-3}{2}$."], answer="C"),
    17: P("", "NB", "onclass", "NB17",
          rf"[NB] Dùng công thức nghiệm của phương trình bậc hai, giải phương trình sau: $3x^2+11x-34=0$. [[nguon:{S2}, Bài 1b]]",
          r"Ta có $a=3$, $b=11$, $c=-34$." + H + r"$\Delta=11^2-4\cdot 3\cdot(-34)=121+408=529>0$ nên phương trình có hai "
          r"nghiệm phân biệt." + H + r"Ta có $\sqrt{\Delta}=23$."
          + H + r"$x_1=\dfrac{-11+23}{6}=2$ và $x_2=\dfrac{-11-23}{6}=-\dfrac{17}{3}$."
          + H + r"Vậy phương trình có hai nghiệm $x_1=2$ và $x_2=-\dfrac{17}{3}$.",
          answer=r"$2$; $-\dfrac{17}3$"),
    18: P("", "NB", "onclass", "NB18",
          r"[NB] Giải phương trình $x^2-7x+12=0$, biết phương trình có một nghiệm là $x_1=3$. "
          r"[[nguon:SGK Toán 9 tập hai, Bài 20, Ví dụ 3]]",
          r"Gọi $x_2$ là nghiệm còn lại của phương trình." + H + r"Theo định lí Viète, ta có $x_1+x_2=7$."
          + H + r"Khi đó $x_2=7-3=4$." + H + r"Vậy phương trình có hai nghiệm $x_1=3$ và $x_2=4$.",
          answer="$3$; $4$"),
    19: P("", "NB", "onclass", "NB19",
          r"[NB] Cho phương trình $x^2+(2m+1)x+3m=0$ ($m$ là tham số) có một nghiệm là $x_1=-2$. Tìm nghiệm còn lại "
          rf"(nếu có) của phương trình đã cho. [[nguon:{S2}, Ví dụ 3]]",
          r"Vì $x_1=-2$ là nghiệm của phương trình nên $(-2)^2+(2m+1)\cdot(-2)+3m=0$"
          + H + r"$4-4m-2+3m=0$" + H + r"$2-m=0$" + H + r"$m=2$."
          + H + r"Với $m=2$, phương trình trở thành $x^2+5x+6=0$."
          + H + r"Theo định lí Viète, ta có $x_1x_2=6$ nên $x_2=6:(-2)=-3$."
          + H + r"Vậy nghiệm còn lại của phương trình là $x_2=-3$.", answer=r"$m=2$; $x_2=-3$"),
    20: P("", "NB", "onclass", "NB20",
          r"[NB] Cho phương trình $x^2-4x-3=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
          rf"hãy tính giá trị của biểu thức $M=x_1^2+x_2^2$. [[nguon:{S1}, Bài 7a]]",
          r"Vì $a\cdot c=1\cdot(-3)=-3<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=4$ và $x_1x_2=-3$."
          + H + r"Ta có $M=x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=4^2-2\cdot(-3)=16+6=22$." + H + r"Vậy $M=22$.",
          answer="$22$"),
    21: P("", "NB", "onclass", "NB21",
          rf"[NB] Phương trình $x^2+mx+6=0$ ($m$ là tham số) nhận $x=2$ là nghiệm thì giá trị $m$ là: [[nguon:{S2}, trắc nghiệm Câu 2]]",
          r"Thay $x=2$ vào phương trình, ta được $2^2+2m+6=0$" + H + r"$2m+10=0$" + H + r"$m=-5$." + H + "Vậy chọn D.",
          options=[r"$m=5$.", r"$m=-4$.", r"$m=3$.", r"$m=-5$."], answer="D"),
    22: P("", "NB", "onclass", "NB22",
          rf"[NB] Tính nhẩm nghiệm phương trình sau: $7x^2-12x+5=0$. [[nguon:{S2}, Bài 4a]]",
          r"Ta có $a+b+c=7+(-12)+5=0$." + H + r"Vậy phương trình có hai nghiệm $x_1=1$ và $x_2=\dfrac{5}{7}$.",
          answer=r"$1$; $\dfrac57$"),
}

# ───────────────────────── THÔNG HIỂU, VẬN DỤNG (trên lớp) ─────────────────────────
BIET = r"Biết phương trình có hai nghiệm phân biệt $x_1$, $x_2$. "
TH = {
    23: cu_bai("Bài 15.", "TH1", level=2,
               statement=r"[TH] Cho phương trình $x^2-5x+2=0$. " + BIET + r"Không giải phương trình, hãy tính giá trị "
                         r"biểu thức $A=x_1^2+x_2^2$. [[nguon:GK2 THCS Cổ Đông, 2024--2025]]",
               solution=gop_y(BAI["Bài 15."]["solution"])),
    24: cu_bai("Bài 16.", "TH2"),
    25: cu_bai("Bài 17.", "TH3",
               statement=r"[TH] Cho phương trình $2x^2-4x+1=0$. " + BIET + r"Chứng minh $x_1$, $x_2$ khác $0$ và tính tổng "
                         r"nghịch đảo hai nghiệm. [[nguon:thi thử vào 10 lần 1, THCS Cầu Giấy, 2025--2026]]",
               solution=gop_y(BAI["Bài 17."]["solution"])),
    26: cu_bai("Bài 18.", "TH4",
               statement=r"[TH] Cho phương trình $2x^2-x-5=0$. " + BIET + r"Không giải phương trình, hãy tính giá trị biểu "
                         r"thức $A=\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$. [[nguon:HK2 Phòng GD\&ĐT Ba Đình, 2024--2025]]",
               solution=gop_y(BAI["Bài 18."]["solution"])),
    27: cu_bai("Bài 19.", "TH5"),
    28: cu_bai("Bài 20.", "TH6"),
    29: cu_bai("Bài 21.", "TH7"),
    30: cu_bai("Bài 22.", "TH8", level=2,
               statement=r"[TH] Cho phương trình $x^2+3x+m=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai nghiệm "
                         r"$x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=2025$. [[nguon:HK2 THCS Thái Thịnh, 2025--2026]]",
               solution=gop_y(BAI["Bài 22."]["solution"]).replace(
                   r"Phương trình có hai nghiệm $x_1$, $x_2$ khi $\Delta\ge 0$", r"Phương trình có hai nghiệm $x_1$, $x_2$ "
                   r"khi $\Delta\ge 0$").replace(r"Vậy $m\le\dfrac{9}{4}$." + H, r"Điều kiện: $m\le\dfrac{9}{4}$." + H)),
}
VD = {
    31: cu_bai("Bài 23.", "VD1",
               statement=r"[VD] Cho phương trình $x^2-(m+2)x+2m=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai nghiệm "
                         r"$x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=7+x_1x_2$. [[nguon:HK2 Hoài Đức, 2024--2025]]",
               solution=gop_y(BAI["Bài 23."]["solution"])),
    32: cu_bai("Bài 24.", "VD2",
               statement=r"[VD] Cho phương trình $x^2+mx-6=0$. Tìm giá trị của $m$ để phương trình có hai nghiệm $x_1$, $x_2$ "
                         r"thỏa mãn $x_1^2+x_2^2-x_1x_2=22$. [[nguon:HK2 THCS\&THPT M.V. Lômônôxốp, 2024--2025]]",
               solution=gop_y(BAI["Bài 24."]["solution"])),
}

# ───────────────────────── BTVN ─────────────────────────
BT_NB = {
    33: cu_bai("Bài 25.", "NB23", statement=r"[NB] Với $x_1\ne 0$, $x_2\ne 0$, biểu thức $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ "
                                            r"viết theo $x_1+x_2$ và $x_1x_2$ là:"),
    34: cu_bai("Bài 26.", "NB24", statement=r"[NB] Đề bài yêu cầu tìm $m$ để phương trình bậc hai có hai nghiệm phân biệt "
                                            r"$x_1$, $x_2$. Điều kiện cần đặt là:"),
    35: cu_bai("Bài 27.", "NB25",
               statement=r"Không giải phương trình, hãy tính $\Delta$ để kiểm tra điều kiện có nghiệm, rồi tính tổng và tích "
                         r"các nghiệm của các phương trình bậc hai sau: [[nguon:SGK Toán 9 tập hai, Bài 20, Luyện tập 1]]"
                         r"[[br]]a) [NB] $2x^2-7x+3=0$;" + QQ + r"b) [NB] $25x^2-20x+4=0$;" + QQ + r"c) [NB] $2\sqrt2\,x^2-4=0$.",
               solution=r"a) Ta có $\Delta=(-7)^2-4\cdot 2\cdot 3=49-24=25>0$ nên phương trình có hai nghiệm phân biệt."
               + H + r"Theo định lí Viète, ta có $x_1+x_2=\dfrac{7}{2}$ và $x_1x_2=\dfrac{3}{2}$."
               + r"[[br]]b) Ta có $\Delta=(-20)^2-4\cdot 25\cdot 4=400-400=0$ nên phương trình có nghiệm kép."
               + H + r"Theo định lí Viète, ta có $x_1+x_2=\dfrac{20}{25}=\dfrac{4}{5}$ và $x_1x_2=\dfrac{4}{25}$."
               + r"[[br]]c) Ta có $\Delta=0^2-4\cdot 2\sqrt2\cdot(-4)=32\sqrt2>0$ nên phương trình có hai nghiệm phân biệt."
               + H + r"Theo định lí Viète, ta có $x_1+x_2=0$ và $x_1x_2=\dfrac{-4}{2\sqrt{2}}=-\sqrt{2}$."),
    36: P("", "NB", "btvn", "NB26",
          rf"Cho phương trình $2x^2-7x+6=0$. [[nguon:{VIETE}, Lý thuyết, Ví dụ]]"
          r"[[br]]a) [NB] Chứng minh phương trình có hai nghiệm phân biệt.[[br]]b) [NB] Tính tổng và tích các nghiệm.",
          r"a) Ta có $\Delta=(-7)^2-4\cdot 2\cdot 6=49-48=1>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + r"[[br]]b) Theo định lí Viète, ta có $x_1+x_2=\dfrac{7}{2}$ và $x_1x_2=\dfrac{6}{2}=3$.",
          answer=r"$\dfrac72$; $3$"),
    37: cu_bai("Bài 29.", "NB27",
               statement=BAI["Bài 29."]["statement"].replace("Tính nhẩm nghiệm của các phương trình sau:",
                                                             r"Tính nhẩm nghiệm của các phương trình sau: "
                                                             r"[[nguon:SGK Toán 9 tập hai, Bài tập 6{.}34]]")),
    38: P("", "NB", "btvn", "NB28",
          r"[NB] Cho phương trình: $x^2-2(m-1)x+m+1=0$. Tìm $m$ để phương trình có hai nghiệm trái dấu. "
          rf"[[nguon:{VIETE}, Dạng 5, Bài 3a]]", BAI["Bài 30."]["solution"], answer="$m<-1$"),
    39: P("", "NB", "btvn", "NB29",
          r"[NB] Không giải phương trình, chứng minh phương trình $x^2-3x-2=0$ có hai nghiệm phân biệt và tính tổng, "
          r"tích của các nghiệm đó.",
          r"Vì $a\cdot c=1\cdot(-2)=-2<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=3$ và $x_1x_2=-2$.", answer="$3$; $-2$"),
    40: cu_bai("Bài 32.", "NB30"),
    41: cu_bai("Bài 33.", "NB31"),
    42: P("", "NB", "btvn", "NB32",
          r"[NB] Cho phương trình $x^2-4x+m=0$. Biết phương trình có một nghiệm $x=2-\sqrt5$. Tìm nghiệm còn lại.",
          r"Gọi $x_1=2-\sqrt5$ và $x_2$ là nghiệm còn lại của phương trình."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=4$." + H + r"Khi đó $x_2=4-(2-\sqrt5)=2+\sqrt5$."
          + H + r"Vậy nghiệm còn lại là $x_2=2+\sqrt5$.", answer=r"$2+\sqrt5$"),
    43: P("", "NB", "btvn", "NB33",
          r"[NB] Cho phương trình $x^2+6x+m=0$. Biết phương trình có một nghiệm $x=-3+\sqrt2$. Tìm nghiệm còn lại.",
          r"Gọi $x_1=-3+\sqrt2$ và $x_2$ là nghiệm còn lại của phương trình."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=-6$." + H + r"Khi đó $x_2=-6-(-3+\sqrt2)=-3-\sqrt2$."
          + H + r"Vậy nghiệm còn lại là $x_2=-3-\sqrt2$.", answer=r"$-3-\sqrt2$"),
    44: P("", "NB", "btvn", "NB34",
          rf"Tính nhẩm nghiệm các phương trình sau: [[nguon:{S2}, Bài 4b, 4c]][[br]]a) [NB] $-\dfrac{{1}}{{2}}x^2+2x+\dfrac{{5}}{{2}}=0$;"
          r"[[br]]b) [NB] $(\sqrt3+1)x^2-2\sqrt3\,x+(\sqrt3-1)=0$.",
          r"a) Ta có $a-b+c=-\dfrac{1}{2}-2+\dfrac{5}{2}=0$."
          + H + r"Vậy phương trình có hai nghiệm $x_1=-1$ và $x_2=-\dfrac{c}{a}=-\dfrac{5}{2}:\left(-\dfrac{1}{2}\right)=5$."
          + r"[[br]]b) Ta có $a+b+c=(\sqrt3+1)-2\sqrt3+(\sqrt3-1)=0$."
          + H + r"Vậy phương trình có hai nghiệm $x_1=1$ và $x_2=\dfrac{c}{a}=\dfrac{\sqrt3-1}{\sqrt3+1}"
          r"=\dfrac{(\sqrt3-1)^2}{(\sqrt3+1)(\sqrt3-1)}=\dfrac{4-2\sqrt3}{2}=2-\sqrt3$.",
          answer=r"a) $-1$; $5$ · b) $1$; $2-\sqrt3$"),
}
BT_TH = {45 + i: cu_bai(k, f"TH{9 + i}") for i, k in enumerate(
    ["Bài 37.", "Bài 38.", "Bài 39.", "Bài 40.", "Bài 41.", "Bài 42.", "Bài 43.", "Bài 44."])}
BT_TH[49].update(statement=r"[TH] Cho phương trình $x^2+5x-7=0$. " + BIET + r"Tính giá trị của biểu thức "
                           r"$A=x_1^2+x_2^2-2x_1x_2$. [[nguon:HK2 THCS Phúc Lợi, 2024--2025]]",
                 solution=gop_y(BAI["Bài 41."]["solution"]), level=2)
BT_VD = {
    53: cu_bai("Bài 45.", "VD3",
               statement=r"[VD] Cho phương trình $x^2-6x-2m+3=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai nghiệm "
                         r"phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=20$. [[nguon:GK2 THCS Mai Dịch, 2024--2025]]",
               solution=gop_y(BAI["Bài 45."]["solution"]).replace(r"Vậy $m>-3$." + H, r"Điều kiện: $m>-3$." + H)),
    54: cu_bai("Bài 46.", "VD4",
               statement=r"[VD] Cho phương trình $x^2-2mx+4m-4=0$ ($m$ là tham số). Tìm tất cả các giá trị của $m$ để "
                         r"phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2-8=0$. "
                         r"[[nguon:thi thử vào 10 lần 2, Phòng GD\&ĐT Thanh Oai, 2025--2026]]",
               solution=gop_y(BAI["Bài 46."]["solution"])),
}
for d in (BT_NB, BT_TH, BT_VD):
    for b in d.values():
        b["tier"] = "btvn"
for b in list(NB.values()) + list(TH.values()) + list(VD.values()):
    b["tier"] = "onclass"
for b in list(VD.values()) + list(BT_VD.values()):
    b["level"] = 3
for b in list(TH.values()) + list(BT_TH.values()):
    b["level"] = 2
    b["statement"] = b["statement"] if b["statement"].startswith("[TH]") else "[TH] " + b["statement"]

# ───────────────────────── GHÉP PHIẾU ─────────────────────────
st = {s["kind"]: copy.deepcopy(s) for s in cu["stages"]}
dich = {"type": "para", "text": r"\textbf{Đích của buổi học:} Bài 33 — tìm $m$ để phương trình có hai nghiệm thỏa mãn "
                                 r"một hệ thức đối xứng. Bài 1--23 ôn định lí Viète và cách viết biểu thức theo tổng, tích; "
                                 r"Bài 24--31 tính giá trị biểu thức đối xứng; Bài 32--33 tìm $m$."}
# Trong mỗi mạch: trắc nghiệm trước, tự trình bày sau (dan_dat_gate). dang_id vẫn trỏ đúng dòng TM.
mach1 = [NB[i] for i in (14, "14b", 16, 21, 1, 3, 13, 4, 5, 6, 18, 19, 17, 22)]
mach2 = [NB[i] for i in (2, 7, 8, 9, 10, 11, 12, 15, 20)]
for i, b in enumerate(mach1 + mach2, 1):
    b["label"] = f"Bài {i}."
for k, b in [*TH.items(), *VD.items(), *BT_NB.items(), *BT_TH.items(), *BT_VD.items()]:
    b["label"] = f"Bài {k + 1}."  # +1 vì TN Câu 5, Câu 6 tách hai bài
luyen1 = [dich, heading("Nhận biết — tổng và tích hai nghiệm, biết một nghiệm tìm nghiệm còn lại"), VIDU["Ví dụ 1"],
          *mach1, heading("Nhận biết — viết biểu thức theo tổng và tích hai nghiệm"), *mach2]
luyen2 = [heading("Thông hiểu"), VIDU["Ví dụ 2"], TH[23], TH[24], VIDU["Ví dụ 3"], TH[25], TH[26], VIDU["Ví dụ 4"], TH[27],
          VIDU["Ví dụ 5"], TH[28], VIDU["Ví dụ 6"], TH[29], VIDU["Ví dụ 7"], TH[30],
          heading("Vận dụng"), VD[31], VD[32]]
st["practice1"].update(title="Luyện tập 1 — Nhận biết", blocks=luyen1, teacher_note=(
    "Khoảng 45 phút — Bài 1--23 là câu nhận biết, ôn định lí Viète và kiến thức phiếu 1: HS trả lời miệng hoặc viết nhanh "
    "đáp số, chữa nhanh. Ví dụ 1 làm mẫu cho Bài 5--8. Bài 15--23 nhắc trước các công thức viết theo tổng, tích dùng ở "
    "Luyện tập 2."))
st["practice2"].update(title="Luyện tập 2 — Thông hiểu và vận dụng", blocks=luyen2, teacher_note=(
    "Khoảng 72 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
    "Ví dụ 2 cho Bài 24--25; Ví dụ 3 cho Bài 26--27; Ví dụ 4 cho Bài 28; Ví dụ 5 cho Bài 29; Ví dụ 6 cho Bài 30; "
    "Ví dụ 7 cho Bài 31--33. Bài 32, 33 HS tự đặt điều kiện có nghiệm; Bài 33 (đề đích) làm cá nhân rồi gọi lên bảng."))
refl = st["reflection"]
mind = [b for b in refl["blocks"] if b.get("type") != "problem"]
refl.update(blocks=mind + list(BT_NB.values()) + list(BT_TH.values()) + list(BT_VD.values()), teacher_note=(
    "Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà Bài 34--55 in thành phiếu riêng, khoảng 90 phút. "
    "Buổi sau chữa Bài 54, Bài 55 trước."))

out = {k: v for k, v in cu.items() if k not in ("stages", "luat_16_11")}
out.update(luat_30_11=True, don_trang=True)
out["stages"] = [st[k] for k in ("review", "concept", "practice1", "practice2", "reflection")]

probs = [b for s in out["stages"] for b in s["blocks"] if b.get("type") == "problem"]
for b in probs:
    print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} L{b["level"]} {b["statement"][:90]}')
assert [int(b["label"][4:-1]) for b in probs] == list(range(1, 56)), "đánh số lệch"
assert not any(re.search(r"\[(NB|TH|VD)\].*\[(NB|TH|VD)\]", b["statement"]) and
               len(set(re.findall(r"\[(NB|TH|VD)\]", b["statement"]))) > 1 for b in probs), "bài lẫn mức"
if "--ghi" in sys.argv:
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT)
