#!/usr/bin/env python3
"""Dựng lại phiếu 3 chương VI 9C (Bài 20 tiếp — biểu thức không đối xứng, tìm m theo hệ thức không đối xứng)
theo luật 30/11.

Khung: thuyết minh chương VI (scripts/tm_ch6_9c_luat_30_11.py, phiếu "3": 31 dòng lớp + 14 dòng BTVN).
Nội dung tái dùng từ seed cũ (sao lưu storage/thung-rac/2026-12-04-chuong-06-9c/…): lý thuyết, 5 ví dụ,
lời giải đã kiểm. Câu NB mới chép NGUYÊN VĂN (Thầy 04/12: không tự soạn) từ
  SGK Toán 9 tập một (1.19, 1.21, 1.22, 1.23, 1.24), SGK Toán 8 tập một (2.22, 2.23, 2.24),
  SGK Toán 9 tập hai (Bài 19 LT5, Bài 20 HĐ4, LT2, 6.43, 6.48),
  S1 = inputs/refs/tailieuthamkhao/phuongtrinhbac2vaViete.pdf Chủ đề 4 (Bài 7b, 7c),
  S2 = cùng file, Chủ đề 5 (TN Câu 3 đổi số; Bài 3a, 3d), tài liệu Viète Mathtech (tl-viete-04, 10, 11, 24).
Câu ⚠️ TỰ SOẠN / ĐỔI SỐ gắn cờ trong teacher_note của bài, báo Thầy soát.
Đáp số đã kiểm SymPy (scripts/kiem_phieu_3_ch6_9c.py).

    .venv/bin/python scripts/dung_phieu_3_ch6_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_3_ch6_9c.py --ghi    # ghi seed
"""
import copy
import json
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-04-chuong-06-9c/seed-truoc-dung-lai-luat-30-11/"
          "phieu-3-viete-bieu-thuc-khong-doi-xung.json")
OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
           "phieu-3-viete-bieu-thuc-khong-doi-xung.json")
H = r"[[br]]\hspace*{1.4em}"
S1 = "tài liệu tham khảo Chủ đề 4"
S2 = "tài liệu tham khảo Chủ đề 5"
VIETE = "tài liệu Mathtech `Định lí Viète và ứng dụng'"
SGK9_1 = "SGK Toán 9 tập một"
SGK9_2 = "SGK Toán 9 tập hai"
SGK8_1 = "SGK Toán 8 tập một"
QQ = r"\qquad "
TU_SOAN = "⚠️ TỰ SOẠN — Thầy soát lời."
DOI_SO = "⚠️ ĐỔI SỐ — Thầy soát lời."

cu = json.loads(CU.read_text(encoding="utf-8"))
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b.get("text", "")) if b.get("variant") == "example" else None
        if m:
            VIDU[m.group(1)] = b


def P(muc, dang, de, giai, options=None, answer="", co=""):
    b = {"type": "problem", "label": "", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": "onclass",
         "dang_id": dang, "statement": de, "solution": giai, "hints": []}
    if options:
        b["options"] = options
    if answer:
        b["answer"] = answer
    if co:
        b["teacher_note"] = co
    return b


def cu_bai(nhan_cu, dang, **sua):
    b = copy.deepcopy(BAI[nhan_cu])
    b.update(dang_id=dang, **sua)
    return b


def nguon(nhan_cu):
    m = re.search(r" ?\[\[nguon:[^\]]*\]\]", BAI[nhan_cu]["statement"])
    return m.group(0) if m else ""


def heading(t):
    return {"type": "para", "variant": "heading", "text": t}


def he(*dong):
    return r"$\begin{cases}" + r"\\".join(dong) + r"\end{cases}$"


