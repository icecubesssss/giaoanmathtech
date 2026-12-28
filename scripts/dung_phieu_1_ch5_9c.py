#!/usr/bin/env python3
"""Dựng Phiếu 1 chương V Hình 9C (cung, hình quạt, hình vành khuyên; chỉ NB + TH) — luật 30/11, 16/12/2026.

Đề nguyên văn từ PHIEU[0] của scripts/khung_ch5_9c_luat_30_11.py (đã đối chiếu ảnh PDF nguồn), hình TikZ tính toạ độ ở đây;
CHỮ (lý thuyết, lời giải, ghi chú GV) do Gemini viết: scripts/gemini/viec_1612_p1_ch5_9c.py → storage/gemini/xong/p1ch5-1612-*.json.

  python3 scripts/dung_phieu_1_ch5_9c.py --kiem   # tính lại mọi đáp số
  python3 scripts/dung_phieu_1_ch5_9c.py --ghi    # ghép ra seed
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
GEM = REPO / "storage/gemini/xong"
OUT = REPO / ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/"
              "phieu-1-do-dai-cung-dien-tich-quat-vanh-khuyen.json")
MLG = r"{\sffamily\bfseries\color{brand}Lời giải}"
H = r"[[br]]\hspace*{1.4em}"


# ───────────────────────── hình (toạ độ tính) ─────────────────────────
def P(deg, r, c=(0, 0)):
    return f"({c[0] + r * math.cos(math.radians(deg)):.3f},{c[1] + r * math.sin(math.radians(deg)):.3f})"


def pic(*dong):
    return (r"\begin{tikzpicture}[line width=0.8pt, font=\small]" + "".join(dong) + r"\end{tikzpicture}")


def cham(*ps):
    return "".join(rf"\fill[ink] {p} circle (1.3pt);" for p in ps)


def nhan(p, chu, them="inner sep=1pt"):
    return rf"\node[{them}] at {p} {{{chu}}};"


def goc(a0, a1, r, chu=None, k=0.3):
    s = rf"\draw[brand] {P(a0, r)} arc ({a0}:{a1}:{r});"
    return s + (nhan(P((a0 + a1) / 2, r + k), chu, r"inner sep=0pt, font=\scriptsize") if chu else "")


def quat(R, a0, a1, A="$A$", B="$B$", chu_goc=None, chu_R=None, ca_tron=False, nen="brand!16", k=0.34, rg=0.42,
         o_vt=None, dau=0.27):
    """Hình quạt tâm O, cung từ a0 tới a1 (ngược chiều kim đồng hồ: điểm cuối a1 là A, điểm đầu a0 là B)."""
    d = [rf"\fill[{nen}] (0,0) -- {P(a0, R)} arc ({a0}:{a1}:{R}) -- cycle;"]
    d.append(rf"\draw[ink] (0,0) circle ({R});" if ca_tron else "")
    d.append(rf"\draw[ink] {P(a1, R)} -- (0,0) -- {P(a0, R)};\draw[ink, line width=1.3pt] {P(a0, R)} arc ({a0}:{a1}:{R});")
    d.append(goc(a0, a1, rg, chu_goc, k))
    d.append(cham("(0,0)", *([P(a1, R)] if A else []), *([P(a0, R)] if B else [])))
    d.append(nhan(o_vt or P((a0 + a1) / 2 + 180, 0.27), "$O$"))
    d += [nhan(P(a1, R + dau), A)] if A else []
    d += [nhan(P(a0, R + dau), B)] if B else []
    if chu_R:   # ghi phía ngoài bán kính OB
        t = math.radians(a0)
        x, y = R / 2 * math.cos(t), R / 2 * math.sin(t)
        n = (math.sin(t), -math.cos(t))
        e = 0.2 + 0.28 * abs(n[0])
        d.append(nhan(f"({x + e * n[0]:.3f},{y + e * n[1]:.3f})", chu_R, r"inner sep=0pt, font=\scriptsize"))
    return pic(*d)


def vanh(R, r, chu_R=None, chu_r=None, mau="brand!16", gR=35, gr=145, duong_kinh=False, A=None, them=""):
    d = [rf"\fill[{mau}, even odd rule] (0,0) circle ({R}) (0,0) circle ({r});",
         rf"\draw[ink] (0,0) circle ({R});\draw[ink] (0,0) circle ({r});"]
    s = r"inner sep=0.8pt, font=\scriptsize, fill=white, fill opacity=0.85, text opacity=1"
    if duong_kinh:
        d.append(rf"\draw[brand, <->, >=stealth] {P(180, r)} -- {P(0, r)};" + nhan("(0,0.2)", chu_r, r"inner sep=0pt, font=\scriptsize"))
        y = -R - 0.22
        d.append(rf"\draw[ink, thin, densely dotted] (-{R},0) -- (-{R},{y:.3f}) ({R},0) -- ({R},{y:.3f});"
                 rf"\draw[brand, <->, >=stealth] (-{R},{y:.3f}) -- ({R},{y:.3f});"
                 + nhan(f"(0,{y - 0.2:.3f})", chu_R, r"inner sep=0pt, font=\scriptsize"))
    else:
        if chu_R:
            d.append(rf"\draw[ink] (0,0) -- {P(gR, R)};" + nhan(P(gR, (R + r) / 2 if R - r > 0.75 else R + 0.36), chu_R,
                                                                  s if R - r > 0.75 else r"inner sep=0pt, font=\scriptsize"))
        if chu_r:
            d.append(rf"\draw[ink] (0,0) -- {P(gr, r)};" + nhan(P(gr, r / 2), chu_r, s.replace("0.85", "1")))
        d.append(cham("(0,0)") + nhan("(0,-0.24)", "$O$"))
    return pic(*d, them)


def tron(R, chu, dk=True):
    """Hình tròn có đường kính (hoặc bán kính) ghi số đo."""
    d = [rf"\fill[brand!12] (0,0) circle ({R});\draw[ink] (0,0) circle ({R});"]
    d.append(rf"\draw[ink] (-{R},0) -- ({R},0);" if dk else rf"\draw[ink] (0,0) -- ({R},0);")
    d.append(cham("(0,0)") + nhan("(0,-0.24)", "$O$") + nhan(f"({0 if dk else R / 2},0.2)", chu, r"inner sep=0pt, font=\scriptsize"))
    return pic(*d)


def conlac(R, g, chu_R, chu_g, vat=0.1):
    """Con lắc treo ở O, dây dài R, biên A (trái), B (phải), góc AOB = g độ."""
    a, b = 270 - g / 2, 270 + g / 2
    d = [r"\draw[ink, line width=1.4pt] (-0.75,0) -- (0.75,0);",
         rf"\draw[ink, dashed] {P(a, R)} -- (0,0) -- {P(b, R)};",
         rf"\draw[brand, line width=1.3pt] {P(a, R)} arc ({a}:{b}:{R});",
         rf"\draw[ink] (0,0) -- (0,-{R});\fill[ink] (0,-{R}) circle ({vat + 0.03});",
         goc(a, b, 0.5), nhan(f"({0.5 * math.tan(math.radians(g / 2)) + 0.33:.3f},-0.5)", chu_g, r"inner sep=0pt, font=\scriptsize"),
         "".join(rf"\draw[ink, fill=white] {P(x, R)} circle ({vat});" for x in (a, b)),
         nhan("(0,0.22)", "$O$"), nhan(P(a, R + 0.32), "$A$"), nhan(P(b, R + 0.32), "$B$")]
    t = math.radians(a)
    x, y = R / 2 * math.cos(t), R / 2 * math.sin(t)
    d.append(nhan(f"({x - 0.42:.3f},{y + 0.08:.3f})", chu_R, r"inner sep=0pt, font=\scriptsize"))
    return pic(*d)


def quat_giay(R, r, a0, a1, nan, chu_R=None, chu_goc=None, chu_giay=None, chu_r=None):
    """Quạt giấy: phần giấy từ r tới R, nan quạt từ O."""
    d = [rf"\fill[brand!16] {P(a0, r)} -- {P(a0, R)} arc ({a0}:{a1}:{R}) -- {P(a1, r)} arc ({a1}:{a0}:{r}) -- cycle;"]
    for i in range(1, nan):
        a = a0 + (a1 - a0) * i / nan
        d.append(rf"\draw[ink!45, line width=0.4pt] (0,0) -- {P(a, R)};")
    d.append(rf"\draw[ink] {P(a0, R)} arc ({a0}:{a1}:{R});\draw[ink, line width=0.5pt] {P(a0, r)} arc ({a0}:{a1}:{r});"
             rf"\draw[ink] {P(a1, R)} -- (0,0) -- {P(a0, R)};")
    d.append(cham("(0,0)") + nhan("(-0.2,-0.2)" if chu_R else "(0,-0.24)", "$O$"))
    s = r"inner sep=1pt, font=\scriptsize, fill=white"
    if chu_goc:
        d.append(goc(a0, a1, 0.3) + nhan(P((a0 + a1) / 2, 0.56), chu_goc, s))
    t = math.radians(a0)
    if chu_R:   # đường kích thước song song OB, lệch ra ngoài
        n = (math.sin(t) * 0.22, -math.cos(t) * 0.22)
        x, y = R * math.cos(t), R * math.sin(t)
        d.append(rf"\draw[brand, <->, >=stealth] ({n[0]:.3f},{n[1]:.3f}) -- ({x + n[0]:.3f},{y + n[1]:.3f});")
        d.append(nhan(f"({x / 2 + n[0] * 2.1 + 0.12:.3f},{y / 2 + n[1] * 2.1:.3f})", chu_R, r"inner sep=0pt, font=\scriptsize"))
    if chu_giay:
        d.append(rf"\draw[brand, <->, >=stealth] (-{R},-0.2) -- (-{r},-0.2);"
                 + nhan(f"({-(R + r) / 2:.3f},-0.42)", chu_giay, r"inner sep=0pt, font=\scriptsize"))
    return pic(*d)


def khan(R, r, chu_ban, chu_ru):
    """Khăn bàn nhìn từ trên xuống: mặt bàn bán kính r, khăn bán kính R."""
    d = [rf"\fill[brand!16, even odd rule] (0,0) circle ({R}) (0,0) circle ({r});"
         rf"\draw[ink] (0,0) circle ({R});\draw[ink] (0,0) circle ({r});",
         rf"\draw[ink] (-{r},0) -- ({r},0);", cham("(0,0)"), nhan("(0,-0.24)", "$O$"),
         nhan("(0,0.2)", chu_ban, r"inner sep=0pt, font=\scriptsize")]
    if chu_ru:
        d.append(rf"\draw[brand, line width=1.1pt] ({r},0) -- ({R},0);" + cham(f"({r},0)", f"({R},0)")
                 + nhan(f"({R + 0.45:.3f},0)", chu_ru, r"inner sep=0pt, font=\scriptsize"))
    return pic(*d)


def rong_roc():
    R, a, b = 1.2, 162, 18
    ta, tb = math.radians(a), math.radians(b)
    L = 1.5     # dây rời bánh xe theo tiếp tuyến tại A, B (hướng xuống)
    A, B = (R * math.cos(ta), R * math.sin(ta)), (R * math.cos(tb), R * math.sin(tb))
    ea = (A[0] - L * math.sin(ta), A[1] + L * math.cos(ta))
    eb = (B[0] + L * math.sin(tb), B[1] - L * math.cos(tb))
    return pic(rf"\draw[ink] (0,0) circle ({R});",
               rf"\draw[brand, line width=1.6pt] ({ea[0]:.3f},{ea[1]:.3f}) -- {P(a, R)} arc ({a}:{b}:{R}) -- ({eb[0]:.3f},{eb[1]:.3f});",
               rf"\draw[ink, dashed] {P(a, R)} -- (0,0) -- {P(b, R)};", goc(b, a, 0.3, r"$144^\circ$", 0.22),
               cham("(0,0)", P(a, R), P(b, R)), nhan("(0,-0.24)", "$O$"), nhan(P(a, R + 0.3), "$A$"), nhan(P(b, R + 0.3), "$B$"))


def long_den():
    R, r, g = 1.35, 1.35 * 0.9 / 1.2, -40
    return pic(rf"\fill[brand!16, even odd rule] (0,0) circle ({R}) (0,0) circle ({r:.4f});",
               rf"\draw[ink] (0,0) circle ({R});\draw[ink] (0,0) circle ({r:.4f});\draw[ink] {P(180 + g, R)} -- {P(g, R)};",
               cham("(0,0)", P(g, R), P(180 + g, R), P(g, r), P(180 + g, r)), nhan("(-0.16,-0.18)", "$O$"),
               nhan(P(180 + g, R + 0.25), "$C$"), nhan(P(g, R + 0.25), "$D$"),
               nhan(P(180 + g + 17, r - 0.22), "$A$"), nhan(P(g + 17, r - 0.22), "$B$"))


def h_duong_tron():
    R = 1.4
    return pic(rf"\draw[ink] (0,0) circle ({R});\draw[ink] {P(200, R)} -- {P(20, R)};\draw[ink] (0,0) -- {P(100, R)};",
               rf"\draw[ink] {P(235, R)} -- {P(320, R)};",
               cham("(0,0)", P(200, R), P(20, R), P(100, R), P(235, R), P(320, R)),
               nhan("(0.1,-0.24)", "$O$"), nhan(P(100, R + 0.27), "$M$"), nhan(P(200, R + 0.27), "$A$"),
               nhan(P(20, R + 0.27), "$B$"), nhan(P(235, R + 0.27), "$C$"), nhan(P(320, R + 0.27), "$D$"),
               nhan("(0.08,0.75)", "$R$", r"inner sep=0pt, font=\scriptsize"))


def h_goc_o_tam():
    R, a0, a1 = 1.4, -15, 65
    return pic(rf"\draw[ink] (0,0) circle ({R});\draw[brand, line width=1.7pt] {P(a0, R)} arc ({a0}:{a1}:{R});",
               rf"\draw[ink] {P(a1, R)} -- (0,0) -- {P(a0, R)};", goc(a0, a1, 0.4, r"$n^\circ$", 0.26),
               cham("(0,0)", P(a0, R), P(a1, R)), nhan("(-0.2,-0.16)", "$O$"), nhan(P(a1, R + 0.27), "$A$"),
               nhan(P(a0, R + 0.27), "$B$"), nhan(P(25, R + 0.25), "$m$", r"inner sep=0pt, font=\scriptsize"),
               nhan(P(205, R + 0.25), "$n$", r"inner sep=0pt, font=\scriptsize"))


def h_pizza():
    R = 1.45
    d = [rf"\fill[orange!22] (0,0) circle ({R});\fill[brand!28] (0,0) -- {P(0, R)} arc (0:45:{R}) -- cycle;",
         rf"\draw[ink, line width=1.3pt] (0,0) circle ({R});"]
    d += [rf"\draw[ink] {P(a, R)} -- {P(a + 180, R)};" for a in (0, 45, 90, 135)]
    d += [rf"\fill[red!55] {P(a + 22.5, 0.98)} circle (0.11);" for a in range(45, 360, 45)]
    return pic(*d, cham("(0,0)"))


SMALL = r"\scriptsize"
# hình đứng trong thẻ lý thuyết
HINH_THE = {
    1: (h_duong_tron(), r"Bán kính $OM$, đường kính $AB$, dây $CD$"),
    2: (h_goc_o_tam(), r"Góc ở tâm $\widehat{AOB}$ chắn cung nhỏ $AmB$"),
    3: (quat(1.4, 20, 110, chu_goc=r"$n^\circ$", chu_R="$R$", ca_tron=True, nen="white",
             o_vt="(-0.18,-0.2)").replace(r"\end{tikzpicture}", nhan(P(65, 1.62), "$l$") + r"\end{tikzpicture}"),
        r"Cung $AB$ có số đo $n^\circ$, độ dài $l$"),
    4: (quat(1.4, 20, 110, chu_goc=r"$n^\circ$", chu_R="$R$", ca_tron=True, o_vt="(-0.18,-0.2)"),
        r"Hình quạt tròn $OAB$ (phần tô màu)"),
    5: (vanh(1.5, 0.8, "$R$", "$r$", gR=40, gr=150), r"Hình vành khuyên (phần tô màu)"),
}


# ───────────────────────── câu của khung ─────────────────────────
def _b(so, muc, ma, dang, nguon, de, dap, hinh=None, hinh_gv=None, opt=None, yc="", rong=None):
    return dict(nhan=f"Bài {so}.", so=so, muc=muc, ma=ma, dang=dang, nguon=nguon, de=de, dap=dap, hinh=hinh, hinh_gv=hinh_gv,
                opt=opt, yc=yc, rong=rong, tier="onclass" if so <= 11 else "btvn")


def cm(x, u="cm"):
    return rf"${x}$ {u}"


BAI = [
    _b(1, "NB", "stk-b14-I-C19-tr59", "NB1", "Sách “Hình học 9 -- Chương 5: Đường tròn” (Trương Ngọc Vỹ), Bài 14, Phần I, Câu 19",
       r"Cho đường tròn $(O)$ như Hình 1, biết số đo $\wideparen{AmB} = 65^\circ$. Số đo góc ở tâm $AOB$ là:", "A",
       hinh=pic(r"\draw[ink] (0,0) circle (1.3);", rf"\draw[ink] {P(212, 1.3)} -- (0,0) -- {P(277, 1.3)};",
                cham("(0,0)", P(212, 1.3), P(277, 1.3)), nhan("(0.06,0.24)", "$O$"), nhan(P(212, 1.57), "$A$"),
                nhan(P(277, 1.57), "$B$"), nhan(P(244.5, 1.53), "$m$", r"inner sep=0pt, font=\scriptsize")),
       opt=[r"$65^\circ$", r"$130^\circ$", r"$35^\circ$", r"$25^\circ$"],
       yc="cung nhỏ AmB bị chắn bởi góc ở tâm AOB nên góc AOB bằng số đo cung AmB", rong="0.26"),
    _b(2, "NB", "gk2-mai-dich-2025-4-1/a", "NB2", "GK2 THCS Mai Dịch, 2025--2026, Bài 4.1a",
       r"Bạn Nam đi học từ nhà đến trường bằng chiếc xe đạp có đường kính bánh xe là $700$ mm. Biết rằng hai bánh xe bằng nhau. "
       r"Tính chu vi của một bánh xe.", r"$700\pi$ mm", hinh_gv=tron(1.2, "$700$ mm"),
       yc=r"dùng C = πd; đề không cho giá trị của π nên để kết quả 700π (mm), thêm '≈ 2199 (mm)' ở cùng dòng tính"),
    _b(3, "NB", "ck1-hai-ba-trung-2024-IV1", "NB3", r"HK1 Phòng GD\&ĐT Hai Bà Trưng, 2024--2025, Bài IV.1",
       r"Một con lắc di chuyển từ vị trí $A$ đến vị trí $B$ (Hình 2). Tính độ dài quãng đường $AB$ mà con lắc di chuyển, biết rằng "
       r"sợi dây $OA$ có chiều dài bằng $1{,}2$ mét và số đo góc $AOB$ bằng $60^\circ$ (lấy $\pi \approx 3{,}14$, sợi dây không giãn "
       r"trong quá trình di chuyển).", r"$\approx 1{,}256$ m", hinh=conlac(1.9, 60, r"$1{,}2$ m", r"$60^\circ$"),
       yc="R = OA = 1,2 m, n = 60; l = 60/180·π·1,2 = 0,4π ≈ 1,256 (m)", rong="0.26"),
    _b(4, "NB", "ck1-trung-vuong-III/1", "NB4", "HK1 THCS Trưng Vương, 2025--2026, Bài III.1",
       r"Một chiếc đồng hồ quả lắc có thanh treo con lắc dài $60$ cm. Khi hoạt động ổn định, đầu con lắc dao động qua lại trên một mặt "
       r"phẳng và quét nên một cung tròn có tâm là điểm treo con lắc với góc ở tâm là $30^\circ$ (Hình 3). Tính độ dài quãng đường con "
       r"lắc di chuyển từ điểm $A$ đến điểm $B$ (lấy $\pi \approx 3{,}14$).", r"$\approx 31{,}4$ cm",
       hinh=conlac(2.1, 30, "$60$ cm", r"$30^\circ$"), yc="R = 60 cm, n = 30; l = 10π ≈ 31,4 (cm)", rong="0.24"),
    _b(5, "NB", "ck1-ban-mai-2024-6a", "NB5", "HK1 Ban Mai School, 2024--2025, mã 001, Bài 6a",
       r"Tính diện tích hình quạt tròn có bán kính $4$ cm và số đo cung là $72^\circ$ (lấy $\pi \approx 3{,}14$ và làm tròn kết quả đến "
       r"hàng phần trăm).", r"$\approx 10{,}05$ cm$^2$", hinh_gv=quat(1.4, 20, 92, None, None, r"$72^\circ$", "$4$ cm"),
       yc="S = 72/360·π·4² = 3,2π ≈ 10,05 (cm²)"),
    _b(6, "NB", "ck1-nguyen-du-2025-4.1/a", "NB6", "HK1 THCS Nguyễn Du, 2025--2026, Bài 4.1a",
       r"Một chiếc quạt giấy đang xòe ra có dạng của một hình quạt tròn với bán kính $25$ cm và góc tạo bởi hai thanh nan ngoài cùng của "
       r"chiếc quạt là $150^\circ$ (Hình 5). Cho $\pi \approx 3{,}14$. Tính diện tích của chiếc quạt (làm tròn kết quả đến hàng đơn vị).",
       r"$\approx 818$ cm$^2$", hinh=quat_giay(1.9, 0.76, 15, 165, 10, "$25$ cm", r"$150^\circ$"),
       yc="S = 150/360·π·25² ≈ 818 (cm²)", rong="0.32"),
    _b(7, "NB", "stk-b15-I-C16-tr158", "NB7", "Sách “Hình học 9 -- Chương 5: Đường tròn” (Trương Ngọc Vỹ), Bài 15, Phần I, Câu 16; "
       "sách in phương án D trùng phương án A, đã đổi D",
       r"Công thức tính diện tích hình vành khuyên tạo bởi hai đường tròn đồng tâm có bán kính $R$ và $r$ (với $R > r$) là", "A",
       opt=[r"$S_v = \pi(R^2 - r^2)$", r"$S_v = \pi(r^2 - R^2)$", r"$S_v = \pi(R - r)^2$", r"$S_v = \pi(R^2 + r^2)$"],
       yc="diện tích hình tròn lớn trừ diện tích hình tròn nhỏ: πR² − πr² = π(R² − r²)"),
    _b(8, "NB", "ck1-phuc-dong-IV1", "NB8", "HK1 THCS Phúc Đồng, 2025--2026, Bài IV.1",
       r"Mặt đĩa CD (Hình 6) có dạng hình vành khuyên, giới hạn bởi hai đường tròn có bán kính lần lượt $1{,}5$ cm và $6$ cm. Cho "
       r"$\pi \approx 3{,}14$. Hỏi hình vành khuyên có diện tích bằng bao nhiêu centimét vuông (làm tròn kết quả đến hàng đơn vị)?",
       r"$\approx 106$ cm$^2$", hinh=vanh(1.6, 0.4, "$6$ cm", None, gR=35,
                                          them=r"\draw[ink] (0,0) -- " + P(145, 0.4) + ";" + nhan(P(145, 0.82), r"$1{,}5$ cm", r"inner sep=0.8pt, font=\scriptsize")),
       yc="S = π(6² − 1,5²) = 33,75π ≈ 106 (cm²)", rong="0.26"),
    _b(9, "TH", "v10-tho-loc-3-2025-IV1", "TH1", "Thi thử vào 10 lần 3 THCS Thọ Lộc, 2025--2026, Bài IV.1",
       r"Một công viên có dạng một hình quạt tròn $OAB$ giới hạn bởi hai bán kính $OA$, $OB$ sao cho $OA = 50$ m, "
       r"$\widehat{AOB} = 72^\circ$ (lấy $\pi \approx 3{,}14$ và các kết quả làm tròn $2$ chữ số thập phân).[[br]]"
       r"a) [TH] Nếu người ta làm hàng rào xung quanh công viên thì hàng rào có chiều dài là bao nhiêu?[[br]]"
       r"b) [TH] Người ta trồng cỏ trong công viên với diện tích bằng $30\%$ diện tích công viên. Tính diện tích trồng cỏ trong công viên.",
       r"a) $\approx 162{,}80$ m; b) $\approx 471{,}00$ m$^2$", hinh_gv=quat(1.6, 54, 126, chu_goc=r"$72^\circ$", chu_R="$50$ m"),
       yc="a) cung AB: 72/180·π·50 = 20π (m); hàng rào = OA + OB + cung = 50 + 50 + 20π ≈ 162,80 (m). b) diện tích công viên "
          "72/360·π·50² = 500π (m²); diện tích trồng cỏ 30%·500π = 150π ≈ 471,00 (m²). Không làm tròn ở bước giữa"),
    _b(10, "TH", "gk2-mai-dich-2024-4.1", "TH2", "GK2 THCS Mai Dịch, 2024--2025, Bài 4.1",
       r"[TH] Một chiếc quạt giấy khi xòe ra có dạng nửa hình tròn bán kính $2{,}2$ dm. Tính diện tích phần giấy của chiếc quạt, biết rằng "
       r"khi gấp lại, phần giấy có chiều dài khoảng $1{,}6$ dm (làm tròn kết quả đến hàng phần trăm của dm$^2$).",
       r"$\approx 7{,}04$ dm$^2$", hinh_gv=quat_giay(1.87, 0.51, 0, 180, 12, r"$2{,}2$ dm", None, r"$1{,}6$ dm"),
       yc="phần giấy là nửa hình vành khuyên, bán kính ngoài R = 2,2 dm, bán kính trong r = 2,2 − 1,6 = 0,6 (dm); "
          "S = 1/2·π(2,2² − 0,6²) = 2,24π ≈ 7,04 (dm²). Đề không cho π ≈ 3,14 nên bấm π trên máy tính"),
    _b(11, "TH", "ck1-tan-trieu-41", "TH3", "HK1 THCS Tân Triều, 2025--2026, Câu 4.1",
       r"[TH] Một công viên có hồ nước hình tròn với bán kính $50$ m. Xung quanh hồ, người ta xây một lối đi hình vành khăn có chiều rộng "
       r"$5$ m. Tính diện tích hồ nước và diện tích lối đi (lấy $\pi \approx 3{,}14$ và kết quả làm tròn đến hàng đơn vị).",
       r"hồ $\approx 7850$ m$^2$; lối đi $\approx 1649$ m$^2$",
       hinh_gv=khan(1.54, 1.4, "", "$5$ m").replace(r"\draw[ink] (-1.4,0) -- (1.4,0);", r"\draw[ink] (0,0) -- (1.4,0);")
       .replace(r"at (0,0.2) {}", r"at (0.7,0.2) {$50$ m}"),
       yc="diện tích hồ π·50² = 2500π ≈ 7850 (m²); lối đi là hình vành khuyên bán kính trong 50 m, bán kính ngoài 50 + 5 = 55 (m); "
          "S = π(55² − 50²) = 525π ≈ 1649 (m²)"),
    _b(12, "NB", "gk2-nhat-tan-2025-IV1/a", "NB9", "GK2 THCS Nhật Tân, 2025--2026, Bài IV.1a",
       r"Một chiếc bàn hình tròn được ghép bởi hai nửa hình tròn có đường kính $AB = 1{,}2$ m (lấy $\pi \approx 3{,}14$ và kết quả làm tròn "
       r"đến chữ số thập phân thứ hai). Tính diện tích mặt bàn.", r"$\approx 1{,}13$ m$^2$",
       hinh_gv=tron(1.2, r"$1{,}2$ m").replace(r"\end{tikzpicture}", cham("(-1.2,0)", "(1.2,0)") + nhan("(-1.45,0)", "$A$")
                                              + nhan("(1.45,0)", "$B$") + r"\end{tikzpicture}"),
       yc="mặt bàn là hình tròn bán kính R = 1,2 : 2 = 0,6 (m); S = π·0,6² = 0,36π ≈ 1,13 (m²)"),
    _b(13, "NB", "ctst9-tr101-2", "NB10", "SGK Toán 9 CTST tập 1, Chương 5, Thực hành 1, tr.99",
       r"Tính độ dài cung $72^\circ$ của một đường tròn có bán kính $25$ cm.", r"$10\pi \approx 31{,}42$ cm",
       hinh_gv=quat(1.4, 20, 92, None, None, r"$72^\circ$", "$25$ cm", nen="white"),
       yc="l = 72/180·π·25 = 10π ≈ 31,42 (cm) (bấm π trên máy tính, làm tròn đến hàng phần trăm)"),
    _b(14, "NB", "tl-6-19", "NB11", "Tài liệu MathTech, Bài 15, phần Hình quạt tròn, Bài 1 (cũng là SGK KNTT, Bài 5.10)",
       r"Tính diện tích của hình quạt tròn bán kính $4$ cm, ứng với cung $36^\circ$.", r"$1{,}6\pi \approx 5{,}03$ cm$^2$",
       hinh_gv=quat(1.4, 20, 56, None, None, r"$36^\circ$", "$4$ cm", rg=0.55, o_vt="(-0.24,-0.1)"),
       yc="S = 36/360·π·4² = 1,6π ≈ 5,03 (cm²) (bấm π trên máy tính, làm tròn đến hàng phần trăm)"),
    _b(15, "NB", "ck1-phan-dinh-giot-2024-IV1", "NB12", "HK1 THCS Phan Đình Giót, 2024--2025, Bài IV.1",
       r"Một bồn hoa trong công viên có dạng hình vành khăn (tô đậm như Hình 10) người ta muốn trồng hoa bên trong phần tô đậm. Tính diện "
       r"tích phần trồng hoa, biết rằng bán kính đường tròn lớn là $12$ m và bán kính đường tròn nhỏ là $10$ m.", r"$44\pi$ m$^2$",
       hinh=vanh(1.5, 1.25, "$12$ m", "$10$ m", mau="brand!45", gR=35, gr=150),
       yc="S = π(12² − 10²) = 44π ≈ 138,23 (m²); đề không cho π nên kết quả 44π, kèm giá trị gần đúng bấm π trên máy tính", rong="0.26"),
    _b(16, "NB", "ck1-cau-dien-41/b", "NB13", "HK1 THCS Cầu Diễn, 2025--2026, Câu 4.1b",
       r"Người ta muốn dùng một chiếc khăn trải bàn hình tròn có đường kính $160$ cm để phủ lên một chiếc bàn hình tròn có đường kính là "
       r"$108$ cm. Tính diện tích phần khăn rủ xuống khỏi mép bàn (lấy $\pi \approx 3{,}14$ và làm tròn đến số thập phân thứ nhất).",
       r"$\approx 10939{,}8$ cm$^2$", hinh_gv=vanh(1.5, 1.0125, "$160$ cm", "$108$ cm", duong_kinh=True),
       yc="bán kính khăn 160 : 2 = 80 (cm), bán kính mặt bàn 108 : 2 = 54 (cm); S = π(80² − 54²) = 3484π ≈ 10939,8 (cm²)"),
    _b(17, "TH", "ck2-phucloi-2024-4.1", "TH4", "HK2 THCS Phúc Lợi, 2024--2025, mã 901, Bài 4.1",
       r"[TH] Bánh xe của một ròng rọc có dạng hình tròn tâm $O$ với chu vi là $460$ mm. Dây Curoa (Courroie) bao bánh xe theo cung $AB$. "
       r"Tính độ dài phần dây Curoa bao bánh xe theo cung $AB$, biết $\widehat{AOB} = 144^\circ$.", r"$184$ mm", hinh_gv=rong_roc(),
       yc="C = 2πR = 460 (mm); l = 144/180·πR = 144/360·2πR = 144/360·460 = 184 (mm). Không cần tính R"),
    _b(18, "TH", "gk2-ngoc-lam-2025-T901-IV1", "TH5", "GK2 THCS Ngọc Lâm, 2025--2026, mã T901, Bài IV.1",
       r"Một phần bánh pizza có dạng hình quạt tròn với đường kính $30$ cm, góc ở tâm là $45^\circ$ (lấy $\pi \approx 3{,}14$ và làm tròn kết "
       r"quả đến hàng đơn vị).[[br]]\parbox[t]{0.48\linewidth}{a) [TH] Tính độ dài cung tròn của miếng pizza.}\hfill"
       r"\parbox[t]{0.48\linewidth}{b) [TH] Tính diện tích của miếng pizza.}", r"a) $\approx 12$ cm; b) $\approx 88$ cm$^2$",
       hinh_gv=quat(1.6, 67.5, 112.5, None, None, r"$45^\circ$", "$15$ cm", rg=0.5),
       yc="bán kính R = 30 : 2 = 15 (cm); a) l = 45/180·π·15 = 3,75π ≈ 12 (cm); b) S = 45/360·π·15² = 28,125π ≈ 88 (cm²), "
          "không lấy kết quả đã làm tròn ở ý a để tính ý b"),
    _b(19, "TH", "v10-chuong-my-l4-2025-IV1/b", "TH6", r"Thi thử vào 10 lần 4 Phòng GD\&ĐT Chương Mỹ, 2025--2026, Bài IV.1b",
       r"[TH] Long đen, hay còn gọi là vòng đệm, là một chi tiết cơ khí có dạng $2$ hình tròn đồng tâm, có lỗ ở giữa. Phần lỗ ở giữa là hình "
       r"tròn có đường kính $AB = 1{,}8$ cm. Viền ngoài của long đen là hình tròn có đường kính $CD = 2{,}4$ cm. Tính diện tích một bề mặt "
       r"long đen (làm tròn kết quả với độ chính xác $0{,}005$).", r"$\approx 1{,}98$ cm$^2$", hinh_gv=long_den(),
       yc="bán kính ngoài R = 2,4 : 2 = 1,2 (cm), bán kính trong r = 1,8 : 2 = 0,9 (cm); S = π(1,2² − 0,9²) = 0,63π ≈ 1,98 (cm²) "
          "(độ chính xác 0,005 nghĩa là làm tròn đến hàng phần trăm)"),
]

VIDU = [
    dict(so=1, truoc=5, muc="NB", ma="gk2-phan-dinh-giot-2024-4.1/a", nguon="GK2 THCS Phan Đình Giót, 2024--2025, Bài 4.1a", hinh_so=4,
         de=r"Hình quạt tô màu ở Hình 4 có bán kính bằng $2$ dm và góc ở tâm bằng $150^\circ$. Tính diện tích của hình quạt đó.",
         hinh=quat(1.5, 15, 165, None, None, r"$150^\circ$", "$2$ dm"), dap="5π/3 (dm²) ≈ 5,24 (dm²)",
         yc="nêu R = 2 dm, n = 150; viết công thức S_q = n/360·πR²; thay số; kết quả để 5π/3 (dm²), đề không yêu cầu làm tròn"),
    dict(so=2, truoc=9, muc="TH", ma="gk2-nam-tu-liem-2025-IV1", nguon="GK2 THCS Nam Từ Liêm, 2025--2026, Bài IV.1", hinh_so=7,
         de=r"Một gia đình xây một bồn cây hình tròn có bán kính $OA$ là $15$ m (Hình 7). Phần quạt tròn $AOB$ (phần tô màu) với "
            r"$\widehat{AOB} = 120^\circ$ được dùng để trồng hoa. Phần còn lại của hình tròn (phần không tô màu) dùng để lát gạch (lấy "
            r"$\pi \approx 3{,}14$, các kết quả làm tròn đến hàng phần mười).[[br]]"
            r"a) Chủ nhà làm hàng rào xung quanh phần trồng hoa (bao gồm cung tròn $AB$, $2$ bán kính $OA$, $OB$). Tính chiều dài hàng rào.[[br]]"
            r"b) Tính diện tích phần lát gạch.",
         hinh=quat(1.45, 30, 150, chu_goc=r"$120^\circ$", chu_R="$15$ m", ca_tron=True), dap="a) ≈ 61,4 m; b) ≈ 471,0 m²",
         yc="a) độ dài cung AB: 120/180·π·15 = 10π (m); hàng rào OA + OB + l = 15 + 15 + 10π ≈ 61,4 (m). b) diện tích bồn cây π·15² = 225π (m²); "
            "diện tích phần trồng hoa 120/360·π·15² = 75π (m²); phần lát gạch 225π − 75π = 150π ≈ 471,0 (m²)"),
    dict(so=3, truoc=10, muc="TH", ma="v10-thai-thinh-2026-IV1", nguon="Thi thử vào 10 THCS Thái Thịnh, 2026--2027, Câu IV.1", hinh_so=8,
         de=r"Một chiếc long đen (vòng đệm) bằng sắt có bề mặt là một hình vành khuyên. Tính diện tích bề mặt (một mặt) của chiếc long đen này "
            r"biết rằng đường kính của hai đường tròn đồng tâm lần lượt là $4$ cm và $6$ cm (Hình 8) (với $\pi \approx 3{,}14$).",
         hinh=vanh(1.5, 1.0, "$6$ cm", "$4$ cm", duong_kinh=True), dap="≈ 15,7 cm²",
         yc="bán kính đường tròn lớn R = 6 : 2 = 3 (cm); bán kính đường tròn nhỏ r = 4 : 2 = 2 (cm); S = π(R² − r²) = π(3² − 2²) = 5π ≈ 15,7 (cm²)"),
    dict(so=4, truoc=11, muc="TH", ma="ck1-ngoc-lam-IV1/b", nguon="HK1 THCS Ngọc Lâm, 2025--2026, Bài IV.1b", hinh_so=9,
         de=r"Dùng một khăn vải hình tròn để phủ lên mặt bàn hình tròn, mặt bàn có đường kính $150$ cm (Hình 9). Biết phần khăn rủ xuống khỏi mép "
            r"bàn dài $20$ cm. Tính diện tích phần khăn rủ xuống khỏi mép bàn biết bề dày mặt bàn không đáng kể (lấy $\pi \approx 3{,}14$, "
            r"kết quả làm tròn đến hàng đơn vị).",
         hinh=khan(1.52, 1.2, "$150$ cm", "$20$ cm"), dap="≈ 10676 cm²",
         yc="bán kính mặt bàn r = 150 : 2 = 75 (cm); bán kính khăn R = 75 + 20 = 95 (cm); phần khăn rủ xuống là hình vành khuyên tạo bởi hai đường tròn "
            "đồng tâm bán kính 95 cm và 75 cm; S = π(95² − 75²) = 3400π ≈ 10676 (cm²)"),
]


def kiem():
    p, pi = 3.14, math.pi
    cung = lambda n, R, q=p: n / 180 * q * R
    qt = lambda n, R, q=p: n / 360 * q * R * R
    vk = lambda R, r, q=p: q * (R * R - r * r)
    ds = [("B2", 700 * pi, 2199, 0), ("B3", cung(60, 1.2), 1.256, 3), ("B4", cung(30, 60), 31.4, 1), ("B5", qt(72, 4), 10.05, 2),
          ("B6", qt(150, 25), 818, 0), ("B8", vk(6, 1.5), 106, 0), ("B9a", 100 + cung(72, 50), 162.80, 2), ("B9b", .3 * qt(72, 50), 471, 2),
          ("B10", vk(2.2, .6, pi) / 2, 7.04, 2), ("B11 hồ", p * 2500, 7850, 0), ("B11 lối", vk(55, 50) + 1e-9, 1649, 0), ("B12", p * .36, 1.13, 2),
          ("B13", cung(72, 25, pi), 31.42, 2), ("B14", qt(36, 4, pi), 5.03, 2), ("B15", vk(12, 10, pi), 138.23, 2), ("B16", vk(80, 54), 10939.8, 1),
          ("B17", 144 / 360 * 460, 184, 0), ("B18a", cung(45, 15), 12, 0), ("B18b", qt(45, 15), 88, 0), ("B19", vk(1.2, .9, pi), 1.98, 2),
          ("V1", qt(150, 2, pi), 5.24, 2), ("V2a", 30 + cung(120, 15), 61.4, 1), ("V2b", p * 225 - qt(120, 15), 471, 1), ("V3", vk(3, 2), 15.7, 1),
          ("V4", vk(95, 75), 10676, 0)]
    for t, x, y, k in ds:
        assert abs(math.floor(x * 10 ** k + .5) / 10 ** k - y) < 1e-9, (t, x, y)
        print(f"{t}: {x:.5f} → {y}")


# ───────────────────────── ghép seed từ kết quả Gemini ─────────────────────────
SUA: dict[str, list[tuple[str, str]]] = {   # sửa tay sau khi soát: {"Bài 5.": [(cũ, mới)]}
    "Bài 9.": [("a) Độ dài cung $AB$ là:", "a) Áp dụng công thức tính độ dài cung tròn, độ dài cung $AB$ là:")],
    "Bài 10.": [("Phần giấy của chiếc quạt là", "Ta có phần giấy của chiếc quạt là")],
    "Bài 11.": [("Diện tích hồ nước là:", "Ta có diện tích hồ nước hình tròn là:")],
    "Bài 17.": [("Chu vi bánh xe là", "Ta có chu vi bánh xe là")],
    "Bài 18.": [("a) Bán kính miếng pizza là:", "a) Ta có bán kính miếng pizza là:")],
    "Bài 19.": [("Bán kính ngoài của long đen là:", "Ta có bán kính ngoài của long đen là:")],
}


def doc(id_):
    g = json.loads((GEM / f"{id_}.json").read_text(encoding="utf-8"))
    return g["ket_qua"]


def sach(s):
    s = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", s.strip())
    return re.sub(r"^(\[\[br\]\])+", "", s)


def canh(chu, hinh, cot=0.30, cap="", cao="3.2cm"):
    """Chữ trái, hình phải (đáp án GV, ví dụ)."""
    trai = 0.975 - cot
    c = rf"\par\vspace{{2pt}}{{\sffamily\scriptsize\itshape\color{{muted}}{cap}}}" if cap else ""
    return (rf"\par\noindent\begin{{minipage}}[t]{{{trai:.3f}\linewidth}}\vspace{{0pt}}{chu}\end{{minipage}}\hfill"
            rf"\begin{{minipage}}[t]{{{cot:.3f}\linewidth}}\vspace{{0pt}}\centering\adjustbox{{max width=\linewidth,max totalheight={cao}}}"
            rf"{{{hinh}}}{c}\end{{minipage}}\par\smallskip ")


def build_seed():
    a, b, c = (doc(f"p1ch5-1612-{x}") for x in "abc")
    LG = {x["label"].strip().rstrip(".") + ".": x["solution"] for x in b["bai"] + c["bai"]}
    VG = {x["label"].strip().rstrip("."): x["solution"] for x in a["vi_du"]}
    for f in sorted(GEM.glob("p1ch5-1612-sua*.json")):
        g = doc(f.stem)
        LG.update({x["label"].strip().rstrip(".") + ".": x["solution"] for x in g.get("bai", [])})
        VG.update({x["label"].strip().rstrip("."): x["solution"] for x in g.get("vi_du", [])})
        for k in ("the", "mo_man", "gv", "so_do", "meo"):
            if g.get(k):
                a[k] = g[k]
    for k, cap in SUA.items():
        d = LG if k in LG else VG
        for x, y in cap:
            assert x in d[k], (k, x)
            d[k] = d[k].replace(x, y)

    def problem(k):
        de = k["de"] if "[TH]" in k["de"] else f"[NB] {k['de']}"
        if "[[br]]" in de and k["muc"] == "TH" and not de.startswith("[TH]"):
            dau, duoi = de.split("[[br]]", 1)
            de = f"{dau} [[nguon:{k['nguon']}]][[br]]{duoi}"
        else:
            de += f" [[nguon:{k['nguon']}]]"
        lg = sach(LG[k["nhan"]])
        r = {"type": "problem", "label": k["nhan"], "tier": k["tier"], "level": 1 if k["muc"] == "NB" else 2, "dang_id": k["dang"],
             "statement": de, "solution": canh(lg, k["hinh_gv"]) if k["hinh_gv"] else lg}
        if k["opt"]:
            r["options"] = k["opt"]
        if k["muc"] == "NB":
            r["answer"] = k["dap"]
        if k["hinh"]:
            so = re.search(r"Hình (\d+)", k["de"]).group(1)
            r["figure"] = {"tikz": k["hinh"], "caption": f"Hình {so}", "pos": "ben", "width": k["rong"] or "0.30"}
        return r

    def example(v):
        de = rf"\textbf{{Ví dụ {v['so']}.}} {v['de']} [[nguon:{v['nguon']}]]"
        lg = sach(VG[f"Ví dụ {v['so']}"]).replace("[[br]]", H)
        return {"type": "noted", "variant": "example",
                "text": canh(de, v["hinh"], 0.30, f"Hình {v['hinh_so']}", "3.4cm").replace(r"\par\noindent", r"\noindent", 1) + MLG + H + lg}

    def day(ks, dau_muc=None):
        r = []
        for k in ks:
            if dau_muc and k["so"] in dau_muc:
                r.append({"type": "para", "variant": "heading", "text": dau_muc[k["so"]]})
            r += [example(v) for v in VIDU if v["truoc"] == k["so"]]
            r.append(problem(k))
        return r

    lop = [k for k in BAI if k["so"] <= 11]
    gv = a["gv"]
    the = [{"type": "noted", "variant": "theory", "title": t["title"].strip(), "text": sach(t["text"]),
            "figure": {"tikz": HINH_THE[i][0], "caption": HINH_THE[i][1]}} for i, t in enumerate(a["the"], 1)]
    assert len(the) == 5
    the.append({"type": "noted", "variant": "trap", "title": "Bẫy mất điểm cần tránh", "text": sach(a["meo"])})
    mm = a["so_do"]
    return {
        "slug": OUT.stem,
        "title": "Đường tròn. Độ dài cung, diện tích hình quạt, hình vành khuyên",
        "eyebrow": "HÌNH HỌC — CHƯƠNG V · PHIẾU 1",
        "grade_label": "Lớp 9 • Hình học",
        "class_tier": "C",
        "chuong": "chuong-05-duong-tron",
        "khuon": "khong_vd",
        "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "don_trang": True, "ve_vao_vo": True, "hinh_to": True,
        "stages": [
            {"kind": "review", "number": 1, "title": "Khám phá", "teacher_note": gv["review"], "blocks": [
                {"type": "opener", "title": "MỞ MÀN THỰC TẾ (3--5 phút)", "text": sach(a["mo_man"]), "tikz": h_pizza()}]},
            {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": gv["concept"], "blocks": the},
            {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "teacher_note": gv["practice1"],
             "blocks": [{"type": "para", "text": r"\textbf{Đích của buổi học:} làm được Bài 9, Bài 10 và Bài 11 (cung, hình quạt, hình vành "
                                                 r"khuyên trong bài toán thực tế)."}]
             + day([k for k in lop if k["muc"] == "NB"], {
                 1: "Góc ở tâm và độ dài cung tròn",
                 5: "Diện tích hình quạt tròn",
                 7: "Diện tích hình vành khuyên",
             })},
            {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu", "teacher_note": gv["practice2"],
             "blocks": day([k for k in lop if k["muc"] == "TH"])},
            {"kind": "reflection", "number": 5, "title": "Tổng kết", "teacher_note": gv["reflection"], "solution": mm["dap_an"],
             "blocks": [{"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": mm["root"],
                         "branches": [{"label": x["label"], "children": [{"label": y} for y in x["children"]]} for x in mm["branches"]]},
                        {"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}]
             + [problem(k) for k in BAI if k["so"] > 11]},
        ],
    }


if __name__ == "__main__":
    kiem()
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(build_seed(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(REPO))
