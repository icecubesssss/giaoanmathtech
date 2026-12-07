#!/usr/bin/env python3
"""Dựng lại phiếu 5 chương VI 9C (luyện tập chung, bài tập cuối chương VI + kiểm tra chương 90′) theo luật 30/11.

Khung: thuyết minh chương VI (phiếu "5": 17 dòng lớp + 19 dòng BTVN). Lớp 57′ vì cùng buổi có kiểm tra chương 90′.
Nội dung tái dùng từ seed cũ (sao lưu storage/thung-rac/2026-12-04-chuong-06-9c/…): lý thuyết, 4 ví dụ, lời giải
TH/VD đã kiểm. Rà NB theo luật Thầy 04–05/12 (một bước, phục vụ bài sau, hỏi riêng kiến thức chung, không gắn tình
huống đề, không tự soạn) và chốt 05/12 (NB không lấy SGK Kết nối tri thức, thay bằng SGK bộ khác / sách tham khảo):
  bỏ TM 1 (SGK KNTT 6.42, không bài nào dùng), TM 5 (gọi chiều dài x — gắn tình huống, SGK KNTT 6.44), TM 7 (bỏ lửng
  ý b — tính biểu thức là TH; ý a thay bằng câu tổng quát Cánh Diều), TM 9 (tính x1²+x2² là TH), TM 4 (S2 Bài 2:
  thay nghiệm rồi giải PT ẩn m là hai bước, nghiệm kép không bài nào dùng), TM 13 (lặp ý giải PT ⇒ xuống BTVN).
  Thêm nguyên văn SGK Toán 9 Cánh Diều tập hai, Bài 3 (Định lí Viète), tr. 64: Bài tập 1, 2, 3 (BTVN: 4a, 4b).
  BTVN TM 18–25 (cắt vụn, gắn tình huống) bỏ hết. Thiếu giờ ⇒ kéo TM 32 (đề luyện số 5, cùng dạng hệ thức bậc nhất
  với Bài TH Lê Ngọc Hân) lên lớp; BTVN thêm sách tham khảo Chủ đề 5 Bài 12 (lãi kép, cùng dạng bài TH lãi suất).
Câu ⚠️ còn giữ theo TM đã duyệt: TM 2 (khai triển — tự soạn), TM 3 (Δ cho sẵn — số liệu lấy từ đề), TM 6 (tiền lãi
— số liệu lấy từ tài liệu Mathtech). Kiểm SymPy: scripts/kiem_phieu_5_ch6_9c.py.

    .venv/bin/python scripts/dung_phieu_5_ch6_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_5_ch6_9c.py --ghi    # ghi seed
"""
import copy
import json
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-04-chuong-06-9c/seed-truoc-dung-lai-luat-30-11/"
          "phieu-5-luyen-tap-chung-bai-tap-cuoi-chuong-vi.json")
OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
           "phieu-5-luyen-tap-chung-bai-tap-cuoi-chuong-vi.json")
H = r"[[br]]\hspace*{1.4em}"
S2 = "tài liệu tham khảo Chủ đề 5"
CD = r"SGK Toán 9 Cánh Diều tập hai, tr.~64"

cu = json.loads(CU.read_text(encoding="utf-8"))
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b.get("text", "")) if b.get("variant") == "example" else None
        if m:
            VIDU[m.group(1)] = b


def P(muc, dang, de, giai, tier="onclass", **them):
    b = {"type": "problem", "label": "", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
         "dang_id": dang, "statement": de, "solution": giai, "hints": []}
    b.update(them)
    return b


def cu_bai(nhan_cu, dang, **sua):
    b = copy.deepcopy(BAI[nhan_cu])
    b.update(dang_id=dang, **sua)
    b.setdefault("hints", [])
    return b


def heading(t):
    return {"type": "para", "variant": "heading", "text": t}