# ───────────────────────── NHẬN BIẾT (trên lớp), khoá = số dòng TM ─────────────────────────
NB = {
    1: P("NB", "NB1",
         rf"Giải các hệ phương trình: [[nguon:{SGK9_1}, Bài tập 1{{.}}23b, 1{{.}}24a]]"
         r"[[br]]a) [NB] " + he(r"0{,}2x+0{,}1y=0{,}3", "3x+y=5") + ";" + QQ
         + r"b) [NB] " + he(r"0{,}5x+2y=-2{,}5", r"0{,}7x-3y=8{,}1") + ".",
         r"a) Nhân hai vế của phương trình thứ nhất với $10$, ta được $2x+y=3$."
         + H + r"Trừ từng vế phương trình $3x+y=5$ cho phương trình $2x+y=3$, ta được $x=2$."
         + H + r"Thay $x=2$ vào $2x+y=3$, ta được $y=3-4=-1$."
         + H + r"Vậy hệ phương trình có nghiệm $(x;y)=(2;-1)$."
         + r"[[br]]b) Nhân hai vế của phương trình thứ nhất với $10$, phương trình thứ hai với $10$, ta được "
         + he("5x+20y=-25", "7x-30y=81") + "."
         + H + r"Từ phương trình thứ nhất, ta có $x+4y=-5$, hay $x=-5-4y$."
         + H + r"Thế $x=-5-4y$ vào phương trình thứ hai, ta được $7(-5-4y)-30y=81$, hay $-58y=116$, nên $y=-2$."
         + H + r"Khi đó $x=-5-4\cdot(-2)=3$."
         + H + r"Vậy hệ phương trình có nghiệm $(x;y)=(3;-2)$.",
         answer=r"a) $(2;-1)$ · b) $(3;-2)$"),
    2: P("NB", "NB2",
         r"[NB] Điều kiện của tham số $m$ để phương trình $x^2-5x+m=0$ có hai nghiệm phân biệt là:",
         r"Ta có $\Delta=(-5)^2-4\cdot 1\cdot m=25-4m$."
         + H + r"Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $25-4m>0$, hay $m<\dfrac{25}{4}$."
         + H + "Vậy chọn D.",
         options=[r"$m\ge\dfrac{25}{4}$.", r"$m\le\dfrac{25}{4}$.", r"$m>\dfrac{25}{4}$.", r"$m<\dfrac{25}{4}$."],
         answer="D", co=DOI_SO + f" Câu mẫu: {S2}, trắc nghiệm Câu 3 (đổi phương trình)."),
    3: cu_bai("Bài 4.", "NB3", statement=BAI["Bài 4."]["statement"].replace(
        "[[nguon:SGK 1{.}7, 1{.}6]]", rf"[[nguon:{SGK9_1}, Bài tập 1{{.}}7, 1{{.}}6]]")),
    4: P("NB", "NB4",
         rf"[NB] Giải hệ phương trình " + he("5x-3y=-2", "14x+8y=19")
         + rf". [[nguon:{SGK9_1}, Bài tập 1{{.}}24b]]",
         r"Nhân hai vế của phương trình thứ nhất với $8$, phương trình thứ hai với $3$, ta được "
         + he("40x-24y=-16", "42x+24y=57") + "."
         + H + r"Cộng từng vế hai phương trình, ta được $82x=41$, nên $x=\dfrac12$."
         + H + r"Thay $x=\dfrac12$ vào $5x-3y=-2$, ta được $\dfrac52-3y=-2$, hay $3y=\dfrac92$, nên $y=\dfrac32$."
         + H + r"Vậy hệ phương trình có nghiệm $(x;y)=\left(\dfrac12;\dfrac32\right)$.",
         answer=r"$\left(\dfrac12;\dfrac32\right)$"),
    5: P("NB", "NB5",
         r"[NB] Cặp số nào sau đây là nghiệm của hệ phương trình " + he("5x+7y=-1", "3x+2y=-5")
         + rf"? [[nguon:{SGK9_1}, Bài tập 1{{.}}19]]",
         r"Thay $x=-3$, $y=2$ vào hệ, ta có $5\cdot(-3)+7\cdot 2=-1$ và $3\cdot(-3)+2\cdot 2=-5$."
         + H + r"Vậy chọn B.",
         options=[r"$(-1;1)$.", r"$(-3;2)$.", r"$(2;-3)$.", r"$(5;5)$."], answer="B"),
    "5b": P("NB", "NB5",
            r"[NB] Tìm hai số $x_1$, $x_2$ biết $x_1+x_2=5$ và $x_1=4x_2$.",
            r"Thay $x_1=4x_2$ vào $x_1+x_2=5$, ta được $4x_2+x_2=5$, hay $5x_2=5$, nên $x_2=1$."
            + H + r"Khi đó $x_1=4\cdot 1=4$."
            + H + r"Vậy $x_1=4$ và $x_2=1$.", answer=r"$x_1=4$; $x_2=1$",
            co=TU_SOAN + " Không tìm được câu nguyên văn về $x_1=kx_2$."),
    6: cu_bai("Bài 9.", "NB6", statement=r"[NB] Với $x_2<0$, biểu thức $|x_2|$ bằng:" + nguon("Bài 9.")),
    7: P("NB", "NB7",
         r"[NB] Khẳng định nào sau đây đúng?",
         r"Theo định nghĩa giá trị tuyệt đối, $|a|=a$ nếu $a\ge 0$ và $|a|=-a$ nếu $a<0$." + H + "Vậy chọn C.",
         options=[r"$|a|=a$ với mọi số $a$.", r"$|a|=-a$ với mọi số $a$.",
                  r"$|a|=a$ nếu $a\ge 0$ và $|a|=-a$ nếu $a<0$.", r"$|a|=-a$ nếu $a\ge 0$ và $|a|=a$ nếu $a<0$."],
         answer="C", co=TU_SOAN + " Không tìm được câu nguyên văn về định nghĩa $|a|$."),
    8: cu_bai("Bài 10.", "NB8", statement=r"[NB] Phương trình $x^2-4x-7=0$ có hai nghiệm $x_1$, $x_2$. "
                                           r"Thay $4=x_1+x_2$ vào biểu thức $4x_1$, ta được:" + nguon("Bài 10.")),
    9: cu_bai("Bài 11.", "NB9", statement=r"[NB] Phương trình $x^2-3x-40=0$ có $a\cdot c<0$ và hai nghiệm $x_1>x_2$. "
                                           r"Khẳng định nào sau đây đúng?" + nguon("Bài 11.")),
    10: cu_bai("Bài 12.", "NB10", statement=r"[NB] Khẳng định sau về phương trình $2x^2-4x-3=0$ đúng hay sai? Vì sao?" + nguon("Bài 12.")),
    11: P("NB", "NB11",
          r"Mỗi phương trình sau có hai nghiệm phân biệt $x_1$, $x_2$. Dùng định lí Viète:"
          r"[[br]]a) [NB] Phương trình $x^2-6x+8=0$. Viết các số $6$ và $8$ theo $x_1$, $x_2$."
          r"[[br]]b) [NB] Phương trình $3x^2-6x-1=0$. Số $2$ bằng tổng hay tích của hai nghiệm?"
          r"[[br]]c) [NB] Phương trình $x^2-2x+m+2=0$ ($m$ là tham số). Viết $2$ và $m+2$ theo $x_1$, $x_2$."
          r"[[br]]d) [NB] Phương trình $x^2-5x-14=0$. Thay $5=x_1+x_2$ vào $5x_2$ rồi khai triển.",
          r"a) Theo định lí Viète, ta có $x_1+x_2=6$ và $x_1x_2=8$." + H + r"Vậy $6=x_1+x_2$ và $8=x_1x_2$."
          + r"[[br]]b) Theo định lí Viète, ta có $x_1+x_2=-\dfrac{-6}{3}=2$ và $x_1x_2=-\dfrac{1}{3}$."
          + H + r"Vậy số $2$ bằng tổng của hai nghiệm ($2=x_1+x_2$)."
          + r"[[br]]c) Theo định lí Viète, ta có $x_1+x_2=2$ và $x_1x_2=m+2$." + H + r"Vậy $2=x_1+x_2$ và $m+2=x_1x_2$."
          + r"[[br]]d) Theo định lí Viète, ta có $x_1+x_2=5$."
          + H + r"Thay $5=x_1+x_2$ vào $5x_2$, ta được $5x_2=(x_1+x_2)x_2=x_1x_2+x_2^2$."
          + H + r"Vậy $5x_2=x_1x_2+x_2^2$.",
          co=TU_SOAN + " Giữ câu cũ (tài liệu Viète Dạng 1), đổi phương trình ý b, d vì trùng Bài 10, Bài 11."),
    12: cu_bai("Bài 14.", "NB12"),
    13: P("NB", "NB13",
          rf"Cho phương trình $3x^2+5x+2=0$. [[nguon:{SGK9_2}, Bài 20, HĐ4]]"
          r"[[br]]a) [NB] Xác định các hệ số $a$, $b$, $c$ rồi tính $a-b+c$."
          r"[[br]]b) [NB] Chứng tỏ rằng $x_1=-1$ là một nghiệm của phương trình.",
          r"a) Ta có $a=3$, $b=5$, $c=2$." + H + r"Khi đó $a-b+c=3-5+2=0$."
          + r"[[br]]b) Thay $x=-1$ vào vế trái của phương trình, ta được $3\cdot(-1)^2+5\cdot(-1)+2=3-5+2=0$."
          + H + r"Vậy $x_1=-1$ là một nghiệm của phương trình.", answer=r"$a-b+c=0$"),
    14: P("NB", "NB14",
          r"[NB] Cho phương trình $x^2-7x+5=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
          rf"hãy tính $\dfrac{{1}}{{x_1-2}}+\dfrac{{1}}{{x_2-2}}$. [[nguon:{S2}, Bài 3d]]",
          r"Ta có $\Delta=(-7)^2-4\cdot 1\cdot 5=29>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=7$ và $x_1x_2=5$."
          + H + r"Ta có $(x_1-2)(x_2-2)=x_1x_2-2(x_1+x_2)+4=5-14+4=-5\ne 0$."
          + H + r"Khi đó $\dfrac{1}{x_1-2}+\dfrac{1}{x_2-2}=\dfrac{x_1+x_2-4}{(x_1-2)(x_2-2)}=\dfrac{7-4}{-5}=-\dfrac35$."
          + H + r"Vậy $\dfrac{1}{x_1-2}+\dfrac{1}{x_2-2}=-\dfrac35$.", answer=r"$-\dfrac35$"),
    15: P("NB", "NB15",
          rf"Áp dụng công thức nghiệm, giải các phương trình sau: [[nguon:{SGK9_2}, Bài 19, Luyện tập 5]]"
          r"[[br]]a) [NB] $2x^2-5x+1=0$;" + QQ + r"b) [NB] $x^2+8x+16=0$.",
          r"a) Ta có $a=2$, $b=-5$, $c=1$, $\Delta=(-5)^2-4\cdot 2\cdot 1=17>0$ nên phương trình có hai nghiệm phân biệt."
          + H + r"$x_1=\dfrac{5+\sqrt{17}}{4}$ và $x_2=\dfrac{5-\sqrt{17}}{4}$."
          + r"[[br]]b) Ta có $a=1$, $b=8$, $c=16$, $\Delta=8^2-4\cdot 1\cdot 16=0$ nên phương trình có nghiệm kép."
          + H + r"$x_1=x_2=-\dfrac{8}{2}=-4$.",
          answer=r"a) $\dfrac{5\pm\sqrt{17}}4$ · b) $-4$"),
    16: P("NB", "NB16",
          r"[NB] Trong các hệ thức sau, hệ thức nào là hệ thức đối xứng giữa hai nghiệm $x_1$, $x_2$?",
          r"Đổi chỗ $x_1$ và $x_2$ trong hệ thức $x_1^2+x_2^2=10$, ta được $x_2^2+x_1^2=10$, không đổi."
          + H + r"Ba hệ thức còn lại đều thay đổi khi đổi chỗ $x_1$ và $x_2$." + H + "Vậy chọn C.",
          options=[r"$x_1-2x_2=1$.", r"$x_1=3x_2$.", r"$x_1^2+x_2^2=10$.", r"$2x_1+x_2=5$."], answer="C",
          co=TU_SOAN + " Không tìm được câu nguyên văn phân biệt hệ thức đối xứng."),
    17: P("NB", "NB17",
          rf"[NB] Phân tích đa thức $x^2+xy$ thành nhân tử. [[nguon:{SGK8_1}, Bài tập 2{{.}}22a]]",
          r"Ta có $x^2+xy=x\cdot x+x\cdot y=x(x+y)$.", answer="$x(x+y)$"),
    18: P("NB", "NB18",
          r"[NB] Cho phương trình $x^2-2(m+1)x+m^2=0$ ($m$ là tham số). Biết phương trình có hai nghiệm phân biệt "
          r"$x_1$, $x_2$. Hãy viết $x_1+x_2$ và $x_1x_2$ theo $m$.",
          r"Theo định lí Viète, ta có $x_1+x_2=2(m+1)$ và $x_1x_2=m^2$."
          + H + r"Vậy $x_1+x_2=2(m+1)$ và $x_1x_2=m^2$.",
          co=TU_SOAN + " Lời theo kiểu SGK 6.23 \"Không giải phương trình, hãy tính tổng và tích…\"."),
    19: P("NB", "NB19",
          r"[NB] Cho phương trình $x^2-4x-3=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
          rf"hãy tính giá trị của biểu thức $N=|x_1-x_2|$. [[nguon:{S1}, Bài 7b]]",
          r"Vì $a\cdot c=1\cdot(-3)=-3<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=4$ và $x_1x_2=-3$."
          + H + r"Ta có $N^2=(x_1-x_2)^2=(x_1+x_2)^2-4x_1x_2=16+12=28$."
          + H + r"Mà $N\ge 0$ nên $N=\sqrt{28}=2\sqrt7$." + H + r"Vậy $N=2\sqrt7$.", answer=r"$2\sqrt7$"),
    20: P("NB", "NB20",
          r"[NB] Cho phương trình $x^2-7x+5=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
          rf"hãy tính $(x_1+1)(x_2+1)$. [[nguon:{S2}, Bài 3a]]",
          r"Ta có $\Delta=(-7)^2-4\cdot 1\cdot 5=29>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=7$ và $x_1x_2=5$."
          + H + r"Ta có $(x_1+1)(x_2+1)=x_1x_2+(x_1+x_2)+1=5+7+1=13$."
          + H + r"Vậy $(x_1+1)(x_2+1)=13$.", answer="$13$"),
    21: P("NB", "NB21",
          rf"[NB] Phân tích đa thức $6a^2b-18ab$ thành nhân tử. [[nguon:{SGK8_1}, Bài tập 2{{.}}22b]]",
          r"Ta có $6a^2b-18ab=6ab\cdot a-6ab\cdot 3=6ab(a-3)$.", answer="$6ab(a-3)$"),
}

