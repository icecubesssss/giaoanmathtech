#!/usr/bin/env python3
"""Sửa Phiếu 5 ch.VI 9C sau soát 25/11/2026 (Thầy chốt cùng ngày, theo khuôn sua_2511_p3_ch6_9c.py).

- NB không lấy số liệu của bài sau: câu cùng dạng, phương trình lấy từ câu CHƯA DÙNG ở P1–P5 và đề KT.
- NB một bước (Bài 5, 7, 8, 17, 18). Bài 1–2 trả đúng dòng thuyết minh (NB4, NB1). Đề Bài 11 và lời giải khớp nhau.
- Lời giải Bài 22, 23, 27, 28 viết đủ (gọi ẩn, điều kiện), không dẫn "câu a)" không có trong đề.
Đề do Claude chốt (bảng DE), Gemini viết lời giải; kiem() tính lại đáp số bằng SymPy.

    .venv/bin/python scripts/gemini/sua_2511_p5_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua2511-p5-ch6-9c-nb      # và -lg
    .venv/bin/python scripts/gemini/sua_2511_p5_ch6_9c.py lap [--ghi]
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_dung_p5_ch6_9c import CHUNG, MODEL, SEED  # noqa: E402

TL = "tài liệu Mathtech \\textquotedblleft Định lí Viète và ứng dụng\\textquotedblright, "


def ng(s):
    return f" [[nguon:số liệu lấy từ {s}]]"


DE = {
    "Bài 3.": (dict(
        statement=r"[NB] Phương trình $x^2-2x-m-1=0$ có $\Delta=4m+8$, có hai nghiệm phân biệt khi" + ng("HK2 THCS Mai Dịch, 2025--2026"),
        options=[r"$m>-2$", r"$m\ge-2$", r"$m<-2$", r"$m>2$"], answer="A"),
        "Chọn A. $\\Delta=4m+8>0$, hay $m>-2$."),
    "Bài 5.": (dict(
        statement=r"Cho phương trình $x^2-(m+1)x+m=0$." + ng("HK2 THCS Chu Văn An (Tây Hồ), 2024--2025") + r"[[br]]a) [NB] Phương trình có $\Delta=(m-1)^2$. Vì sao phương trình luôn có hai nghiệm với mọi $m$?[[br]]b) [NB] Viết tổng và tích hai nghiệm theo $m$."),
        "a) $\\Delta=(m-1)^2\\ge0$ với mọi $m$. b) $x_1+x_2=m+1$ và $x_1x_2=m$."),
    "Bài 7.": (dict(
        statement=r"Cho phương trình bậc hai (ẩn $x$): $x^2+(m+2)x+2m=0$. Tìm $m$ biết rằng phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $2x_1+3x_2=1$. [[nguon:GK2 THCS Lê Ngọc Hân, 2024--2025]][[br]]a) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]b) [NB] Kết hợp $x_1+x_2$ với $2x_1+3x_2=1$, viết $x_2$ theo $m$.[[br]]c) [TH] Tìm $m$."),
        "a) $x_1+x_2=-(m+2)$ và $x_1x_2=2m$. b) nhân hai vế của $x_1+x_2=-(m+2)$ với $2$ rồi trừ, được $x_2=2m+5$. c) điều kiện: $\\Delta=(m+2)^2-4\\cdot2m=m^2-4m+4=(m-2)^2\\ge0$ với mọi $m$ nên PT luôn có hai nghiệm. Theo câu a) và b), $x_1=-(m+2)-(2m+5)=-3m-7$. Thay vào $x_1x_2=2m$: $(-3m-7)(2m+5)=2m$, khai triển $-6m^2-29m-35=2m$, hay $6m^2+31m+35=0$. $\\Delta_m=31^2-4\\cdot6\\cdot35=121$, $\\sqrt{\\Delta_m}=11$. $m=\\dfrac{-31+11}{12}=-\\dfrac53$ hoặc $m=\\dfrac{-31-11}{12}=-\\dfrac72$. Dòng Vậy."),
    "Bài 8.": (dict(
        statement=r"[NB] Một hình chữ nhật có chu vi $20$ cm và diện tích $24\ \text{cm}^2$. Gọi chiều dài là $x$ (cm). Chiều rộng (cm) là [[nguon:tách từ SGK Toán 9 tập hai, Bài tập 6{.}44]]",
        options=["$20-x$", "$10-x$", "$24-x$", "$x-10$"], answer="B"),
        "Chọn B. Nửa chu vi là $20:2=10$ (cm) nên chiều rộng là $10-x$ (cm). KHÔNG giải tiếp."),
    "Bài 9.": (dict(
        statement=r"[NB] Gửi $50$ triệu đồng kì hạn $1$ năm với lãi suất $x$ mỗi năm ($x$ viết dưới dạng số thập phân). Tiền lãi (triệu đồng) sau $1$ năm là" + ng("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright, Dạng 1, Bài 7"),
        options=["$50+x$", "$50x$", r"$\dfrac{50}{x}$", "$50-x$"], answer="B"),
        "Chọn B. Tiền lãi bằng tiền gửi nhân với lãi suất, nên tiền lãi là $50x$ (triệu đồng)."),
    "Bài 10.": (dict(
        statement=r"Cho phương trình $x^2-3x-8=0$." + ng("HK2 THCS Phan Đình Phùng (Đà Nẵng), 2025--2026") + r"[[br]]a) [NB] Không tính $\Delta$, vì sao phương trình có hai nghiệm phân biệt $x_1$, $x_2$?[[br]]b) [NB] Với $x_1+x_2=3$ và $x_1x_2=-8$, tính $\dfrac{1}{x_1}+\dfrac{1}{x_2}$."),
        "a) $a\\cdot c=1\\cdot(-8)=-8<0$. b) $\\dfrac{x_1+x_2}{x_1x_2}=-\\dfrac38$."),
    "Bài 11.": (dict(
        statement=r"Bác Hương gửi tiết kiệm ngân hàng $100$ triệu đồng với kì hạn $12$ tháng. Sau một năm, do chưa có nhu cầu sử dụng nên bác chưa rút sổ tiết kiệm này ra mà gửi tiếp và gửi thêm một sổ tiết kiệm mới với số tiền $50$ triệu đồng, cũng với kì hạn $12$ tháng. Sau hai năm (kể từ khi gửi lần đầu), bác Hương nhận được số tiền cả vốn lẫn lãi là $176$ triệu đồng. Tính lãi suất năm của hình thức gửi tiết kiệm này (giả sử lãi suất không đổi trong suốt quá trình gửi). [[nguon:SGK Toán 9 tập hai, Bài tập 6{.}51]][[br]]a) [NB] Gọi lãi suất năm là $x$ ($x$ viết dưới dạng số thập phân, $x>0$). Viết theo $x$ số tiền cả vốn lẫn lãi của sổ $100$ triệu đồng sau hai năm.[[br]]b) [NB] Viết theo $x$ số tiền cả vốn lẫn lãi của sổ $50$ triệu đồng sau một năm.[[br]]c) [TH] Tính lãi suất năm."),
        "a) $100(1+x)^2$ (triệu đồng). b) $50(1+x)$ (triệu đồng). c) Theo câu a) và b): $100(1+x)^2+50(1+x)=176$; khai triển $100+200x+100x^2+50+50x=176$; $100x^2+250x-26=0$; chia hai vế cho $2$: $50x^2+125x-13=0$; $\\Delta=125^2-4\\cdot50\\cdot(-13)=18\\,225$, $\\sqrt\\Delta=135$; $x_1=\\dfrac{-125+135}{100}=0{,}1$, $x_2=\\dfrac{-125-135}{100}=-2{,}6$; $x_1$ thỏa mãn, $x_2$ không; Vậy lãi suất $10\\%$ một năm."),
    "Bài 13.": (dict(
        statement=r"Biến đổi về dạng quen thuộc:" + ng("HK1 Phường Ba Đình, 2025--2026; SGK Toán 9 tập hai, Bài 19, Ví dụ 8") + r"[[br]]a) [NB] Đưa phương trình $x^2-3x+(x-3)=0$ về dạng $ax^2+bx+c=0$.[[br]]b) [NB] Viết $9x^2-12x+4$ dưới dạng bình phương của một hiệu."),
        "a) $x^2-2x-3=0$. b) $(3x-2)^2$."),
    "Bài 14.": (dict(
        statement=r"Cho phương trình $2x(x-3)+x-3=0$." + ng("HK1 Phòng GD\\&ĐT Hoài Đức, 2024--2025") + r"[[br]]a) [NB] Đưa phương trình về dạng $ax^2+bx+c=0$.[[br]]b) [NB] Phương trình có hai nghiệm $x_1$, $x_2$. Viết $x_1+x_2$ theo định lí Viète."),
        "a) $2x^2-6x+x-3=0$, hay $2x^2-5x-3=0$. b) $x_1+x_2=\\dfrac52$."),
    "Bài 15.": (dict(
        statement=r"Cho phương trình $x^2-5x+a=0$ có một nghiệm $x_1=\sqrt5-1$." + ng(TL + "Dạng 1, Bài 11") + r"[[br]]a) [NB] Tổng hai nghiệm bằng bao nhiêu?[[br]]b) [NB] Từ câu a), tìm nghiệm còn lại $x_2$."),
        "a) $x_1+x_2=5$. b) $x_2=5-(\\sqrt5-1)=6-\\sqrt5$."),
    "Bài 16.": (dict(
        statement=r"Cho phương trình $x^2-12x+4=0$ có hai nghiệm $x_1$, $x_2$." + ng("đề minh họa tuyển sinh lớp 10, Phòng GD\\&ĐT Đống Đa, đề 4, 2025--2026") + r"[[br]]a) [NB] Tính $x_1+x_2$ và $x_1x_2$.[[br]]b) [NB] Viết hệ thức $x_1^2-5x_2=5x_1-x_2^2$ dưới dạng $x_1^2+x_2^2=k(x_1+x_2)$."),
        "a) $12$ và $4$. b) chuyển vế: $x_1^2+x_2^2=5x_1+5x_2$, hay $x_1^2+x_2^2=5(x_1+x_2)$."),
    "Bài 17.": (dict(
        statement=r"Cho phương trình $x^2-(m+3)x+m-1=0$." + ng(TL + "Dạng 5, Bài 7") + r"[[br]]a) [NB] Chỉ rõ các hệ số $a$, $b$, $c$.[[br]]b) [NB] Phương trình có $\Delta=m^2+2m+13$. Viết $\Delta$ dưới dạng $(m+1)^2+k$.[[br]]c) [NB] Từ câu b), vì sao phương trình luôn có hai nghiệm phân biệt với mọi $m$?"),
        "a) $a=1$, $b=-(m+3)$, $c=m-1$. b) $(m+1)^2+12$. c) $(m+1)^2\\ge0$ nên $\\Delta\\ge12>0$ với mọi $m$."),
    "Bài 18.": (dict(
        statement=r"Cho phương trình $x^2-8x+m-1=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $2x_1+x_2=11$." + ng(TL + "Dạng 1, Bài 23") + r"[[br]]a) [NB] Tính $\Delta$ theo $m$.[[br]]b) [NB] Viết $x_1+x_2$ và $x_1x_2$ (theo $m$ nếu cần).[[br]]c) [NB] Từ $x_1+x_2=8$ và $2x_1+x_2=11$, tìm $x_1$."),
        "a) $\\Delta=(-8)^2-4(m-1)=68-4m$. b) $x_1+x_2=8$ và $x_1x_2=m-1$. c) trừ vế: $x_1=11-8=3$."),
    "Bài 19.": (dict(
        statement=r"Thực hiện từng bước chuẩn bị cho bài lập phương trình:" + ng("HK2 THCS Đại Áng, 2025--2026; HK2 THCS Bế Văn Đàn, 2025--2026; GK1 THCS Nguyễn Bỉnh Khiêm, 2025--2026") + r"[[br]]a) [NB] Đổi $24$ phút ra giờ.[[br]]b) [NB] Đổi $3$ giờ $45$ phút ra giờ.[[br]]c) [NB] Xe thứ hai đi quãng đường $150$ km với vận tốc $x$ (km/h, $x>0$). Viết thời gian đi theo $x$.[[br]]d) [NB] Xe thứ nhất đi quãng đường $150$ km đó với vận tốc $x+15$ (km/h). Viết thời gian đi theo $x$.[[br]]e) [NB] Vòi thứ nhất chảy một mình đầy bể trong $x$ giờ ($x>0$). Trong $1$ giờ vòi đó chảy được bao nhiêu phần bể?[[br]]f) [NB] Vòi thứ hai chảy một mình đầy bể lâu hơn vòi thứ nhất $3$ giờ. Trong $1$ giờ vòi thứ hai chảy được bao nhiêu phần bể?"),
        "a) $\\dfrac25$ giờ. b) $\\dfrac{15}{4}$ giờ. c) $\\dfrac{150}{x}$ (giờ). d) $\\dfrac{150}{x+15}$ (giờ). e) $\\dfrac1x$ (bể). f) $\\dfrac{1}{x+3}$ (bể)."),
    "Bài 20.": (dict(
        statement=r"Thực hiện từng bước chuẩn bị cho bài tìm $m$:" + ng(TL + "Dạng 1, Bài 22 và Dạng 7, Bài 5") + r"[[br]]a) [NB] Phương trình $x^2-(m+2)x+m-3=0$ có $\Delta=m^2+16$. Vì sao phương trình luôn có hai nghiệm phân biệt với mọi $m$?[[br]]b) [NB] Viết tổng và tích hai nghiệm của phương trình ở câu a) theo $m$.[[br]]c) [NB] Với $x_1+x_2=2m$ và $x_1x_2=-5$, viết $x_1^2+x_2^2$ theo $m$.[[br]]d) [NB] Tính $\Delta$ của phương trình $x^2-6x-3m=0$ theo $m$.[[br]]e) [NB] Phương trình $x^2-6x-3m=0$ có $\Delta=36+12m$. Tìm điều kiện của $m$ để phương trình có hai nghiệm phân biệt.[[br]]f) [NB] Viết $x_1^2+x_2^2+3x_1x_2$ theo $x_1+x_2$ và $x_1x_2$."),
        "a) $m^2\\ge0$ nên $\\Delta=m^2+16>0$ với mọi $m$. b) $x_1+x_2=m+2$ và $x_1x_2=m-3$. c) $(2m)^2-2\\cdot(-5)=4m^2+10$. d) $36+12m$. e) $36+12m>0$, hay $m>-3$. f) $(x_1+x_2)^2+x_1x_2$."),
}
DE["Bài 20."][0]["statement"] = DE["Bài 20."][0]["statement"].replace(r"e) [NB] Phương trình $x^2-6x-3m=0$ có $\Delta=36+12m$. Tìm", r"e) [NB] Từ $\Delta$ ở câu d), tìm").replace("để phương trình có hai nghiệm phân biệt.[[br]]f)", "để phương trình đó có hai nghiệm phân biệt.[[br]]f)")
LG = {  # bài giữ đề nguyên (không có ý a, b, c), chỉ viết lại lời giải
    "Bài 22.": "Đưa về $2x^2-2x+2-a=0$ (mỗi bước một dòng). Phương trình có nghiệm nên theo định lí Viète, $x_1+x_2=1$. Với $x_1=\\dfrac{1+\\sqrt7}{2}$, $x_2=1-\\dfrac{1+\\sqrt7}{2}=\\dfrac{1-\\sqrt7}{2}$.",
    "Bài 23.": "Phương trình có một nghiệm $x_1=3-\\sqrt6$ nên theo định lí Viète, $x_1x_2=3$. $x_2=\\dfrac{3}{3-\\sqrt6}=\\dfrac{3(3+\\sqrt6)}{9-6}=3+\\sqrt6$. $x_1+x_2=6$. $x_1^2+x_2^2=6^2-2\\cdot3=30$. $\\dfrac1{x_1^2}+\\dfrac1{x_2^2}=\\dfrac{x_1^2+x_2^2}{(x_1x_2)^2}=\\dfrac{30}{9}=\\dfrac{10}{3}$.",
    "Bài 27.": "Đổi $15$ phút $=\\dfrac14$ giờ. Gọi vận tốc lúc đi từ A đến B là $x$ (km/h). Điều kiện: $x>0$. Thời gian lúc đi $\\dfrac{90}{x}$ (giờ). Vận tốc lúc về $x+10$ (km/h), thời gian lúc về $\\dfrac{100}{x+10}$ (giờ). Theo đề bài, $\\dfrac{90}{x}-\\dfrac{100}{x+10}=\\dfrac14$. Quy đồng mẫu hai vế rồi khử mẫu: $360(x+10)-400x=x(x+10)$. $x^2+50x-3\\,600=0$. $\\Delta=16\\,900$, $\\sqrt\\Delta=130$. $x_1=40$, $x_2=-90$. Đối chiếu. Vậy $40$ km/h.",
    "Bài 28.": "Đổi $1$ giờ $12$ phút $=\\dfrac65$ giờ. Gọi thời gian khối lớp 9 làm riêng xong công việc là $x$ (giờ). Điều kiện: $x>0$. Trong $1$ giờ khối 9 làm được $\\dfrac1x$ (công việc). Thời gian khối lớp 8 làm riêng $x+1$ (giờ) nên trong $1$ giờ làm được $\\dfrac1{x+1}$ (công việc). Trong $1$ giờ cả hai khối làm được $1:\\dfrac65=\\dfrac56$ (công việc). Theo đề bài, $\\dfrac1x+\\dfrac1{x+1}=\\dfrac56$. Khử mẫu $6(x+1)+6x=5x(x+1)$. $5x^2-7x-6=0$. $\\Delta=169$, $\\sqrt\\Delta=13$. $x_1=2$, $x_2=-\\dfrac35$. Đối chiếu. Vậy khối 9: $2$ giờ, khối 8: $2+1=3$ giờ.",
}
CO_Y = ("Bài 7.", "Bài 11.")
VIEC = {"sua2511-p5-ch6-9c-nb": [k for k in DE if k not in CO_Y], "sua2511-p5-ch6-9c-lg": list(CO_Y) + list(LG)}
DANG = {"Bài 1.": "NB4", "Bài 2.": "NB1"}


def kiem():
    x, m = sp.symbols("x m")
    D = lambda p: sp.expand(sp.discriminant(p, x))  # noqa: E731
    z = lambda e: sp.simplify(sp.expand(e)) == 0  # noqa: E731
    R = sp.Rational
    assert z(D(x**2-2*x-m-1) - (4*m+8)) and z(D(x**2-(m+1)*x+m) - (m-1)**2)
    assert z(D(x**2-(m+3)*x+m-1) - ((m+1)**2+12)) and z(D(x**2-8*x+m-1) - (68-4*m))
    assert z(D(x**2-(m+2)*x+m-3) - (m**2+16)) and z(D(x**2-6*x-3*m) - (36+12*m))
    assert z(x**2-3*x+x-3 - (x**2-2*x-3)) and z(2*x*(x-3)+x-3 - (2*x**2-5*x-3)) and z((3*x-2)**2-(9*x**2-12*x+4))
    assert z((sp.sqrt(5)-1)**2 - (6-2*sp.sqrt(5)))   # đề gốc cho nghiệm căn(6-2căn5)
    assert z((2*m)**2+10-(4*m**2+10)) and R(24, 60) == R(2, 5) and 3+R(45, 60) == R(15, 4)
    assert D(x**2-2*x-3) > 0 and D(x**2-3*x-8) == 41 and D(x**2-12*x+4) > 0 and D(2*x**2-5*x-3) > 0
    ms = sp.solve((-3*m-7)*(2*m+5)-2*m, m)
    assert set(ms) == {R(-5, 3), R(-7, 2)}
    for v in ms:
        p = x**2+(v+2)*x+2*v
        assert any(2*a+3*b == 1 for a, b in (sp.solve(p, x), sp.solve(p, x)[::-1]))
    assert set(sp.solve(100*(1+x)**2+50*(1+x)-176, x)) == {R(1, 10), R(-26, 10)}
    assert set(sp.solve(x**2+50*x-3600, x)) == {40, -90} and set(sp.solve(5*x**2-7*x-6, x)) == {2, R(-3, 5)}
    assert R(90, 40)-R(100, 50) == R(1, 4) and R(1, 2)+R(1, 3) == R(5, 6)
    a, b = 3-sp.sqrt(6), 3+sp.sqrt(6)
    assert z(1/a**2+1/b**2-R(10, 3))


def bai(seed):
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def lap_de(b, nhan):
    for tr, v in DE.get(nhan, ({}, ""))[0].items():
        b[tr] = v


def viec():
    kiem()
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    for vid, nhan in VIEC.items():
        dong = []
        for n in nhan:
            lap_de(B[n], n)
            them = "".join(f"\n    {t}: {json.dumps(B[n][t], ensure_ascii=False)}" for t in ("options", "answer") if B[n].get(t))
            dong.append(f"- {n}\n    ĐỀ: {B[n]['statement']}{them}\n    GHI CHÚ: {DE[n][1] if n in DE else LG[n]}")
        prompt = CHUNG + r'''
## Việc: viết LỜI GIẢI (sổ tay giáo viên) cho các bài dưới đây. Đề giáo viên đã chốt — chép NGUYÊN vào "statement" (giữ cả [[nguon:…]], [[br]], thẻ [NB]/[TH]).
- Câu [NB]: chỉ một bước, một dòng, trả lời đúng cái được hỏi, không làm thêm. Trắc nghiệm mở đầu "Chọn X." rồi một câu lí do.
- Bài có ý a), b), c): mỗi ý bắt đầu "a) …", cách nhau [[br]]; dòng con mở đầu [[br]]\hspace*{1.4em} (đúng MỘT \hspace*{1.4em} mỗi dòng). Ý cuối [TH] được viết "Theo câu a)" khi câu a) có thật trong đề.
- Bài đề nguyên không chia ý: TUYỆT ĐỐI không viết "Theo câu a)", "câu b)"; dòng đầu không thụt, các dòng sau mở đầu [[br]]\hspace*{1.4em} (đúng một lần). Mỗi phép biến đổi một dòng. Trước khi dùng định lí Viète phải nêu phương trình có nghiệm. Bài lập phương trình phải gọi ẩn, đặt điều kiện. Dòng cuối "Vậy …".
- Không dùng dấu ba chấm, không để câu cụt, không để nháp.
Đầu ra {"sua":[{"label","statement","solution"}…],"ghi_chu":"…"} — đủ mọi bài, đúng nhãn.

## Sơ đồ
''' + "\n".join(dong) + "\n"
        v = {"id": vid, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
             "timeout": "900s", "meta": {"loai": "sua2511-p5-ch6-9c", "seed": SEED, "labels": nhan}}
        (REPO / f"storage/gemini/hang-doi/{vid}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
        print(vid, len(nhan), "bài", len(prompt) // 1000, "k ký tự")


# khối không phải bài: (nhận diện, [(cũ, mới)…]) — mỗi chuỗi cũ phải có đúng một lần
KHOI = [
    ("KIỂM TRA BÀI CŨ", [(r"Nếu $x_1$ là nghiệm của phương trình $x^2-4x+2=0$", r"Nếu $x_1$ là nghiệm của phương trình $x^2-9x+10=0$")]),
    ("Ví dụ 2.", [
        (r"nên $x_1^2=[[fill:4x_1-2]]$ và $x_2^2=4x_2-2$.", r"nên $x_1^2=[[fill:4x_1-2]]$ và $x_2^2=[[fill:4x_2-2]]$."),
        (r"=x_1^2-3x_1=(4x_1-2)-3x_1=[[fill:x_1-2]]$.", r"=x_1^2-3x_1=([[fill:4x_1-2]])-3x_1=[[fill:x_1-2]]$."),
        (r"Bất phương trình trở thành $m(x_1-2)+5>14-m(4x_2-2+3x_1-15)$.", r"Bất phương trình trở thành $m([[fill:x_1-2]])+5>14-m([[fill:4x_2-2]]+3x_1-15)$."),
        (r"Chuyển vế và thu gọn, ta được $m\big(4([[fill:x_1+x_2]])-19\big)>9$.", r"Khai triển và chuyển vế, ta được $4mx_1+4mx_2-19m>9$.[[br]]Đặt nhân tử chung, ta được $m\big(4([[fill:x_1+x_2]])-19\big)>9$.")]),
    ("Ví dụ 4.", [(r"Giải phương trình được $m_1=6$, $m_2=-5$.", r"Giải phương trình được $m_1=[[fill:6]]$, $m_2=[[fill:-5]]$.")]),
    ("Đích của buổi học", [(" hệ thức cho trước và hoàn thiện ôn tập chuẩn bị kiểm tra chương VI.", " hệ thức cho trước.[[br]]Mạch 1: định lí Viète. Mạch 2: biểu thức không đối xứng. Mạch 3: lập phương trình, tìm $m$.")]),
    ("6. Biểu thức không đối xứng", None),
]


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
            for cu, moi in THAY:
                s = s.replace(cu, moi)
            if not re.search(r"\[\[br\]\][a-g]\) ", B[n]["statement"]):
                assert "câu a)" not in s and "câu b)" not in s, n
            assert r"\hspace*{1.4em}\hspace*" not in s and "⇒" not in s and "]]]" not in s and ";" not in s.replace(r"\;", ""), n
            assert not re.search(r"[Dd]o đó|[Ss]uy ra|nháp|…", s), n
            B[n]["solution"] = s
            print(f"--- {n}\n   " + s.replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))
    for n, d in DANG.items():
        B[n]["dang_id"] = d
    for n, a in (("Bài 1.", "C"), ("Bài 2.", "B")):
        B[n]["answer"] = a
        B[n]["solution"] = f"Chọn {a}. " + re.sub(rf"(\[\[br\]\]\\hspace\*{{1\.4em}})?\s*Chọn {a}\.", "", B[n]["solution"].removeprefix(f"Chọn {a}. "))
    for b in B.values():  # dòng lời giải thụt đúng một nấc
        b["solution"] = re.sub(r"(\\hspace\*\{1\.4em\}){2,}", lambda _: r"\hspace*{1.4em}", b["solution"])
    for s in seed["stages"]:
        for b in s["blocks"]:
            nd = (b.get("title") or "") + "|" + (b.get("text") or "")[:40]
            for dau, doi in KHOI:
                if dau in nd and doi is None:
                    b["title"] = "6. Nghiệm của phương trình bậc hai"
                    b["text"] = r"Nếu $x_1$ là nghiệm của $ax^2+bx+c=0$ ($a\ne0$) thì $ax_1^2+bx_1+c=0$, tức là $ax_1^2=-bx_1-c$."
                elif dau in nd:
                    for cu, moi in doi:
                        if moi in b["text"]:
                            continue
                        assert b["text"].count(cu) == 1, cu
                        b["text"] = b["text"].replace(cu, moi)
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED)


SUA = {  # Claude sửa tay lời giải sau khi soát (nhãn -> lời giải)
    "Bài 17.": r"a) Các hệ số là $a=1$, $b=-(m+3)$, $c=m-1$.[[br]]b) Ta có $\Delta=m^2+2m+13=(m+1)^2+12$.[[br]]c) Theo câu b), $\Delta=(m+1)^2+12>0$ với mọi $m$ (vì $(m+1)^2\ge0$) nên phương trình luôn có hai nghiệm phân biệt với mọi $m$.",
}
THAY = [
    (r", chứng tỏ phương trình", r" nên phương trình"),
    (r"b) Nhân hai vế của $x_1+x_2=-(m+2)$ với $2$ được $2x_1+2x_2=-2m-4$, trừ vế với vế vào $2x_1+3x_2=1$ ta được $x_2=2m+5$.",
     r"b) Nhân hai vế của $x_1+x_2=-(m+2)$ với $2$, ta được $2x_1+2x_2=-2m-4$.[[br]]\hspace*{1.4em}Trừ từng vế $2x_1+3x_2=1$ cho $2x_1+2x_2=-2m-4$, ta được $x_2=1-(-2m-4)=2m+5$."),
    (r"=-(m+2)$, $x_1x_2=2m$.", r"=-(m+2)$ và $x_1x_2=2m$."),
    (r"=\dfrac{1}{4}$[[br]]\hspace*{1.4em}Quy", r"=\dfrac{1}{4}$.[[br]]\hspace*{1.4em}Quy"),
    (r"=\dfrac{5}{6}$[[br]]\hspace*{1.4em}Quy", r"=\dfrac{5}{6}$.[[br]]\hspace*{1.4em}Quy"),
]

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