# ───────────────────────── NHẬN BIẾT (trên lớp), dang_id = NB<dòng TM> ─────────────────────────
NB8 = P("NB", "NB8",
        rf"[NB] Cho phương trình $3x^2-4x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho? "
        rf"[[nguon:{S2}, trắc nghiệm Câu 1]]",
        r"Ta có $a=3$, $b=-4$, $c=1$, $\Delta=(-4)^2-4\cdot 3\cdot 1=4>0$."
        + H + r"Vì $\Delta>0$ nên phương trình có hai nghiệm phân biệt."
        + H + "Vậy chọn C.",
        options=["Phương trình vô nghiệm.", "Phương trình có nghiệm kép.",
                 "Phương trình có hai nghiệm phân biệt.", "Phương trình vô số nghiệm."],
        answer="C")
NB3 = cu_bai("Bài 3.", "NB3", solution=(
    r"Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $4m+8>0$, hay $m>-2$." + H + "Vậy chọn A."))
NB1 = P("NB", "NB1",
        rf"[NB] Nếu $x_1$, $x_2$ là hai nghiệm của phương trình $ax^2+bx+c=0$ ($a\ne 0$) thì "
        rf"[[nguon:{CD}, Bài tập 1]]",
        r"Theo định lí Viète, ta có $x_1+x_2=-\dfrac{b}{a}$ và $x_1x_2=\dfrac{c}{a}$." + H + "Vậy chọn D.",
        options=[r"$x_1+x_2=-\dfrac{b}{a}$; $x_1x_2=-\dfrac{c}{a}$.",
                 r"$x_1+x_2=\dfrac{c}{a}$; $x_1x_2=-\dfrac{b}{a}$.",
                 r"$x_1+x_2=\dfrac{b}{a}$; $x_1x_2=-\dfrac{c}{a}$.",
                 r"$x_1+x_2=-\dfrac{b}{a}$; $x_1x_2=\dfrac{c}{a}$."],
        answer="D")
NB4 = P("NB", "NB4",
        rf"[NB] Trong các phát biểu sau, phát biểu nào đúng, phát biểu nào sai? [[nguon:{CD}, Bài tập 2]]",
        r"a) Đúng.[[br]]b) Sai, vì nghiệm còn lại là $x_2=-\dfrac{c}{a}$.[[br]]c) Đúng."
        r"[[br]]d) Sai, vì nghiệm còn lại là $x_2=\dfrac{c}{a}$.",
        dung_sai=[r"Nếu phương trình $ax^2+bx+c=0$ ($a\ne 0$) có $a+b+c=0$ thì phương trình có một nghiệm là "
                  r"$x_1=1$ và nghiệm còn lại là $x_2=\dfrac{c}{a}$.",
                  r"Nếu phương trình $ax^2+bx+c=0$ ($a\ne 0$) có $a-b+c=0$ thì phương trình có một nghiệm là "
                  r"$x_1=-1$ và nghiệm còn lại là $x_2=\dfrac{c}{a}$.",
                  r"Nếu phương trình $ax^2+bx+c=0$ ($a\ne 0$) có $a-b+c=0$ thì phương trình có một nghiệm là "
                  r"$x_1=-1$ và nghiệm còn lại là $x_2=-\dfrac{c}{a}$.",
                  r"Nếu phương trình $ax^2+bx+c=0$ ($a\ne 0$) có $a+b+c=0$ thì phương trình có một nghiệm là "
                  r"$x_1=1$ và nghiệm còn lại là $x_2=-\dfrac{c}{a}$."])
NB7 = P("NB", "NB7",
        rf"[NB] Giải thích vì sao nếu $ac<0$ thì phương trình $ax^2+bx+c=0$ ($a\ne 0$) có hai nghiệm là hai số "
        rf"trái dấu nhau. [[nguon:{CD}, Bài tập 3]]",
        r"Ta có $\Delta=b^2-4ac$. Vì $b^2\ge 0$ và $ac<0$ nên $-4ac>0$, do đó $\Delta>0$."
        + H + r"Vì $\Delta>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
        + H + r"Theo định lí Viète, $x_1x_2=\dfrac{c}{a}=\dfrac{ac}{a^2}<0$ (vì $ac<0$ và $a^2>0$)."
        + H + r"Vậy nếu $ac<0$ thì phương trình có hai nghiệm là hai số trái dấu nhau.")