# ───────────────────────── THÔNG HIỂU, VẬN DỤNG (trên lớp) ─────────────────────────
BIET = r"Biết phương trình có hai nghiệm phân biệt $x_1$, $x_2$. "


def bo_cau_a(sol, dk=None):
    """Lời giải cũ 'a) … [[br]]b) Theo câu a), … .[[br]]~rest' → một mạch. dk: thay 'Vậy <đk>.' thành 'Điều kiện: <đk>.'"""
    sol = re.sub(r"^a\) ", "", sol)
    sol = re.sub(r"\[\[br\]\][bc]\) Theo câu [ab]\), [^\[]*?\.\[\[br\]\]\\hspace\*\{1\.4em\}", lambda _m: H, sol)
    if dk:
        sol = sol.replace(f"Vậy {dk}." + H, "")
    assert not re.search(r"\[\[br\]\][bc]\)", sol), sol[:300]
    return sol


def chi_y_b(sol):
    """Bỏ hẳn ý a (đề đã cho biết có hai nghiệm phân biệt)."""
    sol = re.sub(r"^a\) .*?\[\[br\]\]b\) ", "", sol, count=1)
    sol = re.sub(r"^Theo câu a\), [^\[]*?\.\[\[br\]\]\\hspace\*\{1\.4em\}", "", sol)
    assert "a)" not in sol[:5], sol[:200]
    return sol


