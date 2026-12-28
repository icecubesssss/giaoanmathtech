#!/usr/bin/env python3
"""Dựng ĐỀ KIỂM TRA GIỮA HỌC KÌ II chính thức lớp 9C (90′) — 17/12/2026.

Khung và điểm theo ĐỀ CHUẨN: GK2 THCS Cầu Diễn 2025–2026 (2,0 – 1,5 – 2,0 – 4,0 – 0,5). Câu lấy NGUYÊN VĂN đề GK2 thật ở
inputs/refs/de-thi/lop-9/giua-ki-2/ (đã soi ảnh trang); chỗ đổi chữ ghi ở SUA_CHU.

    .venv/bin/python scripts/dung_gk2_lop9.py              # kiểm số + ghi tờ đề
    .venv/bin/python scripts/dung_gk2_lop9.py --viec       # sinh việc Gemini viết đáp án (gk2-lop9-dap-an)
    .venv/bin/python scripts/dung_gk2_lop9.py --dap-an     # soát kết quả Gemini, ghi ma trận – đáp án
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dung_kt_ch2_9c import CAM, ghi, nap_kq, so  # noqa: E402

D = ROOT / "inputs/seeds/lop-9/de-kiem-tra-giua-ki-2"
VID = "gk2-lop9-dap-an"
XONG = ROOT / f"storage/gemini/xong/{VID}.json"

# (câu, nội dung, chương, mức, điểm, phút, nguồn, đáp số)
CAU = [
    ("1a", "Tính giá trị biểu thức chứa căn", "ĐS III", "NB", 0.5, 4, "THCS Phan Đình Giót (2024--2025)", r"$-\dfrac{1}{10}$"),
    ("1b", "Rút gọn biểu thức chứa căn", "ĐS III", "TH", 1.0, 9, "THCS Phan Đình Giót (2024--2025)",
     r"$\dfrac{\sqrt{x}-1}{\sqrt{x}-2}$"),
    ("1c", "Bất phương trình chứa căn, tìm số nguyên lớn nhất", "ĐS III", "VD", 0.5, 6, "THCS Phan Đình Giót (2024--2025)", "$x=120$"),
    ("2", "Giải bài toán bằng cách lập phương trình bậc hai (năng suất)", "ĐS VI", "TH", 1.5, 12, "THCS Mai Dịch (2025--2026)",
     "$8$ bài tập"),
    ("3.1a", "Giải phương trình bậc hai bằng công thức nghiệm", "ĐS VI", "NB", 0.5, 4, "THCS Phan Đình Giót (2024--2025)",
     r"$\dfrac{1}{3}$; $-3$"),
    ("3.1b", "Giải phương trình bậc hai", "ĐS VI", "NB", 0.5, 3, "THCS Phan Đình Giót (2024--2025)", "$-1$; $7$"),
    ("3.2", "Tìm $m$ để hai nghiệm thoả mãn hệ thức (định lí Viète)", "ĐS VI", "VD", 1.0, 9, "THCS Cầu Diễn (2025--2026)",
     r"$m=1$; $m=\dfrac{1}{2}$"),
    ("4.1", "Bài toán thực tế: đường tròn nội tiếp tam giác đều", "HH IX", "TH", 1.0, 7, "Xã Đông Anh (2025--2026)", "Không đặt khít"),
    ("4.2a", "Chứng minh tứ giác nội tiếp", "HH IX", "NB", 1.0, 8, "THCS Đức Giang (2025--2026)", "Chứng minh"),
    ("4.2b", "Chứng minh hệ thức tích bằng tam giác đồng dạng", "HH IX", "TH", 1.5, 8, "THCS Đức Giang (2025--2026)", "Chứng minh"),
    ("4.2c", "Chứng minh ba đường thẳng đồng quy", "HH IX", "VD", 0.5, 6, "THCS Đức Giang (2025--2026)", "Chứng minh"),
    ("5", "Bài toán thực tế tìm giá trị lớn nhất (doanh thu)", "ĐS VI", "VDC", 0.5, 7, "THCS Nhật Tân (2025--2026)",
     r"$12$ con; $75\,936\,000$ đồng"),
]
SUA_CHU = [
    "Câu 3.1: lấy ý a, b trong ba ý của đề THCS Phan Đình Giót.",
    "Câu 3.2: chỉ hỏi ý b của đề THCS Cầu Diễn, vì ý a (chứng minh luôn có hai nghiệm) đã là Bài 46 của Phiếu 6.1; "
    "thêm chữ ``($m$ là tham số)''.",
    "Câu 4.1: lỗi gõ của đề gốc không có; vẽ lại hình minh hoạ.",
    "Câu 5: sửa ``để có thể đạt được'' thành ``có thể đạt được''.",
]
SUA_CHU.pop(2)

HINH_DONG_HO = (r"\begin{tikzpicture}[line width=0.9pt,scale=0.95]\draw (0,0)--(3.6,0)--(1.8,3.118)--cycle;"
                r"\draw[line width=1.6pt] (1.8,1.039) circle (1.0);\draw[line width=0.5pt] (1.8,1.039) circle (0.88);"
                r"\foreach \k in {1,...,12}{\node[font=\tiny,inner sep=0pt] at ($(1.8,1.039)+({90-30*\k}:0.72)$) {\k};}"
                r"\draw[line width=1.2pt] (1.8,1.039)--++(60:0.36);\draw[line width=0.8pt] (1.8,1.039)--++(-60:0.52);"
                r"\fill (1.8,1.039) circle (1.4pt);\end{tikzpicture}")


def hinh_42() -> str:
    """Toạ độ tính từ R, góc của K."""
    from math import cos, radians, sin
    R = 2.4
    P = {"O": (0, 0), "A": (-R, 0), "B": (R, 0), "I": (-R / 2, 0), "C": (-R / 2, R * 3 ** .5 / 2), "D": (-R / 2, -R * 3 ** .5 / 2)}
    P["K"] = (R * cos(radians(66)), R * sin(radians(66)))

    def chan(p, a, b):
        vx, vy = b[0] - a[0], b[1] - a[1]
        t = ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy)
        return a[0] + t * vx, a[1] + t * vy
    P["M"], P["N"] = chan(P["D"], P["A"], P["C"]), chan(P["D"], P["C"], P["B"])
    t = (P["I"][0] - P["A"][0]) / (P["K"][0] - P["A"][0])
    P["H"] = (P["I"][0], t * P["K"][1])
    assert all(abs(P["M"][i] + P["N"][i] - 2 * P["I"][i]) < 1e-9 for i in (0, 1))

    def vuong(v, a, b, d=0.17):
        def dv(q):
            x, y = q[0] - v[0], q[1] - v[1]
            n = (x * x + y * y) ** .5
            return x / n * d, y / n * d
        (ax, ay), (bx, by) = dv(a), dv(b)
        return (rf"\draw[line width=0.5pt] ({v[0]+ax:.3f},{v[1]+ay:.3f})--({v[0]+ax+bx:.3f},{v[1]+ay+by:.3f})--"
                rf"({v[0]+bx:.3f},{v[1]+by:.3f});")
    s = r"\begin{tikzpicture}[line width=0.9pt,scale=1.05]"
    s += "".join(rf"\coordinate ({k}) at ({x:.3f},{y:.3f});" for k, (x, y) in P.items())
    s += rf"\draw (O) circle ({R});\draw (A)--(B) (C)--(D) (A)--(K)--(B) (C)--(B) (M)--(C) (D)--(M) (D)--(N);\draw[dashed] (M)--(N);"
    s += (vuong(P["I"], P["C"], P["B"]) + vuong(P["K"], P["A"], P["B"]) + vuong(P["M"], P["C"], P["D"])
          + vuong(P["N"], P["B"], P["D"]))
    vt = {"O": "below right", "A": "left", "B": "right", "I": "below right", "C": "above", "D": "below", "K": "above right",
          "M": "left", "N": "above right", "H": "above left"}
    s += "".join(rf"\fill ({k}) circle (1.3pt) node[{v}] {{${k}$}};" for k, v in vt.items())
    return s + r"\end{tikzpicture}"


def _d(x: float) -> str:
    t = f"{x:.2f}".rstrip("0").replace(".", ",")
    return t + "0" if t.endswith(",") else t


DE = {
    "Câu 1.": (2, r"\textbf{(2,0 điểm)} Cho hai biểu thức $A=\dfrac{\sqrt{x}-2}{\sqrt{x}+9}$ và "
               r"$B=\dfrac{3\sqrt{x}-6}{x-2\sqrt{x}}+\dfrac{\sqrt{x}-3}{\sqrt{x}}-\dfrac{1}{2-\sqrt{x}}$ với $x>0$, $x\ne 4$.[[br]]"
               r"a) \textbf{(0,5 điểm)} Tính giá trị của biểu thức $A$ khi $x=1$.[[br]]"
               r"b) \textbf{(1,0 điểm)} Rút gọn biểu thức $B$.[[br]]"
               r"c) \textbf{(0,5 điểm)} Cho biểu thức $P=A\cdot B$. Tìm $x$ là số nguyên lớn nhất để $P<\dfrac{1}{2}$."),
    "Câu 2.": (2, r"\textbf{(1,5 điểm)} \textit{Giải bài toán bằng cách lập phương trình hoặc hệ phương trình.}[[br]]"
               r"Để chuẩn bị tham gia kỳ thi tuyển sinh vào lớp 10, bạn Quân đã lập kế hoạch sẽ làm xong $80$ bài tập trong khoảng "
               r"thời gian nhất định với số lượng bài tập được chia đều trong các ngày. Trên thực tế, khi làm bài tập mỗi ngày bạn "
               r"Quân đã làm thêm $2$ bài tập so với kế hoạch ban đầu nên đã hoàn thành sớm hơn $2$ ngày so với dự định. Hỏi theo kế "
               r"hoạch, mỗi ngày bạn Quân phải làm xong bao nhiêu bài tập?"),
    "Câu 3.": (2, r"\textbf{(2,0 điểm)}[[br]]1) \textbf{(1,0 điểm)} Giải các phương trình sau:[[br]]"
               r"\hspace*{1.4em}a) $3x^2+8x-3=0$;\qquad\qquad b) $x^2-6x-7=0$.[[br]]"
               r"2) \textbf{(1,0 điểm)} Cho phương trình $x^2-2mx-3=0$ ($m$ là tham số). Tìm $m$ để hai nghiệm $x_1$, $x_2$ của "
               r"phương trình thoả mãn $x_1^2+x_2^2=3(x_1+x_2)+4$."),
    "Câu 4.": (3, r"\textbf{(4,0 điểm)}\par\nopagebreak\noindent\begin{minipage}[t]{0.68\linewidth}\vspace{0pt}"
               r"1) \textbf{(1,0 điểm)} Một xưởng thiết kế đồ gỗ được đặt hàng làm một loại khung gỗ hình tam giác đều để đặt vừa khít "
               r"một chiếc đồng hồ hình tròn (mẫu như hình bên). Biết một cạnh của khung gỗ dài $30$ cm (bỏ qua độ dày của khung). Hỏi "
               r"với kích thước khung như vậy có đặt khít được chiếc đồng hồ có đường kính $1{,}8$ dm hay không?\end{minipage}\hfill"
               r"\begin{minipage}[t]{0.28\linewidth}\vspace{0pt}\centering\adjustbox{max width=\linewidth}{" + HINH_DONG_HO
               + r"}\end{minipage}\par\smallskip\noindent "
               r"2) \textbf{(3,0 điểm)} Cho $(O;R)$ đường kính $AB$, gọi $I$ là trung điểm của $OA$, dây $CD$ vuông góc với $AB$ tại "
               r"$I$. Lấy $K$ tuỳ ý trên cung $BC$ nhỏ, $AK$ cắt $CD$ tại $H$.[[br]]"
               r"\hspace*{1.4em}a) \textbf{(1,0 điểm)} Chứng minh tứ giác $BIHK$ là tứ giác nội tiếp.[[br]]"
               r"\hspace*{1.4em}b) \textbf{(1,5 điểm)} Chứng minh $AH\cdot AK=R^2$.[[br]]"
               r"\hspace*{1.4em}c) \textbf{(0,5 điểm)} Kẻ $DN$ vuông góc với $CB$ tại $N$, $DM$ vuông góc với $AC$ tại $M$. Chứng minh các "
               r"đường thẳng $MN$, $AB$, $CD$ đồng quy."),
    "Câu 5.": (4, r"\textbf{(0,5 điểm)} Trong một trang trại nuôi $100$ con gà. Mỗi con gà đẻ trung bình $250$ quả trứng mỗi năm. Giá bán "
               r"mỗi quả trứng là $3\,000$ đồng. Chủ trang trại nhận thấy có thể tăng số lượng gà để tăng doanh thu khi bán trứng nên "
               r"chủ trang trại đã nuôi thêm một số con gà nữa. Nhưng với mỗi một con gà tăng thêm thì số trứng thu về trên mỗi con lại "
               r"giảm $2$ quả so với trước do ảnh hưởng về điều kiện sống (coi mỗi con gà đẻ được số trứng như nhau). Hỏi nên bổ sung ít "
               r"nhất bao nhiêu con gà để doanh thu từ bán trứng đạt cao nhất? Tính doanh thu tối đa có thể đạt được."),
}

DAP_SO = r'''
## Các bước và điểm ĐÚNG (đã kiểm bằng máy; giữ đúng số, đúng điểm; [x] là điểm của bước)
- Câu 1 (2,0):
  a) (0,5) $x=1$ thoả mãn điều kiện $x>0$, $x\ne4$; thay vào $A=\dfrac{\sqrt{1}-2}{\sqrt{1}+9}$ [0,25]; $A=\dfrac{-1}{10}=-\dfrac{1}{10}$ + Vậy [0,25].
  b) (1,0) $B=\dfrac{3(\sqrt{x}-2)}{\sqrt{x}(\sqrt{x}-2)}+\dfrac{\sqrt{x}-3}{\sqrt{x}}+\dfrac{1}{\sqrt{x}-2}$ [0,25]; $B=\dfrac{3\sqrt{x}-6+(\sqrt{x}-3)(\sqrt{x}-2)+\sqrt{x}}{\sqrt{x}(\sqrt{x}-2)}$ [0,25]; $B=\dfrac{3\sqrt{x}-6+x-5\sqrt{x}+6+\sqrt{x}}{\sqrt{x}(\sqrt{x}-2)}=\dfrac{x-\sqrt{x}}{\sqrt{x}(\sqrt{x}-2)}$ [0,25]; $B=\dfrac{\sqrt{x}(\sqrt{x}-1)}{\sqrt{x}(\sqrt{x}-2)}=\dfrac{\sqrt{x}-1}{\sqrt{x}-2}$ + Vậy [0,25]. Mỗi dấu "=" dài để ở một dòng riêng.
  c) (0,5) $P=\dfrac{\sqrt{x}-2}{\sqrt{x}+9}\cdot\dfrac{\sqrt{x}-1}{\sqrt{x}-2}=\dfrac{\sqrt{x}-1}{\sqrt{x}+9}$; $P<\dfrac12$ thì $\dfrac{\sqrt{x}-1}{\sqrt{x}+9}<\dfrac12$; vì $\sqrt{x}+9>0$, nhân hai vế với $2(\sqrt{x}+9)$: $2\sqrt{x}-2<\sqrt{x}+9$ [0,25]; $\sqrt{x}<11$; $x<121$; kết hợp điều kiện $0<x<121$, $x\ne4$; $x$ nguyên lớn nhất là $120$. Vậy $x=120$ [0,25].
- Câu 2 (1,5): gọi số bài tập mỗi ngày bạn Quân phải làm theo kế hoạch là $x$ (bài tập), $x\in\mathbb{N}^*$, $x<80$ [0,25]; thời gian theo kế hoạch $\dfrac{80}{x}$ (ngày); thực tế mỗi ngày làm $x+2$ bài tập, thời gian thực tế $\dfrac{80}{x+2}$ (ngày) [0,25]; vì hoàn thành sớm hơn $2$ ngày: $\dfrac{80}{x}-\dfrac{80}{x+2}=2$ [0,25]; $80(x+2)-80x=2x(x+2)$; $x^2+2x-80=0$ [0,25]; $\Delta'=1^2+80=81>0$, $x=8$ (thoả mãn) hoặc $x=-10$ (loại) [0,25]; Vậy theo kế hoạch mỗi ngày bạn Quân phải làm xong $8$ bài tập [0,25].
- Câu 3 (2,0): viết nhãn "1a) ", "1b) ", "2) ".
  1a) (0,5) $3x^2+8x-3=0$ có $\Delta'=4^2-3\cdot(-3)=25>0$ [0,25]; $x_1=\dfrac{-4+5}{3}=\dfrac13$, $x_2=\dfrac{-4-5}{3}=-3$. Vậy phương trình có hai nghiệm $x=\dfrac13$, $x=-3$ [0,25].
  1b) (0,5) $x^2-6x-7=0$ có $a-b+c=1-(-6)+(-7)=0$ [0,25]; phương trình có hai nghiệm $x_1=-1$, $x_2=-\dfrac{c}{a}=7$ + Vậy [0,25].
  2) (1,0) $\Delta'=(-m)^2-1\cdot(-3)=m^2+3>0$ với mọi $m$ nên phương trình luôn có hai nghiệm phân biệt $x_1$, $x_2$ [0,25]; theo định lí Viète $x_1+x_2=2m$, $x_1x_2=-3$ [0,25]; $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2$, đề bài thành $(2m)^2-2\cdot(-3)=3\cdot2m+4$; $4m^2-6m+2=0$ [0,25]; $2m^2-3m+1=0$; có $a+b+c=2-3+1=0$; $m=1$ hoặc $m=\dfrac12$. Vậy $m=1$ hoặc $m=\dfrac12$ [0,25].
- Câu 4.1 (1,0): để đặt vừa khít, đường tròn viền đồng hồ phải là đường tròn nội tiếp tam giác đều cạnh $30$ cm [0,25]; bán kính đường tròn nội tiếp tam giác đều cạnh $a$ là $r=\dfrac{a\sqrt3}{6}=\dfrac{30\sqrt3}{6}=5\sqrt3\approx8{,}66$ (cm) [0,25]; đổi $1{,}8$ dm $=18$ cm, bán kính đồng hồ $18:2=9$ (cm) [0,25]; vì $9>5\sqrt3$ nên đồng hồ lớn hơn đường tròn nội tiếp khung. Vậy khung gỗ không đặt khít được chiếc đồng hồ đó [0,25].
- Câu 4.2 (3,0):
  a) (1,0) Vẽ hình đúng đến ý a [0,25]; $CD\perp AB$ tại $I$ nên $\widehat{HIB}=90^\circ$, tam giác $HIB$ vuông tại $I$ nên $H$, $I$, $B$ thuộc đường tròn đường kính $HB$ (1) [0,25]; $\widehat{AKB}=90^\circ$ (góc nội tiếp chắn nửa đường tròn), tam giác $HKB$ vuông tại $K$ nên $H$, $K$, $B$ thuộc đường tròn đường kính $HB$ (2) [0,25]; từ (1) và (2), bốn điểm $B$, $I$, $H$, $K$ cùng thuộc đường tròn đường kính $HB$. Vậy tứ giác $BIHK$ là tứ giác nội tiếp [0,25].
  b) (1,5) xét $\triangle AHI$ và $\triangle ABK$: $\widehat{AIH}=90^\circ$ (vì $CD\perp AB$), $\widehat{AKB}=90^\circ$ (ý a) nên $\widehat{AIH}=\widehat{AKB}$ [0,25]; $\widehat{BAK}$ là góc chung [0,25]; $\triangle AHI\backsim\triangle ABK$ (g.g) [0,25]; $\dfrac{AH}{AB}=\dfrac{AI}{AK}$ nên $AH\cdot AK=AI\cdot AB$ [0,25]; $I$ là trung điểm của $OA$ nên $AI=\dfrac{R}{2}$, $AB=2R$ [0,25]; $AH\cdot AK=\dfrac{R}{2}\cdot2R=R^2$ + Vậy [0,25].
  c) (0,5) $\widehat{ACB}=90^\circ$ (góc nội tiếp chắn nửa đường tròn), $\widehat{CMD}=\widehat{CND}=90^\circ$, tứ giác $CMDN$ có ba góc vuông nên là hình chữ nhật, hai đường chéo $MN$ và $CD$ cắt nhau tại trung điểm của mỗi đường [0,25]; tam giác $OCD$ cân tại $O$ ($OC=OD=R$) có đường cao $OI$ nên $I$ là trung điểm của $CD$, đường thẳng $MN$ đi qua $I$; mà $AB$ và $CD$ cắt nhau tại $I$. Vậy ba đường thẳng $MN$, $AB$, $CD$ đồng quy tại $I$ [0,25].
- Câu 5 (0,5): gọi số con gà bổ sung là $x$ (con), $x\in\mathbb{N}^*$, $x<125$; số gà $100+x$ (con), mỗi con đẻ $250-2x$ (quả); số trứng mỗi năm $T=(100+x)(250-2x)=-2x^2+50x+25\,000$ [0,25]; $T=25\,312-2(x-12)(x-13)$; với $x$ là số nguyên, $x-12$ và $x-13$ là hai số nguyên liên tiếp nên $(x-12)(x-13)\ge0$, $T\le25\,312$, dấu "=" xảy ra khi $x=12$ hoặc $x=13$; doanh thu tối đa $25\,312\cdot3\,000=75\,936\,000$ (đồng). Vậy nên bổ sung ít nhất $12$ con gà, doanh thu tối đa là $75\,936\,000$ đồng [0,25].
'''
VIEC = r'''
## Việc của bạn — trả về JSON đúng schema
- "cau": đúng 6 phần tử, "ma" lần lượt "Câu 1", "Câu 2", "Câu 3", "Câu 4.1", "Câu 4.2", "Câu 5". "text" KHÔNG ghi lại tiêu đề câu; nhiều ý thì mỗi ý bắt đầu dòng mới bằng "\\textbf{a) (0,5đ)}[[br]]…". Điểm mỗi bước ghi cuối dòng " \\hfill \\textit{(0,25đ)}". Mỗi ý có một câu "Vậy". Dòng có \\hfill phải ngắn: công thức dài thì xuống dòng, điểm đặt ở dòng cuối của bước.
- "bieu_diem": "Câu 1: $2{,}0$đ (a $0{,}5$đ, b $1{,}0$đ, c $0{,}5$đ)[[br]]…" đủ 5 câu.
- "tru_diem": các lỗi trừ điểm: Câu 1a không đối chiếu điều kiện trừ $0{,}25$đ; Câu 1c không kết hợp điều kiện trừ $0{,}25$đ; Câu 2 thiếu điều kiện của ẩn hoặc không loại $x=-10$ trừ $0{,}25$đ; Câu 3.2 không chứng tỏ phương trình có hai nghiệm trừ $0{,}25$đ; Câu 4.1 không đổi đơn vị thì không cho điểm hai bước cuối; Câu 4.2 không vẽ hình thì không chấm; học sinh giải cách khác đúng vẫn cho điểm tối đa. Mỗi lỗi một dòng.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.
'''
THEN_CHOT = {
    "Câu 1": [r"-\dfrac{1}{10}", r"\dfrac{\sqrt{x}-1}{\sqrt{x}-2}", r"\dfrac{\sqrt{x}-1}{\sqrt{x}+9}", "x<121", "x=120"],
    "Câu 2": [r"\dfrac{80}{x+2}", "x^2+2x-80=0", "=8", "=-10"],
    "Câu 3": ["25", r"\dfrac{1}{3}", "-3", "7", "m^2+3", "4m^2-6m+2=0", "m=1", r"m=\dfrac{1}{2}"],
    "Câu 4.1": [r"5\sqrt{3}", "8,66", "9"],
    "Câu 4.2": [r"\widehat{AKB}", r"\backsim", r"AI\cdotAB", "R^2", "hình chữ nhật".replace(" ", "")],
    "Câu 5": ["25\\312".replace("\\", ""), "75936000", "12"],
}
DIEM = {"Câu 1": 2, "Câu 2": 1.5, "Câu 3": 2, "Câu 4.1": 1, "Câu 4.2": 3, "Câu 5": .5}


def kiem_dap_so() -> list[str]:
    from sympy import Rational as Q, simplify, solve, solveset, sqrt, symbols
    x = symbols("x", positive=True)
    y, m = symbols("y m", real=True)
    s = sqrt(x)
    A, B = (s - 2) / (s + 9), (3 * s - 6) / (x - 2 * s) + (s - 3) / s - 1 / (2 - s)
    loi = []

    def can(t, a, b):
        if a != b:
            loi.append(f"{t}: {a} ≠ {b}")
    can("1a", A.subs(x, 1), Q(-1, 10))
    can("1b", simplify(B - (s - 1) / (s - 2)), 0)
    can("1c", max(n for n in range(1, 2000) if n != 4 and (A * B).subs(x, n) < Q(1, 2)), 120)
    can("2", solve(80 / y - 80 / (y + 2) - 2, y), [-10, 8])
    can("3.1a", set(solve(3 * y**2 + 8 * y - 3, y)), {Q(1, 3), -3})
    can("3.1b", set(solve(y**2 - 6 * y - 7, y)), {-1, 7})
    can("3.2", set(solve((2 * m)**2 + 6 - 3 * 2 * m - 4, m)), {1, Q(1, 2)})
    for v in (1, Q(1, 2)):
        r = solve(y**2 - 2 * v * y - 3, y)
        can("3.2 thử", simplify(r[0]**2 + r[1]**2 - 3 * (r[0] + r[1]) - 4), 0)
    can("4.1", 30 * sqrt(3) / 6 < 9, True)
    gt = {n: (100 + n) * (250 - 2 * n) * 3000 for n in range(0, 125)}
    can("5", [(n, v) for n, v in gt.items() if v == max(gt.values())], [(12, 75936000), (13, 75936000)])
    can("Σ điểm", sum(c[4] for c in CAU), 10)
    return loi


def para(t):
    return {"type": "para", "text": t}


def goi(slug, title, eyebrow, stages):
    kinds = ["review", "concept", "practice1", "practice2", "reflection"]
    thoang = {"trinh_bay": "thoang"} if slug.startswith("de-") else {}
    return {"slug": slug, "title": title, "eyebrow": eyebrow, "grade_label": "Lớp 9", "class_tier": "", "theme": "de_thi", **thoang,

            "stages": [{"kind": k, "number": i, "title": t, "blocks": b} for i, (k, (t, b)) in enumerate(zip(kinds, stages), 1)]}


def to_de(c: dict | None = None) -> dict:
    bl = [{"type": "problem", "label": k, "level": lv, "statement": st, "tier": "onclass"} for k, (lv, st) in DE.items()]
    if c:  # lời giải chỉ in ở bản giáo viên
        gi = [c["Câu 1"], c["Câu 2"], c["Câu 3"],
              r"\textbf{Ý 1 (1,0đ)}[[br]]" + c["Câu 4.1"] + hinh_kem("Ý 2 (3,0đ)") + c["Câu 4.2"], c["Câu 5"]]
        for b, g in zip(bl, gi):
            b["solution"] = g
    st = [("", [b]) for b in bl]
    st[-1][1].append(para("\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}"))
    return goi("de-kiem-tra-giua-ki-2-chinh-thuc", "Đề kiểm tra giữa học kì II (90 phút)", "LỚP 9 • ĐỀ CHÍNH THỨC", st)


def viec() -> None:
    from gemini.viec_1112_kt_ch2_9c import LUAT
    de = "\n".join(f"- {k} {re.sub(r'.begin.tikzpicture.*?end.tikzpicture.', '(hình)', s)}" for k, (_, s) in DE.items())
    p = ("Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra giữa học kì II Toán 9 (90 phút, thang 10). Đề đã chốt: KHÔNG đổi đề, "
         "KHÔNG đổi số. KHÔNG chạy lệnh, KHÔNG mở file.\n\n## ĐỀ\n" + de + "\n" + DAP_SO + LUAT
         + "\n(Số câu nhắc trong luật trên là của đề khác, chỉ áp dụng cách viết. Bài hình cũng KHÔNG dùng 'Suy ra', 'Do đó': dùng "
           "'nên', 'Vì … nên' hoặc xuống dòng.)\n" + VIEC)
    out = ROOT / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps({"id": VID, "model": "gemini-4-hydrogen-medium", "prompt": p, "files": [],
                               "schema": "scripts/gemini/schema/dap-an-kt-ch2-9c.json", "timeout": "1200s",
                               "meta": {"loai": "de-kiem-tra", "seed_dich": "lop-9/de-kiem-tra-giua-ki-2"}},
                              ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(ROOT))


# Sửa trình bày sau Gemini (tách dòng để điểm không rớt hàng); mỗi chuỗi phải khớp đúng 1 lần.
SUA_TAY = [
    ("Câu 2", r"(bài tập), điều kiện $x", r"(bài tập), $x"),
    ("Câu 2", r"làm được $x+2$ (bài tập) nên thời gian hoàn thành thực tế là", r"làm được $x+2$ (bài tập).[[br]]Thời gian hoàn thành thực tế là"),
    ("Câu 4.1", r"cạnh $a$ là $r=", r"cạnh $a$ là:[[br]]$r="),
    ("Câu 4.2", r"Nên $\triangle AHI", r"Vì vậy $\triangle AHI"),
    ("Câu 4.2", r"=90^\circ$, nên tứ giác $CMDN$ có ba góc vuông và là hình chữ nhật, hai đường chéo",
     r"=90^\circ$.[[br]]Tứ giác $CMDN$ có ba góc vuông nên là hình chữ nhật.[[br]]Hai đường chéo"),
]


def sua_tay(kq: dict) -> list[str]:
    loi = []
    for ma, cu, moi in SUA_TAY:
        c = next(c for c in kq["cau"] if c["ma"] == ma)
        if c["text"].count(cu) != 1:
            loi.append(f"{ma}: không khớp chỗ sửa {cu[:40]}")
        c["text"] = c["text"].replace(cu, moi)
    return loi


def hinh_kem(nhan: str) -> str:
    """Nhãn ý 2 và hình nằm chung một khối, không bị ngắt trang giữa hai thứ."""
    return (r"\par\noindent\begin{minipage}{\linewidth}\textbf{" + nhan + r"}\par\centering\adjustbox{max width=0.46\linewidth}{"
            + hinh_42() + r"}\end{minipage}\par ")


def soat(kq: dict) -> list[str]:
    cau, loi = {c["ma"]: c["text"] for c in kq["cau"]}, []
    for c, d in DIEM.items():
        t = cau.get(c, "")
        tong = sum(float(v.replace(",", ".")) for v in re.findall(r"\\textit\{\((\d+(?:,\d+)?)đ\)\}", t))
        if abs(tong - d) > 1e-9:
            loi.append(f"barem {c}: {tong} ≠ {d}")
        gon = re.sub(r"\s|\\,|\\left|\\right|\\!", "", t).replace("{,}", ",").replace(r"\sqrt3", r"\sqrt{3}")
        gon = gon.replace(r"\dfrac13", r"\dfrac{1}{3}").replace(r"\dfrac12", r"\dfrac{1}{2}")
        loi += [f"{c} thiếu {k}" for k in THEN_CHOT[c] if k not in gon]
        if "Vậy" not in t:
            loi.append(f"{c} thiếu Vậy")
    for v in [kq["bieu_diem"], kq["tru_diem"], *cau.values()]:
        for pat in CAM:
            if (mm := re.search(pat, v)):
                loi.append(f"từ cấm /{pat}/ …{v[max(0, mm.start()-30):][:70]}")
    return loi


def ma_tran(kq: dict) -> dict:
    c = {k["ma"]: k["text"] for k in kq["cau"]}
    dong = "".join(f"{a} & {b} & {ch} & {mu} & {_d(d)} & {p} & {n} \\\\ \\hline\n" for a, b, ch, mu, d, p, n, _ in CAU)
    bang = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.1}\n\\begin{tabular}{|c|p{5.6cm}|c|c|c|c|p{3.6cm}|}\n\\hline\n"
            "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Chương} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} & "
            "\\textbf{Nguồn (đề giữa kì II)} \\\\ \\hline\n" + dong +
            f"\\multicolumn{{4}}{{|c|}}{{\\textbf{{TỔNG CỘNG}}}} & \\textbf{{10,0}} & \\textbf{{{sum(r[5] for r in CAU)}}} & \\\\ \\hline\n"
            "\\end{tabular}\\end{center}")
    muc = ["NB", "TH", "VD", "VDC"]
    hang = ""
    for ten, chs in [("Đại số chương VI", ["ĐS VI"]), ("Hình học chương IX", ["HH IX"]), ("Ôn kì I: chương III Đại số", ["ĐS III"]),
                     ("\\textbf{Tổng điểm}", ["ĐS VI", "HH IX", "ĐS III"])]:
        v = [sum(r[4] for r in CAU if r[2] in chs and r[3] == k) for k in muc]
        hang += f"{ten} & " + " & ".join(_d(i) if i else "0" for i in v) + f" & \\textbf{{{_d(sum(v))}}} \\\\ \\hline\n"
    bt = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.1}\n\\begin{tabular}{|l|c|c|c|c|c|}\n\\hline\n"
          "\\textbf{Mạch kiến thức} & \\textbf{NB} & \\textbf{TH} & \\textbf{VD} & \\textbf{VDC} & \\textbf{Tổng} \\\\ \\hline\n"
          + hang + "\\end{tabular}\\end{center}")
    ds = "[[br]]".join(f"\\textbf{{{r[0]})}} {r[7]}" for r in CAU if r[7] != "Chứng minh")
    return goi("ma-tran-va-dap-an-giua-ki-2-chinh-thuc", "Ma trận đề và đáp án — Giữa học kì II",
               "TÀI LIỆU GIÁO VIÊN • LỚP 9 • ĐỀ KIỂM TRA GIỮA HỌC KÌ II", [
        ("Ma trận đề", [
            para("\\textbf{Thời gian:} $90$ phút, thang điểm $10$, tự luận. \\textbf{Phạm vi:} chương VI (phương trình bậc hai, định lí Viète, "
                 "lập phương trình) và chương IX (đường tròn ngoại tiếp, đường tròn nội tiếp, tứ giác nội tiếp) SGK Toán 9 tập hai; một câu "
                 "rút gọn ôn kì I. \\textbf{Đề chuẩn về cấu trúc và điểm:} đề giữa kì II THCS Cầu Diễn (2025--2026)."),
            para(bang), para(bt)]),
        ("Đáp án Câu 1 và Câu 2", [para("\\textbf{CÂU 1 (2,0 điểm).}"), para(c["Câu 1"]), para("\\textbf{CÂU 2 (1,5 điểm).}"),
                                    para(c["Câu 2"])]),
        ("Đáp án Câu 3", [para("\\textbf{CÂU 3 (2,0 điểm).}"), para(c["Câu 3"])]),
        ("Đáp án Câu 4", [para("\\textbf{CÂU 4 (4,0 điểm).} \\textbf{Ý 1 (1,0 điểm).}"), para(c["Câu 4.1"]), para(hinh_kem("Ý 2 (3,0 điểm).") + c["Câu 4.2"])]),
        ("Đáp án Câu 5 và biểu điểm", [para("\\textbf{CÂU 5 (0,5 điểm).}"), para(c["Câu 5"]),
                                        para("\\textbf{Biểu điểm}[[br]]" + kq["bieu_diem"].replace("[[br]]", " $-$ ")), para("\\textbf{Lưu ý chấm}[[br]]" + kq["tru_diem"]),
                                        para("{\\small\\textbf{Chỗ đổi so với đề gốc}[[br]]" + "[[br]]".join(SUA_CHU) + "}")])])


def main() -> int:
    loi = kiem_dap_so()
    if not loi:
        print("SymPy SẠCH; 10 điểm;", sum(c[5] for c in CAU), "phút")
        ghi(D / "de-kiem-tra-giua-ki-2-chinh-thuc.json", to_de())
        if "--viec" in sys.argv:
            viec()
        if "--dap-an" in sys.argv:
            kq = nap_kq(XONG)
            print("ghi_chu:", kq.get("ghi_chu"))
            loi = sua_tay(kq) + soat(kq)
            if not loi:
                print("đáp án Gemini soát SẠCH")
                ghi(D / "de-kiem-tra-giua-ki-2-chinh-thuc.json", to_de({c["ma"]: c["text"] for c in kq["cau"]}))
                ghi(D / "ma-tran-va-dap-an-giua-ki-2-chinh-thuc.json", ma_tran(kq))
    for x in loi:
        print("✗", x)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