NB2 = cu_bai("Bài 2.", "NB2", statement=r"[NB] Khai triển $(x_1+x_2)^2$ ta được kết quả là:",
             solution=r"Ta có $(x_1+x_2)^2=x_1^2+2x_1x_2+x_2^2$." + H + "Vậy chọn B.")
NB6 = cu_bai("Bài 9.", "NB6", solution=(
    r"Tiền lãi bằng số tiền gửi nhân với lãi suất nên tiền lãi sau $1$ năm là $50x$ (triệu đồng)."
    + H + "Vậy chọn B."))
NB10 = P("NB", "NB10",
         rf"Dùng công thức nghiệm của phương trình bậc hai, giải các phương trình sau: "
         rf"[[nguon:{S2}, Bài 1a, 1c, 1d]]"
         r"[[br]]a) [NB] $x^2-3x+7=0$;\qquad b) [NB] $-10x^2-11x+6=0$;\qquad c) [NB] $9x^2-30x+25=0$.",
         r"a) Ta có $a=1$, $b=-3$, $c=7$, $\Delta=(-3)^2-4\cdot 1\cdot 7=-19<0$."
         + H + "Vậy phương trình vô nghiệm."
         r"[[br]]b) Ta có $a=-10$, $b=-11$, $c=6$, $\Delta=(-11)^2-4\cdot(-10)\cdot 6=361>0$, $\sqrt\Delta=19$."
         + H + r"Phương trình có hai nghiệm phân biệt $x_1=\dfrac{11+19}{-20}=-\dfrac{3}{2}$, "
         r"$x_2=\dfrac{11-19}{-20}=\dfrac{2}{5}$."
         + H + r"Vậy phương trình có hai nghiệm $x_1=-\dfrac32$ và $x_2=\dfrac25$."
         r"[[br]]c) Ta có $a=9$, $b=-30$, $c=25$, $\Delta=(-30)^2-4\cdot 9\cdot 25=0$."
         + H + r"Phương trình có nghiệm kép $x_1=x_2=\dfrac{30}{18}=\dfrac{5}{3}$."
         + H + r"Vậy phương trình có nghiệm kép $x_1=x_2=\dfrac53$.")

# ───────────────────────── THÔNG HIỂU, VẬN DỤNG (trên lớp) ─────────────────────────
TH1 = cu_bai("Bài 6.", "TH1")
TH2 = cu_bai("Bài 7.", "TH2",
             statement=r"[TH] " + BAI["Bài 7."]["statement"].split("[[br]]")[0],
             solution=(
                 r"Ta có $\Delta=(m+2)^2-4\cdot 1\cdot 2m=m^2-4m+4=(m-2)^2\ge 0$ với mọi $m$ nên phương trình luôn có "
                 r"hai nghiệm $x_1$, $x_2$."
                 + H + r"Theo định lí Viète, ta có $x_1+x_2=-(m+2)$ và $x_1x_2=2m$."
                 + H + r"Nhân hai vế của $x_1+x_2=-(m+2)$ với $2$, ta được $2x_1+2x_2=-2m-4$."
                 + H + r"Trừ từng vế $2x_1+3x_2=1$ cho $2x_1+2x_2=-2m-4$, ta được $x_2=2m+5$."
                 + H + r"Khi đó $x_1=-(m+2)-(2m+5)=-3m-7$."
                 + H + r"Thay $x_1=-3m-7$ và $x_2=2m+5$ vào $x_1x_2=2m$, ta được $(-3m-7)(2m+5)=2m$"
                 + H + r"$-6m^2-29m-35=2m$"
                 + H + r"$6m^2+31m+35=0$."
                 + H + r"Ta có $\Delta_m=31^2-4\cdot 6\cdot 35=121$, $\sqrt{\Delta_m}=11$."
                 + H + r"Phương trình có hai nghiệm $m_1=\dfrac{-31+11}{12}=-\dfrac{5}{3}$, "
                 r"$m_2=\dfrac{-31-11}{12}=-\dfrac{7}{2}$."
                 + H + r"Vậy $m=-\dfrac{5}{3}$ hoặc $m=-\dfrac{7}{2}$."))