sol8 = BAI["Bài 8."]["solution"]
sol8 = (r"Ta có $\Delta=[-2(m-1)]^2-4\cdot 1\cdot(2m-3)=4m^2-16m+16=4(m-2)^2$."
        + H + r"Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $4(m-2)^2>0$, hay $m\ne 2$."
        + H + sol8.split(r"hay $m\ne 2$.[[br]]\hspace*{1.4em}", 1)[1])
sol19 = BAI["Bài 19."]["solution"]
sol19 = (r"Ta có $\Delta=(-2m)^2-4\cdot 1\cdot(m-1)=4m^2-4m+4=(2m-1)^2+3$."
         + H + r"Vì $(2m-1)^2\ge 0$ với mọi $m$ nên $\Delta=(2m-1)^2+3>0$ với mọi $m$, do đó phương trình luôn có hai "
         r"nghiệm phân biệt $x_1$, $x_2$."
         + H + sol19.split(r"với mọi $m$.[[br]]\hspace*{1.4em}Theo định lí Viète", 1)[1].join(["Theo định lí Viète", ""]))

TH = {
    22: cu_bai("Bài 6.", "TH1", statement=r"[TH] Cho phương trình $x^2-3x+m=0$ ($m$ là tham số). Tìm $m$ để phương trình "
                                          r"có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1-2x_2=6$. "
                                          r"[[nguon:GK2 THCS Ba Đình, 2024--2025]]",
               solution=bo_cau_a(BAI["Bài 6."]["solution"], dk=r"$m<\dfrac94$")),
    23: cu_bai("Bài 7.", "TH2", statement=r"[TH] Cho phương trình $x^2-3x+m-1=0$ ($m$ là tham số). Tìm $m$ để phương trình "
                                          r"có hai nghiệm $x_1$, $x_2$ thỏa mãn $2x_1-5x_2=-8$. "
                                          r"[[nguon:GK2 THCS Mai Dịch, 2025--2026]]",
               solution=bo_cau_a(BAI["Bài 7."]["solution"], dk=r"$m\le\dfrac{13}{4}$")),
    24: cu_bai("Bài 8.", "TH3", statement=r"[TH] Cho phương trình $x^2-2(m-1)x+2m-3=0$ ($m$ là tham số). Tìm $m$ để "
                                          r"phương trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1=3x_2$. "
                                          r"[[nguon:thi thử vào 10 lần 1, Phòng GD\&ĐT Quốc Oai, 2024--2025]]",
               solution=sol8),
    25: cu_bai("Bài 32.", "TH4"),
    26: cu_bai("Bài 16.", "TH5", statement=r"[TH] Cho phương trình $4x^2-2x-1=0$. " + BIET + r"Không giải phương trình, "
                                           r"hãy tính giá trị của biểu thức $A=(x_1-x_2)^2-x_1\left(x_1-\dfrac12\right)$. "
                                           r"[[nguon:HK2 THCS Phúc Đồng, 2025--2026]]",
               solution=chi_y_b(BAI["Bài 16."]["solution"])),
    27: cu_bai("Bài 17.", "TH6", statement=r"[TH] Cho phương trình $2x^2-ax-6=0$. " + BIET + r"Biết $x_1$, $x_2$ thỏa mãn "
                                           r"$-3x_1+x_1x_2^2=\dfrac92$. Tính giá trị biểu thức $K=\dfrac{1}{x_1}+\dfrac{1}{x_2}$. "
                                           r"[[nguon:GK2 THCS Trưng Vương, 2025--2026]]",
               solution=chi_y_b(BAI["Bài 17."]["solution"]).replace(
                   r"Vì $a\cdot c<0$", r"Vì $a\cdot c=2\cdot(-6)=-12<0$")),
    28: cu_bai("Bài 18.", "TH7", statement=r"[TH] Cho phương trình $x^2-8x-5=0$. " + BIET + r"Với $x_1>x_2$, không giải "
                                           r"phương trình, tính giá trị biểu thức $T=\dfrac{|x_1|-|x_2|}{x_1^2+x_2^2}$. "
                                           r"[[nguon:thi thử vào 10, Cụm trường THCS công lập, 2026--2027]]",
               solution=chi_y_b(BAI["Bài 18."]["solution"])),
    29: cu_bai("Bài 19.", "TH8", statement=r"[TH] Cho phương trình $x^2-2mx+m-1=0$ ($m$ là tham số). Tìm $m$ để phương "
                                           r"trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2x_2+mx_2-x_2=4$. "
                                           r"[[nguon:đề luyện thi vào 10 số 8, Mathtech, 2025--2026]]",
               solution=sol19),
}
VD = {30: cu_bai("Bài 20.", "VD1"), 31: cu_bai("Bài 21.", "VD2")}

