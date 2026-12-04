#!/usr/bin/env python3
"""Sửa Phiếu 3 ch.VI 9C sau soát 25/11/2026 (Thầy chốt cùng ngày).

- NB không lấy số liệu của bài sau (đặc biệt Bài 19, 20 và bài BTVN): câu cùng dạng, số liệu lấy từ câu CHƯA DÙNG của ngân hàng.
- NB chỉ một bước; Bài 18 trả về luyện đề 8 (đúng tab chọn câu; luyện đề 19 trùng phương trình bài đích).
- Lời giải bỏ dẫn "câu a)" không có trong đề, bỏ dòng cụt.
Đề do Claude chốt (bảng DE), Gemini viết lời giải; kiem() tính lại đáp số bằng SymPy.

    .venv/bin/python scripts/gemini/sua_2511_p3_ch6_9c.py viec          # ghi 2 việc
    python3 scripts/gemini/tho.py --mot sua2511-p3-ch6-9c-nb            # và -lg
    .venv/bin/python scripts/gemini/sua_2511_p3_ch6_9c.py lap [--ghi]
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_dung_p3_ch6_9c import CHUNG, MODEL, SEED  # noqa: E402

TL = "tài liệu Mathtech \\textquotedblleft Định lí Viète và ứng dụng\\textquotedblright, "
D1, D2, D4 = TL + "Dạng 1, ", TL + "Dạng 2, ", TL + "Dạng 4, "


def ng(s):
    return f" [[nguon:số liệu lấy từ {s}]]"


# nhãn -> (trường đổi, ghi chú đáp số cho thợ)
DE = {
    "Bài 1.": (dict(
        statement=r"[NB] Phương trình $x^2+2x+m=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1-2x_2=1$. Hệ phương trình tìm $x_1$, $x_2$ từ định lí Viète và hệ thức đề bài là" + ng(D2 + "Bài 3"),
        options=[r"$\begin{cases}x_1+x_2=2\\x_1-2x_2=1\end{cases}$", r"$\begin{cases}x_1+x_2=-2\\x_1-2x_2=1\end{cases}$",
                 r"$\begin{cases}x_1x_2=-2\\x_1-2x_2=1\end{cases}$", r"$\begin{cases}x_1+x_2=m\\x_1-2x_2=1\end{cases}$"],
        answer="B"), "Chọn B. $x_1+x_2=-2$."),
    "Bài 2.": (dict(
        statement=r"[NB] Phương trình $x^2+2x+m=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1-2x_2=1$. Sau khi giải hệ tìm được $x_1$ và $x_2$, để tìm $m$ ta thay $x_1$, $x_2$ vào hệ thức nào sau đây?" + ng(D2 + "Bài 3"),
        options=["$x_1+x_2=-2$", "$x_1x_2=m$", "$x_1-2x_2=1$", "$x_1x_2=-m$"], answer="B"),
        "Chọn B. Vì hệ thức theo định lí Viète có chứa $m$ là $x_1x_2=m$. KHÔNG giải hệ, KHÔNG tìm m."),
    "Bài 9.": (dict(
        statement=r"[NB] Biết $x_1$ là nghiệm của $x^2-4x-7=0$ nên $x_1^2=4x_1+7$. Khi đó $x_1\cdot x_1^2$ bằng" + ng(D1 + "Bài 6"),
        options=["$4x_1^2+7$", "$4x_1+7x_1$", "$4x_1^2+7x_1$", "$11x_1^2$"], answer="C"),
        "Chọn C. $x_1^3=x_1(4x_1+7)=4x_1^2+7x_1$."),
    "Bài 10.": (dict(
        statement=r"[NB] Phương trình $x^2-3x-40=0$ có $a\cdot c<0$ và hai nghiệm $x_1>x_2$. Khi đó" + ng(D1 + "Bài 1")),
        "Chọn C. Hai nghiệm trái dấu, mà $x_1>x_2$ nên $x_1>0>x_2$."),
    "Bài 11.": (dict(
        statement=r"[NB] Khẳng định sau về phương trình $2x^2-4x-3=0$ đúng hay sai? Vì sao?" + ng(D1 + "Bài 7"),
        dung_sai=[r"Theo định lí Viète, tổng hai nghiệm của phương trình là $x_1+x_2=-2$."], answer="Sai"),
        "Sai. $a=2$, $b=-4$ nên $x_1+x_2=-\\dfrac{-4}{2}=2$."),
    "Bài 12.": (dict(
        statement=r"Dùng tính chất nghiệm của phương trình bậc hai:" + ng(TL + "Dạng 1") + r"[[br]]a) [NB] $x_1$ là nghiệm của $x^2-6x+8=0$. Viết $x_1^2$ theo $x_1$.[[br]]b) [NB] $x_2$ là nghiệm của $2x^2-4x-3=0$. Viết $2x_2^2$ theo $x_2$.[[br]]c) [NB] $x_1$ là nghiệm của $x^2-2x+m+2=0$. Viết $x_1^2$ theo $x_1$ và $m$.[[br]]d) [NB] $x_2$ là nghiệm của $x^2-3x-40=0$. Viết $3x_2+40$ theo $x_2^2$."),
        "a) $6x_1-8$. b) $4x_2+3$. c) $2x_1-m-2$. d) $x_2^2$."),
    "Bài 13.": (dict(
        statement=r"Biến đổi các biểu thức sau:" + ng(TL + "Dạng 1") + r"[[br]]a) [NB] Viết $4x_1+7+4x_2$ theo $x_1+x_2$.[[br]]b) [NB] Với $x_1+x_2=6$ và $x_1x_2=8$, tính $6(x_1+x_2)-8-2x_1x_2$.[[br]]c) [NB] Quy đồng mẫu thức: $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ (với $x_1x_2\ne0$)."),
        "a) $4(x_1+x_2)+7$. b) $6\\cdot6-8-2\\cdot8=12$. c) $\\dfrac{x_1^2+x_2^2}{x_1x_2}$ (dừng ở đây)."),
    "Bài 14.": (dict(
        statement=r"Thực hiện từng bước chuẩn bị cho bài tìm $m$:" + ng(TL + "Dạng 1 và Dạng 2; HK2 THCS Hát Môn, 2025--2026") + r"[[br]]a) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$ với $x_1$, $x_2$ là hai nghiệm của $x^2+(m+1)x+m-1=0$.[[br]]b) [NB] $x_1$ là nghiệm của $x^2+(m+1)x+m-1=0$. Viết $x_1^2$ theo $x_1$ và $m$.[[br]]c) [NB] Đặt nhân tử chung: $x_1^2x_2+x_1x_2$.[[br]]d) [NB] Vì sao phương trình $x^2-2mx-6=0$ luôn có hai nghiệm trái dấu với mọi $m$?[[br]]e) [NB] Để $\dfrac{1}{x_1}+\dfrac{1}{x_2}$ có nghĩa, tích $x_1x_2$ cần thỏa mãn điều kiện gì?"),
        "a) $x_1+x_2=-(m+1)$ và $x_1x_2=m-1$. b) $x_1^2=-(m+1)x_1-m+1$. c) $x_1x_2(x_1+1)$. d) $a\\cdot c=-6<0$ với mọi $m$. e) $x_1x_2\\ne0$."),
    "Bài 15.": (dict(
        statement=r"Cho phương trình $4x^2-2x-1=0$ có hai nghiệm là $x_1$, $x_2$. Không giải phương trình, hãy tính giá trị của biểu thức $A=(x_1-x_2)^2-x_1\left(x_1-\dfrac12\right)$. [[nguon:HK2 THCS Phúc Đồng, 2025--2026]][[br]]a) [NB] Khai triển $(x_1-x_2)^2$.[[br]]b) [NB] Từ $4x_2^2-2x_2-1=0$, viết $x_2^2$ theo $x_2$.[[br]]c) [TH] Tính giá trị của $A$."),
        "a) chỉ khai triển. b) $x_2^2=\\dfrac12x_2+\\dfrac14$. c) điều kiện có nghiệm $a\\cdot c=-4<0$, Viète $x_1+x_2=\\dfrac12$, $x_1x_2=-\\dfrac14$; theo câu a) rút gọn $A=x_2^2-2x_1x_2+\\dfrac12x_1$; theo câu b) thay $x_2^2$; $A=1$."),
    "Bài 16.": (dict(
        statement=r"Cho phương trình $x^2-3x-1=0$ có hai nghiệm phân biệt $x_1$, $x_2$. Không giải phương trình, hãy tính giá trị của biểu thức $A=x_1^3+10x_2-30$. [[nguon:thi thử vào 10, THCS Mỹ Đình 2, 2026--2027]][[br]]a) [NB] Viết $x_1^2$ theo $x_1$.[[br]]b) [TH] Tính giá trị của biểu thức $A$."),
        "a) $x_1^2=3x_1+1$. b) Viète $x_1+x_2=3$; theo câu a), $x_1^3=x_1(3x_1+1)=3x_1^2+x_1$, thay tiếp $3(3x_1+1)+x_1=10x_1+3$; $A=10(x_1+x_2)-27=3$."),
    "Bài 18.": (dict(
        statement=r"Cho phương trình $x^2-2mx+m-1=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2x_2+mx_2-x_2=4$. [[nguon:đề luyện thi vào 10 số 8, Mathtech, 2025--2026]][[br]]a) [NB] Viết $x_1x_2$ theo $m$.[[br]]b) [NB] Vì $x_1$ là nghiệm của phương trình, viết $x_1^2$ theo $x_1$ và $m$.[[br]]c) [TH] Tìm $m$."),
        "a) $x_1x_2=m-1$. b) $x_1^2=2mx_1-m+1$. c) $\\Delta=4m^2-4m+4=(2m-1)^2+3>0$ với mọi $m$; theo câu b) vế trái $=(2mx_1-m+1)x_2+mx_2-x_2=2mx_1x_2$; theo câu a) $2m(m-1)=4$, $m^2-m-2=0$, $a-b+c=1-(-1)-2=0$ nên $m=-1$ hoặc $m=2$."),
    "Bài 21.": (dict(
        statement=r"[NB] Phương trình $x^2-3x+m+1=0$ có hai nghiệm $x_1$, $x_2$ thì $x_1x_2=m+1$. Hai nghiệm đều khác $0$ khi" + ng("GK2 THCS Mỹ Đình 2, 2025--2026"),
        options=["$m\\ne1$", "$m\\ne-1$", "$m\\ne0$", "$m\\ne3$"], answer="B"), "Chọn B. $x_1x_2\\ne0$ nên $m+1\\ne0$, hay $m\\ne-1$."),
    "Bài 22.": (dict(
        statement=r"[NB] Khẳng định sau đúng hay sai? Vì sao?" + ng(D1 + "Bài 14"),
        dung_sai=[r"Phương trình $x^2-(m+3)x+\dfrac14m^2+1=0$ có hai nghiệm thì tổng hai nghiệm là $x_1+x_2=-(m+3)$."], answer="Sai"),
        "Sai. $a=1$, $b=-(m+3)$ nên $x_1+x_2=m+3$."),
    "Bài 23.": (dict(
        statement=r"Cho phương trình $x^2-6x+c=0$ có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1=2x_2$." + ng(D4 + "Bài 5") + r"[[br]]a) [NB] Tính $\Delta$ theo $c$.[[br]]b) [NB] Viết $x_1+x_2$ và $x_1x_2$ (theo $c$ nếu cần).[[br]]c) [NB] Thay $x_1=2x_2$ vào $x_1+x_2=6$ để tìm $x_2$."),
        "a) $\\Delta=36-4c$. b) $x_1+x_2=6$ và $x_1x_2=c$. c) $3x_2=6$ nên $x_2=2$."),
    "Bài 24.": (dict(
        statement=r"Thực hiện từng bước biến đổi sau:" + ng(TL + "Dạng 1; HK2 THCS Ngọc Lâm, mã đề T902, 2024--2025") + r"[[br]]a) [NB] Phương trình $x^2-(m+1)x-2024=0$ có tích hai nghiệm bằng bao nhiêu?[[br]]b) [NB] Với $x_1x_2=-2024$, viết $x_1^2x_2$ theo $x_1$.[[br]]c) [NB] Với $x_1x_2\ne0$, viết $\dfrac{1}{x_1}+\dfrac{1}{x_2}$ theo $x_1+x_2$ và $x_1x_2$.[[br]]d) [NB] Viết $x_1^2+x_2^2-x_1x_2$ theo $x_1+x_2$ và $x_1x_2$.[[br]]e) [NB] Phương trình $x^2-2mx+m^2-m-1=0$ có hai nghiệm $x_1$, $x_2$. Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]f) [NB] Tính $\Delta$ của phương trình $x^2+kx+3-5k=0$ theo $k$.[[br]]g) [NB] Vì sao phương trình $x^2-mx-8=0$ luôn có hai nghiệm phân biệt với mọi $m$?"),
        "a) $-2024$. b) $x_1^2x_2=x_1\\cdot x_1x_2=-2024x_1$. c) $\\dfrac{x_1+x_2}{x_1x_2}$. d) $(x_1+x_2)^2-3x_1x_2$. e) $2m$ và $m^2-m-1$. f) $\\Delta=k^2-4(3-5k)=k^2+20k-12$. g) $a\\cdot c=-8<0$."),
    "Bài 25.": (dict(
        statement=r"Tính nhanh tổng, tích và giá trị biểu thức đối xứng:" + ng(TL + "Dạng 1; GK2 THCS Mỹ Đình 2, 2025--2026; HK2 THCS Ngọc Lâm, mã đề T902, 2024--2025") + r"[[br]]a) [NB] Viết $x_1+x_2$ và $x_1x_2$ của $x^2-3x+m+1=0$ theo $m$.[[br]]b) [NB] Viết $x_1+x_2$ và $x_1x_2$ của $x^2-2x+m+2=0$ theo $m$.[[br]]c) [NB] Viết $x_1+x_2$ và $x_1x_2$ của $x^2-2(m-2)x+m^2+2m-3=0$ theo $m$.[[br]]d) [NB] Với $x_1+x_2=-6$ và $x_1x_2=-27$, tính $x_1^2+x_2^2$.[[br]]e) [NB] Với $x_1+x_2=4$ và $x_1x_2=-7$, tính $x_1^2+x_2^2$.[[br]]f) [NB] Với $x_1+x_2=2$ và $x_1x_2=-\dfrac32$, tính $(x_1-x_2)^2$."),
        "a) $3$ và $m+1$. b) $2$ và $m+2$. c) $2(m-2)$ và $m^2+2m-3$. d) $90$. e) $30$. f) $10$."),
    "Bài 26.": (dict(
        statement=r"Cho phương trình $x^2-3x-40=0$ có hai nghiệm $x_1$, $x_2$." + ng(D1 + "Bài 1") + r"[[br]]a) [NB] Tính $x_1+x_2$ và $x_1x_2$.[[br]]b) [NB] Tính $x_1^2+x_2^2$."),
        "a) $3$ và $-40$. b) $9+80=89$."),
    "Bài 27.": (dict(
        statement=r"Tìm nhanh nghiệm còn lại hoặc tổng, tích hai nghiệm:" + ng(D4 + "Bài 2, 3, 4") + r"[[br]]a) [NB] $x^2-5x+k=0$ có $x_1=\dfrac{5-\sqrt{13}}{2}$. Tổng hai nghiệm bằng bao nhiêu?[[br]]b) [NB] Từ câu a), tìm nghiệm còn lại $x_2$.[[br]]c) [NB] $2x^2-4x+m=0$ có $x_1=\dfrac{2+\sqrt{10}}{2}$. Tổng hai nghiệm bằng bao nhiêu?[[br]]d) [NB] Từ câu c), tìm nghiệm còn lại $x_2$.[[br]]e) [NB] $-x^2-bx+1=0$ có $x_1=\dfrac{1-\sqrt3}{2}$. Tích hai nghiệm bằng bao nhiêu?[[br]]f) [NB] Từ câu e), tính $x_2=\dfrac{-1}{x_1}$."),
        "a) $5$. b) $\\dfrac{5+\\sqrt{13}}{2}$. c) $2$. d) $\\dfrac{2-\\sqrt{10}}{2}$. e) $-1$. f) $x_2=\\dfrac{-2}{1-\\sqrt3}=1+\\sqrt3$."),
}
# bài giữ đề, chỉ viết lại lời giải (đề nguyên không có ý a, b, c)
LG = {
    "Bài 28.": "Tích hai nghiệm $-1$; $x_2=\\dfrac{1+\\sqrt5}{2}$; tổng $1$; kết quả $4$.",
    "Bài 29.": "$x_2=\\dfrac{3+\\sqrt{13}}{2}$; kết quả $13$.",
    "Bài 30.": "$x_2=\\dfrac{3-\\sqrt{21}}{2}$; kết quả $21$. Tách mỗi bước một dòng.",
    "Bài 31.": "Tổng $2$, tích $-2$; $\\dfrac{x_1}{x_2}+\\dfrac{x_2}{x_1}=-4$; $m=20$.",
    "Bài 32.": "$x_1^2+x_2^2=k^2-2(1-5k)=73$, $k^2+10k-75=0$; loại $k=-15$; $k=5$ thử $\\Delta=121>0$; $B=-485$.",
    "Bài 33.": "Tích $-3$ nên $x_1x_2^2=-3x_2$; $-3(x_1+x_2)=\\dfrac92$, tổng $-\\dfrac32$; $K=\\dfrac12$. Mở đầu nói rõ $a\\cdot c$: hệ số $2\\cdot(-6)=-12<0$ nên PT có hai nghiệm phân biệt (không dùng chữ a vì đề có tham số $a$).",
    "Bài 34.": "$\\Delta=40-4m>0$, $m<10$; $x_1x_2=m-1\\ne0$, $m\\ne1$; $m=\\dfrac{6}{m-1}$, $m^2-m-6=0$; $m=3$ hoặc $m=-2$ (thỏa mãn).",
    "Bài 35.": "$\\Delta=4m^2+1>0$; tổng $2m-1$, tích $-m$, $m\\ne0$; $\\dfrac{2m-1}{-m}=-m$, $2m-1=m^2$, $m=1$; $A=-3$.",
}
LT = [  # lí thuyết thuần SGK
    ("1. Nghiệm của phương trình bậc hai (hạ bậc)", "1. Nghiệm của phương trình bậc hai",
     r"Nếu $x_1$ là nghiệm của $ax^2+bx+c=0$ ($a\ne0$) thì $ax_1^2+bx_1+c=0$, tức là $ax_1^2=-bx_1-c$."),
    ("2. Định lí Viète", None,
     r"Nếu $x_1$, $x_2$ là hai nghiệm của $ax^2+bx+c=0$ ($a\ne0$) thì $x_1+x_2=-\dfrac{b}{a}$ và $x_1x_2=\dfrac{c}{a}$.[[br]]Định lí chỉ áp dụng khi phương trình có nghiệm ($\Delta\ge0$). [[nguon:SGK Toán 9 tập hai, tr.21]]"),
    ("3. Dấu của hai nghiệm", "3. Hai nghiệm trái dấu",
     r"Nếu $a\cdot c<0$ thì phương trình có hai nghiệm phân biệt trái dấu ($x_1x_2=\dfrac{c}{a}<0$)."),
]
NB = [k for k in DE if k not in ("Bài 15.", "Bài 16.", "Bài 18.")]
VIEC = {"sua2511-p3-ch6-9c-nb": NB, "sua2511-p3-ch6-9c-lg": ["Bài 15.", "Bài 16.", "Bài 18."] + list(LG)}


def kiem():
    x, m, k = sp.symbols("x m k")
    S = lambda p: sum(sp.roots(p, x, multiple=True))  # noqa: E731
    P = lambda p: sp.prod(sp.roots(p, x, multiple=True))  # noqa: E731
    z = lambda e: sp.simplify(sp.expand(e)) == 0  # noqa: E731
    assert z(S(x**2 + 2*x + m) + 2) and z(S(2*x**2 - 4*x - 3) - 2) and z(P(2*x**2 - 4*x - 3) + sp.Rational(3, 2))
    assert z(S(x**2 + (m+1)*x + m - 1) + m + 1) and z(P(x**2 + (m+1)*x + m - 1) - (m - 1))
    p = x**2 - 2*m*x + m - 1
    for a, b in (sp.roots(p, x, multiple=True), sp.roots(p, x, multiple=True)[::-1]):
        assert z(a**2*b + m*b - b - 2*m*(m - 1))
    assert set(sp.solve(2*m*(m-1) - 4, m)) == {2, -1} and z(sp.discriminant(p, x) - ((2*m-1)**2 + 3))
    assert z(sp.discriminant(x**2 + k*x + 3 - 5*k, x) - (k**2 + 20*k - 12))
    assert 36 + 54 == 90 and 16 + 14 == 30 and 4 + 6 == 10 and 9 + 80 == 89 and 36 - 8 - 16 == 12
    for c, b, r, t in ((1, -5, (5-sp.sqrt(13))/2, (5+sp.sqrt(13))/2), (2, -4, (2+sp.sqrt(10))/2, (2-sp.sqrt(10))/2)):
        assert z(r + t + sp.Rational(b, c))
    assert z((1-sp.sqrt(3))/2*(1+sp.sqrt(3)) + 1)
    for a, b in (sp.roots(4*x**2-2*x-1, x, multiple=True), sp.roots(4*x**2-2*x-1, x, multiple=True)[::-1]):
        assert z((a-b)**2 - a*(a-sp.Rational(1, 2)) - 1)
    for a, b in (sp.roots(x**2-3*x-1, x, multiple=True), sp.roots(x**2-3*x-1, x, multiple=True)[::-1]):
        assert z(a**3 + 10*b - 33)


def bai(seed):
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def lap_de(b, nhan):
    for tr, v in DE.get(nhan, ({}, ""))[0].items():
        b[tr] = v


def viec():
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    for vid, nhan in VIEC.items():
        dong = []
        for n in nhan:
            lap_de(B[n], n)
            them = "".join(f"\n    {t}: {json.dumps(B[n][t], ensure_ascii=False)}" for t in ("options", "dung_sai", "answer") if B[n].get(t))
            dong.append(f"- {n}\n    ĐỀ: {B[n]['statement']}{them}\n    GHI CHÚ: {DE[n][1] if n in DE else LG[n]}")
        prompt = CHUNG + r'''
## Việc: viết LỜI GIẢI (sổ tay giáo viên) cho các bài dưới đây. Đề giáo viên đã chốt — chép NGUYÊN vào "statement" (giữ cả [[nguon:…]], [[br]], thẻ [NB]/[TH]).
- Câu [NB]: chỉ một bước, một dòng, trả lời đúng cái được hỏi, không làm thêm. Trắc nghiệm mở đầu "Chọn X." rồi một câu lí do. Đúng/Sai mở đầu "Sai." hoặc "Đúng." rồi lí do.
- Bài có ý a), b), c): mỗi ý bắt đầu "a) …", cách nhau [[br]]; dòng con mở đầu [[br]]\hspace*{1.4em} (đúng MỘT \hspace*{1.4em} mỗi dòng). Ý cuối [TH] được viết "Theo câu a)" khi câu a) có thật trong đề.
- Bài đề nguyên không chia ý: TUYỆT ĐỐI không viết "Theo câu a)", "câu b)"; dòng đầu không thụt, các dòng sau mở đầu [[br]]\hspace*{1.4em} (đúng một lần). Mỗi phép biến đổi một dòng. Trước khi dùng định lí Viète phải nêu phương trình có hai nghiệm (tính $a\cdot c<0$, hoặc $\Delta$, hoặc "Phương trình có hai nghiệm" nếu đề đã cho). Dòng cuối "Vậy …".
- Không dùng dấu ba chấm, không để câu cụt, không để nháp.
Đầu ra {"sua":[{"label","statement","solution"}…],"ghi_chu":"…"} — đủ mọi bài, đúng nhãn.

## Sơ đồ
''' + "\n".join(dong) + "\n"
        v = {"id": vid, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
             "timeout": "900s", "meta": {"loai": "sua2511-p3-ch6-9c", "seed": SEED, "labels": nhan}}
        (REPO / f"storage/gemini/hang-doi/{vid}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
        print(vid, len(nhan), "bài", len(prompt) // 1000, "k ký tự")


def lap(ghi):
    kiem()
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    for vid, nhan in VIEC.items():
        kq = json.loads((REPO / f"storage/gemini/xong/{vid}.json").read_text())
        data = kq.get("ket_qua") or kq.get("json") or kq
        sol = {r["label"].rstrip(".") + ".": r["solution"] for r in data["sua"]}
        assert set(sol) == set(nhan), set(nhan) ^ set(sol)
        print("## ghi chú thợ:", data["ghi_chu"])
        for n in nhan:
            lap_de(B[n], n)
            s = SUA.get(n, sol[n])
            if not re.search(r"\[\[br\]\][a-g]\) ", B[n]["statement"]):
                assert "câu a)" not in s and "câu b)" not in s, n
            assert r"\hspace*{1.4em}\hspace*" not in s and "⇒" not in s and "]]]" not in s, n
            assert not re.search(r"[Dd]o đó|[Ss]uy ra|nháp|…", s), n
            B[n]["solution"] = s
            print(f"--- {n}\n   " + s.replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))
    for s in seed["stages"]:
        for b in s["blocks"]:
            for cu, moi, t in LT:
                if b.get("variant") == "theory" and b.get("title") in (cu, moi):
                    b["title"], b["text"] = moi or cu, t
                if b.get("variant") == "example" and "Ví dụ 3." in b["text"][:30]:  # bớt hai dòng tràn; khoét ô in lại đáp án
                    b["text"] = b["text"].replace(
                        "Vì $x_1$ là nghiệm của phương trình $x^2-3x-5=0$ nên", "Vì $x_1$ là nghiệm của phương trình nên").replace(
                        "Thay vào biểu thức $A$, ta được $A=(3x_1+5)+3x_2", "Khi đó $A=([[fill:3x_1+5]])+3x_2")
                if b.get("variant") == "example" and "Ví dụ 5." in b["text"][:30]:
                    b["text"] = b["text"].replace(r"\hspace*{1.4em}", "")  # ví dụ một ý: không thụt (như Ví dụ 2, 4)
                if b.get("type") == "para" and "Đích của buổi học" in b["text"]:
                    b["text"] = b["text"].split("[[br]]")[0] + ("[[br]]Mạch 1--2: hệ thức bậc nhất. Mạch 3--5: hạ bậc, "
                                                               "giá trị tuyệt đối. Mạch 6: vận dụng.")
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED)


T = r"[[br]]\hspace*{1.4em}"
SUA = {
    "Bài 9.": r"Chọn C. Ta có $x_1^3=x_1\cdot x_1^2=x_1(4x_1+7)=4x_1^2+7x_1$.",
    "Bài 10.": r"Chọn C. Vì $a\cdot c=1\cdot(-40)=-40<0$ nên hai nghiệm trái dấu, mà $x_1>x_2$ nên $x_1>0>x_2$.",
    "Bài 24.": r"a) Theo định lí Viète, tích hai nghiệm là $x_1x_2=-2024$.[[br]]b) Ta có $x_1^2x_2=x_1\cdot x_1x_2=-2024x_1$.[[br]]c) Ta có $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{x_1x_2}$.[[br]]d) Ta có $x_1^2+x_2^2-x_1x_2=(x_1+x_2)^2-3x_1x_2$.[[br]]e) Theo định lí Viète, ta có $x_1+x_2=2m$ và $x_1x_2=m^2-m-1$.[[br]]f) Ta có $\Delta=k^2-4(3-5k)=k^2+20k-12$.[[br]]g) Phương trình có $a\cdot c=-8<0$ với mọi $m$ nên luôn có hai nghiệm phân biệt với mọi $m$.",
    "Bài 29.": T.join([r"Phương trình $x^2-3x+m=0$ có nghiệm $x=\dfrac{3-\sqrt{13}}{2}$ nên $\Delta\ge0$.",
                       r"Gọi hai nghiệm là $x_1$, $x_2$ với $x_1=\dfrac{3-\sqrt{13}}{2}$.",
                       r"Theo định lí Viète, ta có $x_1+x_2=3$.",
                       r"Khi đó $x_2=3-\dfrac{3-\sqrt{13}}{2}=\dfrac{3+\sqrt{13}}{2}$.",
                       r"Ta có $(x_1-x_2)^2=\left(\dfrac{3-\sqrt{13}}{2}-\dfrac{3+\sqrt{13}}{2}\right)^2=\left(-\sqrt{13}\right)^2=13$.",
                       r"Vậy bình phương hiệu các nghiệm của phương trình là $13$."]),
}  # Claude sửa tay lời giải sau khi soát (nhãn -> lời giải)

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