TH3 = cu_bai("Bài 11.", "TH3",
             statement=r"[TH] " + BAI["Bài 11."]["statement"].split("[[br]]")[0],
             solution=(
                 r"Gọi lãi suất năm của hình thức gửi tiết kiệm này là $x$ ($x$ viết dưới dạng số thập phân). "
                 r"Điều kiện: $x>0$."
                 + H + r"Số tiền cả vốn lẫn lãi của sổ $100$ triệu đồng sau một năm là $100(1+x)$ (triệu đồng), "
                 r"sau hai năm là $100(1+x)^2$ (triệu đồng)."
                 + H + r"Số tiền cả vốn lẫn lãi của sổ $50$ triệu đồng sau một năm là $50(1+x)$ (triệu đồng)."
                 + H + r"Theo đề bài, ta có phương trình $100(1+x)^2+50(1+x)=176$"
                 + BAI["Bài 11."]["solution"].split(r"$100(1+x)^2+50(1+x)=176$", 1)[1]))
TH10 = cu_bai("Bài 26.", "TH10", tier="onclass")
VD1 = cu_bai("Bài 12.", "VD1")

# ───────────────────────── BTVN ─────────────────────────
NB13 = P("NB", "NB13",
         rf"[NB] Dùng công thức nghiệm của phương trình bậc hai, giải phương trình sau: $x^2-2\sqrt2x+2=0$. "
         rf"[[nguon:{S2}, Bài 1e]]",
         r"Ta có $a=1$, $b=-2\sqrt2$, $c=2$, $\Delta=(-2\sqrt2)^2-4\cdot 1\cdot 2=8-8=0$."
         + H + r"Phương trình có nghiệm kép $x_1=x_2=\dfrac{2\sqrt2}{2}=\sqrt2$."
         + H + r"Vậy phương trình có nghiệm kép $x_1=x_2=\sqrt2$.", tier="btvn")
NB14 = P("NB", "NB14",
         rf"Cho phương trình $2x^2-3x-6=0$. [[nguon:{CD}, Bài tập 4a, 4b]]"
         r"[[br]]a) [NB] Chứng minh phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
         r"[[br]]b) [NB] Tính $x_1+x_2$; $x_1x_2$. Chứng minh cả hai nghiệm $x_1$, $x_2$ đều khác $0$.",
         r"a) Ta có $a=2$, $b=-3$, $c=-6$, $\Delta=(-3)^2-4\cdot 2\cdot(-6)=57>0$."
         + H + r"Vậy phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
         r"[[br]]b) Theo định lí Viète, ta có $x_1+x_2=\dfrac{3}{2}$ và $x_1x_2=\dfrac{-6}{2}=-3$."
         + H + r"Vì $x_1x_2=-3\ne 0$ nên $x_1\ne 0$ và $x_2\ne 0$."
         + H + r"Vậy $x_1+x_2=\dfrac32$, $x_1x_2=-3$ và cả hai nghiệm đều khác $0$.", tier="btvn")