# ───────────────────────── BTVN ─────────────────────────
BT_NB = {
    32: [cu_bai("Bài 22.", "NB22", statement=r"[NB] Phương trình $x^2-3x+m+1=0$ có hai nghiệm $x_1$, $x_2$ thì "
                                              r"$x_1x_2=m+1$. Hai nghiệm đều khác $0$ khi:" + nguon("Bài 22."))],
    33: [cu_bai("Bài 23.", "NB23")],
    # Dòng TM 34 (giải hệ): SGK 1.21, 1.22 trắc nghiệm; 1.23a, c và 1.24c tự luận.
    34: [P("NB", "NB24",
           r"[NB] Hệ phương trình " + he(r"1{,}5x-0{,}6y=0{,}3", "-2x+y=-2") + rf" [[nguon:{SGK9_1}, Bài tập 1{{.}}21]]",
           r"Từ phương trình thứ hai, ta có $y=2x-2$."
           + H + r"Thế vào phương trình thứ nhất, ta được $1{,}5x-0{,}6(2x-2)=0{,}3$, hay $0{,}3x=-0{,}9$, nên $x=-3$."
           + H + r"Khi đó $y=2\cdot(-3)-2=-8$." + H + "Vậy chọn C.",
           options=[r"có nghiệm là $(0;-0{,}5)$.", r"có nghiệm là $(1;0)$.", r"có nghiệm là $(-3;-8)$.", "vô nghiệm."],
           answer="C"),
         P("NB", "NB24",
           r"[NB] Hệ phương trình " + he(r"0{,}6x+0{,}3y=1{,}8", "2x+y=-6") + rf" [[nguon:{SGK9_1}, Bài tập 1{{.}}22]]",
           r"Nhân hai vế của phương trình thứ nhất với $\dfrac{10}{3}$, ta được $2x+y=6$."
           + H + r"Hai phương trình $2x+y=6$ và $2x+y=-6$ không thể cùng đúng." + H + "Vậy chọn B.",
           options=["có một nghiệm.", "vô nghiệm.", "có vô số nghiệm.", "có hai nghiệm."], answer="B"),
         P("NB", "NB24",
           rf"Giải các hệ phương trình: [[nguon:{SGK9_1}, Bài tập 1{{.}}23a, c; 1{{.}}24c]]"
           r"[[br]]a) [NB] " + he("2x+5y=10", r"\dfrac25x+y=1") + ";" + QQ
           + r"b) [NB] " + he(r"\dfrac32x-y=\dfrac12", "6x-4y=2") + ";"
           + r"[[br]]c) [NB] " + he("2(x-2)+3(1+y)=-2", "3(x-2)-2(1+y)=-3") + ".",
           r"a) Nhân hai vế của phương trình thứ hai với $5$, ta được $2x+5y=5$."
           + H + r"Hai phương trình $2x+5y=10$ và $2x+5y=5$ không thể cùng đúng."
           + H + "Vậy hệ phương trình vô nghiệm."
           + r"[[br]]b) Nhân hai vế của phương trình thứ nhất với $4$, ta được $6x-4y=2$, trùng với phương trình thứ hai."
           + H + r"Vậy hệ phương trình có vô số nghiệm $(x;y)$ với $y=\dfrac32x-\dfrac12$."
           + r"[[br]]c) Đặt $u=x-2$, $v=1+y$, ta được " + he("2u+3v=-2", "3u-2v=-3") + "."
           + H + r"Nhân hai vế phương trình thứ nhất với $2$, phương trình thứ hai với $3$ rồi cộng từng vế, ta được "
           r"$13u=-13$, nên $u=-1$, khi đó $3v=-2+2=0$, nên $v=0$."
           + H + r"Suy ra $x-2=-1$ và $1+y=0$, tức là $x=1$ và $y=-1$."
           + H + r"Vậy hệ phương trình có nghiệm $(x;y)=(1;-1)$.",
           answer=r"a) vô nghiệm · b) vô số nghiệm · c) $(1;-1)$")],
    # Dòng TM 35 (biểu thức theo tổng, tích): SGK 6.43, S1 7c, SGK 6.48, tl-viete-04, tl-viete-10.
    35: [P("NB", "NB25",
           r"[NB] Gọi $x_1$, $x_2$ là hai nghiệm của phương trình $x^2-5x+6=0$. Khi đó, giá trị của biểu thức "
           rf"$A=x_1^2+x_2^2$ là: [[nguon:{SGK9_2}, Bài tập 6{{.}}43]]",
           r"Ta có $\Delta=(-5)^2-4\cdot 1\cdot 6=1>0$ nên phương trình có hai nghiệm phân biệt."
           + H + r"Theo định lí Viète, ta có $x_1+x_2=5$ và $x_1x_2=6$."
           + H + r"Ta có $A=(x_1+x_2)^2-2x_1x_2=25-12=13$." + H + "Vậy chọn A.",
           options=["$13$.", "$19$.", "$25$.", "$5$."], answer="A"),
         P("NB", "NB25",
           r"[NB] Cho phương trình $x^2-4x-3=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
           rf"hãy tính giá trị của biểu thức $P=\dfrac{{x_1}}{{x_2-1}}+\dfrac{{x_2}}{{x_1-1}}$. [[nguon:{S1}, Bài 7c]]",
           r"Vì $a\cdot c=1\cdot(-3)=-3<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
           + H + r"Theo định lí Viète, ta có $x_1+x_2=4$ và $x_1x_2=-3$."
           + H + r"Ta có $(x_1-1)(x_2-1)=x_1x_2-(x_1+x_2)+1=-3-4+1=-6\ne 0$."
           + H + r"Khi đó $P=\dfrac{x_1(x_1-1)+x_2(x_2-1)}{(x_1-1)(x_2-1)}=\dfrac{x_1^2+x_2^2-(x_1+x_2)}{-6}$."
           + H + r"Mà $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=16+6=22$ nên $P=\dfrac{22-4}{-6}=-3$."
           + H + r"Vậy $P=-3$.", answer="$-3$"),
         P("NB", "NB25",
           r"Cho phương trình $x^2-11x+30=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
           rf"hãy tính: [[nguon:{SGK9_2}, Bài tập 6{{.}}48]][[br]]a) [NB] $x_1^2+x_2^2$;" + QQ + r"b) [NB] $x_1^3+x_2^3$.",
           r"Ta có $\Delta=(-11)^2-4\cdot 1\cdot 30=1>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
           + H + r"Theo định lí Viète, ta có $x_1+x_2=11$ và $x_1x_2=30$."
           + r"[[br]]a) $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=121-60=61$."
           + r"[[br]]b) $x_1^3+x_2^3=(x_1+x_2)^3-3x_1x_2(x_1+x_2)=1331-990=341$.",
           answer="a) $61$ · b) $341$"),
         P("NB", "NB25",
           r"[NB] Cho phương trình $x^2-x-10=0$. Chứng tỏ phương trình có hai nghiệm phân biệt $x_1$; $x_2$ và tính "
           rf"$x_1^2+x_2^2$ và $\dfrac{{1}}{{x_1}}+\dfrac{{1}}{{x_2}}$. [[nguon:{VIETE}, Dạng 1]]",
           r"Vì $a\cdot c=1\cdot(-10)=-10<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
           + H + r"Theo định lí Viète, ta có $x_1+x_2=1$ và $x_1x_2=-10$."
           + H + r"Ta có $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=1+20=21$."
           + H + r"Ta có $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{x_1x_2}=\dfrac{1}{-10}=-\dfrac{1}{10}$.",
           answer=r"$21$; $-\dfrac1{10}$"),
         P("NB", "NB25",
           r"[NB] Cho phương trình $x^2+x-6=0$. Gọi $x_1$; $x_2$ là hai nghiệm của phương trình. Không giải phương trình, "
           rf"hãy tính giá trị của biểu thức sau: $A=\dfrac{{x_1}}{{x_2}}+\dfrac{{x_2}}{{x_1}}$. [[nguon:{VIETE}, Dạng 1]]",
           r"Vì $a\cdot c=1\cdot(-6)=-6<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
           + H + r"Theo định lí Viète, ta có $x_1+x_2=-1$ và $x_1x_2=-6$."
           + H + r"Ta có $A=\dfrac{x_1^2+x_2^2}{x_1x_2}=\dfrac{(x_1+x_2)^2-2x_1x_2}{x_1x_2}=\dfrac{1+12}{-6}=-\dfrac{13}{6}$."
           + H + r"Vậy $A=-\dfrac{13}{6}$.", answer=r"$-\dfrac{13}6$")],
    # Dòng TM 36 (nhẩm nghiệm, phương trình tích): SGK Bài 20 LT2; SGK8 2.24.
    36: [P("NB", "NB26",
           rf"Tính nhẩm nghiệm của các phương trình sau: [[nguon:{SGK9_2}, Bài 20, Luyện tập 2]]"
           r"[[br]]a) [NB] $3x^2-11x+8=0$;" + QQ + r"b) [NB] $4x^2+15x+11=0$;"
           r"[[br]]c) [NB] $x^2+2\sqrt2x+2=0$, biết phương trình có một nghiệm là $x=-\sqrt2$.",
           r"a) Ta có $a+b+c=3-11+8=0$ nên phương trình có hai nghiệm $x_1=1$ và $x_2=\dfrac{8}{3}$."
           + r"[[br]]b) Ta có $a-b+c=4-15+11=0$ nên phương trình có hai nghiệm $x_1=-1$ và $x_2=-\dfrac{11}{4}$."
           + r"[[br]]c) Gọi $x_1=-\sqrt2$ và $x_2$ là nghiệm còn lại. Theo định lí Viète, ta có $x_1x_2=2$."
           + H + r"Khi đó $x_2=\dfrac{2}{-\sqrt2}=-\sqrt2$." + H + r"Vậy phương trình có nghiệm kép $x_1=x_2=-\sqrt2$.",
           answer=r"a) $1$; $\dfrac83$ · b) $-1$; $-\dfrac{11}4$ · c) $-\sqrt2$"),
         P("NB", "NB26",
           rf"Tìm $x$, biết: [[nguon:{SGK8_1}, Bài tập 2{{.}}24]][[br]]a) [NB] $x^2-4x=0$;" + QQ + r"b) [NB] $2x^3-2x=0$.",
           r"a) Ta có $x^2-4x=x(x-4)=0$ nên $x=0$ hoặc $x=4$."
           + r"[[br]]b) Ta có $2x^3-2x=2x(x^2-1)=2x(x-1)(x+1)=0$ nên $x=0$ hoặc $x=1$ hoặc $x=-1$.",
           answer=r"a) $0$; $4$ · b) $0$; $1$; $-1$")],
    # Dòng TM 37 (đổi số vì trùng Bài 9): tl-viete-11.
    37: [P("NB", "NB27",
           r"Cho phương trình $3x^2-5x+1=0$. [[nguon:" + VIETE + r", Dạng 1]]"
           r"[[br]]a) [NB] Chứng minh phương trình luôn có $2$ nghiệm phân biệt $x_1$; $x_2$."
           r"[[br]]b) [NB] Tính giá trị của biểu thức $M=x_1^2+x_2^2-6x_1x_2$.",
           r"a) Ta có $\Delta=(-5)^2-4\cdot 3\cdot 1=13>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$."
           + r"[[br]]b) Theo định lí Viète, ta có $x_1+x_2=\dfrac53$ và $x_1x_2=\dfrac13$."
           + H + r"Ta có $M=(x_1+x_2)^2-8x_1x_2=\dfrac{25}{9}-\dfrac{8}{3}=\dfrac{1}{9}$." + H + r"Vậy $M=\dfrac19$.",
           answer=r"$\dfrac19$")],
    # Dòng TM 38 (phân tích thành nhân tử — dùng khi biến đổi biểu thức của hai nghiệm): SGK8 2.22c, d; 2.23.
    38: [P("NB", "NB28",
           rf"Phân tích các đa thức sau thành nhân tử: [[nguon:{SGK8_1}, Bài tập 2{{.}}22c, d; 2{{.}}23]]"
           r"[[br]]a) [NB] $x^3-4x$;" + QQ + r"b) [NB] $x^4-8x$;"
           r"[[br]]c) [NB] $x^2-9+xy+3y$;" + QQ + r"d) [NB] $x^2y+x^2+xy-1$.",
           r"a) $x^3-4x=x(x^2-4)=x(x-2)(x+2)$."
           + r"[[br]]b) $x^4-8x=x(x^3-8)=x(x-2)(x^2+2x+4)$."
           + r"[[br]]c) $x^2-9+xy+3y=(x-3)(x+3)+y(x+3)=(x+3)(x-3+y)$."
           + r"[[br]]d) $x^2y+x^2+xy-1=(x^2y+xy)+(x^2-1)=xy(x+1)+(x-1)(x+1)=(x+1)(xy+x-1)$.")],
}
BT_TH = {39: cu_bai("Bài 29.", "TH9"), 40: cu_bai("Bài 30.", "TH10"), 41: cu_bai("Bài 31.", "TH11"),
         42: cu_bai("Bài 33.", "TH12")}