mo4 = BAI["Bài 4."]["statement"]
assert mo4.startswith("Giải các phương trình $2x^2-5x+3=0$ (1) và $x^2-5x-4=0$ (2).")
TH4 = P("TH", "TH4",
        r"Giải các phương trình: [[nguon:GK2 THCS Cầu Diễn, 2025--2026]]"
        r"[[br]]a) [TH] $2x^2-5x+3=0$;\qquad b) [TH] $x^2-5x-4=0$.",
        r"a) Ta có $a=2$, $b=-5$, $c=3$ và $a+b+c=2-5+3=0$."
        + H + r"Vậy phương trình có hai nghiệm $x_1=1$, $x_2=\dfrac{3}{2}$."
        r"[[br]]b) Ta có $a=1$, $b=-5$, $c=-4$, $\Delta=(-5)^2-4\cdot 1\cdot(-4)=41>0$."
        + H + r"Vậy phương trình có hai nghiệm phân biệt $x_1=\dfrac{5+\sqrt{41}}{2}$, $x_2=\dfrac{5-\sqrt{41}}{2}$.",
        tier="btvn")
BT_TH = [TH4, cu_bai("Bài 21.", "TH5"), cu_bai("Bài 22.", "TH6"), cu_bai("Bài 23.", "TH7"),
         cu_bai("Bài 24.", "TH8"), cu_bai("Bài 25.", "TH9")]
TH13 = P("TH", "TH13",
         r"[TH] Bác Hoà vay $150\,000\,000$ đồng của một ngân hàng để làm kinh tế gia đình trong thời hạn một năm. "
         r"Lẽ ra cuối năm bác phải trả cả vốn lẫn lãi, nhưng bác đã được ngân hàng cho kéo dài thời hạn thêm một năm "
         r"nữa, số lãi của năm đầu được gộp vào với vốn để tính lãi năm sau và lãi suất vẫn như cũ. Hết hai năm, bác "
         r"Hoà phải trả tất cả là $165\,375\,000$ đồng. Hỏi lãi suất cho vay của ngân hàng đó là bao nhiêu phần trăm "
         rf"trong một năm? [[nguon:{S2}, Bài 12]]",
         r"Gọi lãi suất cho vay của ngân hàng đó là $x$ ($x$ viết dưới dạng số thập phân). Điều kiện: $x>0$."
         + H + r"Đổi $150\,000\,000$ đồng $=150$ triệu đồng, $165\,375\,000$ đồng $=165{,}375$ triệu đồng."
         + H + r"Sau một năm, số tiền cả vốn lẫn lãi bác Hoà phải trả là $150(1+x)$ (triệu đồng)."
         + H + r"Số tiền đó được gộp làm vốn của năm sau nên sau hai năm, số tiền bác Hoà phải trả là "
         r"$150(1+x)(1+x)=150(1+x)^2$ (triệu đồng)."
         + H + r"Theo đề bài, ta có phương trình $150(1+x)^2=165{,}375$."
         + H + r"Chia hai vế cho $150$, ta được $(1+x)^2=1{,}1025$."
         + H + r"Vì $1+x>0$ nên $1+x=1{,}05$, do đó $x=0{,}05$ (thỏa mãn điều kiện)."
         + H + r"Vậy lãi suất cho vay của ngân hàng đó là $5\%$ một năm.", tier="btvn")
TH14 = P("TH", "TH14",
         r"[TH] Một mảnh đất hình chữ nhật có diện tích $80\ \text{m}^2$. Nếu giảm chiều rộng $3$ m và tăng chiều dài "
         rf"$10$ m thì diện tích mảnh đất tăng thêm $20\ \text{{m}}^2$. Tính kích thước của mảnh đất. "
         rf"[[nguon:{S2}, Bài 8]]",
         r"Gọi chiều rộng của mảnh đất là $x$ (m). Điều kiện: $x>3$."
         + H + r"Chiều dài của mảnh đất là $\dfrac{80}{x}$ (m)."
         + H + r"Sau khi thay đổi, chiều rộng là $x-3$ (m), chiều dài là $\dfrac{80}{x}+10$ (m), diện tích là "
         r"$80+20=100$ ($\text{m}^2$)."
         + H + r"Theo đề bài, ta có phương trình $(x-3)\left(\dfrac{80}{x}+10\right)=100$."
         + H + r"Nhân hai vế với $x$, ta được $(x-3)(80+10x)=100x$, hay $10x^2-50x-240=0$, tức là $x^2-5x-24=0$."
         + H + r"Ta có $\Delta=(-5)^2-4\cdot 1\cdot(-24)=121$, $\sqrt\Delta=11$."
         + H + r"Phương trình có hai nghiệm $x_1=\dfrac{5+11}{2}=8$, $x_2=\dfrac{5-11}{2}=-3$."
         + H + r"Giá trị $x_1=8$ thỏa mãn điều kiện, $x_2=-3$ không thỏa mãn điều kiện."
         + H + r"Khi đó, chiều dài của mảnh đất là $\dfrac{80}{8}=10$ (m)."
         + H + r"Vậy mảnh đất có chiều rộng $8$ m và chiều dài $10$ m.", tier="btvn")
TH15 = P("TH", "TH15",
         r"[TH] Một miếng tôn hình chữ nhật có chu vi là $140$ cm. Người ta cắt bỏ bốn hình vuông có cạnh là $4$ cm ở "
         r"bốn góc rồi gấp lên thành một hình hộp chữ nhật (không có nắp). Biết thể tích hình hộp chữ nhật là "
         rf"$2\,816\ \text{{cm}}^3$. Tính chiều dài miếng tôn ban đầu. [[nguon:{S2}, Bài 9]]",
         r"Nửa chu vi miếng tôn là $140:2=70$ (cm)."
         + H + r"Gọi chiều dài miếng tôn ban đầu là $x$ (cm). Điều kiện: $35\le x<62$."
         + H + r"Chiều rộng miếng tôn là $70-x$ (cm)."
         + H + r"Hình hộp chữ nhật có chiều cao $4$ cm, đáy là hình chữ nhật có hai kích thước $x-8$ (cm) và "
         r"$70-x-8=62-x$ (cm)."
         + H + r"Theo đề bài, ta có phương trình $4(x-8)(62-x)=2\,816$, hay $(x-8)(62-x)=704$."
         + H + r"Khai triển và rút gọn, ta được $x^2-70x+1\,200=0$."
         + H + r"Ta có $\Delta=(-70)^2-4\cdot 1\cdot 1\,200=100$, $\sqrt\Delta=10$."
         + H + r"Phương trình có hai nghiệm $x_1=\dfrac{70+10}{2}=40$, $x_2=\dfrac{70-10}{2}=30$."
         + H + r"Giá trị $x_1=40$ thỏa mãn điều kiện, $x_2=30$ không thỏa mãn điều kiện (khi đó chiều rộng là "
         r"$40$ cm, lớn hơn chiều dài)."
         + H + r"Vậy chiều dài miếng tôn ban đầu là $40$ cm.", tier="btvn")
BT_TH += [cu_bai("Bài 27.", "TH11"), cu_bai("Bài 28.", "TH12"), TH13, TH14, TH15]
BT_VD = [cu_bai("Bài 29.", "VD2"), cu_bai("Bài 30.", "VD3")]

# ───────────────────────── GHÉP PHIẾU ─────────────────────────
st = {s["kind"]: copy.deepcopy(s) for s in cu["stages"]}
mach1 = [NB8, NB3, NB1, NB4, NB7]          # trắc nghiệm, Đúng/Sai trước, tự trình bày sau
mach2 = [NB2, NB6, NB10]
nb_lop = mach1 + mach2
th_lop = [TH1, TH2, TH10, TH3]
lop = nb_lop + th_lop + [VD1]
nha = [NB13, NB14] + BT_TH + BT_VD
for b in nha:
    b["tier"] = "btvn"
for so_bai, b in enumerate(lop + nha, 1):
    b["label"] = f"Bài {so_bai}."


def so(b):
    return int(b["label"][4:-1])


def doan(ds):
    return f"Bài {so(ds[0])}--{so(ds[-1])}" if len(ds) > 1 else f"Bài {so(ds[0])}"