BT_VD = {
    43: P("VD", "VD3",
          r"[VD] Cho phương trình $x^2-2(m-2)x+(m^2+2m-3)=0$ (ẩn $x$, tham số $m$). Tìm các giá trị của $m$ để phương "
          r"trình có hai nghiệm phân biệt $x_1$; $x_2$ thỏa mãn $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{5}$. "
          rf"[[nguon:{VIETE}, Dạng 1]]",
          r"Ta có $\Delta'=(m-2)^2-(m^2+2m-3)=-6m+7$."
          + H + r"Phương trình có hai nghiệm phân biệt khi $\Delta'>0$, tức là $-6m+7>0$, hay $m<\dfrac76$."
          + H + r"Theo định lí Viète, ta có $x_1+x_2=2(m-2)$ và $x_1x_2=m^2+2m-3$."
          + H + r"Để $\dfrac{1}{x_1}$, $\dfrac{1}{x_2}$ xác định thì $x_1x_2\ne 0$, tức là $m^2+2m-3\ne 0$, hay "
          r"$m\ne 1$ và $m\ne -3$."
          + H + r"Ta có $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{5}$ hay $\dfrac{x_1+x_2}{x_1x_2}=\dfrac{x_1+x_2}{5}$, "
          r"tức là $(x_1+x_2)(5-x_1x_2)=0$."
          + H + r"Trường hợp 1: $x_1+x_2=0$, tức là $2(m-2)=0$, nên $m=2$ (không thỏa mãn $m<\dfrac76$)."
          + H + r"Trường hợp 2: $x_1x_2=5$, tức là $m^2+2m-3=5$, hay $m^2+2m-8=0$, nên $m=2$ hoặc $m=-4$."
          + H + r"Đối chiếu điều kiện $m<\dfrac76$, $m\ne 1$, $m\ne -3$, ta được $m=-4$."
          + H + r"Vậy $m=-4$."),
    44: cu_bai("Bài 35.", "VD4"),
    45: cu_bai("Bài 36.", "VD5"),
}
for v in BT_NB.values():
    for b in v:
        b["tier"] = "btvn"
for d in (BT_TH, BT_VD):
    for b in d.values():
        b["tier"] = "btvn"
for b in list(TH.values()) + list(VD.values()):
    b["tier"] = "onclass"
for b in list(TH.values()) + list(BT_TH.values()):
    b["level"] = 2
for b in list(VD.values()) + list(BT_VD.values()):
    b["level"] = 3

# Bài làm thêm (ngoài giờ): giữ cũ B37–B44 trừ B34 (trùng P5); B42 bỏ ý a.
THEM = [cu_bai(f"Bài {k}.", BAI[f"Bài {k}."]["dang_id"]) for k in (37, 38, 39, 40, 41, 42, 43, 44)]
b42 = THEM[5]
b42.update(dang_id="TH2", statement=r"[TH] Cho phương trình $x^2-3x-1=0$. " + BIET + r"Không giải phương trình, hãy tính "
                                     r"giá trị của biểu thức $A=x_1^3+10x_2-30$. [[nguon:thi thử vào 10, THCS Mỹ Đình 2, "
                                     r"2026--2027]]",
           solution=chi_y_b(b42["solution"]))

# ───────────────────────── RÀ LẠI NB (Thầy 04/12) ─────────────────────────
# Thầy: "Bài 18, 19 để làm gì? Bài 16 tính xong phải nhận xét nghiệm. Bài 20, 21 không đúng NB. Check hết lại."
# Trên lớp bỏ: dòng 2 (tìm điều kiện Δ > 0 là TH), dòng 1 và 4 (giải hệ lặp Bài giải hệ SGK 1.7, 1.6; dòng 1 xuống
# BTVN), dòng 7 (|a| lặp câu |x_2|), dòng 14, 19, 20 (tính biểu thức đối xứng = TH, nội dung phiếu 2),
# dòng 17, 21 (phân tích nhân tử lớp 8, không bài nào dùng). Dòng 11 giữ ý a, c (ý b lặp Bài Đ/S, ý d lặp câu thay
# 4 = x_1 + x_2). Dòng 13: HĐ4 (tính a - b + c mà không kết luận nghiệm) thay bằng SGK Luyện tập 2a, b (nhẩm nghiệm,
# dùng ở bài x_1 = 3x_2). Thiếu giờ ⇒ kéo 3 bài TH BTVN (dòng 39--41) lên lớp.
NB[11] = P("NB", "NB11",
           r"Mỗi phương trình sau có hai nghiệm phân biệt $x_1$, $x_2$. Dùng định lí Viète:"
           r"[[br]]a) [NB] Phương trình $x^2-6x+8=0$. Viết các số $6$ và $8$ theo $x_1$, $x_2$."
           r"[[br]]b) [NB] Phương trình $x^2-2x+m+2=0$ ($m$ là tham số). Viết $2$ và $m+2$ theo $x_1$, $x_2$.",
           r"a) Theo định lí Viète, ta có $x_1+x_2=6$ và $x_1x_2=8$." + H + r"Vậy $6=x_1+x_2$ và $8=x_1x_2$."
           + r"[[br]]b) Theo định lí Viète, ta có $x_1+x_2=2$ và $x_1x_2=m+2$." + H + r"Vậy $2=x_1+x_2$ và $m+2=x_1x_2$.",
           co=TU_SOAN + " Giữ câu cũ (tài liệu Viète Dạng 1), còn ý a, c cũ.")
NB[13] = P("NB", "NB13",
           rf"Tính nhẩm nghiệm của các phương trình sau: [[nguon:{SGK9_2}, Bài 20, Luyện tập 2]]"
           r"[[br]]a) [NB] $3x^2-11x+8=0$;" + QQ + r"b) [NB] $4x^2+15x+11=0$.",
           r"a) Ta có $a+b+c=3-11+8=0$." + H + r"Vậy phương trình có hai nghiệm $x_1=1$ và $x_2=\dfrac{8}{3}$."
           + r"[[br]]b) Ta có $a-b+c=4-15+11=0$." + H + r"Vậy phương trình có hai nghiệm $x_1=-1$ và $x_2=-\dfrac{11}{4}$.",
           answer=r"a) $1$; $\dfrac83$ · b) $-1$; $-\dfrac{11}4$")
LEN = [BT_TH.pop(k) for k in (39, 40, 41)]
for b in LEN:
    b["tier"] = "onclass"


def len_th(b, de=None):
    b = copy.deepcopy(b)
    b.update(level=2, dang_id="TH12", tier="btvn")
    b["statement"] = (de or b["statement"]).replace("[NB]", "[TH]")
    b.pop("teacher_note", None)
    if not b.get("options"):
        b.pop("answer", None)  # bài TH: cổng trình bày soi cả `answer`, lời giải đã có "Vậy"
    return b


b_he = copy.deepcopy(NB[1]); b_he.update(tier="btvn", dang_id="NB24")
b_lt2c = P("NB", "NB26",
           r"[NB] Tính nhẩm nghiệm của phương trình $x^2+2\sqrt2x+2=0$, biết phương trình có một nghiệm là $x=-\sqrt2$. "
           rf"[[nguon:{SGK9_2}, Bài 20, Luyện tập 2c]]",
           r"Gọi $x_1=-\sqrt2$ và $x_2$ là nghiệm còn lại. Theo định lí Viète, ta có $x_1x_2=2$."
           + H + r"Khi đó $x_2=\dfrac{2}{-\sqrt2}=-\sqrt2$." + H + r"Vậy phương trình có nghiệm kép $x_1=x_2=-\sqrt2$.",
           answer=r"$-\sqrt2$")
b_lt2c["tier"] = "btvn"
b_v11 = len_th(BT_NB[37][0], r"[TH] Cho phương trình $3x^2-5x+1=0$. Biết phương trình có hai nghiệm phân biệt $x_1$; $x_2$. "
               r"Tính giá trị của biểu thức $M=x_1^2+x_2^2-6x_1x_2$. [[nguon:" + VIETE + r", Dạng 1]]")