dich = {"type": "para", "text": rf"\textbf{{Đích của buổi học:}} Bài {so(VD1)} — chứng tỏ phương trình luôn có hai "
                                r"nghiệm phân biệt rồi tìm $m$ để hai nghiệm thỏa mãn hệ thức cho trước."
                                rf"[[br]]{doan(nb_lop)} ôn số nghiệm, định lí Viète, nhẩm nghiệm, khai triển, tiền lãi "
                                rf"và công thức nghiệm; {doan(th_lop)} tính giá trị biểu thức, tìm $m$ theo hệ thức, "
                                rf"bài toán lãi suất; Bài {so(VD1)} vận dụng."}
luyen1 = [dich, heading("Nhận biết — số nghiệm, định lí Viète"), *mach1,
          heading("Nhận biết — khai triển, tiền lãi, công thức nghiệm"), *mach2]
luyen2 = [heading("Thông hiểu"),
          VIDU["Ví dụ 1"], TH1,
          VIDU["Ví dụ 2"], TH2, TH10,
          VIDU["Ví dụ 3"], TH3,
          heading("Vận dụng"), VIDU["Ví dụ 4"], VD1]
st["practice1"].update(title="Luyện tập 1 — Nhận biết", blocks=luyen1, teacher_note=(
    f"Khoảng 15 phút — {doan(nb_lop)} là câu nhận biết, hỏi riêng từng kiến thức: HS trả lời miệng hoặc viết nhanh, "
    f"chữa nhanh. {doan(mach1)} ôn số nghiệm theo $\\Delta$, định lí Viète, nhẩm nghiệm và trường hợp $ac<0$ (dùng ở "
    f"{doan(th_lop)} và Bài {so(VD1)}); {doan(mach2)} ôn khai triển $(x_1+x_2)^2$ (dùng ở {doan([TH1])}), tiền lãi "
    f"(dùng ở {doan([TH3])}) và công thức nghiệm."))
st["practice2"].update(title="Luyện tập 2 — Thông hiểu và vận dụng", blocks=luyen2, teacher_note=(
    "Khoảng 42 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
    f"Ví dụ 1 cho {doan([TH1])}; Ví dụ 2 cho {doan([TH2, TH10])}; Ví dụ 3 cho {doan([TH3])}; "
    f"Ví dụ 4 cho Bài {so(VD1)}. Bài {so(VD1)} (đề đích) làm cá nhân rồi gọi lên bảng."))
refl = st["reflection"]
mind = [b for b in refl["blocks"] if b.get("type") != "problem"]
refl.update(blocks=mind + nha,
            teacher_note=(f"Sơ đồ tư duy 5 phút cuối phần ôn tập. Bài tập về nhà {doan(nha)} in thành phiếu riêng. "
                          "Dành 90 phút còn lại làm đề kiểm tra chương VI."))

out = {k: v for k, v in cu.items() if k not in ("stages", "luat_16_11")}
out.update(luat_30_11=True, don_trang=True)
out["stages"] = [st[k] for k in ("review", "concept", "practice1", "practice2", "reflection")]

probs = [b for s in out["stages"] for b in s["blocks"] if b.get("type") == "problem"]
for b in probs:
    print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} L{b["level"]} {b["statement"][:95]}')
assert [int(b["label"][4:-1]) for b in probs] == list(range(1, len(probs) + 1)), "đánh số lệch"
assert not any(len(set(re.findall(r"\[(NB|TH|VD)\]", b["statement"]))) > 1 for b in probs), "bài lẫn mức"
assert all(re.search(r"\[(NB|TH|VD)\]", b["statement"]) for b in probs), "thiếu thẻ mức"
assert not any("+" in b["dang_id"] for b in probs), "dang_id gộp"
assert not any(re.search(r"[Tt]heo câu [a-i]\)", b["solution"]) for b in probs if b["level"] > 1), "còn 'theo câu'"
if "--ghi" in sys.argv:
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT)