b_v11["solution"] = (r"Theo định lí Viète, ta có $x_1+x_2=\dfrac53$ và $x_1x_2=\dfrac13$."
                     + H + r"Ta có $M=(x_1+x_2)^2-8x_1x_2=\dfrac{25}{9}-\dfrac{8}{3}=\dfrac{1}{9}$." + H + r"Vậy $M=\dfrac19$.")
bt_nb = [*BT_NB[32], BT_NB[34][0], *BT_NB[33], b_he, b_lt2c]
bt_th = [len_th(BT_NB[35][0]), len_th(BT_NB[35][1]), len_th(BT_NB[35][2]), len_th(BT_NB[35][3]), len_th(BT_NB[35][4]),
         b_v11, BT_TH[42]]
bt_th[2]["solution"] += H + r"Vậy $x_1^2+x_2^2=61$ và $x_1^3+x_2^3=341$."
bt_th[3]["solution"] += H + r"Vậy $x_1^2+x_2^2=21$ và $\dfrac{1}{x_1}+\dfrac{1}{x_2}=-\dfrac{1}{10}$."

# ───────────────────────── GHÉP PHIẾU ─────────────────────────
st = {s["kind"]: copy.deepcopy(s) for s in cu["stages"]}
# Trong mỗi mạch: trắc nghiệm, Đúng/Sai trước, tự trình bày sau (dan_dat_gate). dang_id vẫn trỏ đúng dòng TM.
mach1 = [NB[i] for i in (5, 3, "5b", 15, 18)]
mach2 = [NB[i] for i in (6, 8, 9, 10, 11, 12, 13)]
th_lop = [*LEN, TH[22], TH[23], TH[24], TH[25], TH[26], TH[27], TH[28], TH[29]]
lop = mach1 + mach2 + th_lop + [VD[30], VD[31]]
nha = bt_nb + bt_th + list(BT_VD.values())
for so, b in enumerate(lop + nha + THEM, 1):
    b["label"] = f"Bài {so}."


def so(b):
    return int(b["label"][4:-1])


def doan(ds):
    return f"Bài {so(ds[0])}--{so(ds[-1])}" if len(ds) > 1 else f"Bài {so(ds[0])}"


nb_lop = mach1 + mach2
dich = {"type": "para", "text": rf"\textbf{{Đích của buổi học:}} Bài {so(VD[31])} — tính giá trị một biểu thức không đối "
                                rf"xứng của hai nghiệm mà không giải phương trình.[[br]]{doan(nb_lop)} ôn giải hệ phương "
                                rf"trình, định lí Viète, nhẩm nghiệm, giá trị tuyệt đối và thay ngược; {doan(th_lop)} biết "
                                rf"một nghiệm, hệ thức bậc nhất, tỉ lệ, thay ngược tổng và tích; {doan([VD[30], VD[31]])} "
                                r"vận dụng."}
luyen1 = [dich, heading("Nhận biết — giải hệ phương trình, định lí Viète"), *mach1,
          heading("Nhận biết — giá trị tuyệt đối, thay ngược, nhẩm nghiệm"), *mach2]
luyen2 = [heading("Thông hiểu"), *LEN, VIDU["Ví dụ 1"], TH[22], TH[23], VIDU["Ví dụ 2"], TH[24], TH[25],
          VIDU["Ví dụ 3"], TH[26], TH[27], VIDU["Ví dụ 4"], TH[28], VIDU["Ví dụ 5"], TH[29],
          heading("Vận dụng"), VD[30], VD[31]]
st["practice1"].update(title="Luyện tập 1 — Nhận biết", blocks=luyen1, teacher_note=(
    f"Khoảng 27 phút — {doan(nb_lop)} là câu nhận biết: HS trả lời miệng hoặc viết nhanh đáp số, chữa nhanh. "
    f"{doan(mach1)} ôn giải hệ phương trình (chương I), Viète, giải phương trình bậc hai, dùng ở "
    f"{doan([TH[22], TH[25]])}; {doan(mach2)} ôn giá trị tuyệt đối, thay ngược tổng, tích, nhẩm nghiệm, dùng ở "
    f"{doan([TH[24], VD[31]])}."))
st["practice2"].update(title="Luyện tập 2 — Thông hiểu và vận dụng", blocks=luyen2, teacher_note=(
    f"Khoảng 90 phút — {doan(LEN)} ôn phiếu 2 (biết một nghiệm, biểu thức đối xứng), HS tự làm. "
    f"GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
    f"Ví dụ 1 cho {doan([TH[22], TH[23]])}; Ví dụ 2 cho {doan([TH[24], TH[25]])}; Ví dụ 3 cho {doan([TH[26], TH[27]])}; "
    f"Ví dụ 4 cho {doan([TH[28]])}; Ví dụ 5 cho {doan([TH[29], VD[31]])}. HS tự đặt điều kiện có nghiệm và tự đối chiếu. "
    f"Bài {so(VD[31])} (đề đích) làm cá nhân rồi gọi lên bảng."))
refl = st["reflection"]
mind = [b for b in refl["blocks"] if b.get("type") != "problem"]
i_them = next(i for i, b in enumerate(mind) if "mở rộng" in b.get("text", ""))
refl.update(blocks=mind[:i_them] + nha + mind[i_them:] + THEM,
            teacher_note=(f"Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà {doan(nha)} in thành phiếu riêng. "
                          f"{doan(THEM)} là bài làm thêm, không tính vào quỹ giờ. Buổi sau chữa các bài vận dụng trước."))

out = {k: v for k, v in cu.items() if k not in ("stages", "luat_16_11")}
out.update(luat_30_11=True, don_trang=True)
out["stages"] = [st[k] for k in ("review", "concept", "practice1", "practice2", "reflection")]

probs = [b for s in out["stages"] for b in s["blocks"] if b.get("type") == "problem"]
CO = []
for b in probs:
    co = b.pop("teacher_note", "")  # schema bài không có trường ghi chú: cờ chỉ in ra báo cáo
    if co:
        CO.append(f'{b["label"]} {co}')
    print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} L{b["level"]} {"⚠️" if co else "  "} {b["statement"][:85]}')
print("\n".join(["", "CỜ:"] + CO))
assert [int(b["label"][4:-1]) for b in probs] == list(range(1, len(probs) + 1)), "đánh số lệch"
assert not any(len(set(re.findall(r"\[(NB|TH|VD)\]", b["statement"]))) > 1 for b in probs), "bài lẫn mức"
if "--ghi" in sys.argv:
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT)
