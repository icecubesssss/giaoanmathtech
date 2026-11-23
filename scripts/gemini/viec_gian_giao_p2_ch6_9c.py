#!/usr/bin/env python3
"""Việc Gemini đợt 6 — Phiếu 2 ch.VI 9C (23/11/2026): góp ý checklist + LUẬT BỚT GIÀN GIÁO DẦN (Thầy duyệt 23/11).

A. Kiến thức cần nhớ: mục 1 = phát biểu SGK tr.21 + một dòng "chỉ áp dụng khi có nghiệm (Δ ≥ 0)" (bỏ câu gài cách
   làm "trước hết cần tính Δ"); mục 2–4 mỗi ý một dòng, mục 4 chỉ công thức kết quả.
B. Bài 16 cũ (Sở HN, nay Bài 24): giải theo Viète cùng khuôn Ví dụ 6 (tổng không phụ thuộc a ⇒ nghiệm kia ⇒ tích ⇒ 7).
C. LT2 + BTVN bớt giàn giáo: bài đầu mạch ≤ 2 câu dẫn, bài thứ hai ≤ 1, bài cuối mạch / bài VD / đích / BTVN = đúng ý
   đề gốc. Thẻ NB bỏ ra ⇒ câu NB đứng riêng (một bước) ở LT1 Mạch 2–3 và đầu BTVN, cùng dang_id ⇒ khớp TM.

Claude CHỐT ĐỀ (DE dưới đây, nhãn theo đánh số MỚI); Gemini viết lời giải (+ viết lại 4 mục lý thuyết).

    .venv/bin/python scripts/gemini/viec_gian_giao_p2_ch6_9c.py
    python3 scripts/gemini/tho.py --song-song 3   (gg-p2-ch6-9c-lt, gg-p2-ch6-9c-lop, gg-p2-ch6-9c-btvn)
    .venv/bin/python scripts/gemini/lap_gian_giao_p2_ch6_9c.py [--ghi]
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_dung_p2_ch6_9c import CHUNG, MODEL, SEED  # noqa: E402

VID_LT, VID_LOP, VID_BTVN = "gg-p2-ch6-9c-lt", "gg-p2-ch6-9c-lop", "gg-p2-ch6-9c-btvn"
ANH = [f"storage/gemini/tep/p2-ch6-9c/sgk9t2-tr{p}.png" for p in (21, 23, 28)]
BR = "[[br]]"


def y(*ds):
    return BR + BR.join(ds)


# ── ĐỀ (Claude chốt) ─────────────────────────────────────────────────────────
# nhãn mới → dict(cu = nhãn cũ hoặc None (bài mới), tier, dang, level, kieu tn|tl, statement, options, dap = đáp số
# cho thợ, chỉ dẫn lời giải). Bài cũ KHÔNG có trong DE thì giữ nguyên (chỉ đổi số).
NG_BA_DINH = r"\textit{(câu nhỏ tách từ đề HK2 Phòng GD\&ĐT Ba Đình, 2024--2025)}"
DE = {
    # ───── LT1 Mạch 2 (thêm NB7 đứng riêng — chuẩn bị Bài 24 cũ 16 theo đường Viète) ─────
    "Bài 9.": dict(cu=None, tier="onclass", dang="NB7", level=1, kieu="tl",
                   statement=r"Cho phương trình $x^2-6x+m=0$ có một nghiệm $x_1=3-\sqrt2$. "
                             r"\textit{(cùng dạng đề minh hoạ vào 10, Sở GD\&ĐT Hà Nội)}"
                             + y("a) [NB] Tổng hai nghiệm bằng bao nhiêu?", "b) [NB] Tìm nghiệm còn lại $x_2$.",
                                 "c) [NB] Tính tích hai nghiệm."),
                   dap=r"a) Theo định lí Viète $x_1+x_2=6$. b) $x_2=6-(3-\sqrt2)=3+\sqrt2$. "
                       r"c) $x_1x_2=(3-\sqrt2)(3+\sqrt2)=9-2=7$. Mỗi ý MỘT dòng, không tìm $m$."),
    # ───── LT1 Mạch 3 "Viết biểu thức, hệ thức theo tổng và tích" ─────
    "Bài 10.": dict(cu=None, tier="onclass", dang="NB6", level=1, kieu="tn",
                    statement=r"[NB] Biểu thức $(x_1-x_2)^2$ viết theo $x_1+x_2$ và $x_1x_2$ là \textit{(tách từ SGK 6{.}35)}",
                    options=[r"$(x_1+x_2)^2-2x_1x_2$", r"$(x_1+x_2)^2-4x_1x_2$", r"$(x_1+x_2)^2+4x_1x_2$",
                             r"$(x_1+x_2)^2-x_1x_2$"],
                    dap=r"Chọn B. Lí do một dòng: $(x_1-x_2)^2=x_1^2+x_2^2-2x_1x_2=(x_1+x_2)^2-4x_1x_2$."),
    "Bài 11.": dict(cu=None, tier="onclass", dang="NB6", level=1, kieu="tn",
                    statement=r"[NB] Biểu thức $x_1^3+x_2^3$ viết theo $x_1+x_2$ và $x_1x_2$ là \textit{(tách từ SGK 6{.}48)}",
                    options=[r"$(x_1+x_2)^3-3x_1x_2$", r"$(x_1+x_2)^3+3x_1x_2(x_1+x_2)$",
                             r"$(x_1+x_2)^3-3x_1x_2(x_1+x_2)$", r"$(x_1+x_2)^3-x_1x_2(x_1+x_2)$"],
                    dap=r"Chọn C. Lí do: $(x_1+x_2)^3=x_1^3+x_2^3+3x_1x_2(x_1+x_2)$."),
    "Bài 12.": dict(cu=None, tier="onclass", dang="NB6", level=1, kieu="tn",
                    statement=r"[NB] Với $x_1\ne 0$, $x_2\ne 0$, quy đồng $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ được "
                              + NG_BA_DINH,
                    options=[r"$\dfrac{x_1+x_2}{x_1x_2}$", r"$\dfrac{x_1^2+x_2^2}{x_1+x_2}$",
                             r"$\dfrac{x_1^2+x_2^2}{x_1x_2}$", r"$1$"],
                    dap=r"Chọn C. Lí do: mẫu chung $x_1x_2$, tử $x_1\cdot x_1+x_2\cdot x_2=x_1^2+x_2^2$."),
    "Bài 13.": dict(cu=None, tier="onclass", dang="NB8", level=1, kieu="tn",
                    statement=r"[NB] Đề bài yêu cầu tìm $m$ để phương trình bậc hai có hai nghiệm $x_1$, $x_2$. Điều kiện "
                              r"cần đặt là \textit{(câu nhỏ tách từ đề HK2 Phòng GD\&ĐT Hoài Đức, 2024--2025)}",
                    options=[r"$\Delta>0$", r"$\Delta<0$", r"$\Delta=0$", r"$\Delta\ge 0$"],
                    dap=r"Chọn D. Lí do: \"có hai nghiệm\" gồm cả hai nghiệm trùng nhau nên $\Delta\ge 0$ "
                        r"(\"hai nghiệm phân biệt\" mới là $\Delta>0$)."),
    "Bài 15.": dict(cu=None, tier="onclass", dang="NB6", level=1, kieu="tl",
                    statement="Viết các biểu thức sau theo $x_1+x_2$ và $x_1x_2$."
                              + y("a) [NB] $x_1^2+x_2^2+x_1x_2$", "b) [NB] $x_1^2x_2+x_1x_2^2$",
                                  "c) [NB] $(x_1+1)(x_2+1)$", "d) [NB] $(x_1-3)(x_2-3)$"),
                    dap=r"a) $(x_1+x_2)^2-2x_1x_2+x_1x_2=(x_1+x_2)^2-x_1x_2$. b) $x_1x_2(x_1+x_2)$. "
                        r"c) $x_1x_2+(x_1+x_2)+1$. d) $x_1x_2-3(x_1+x_2)+9$. Mỗi ý một dòng \"Ta có …\"."),
    "Bài 16.": dict(cu=None, tier="onclass", dang="NB6", level=1, kieu="tl",
                    statement="Cho phương trình $3x^2-5x-1=0$."
                              + y(r"a) [NB] Tính $\Delta$.", "b) [NB] Tính $x_1+x_2$ và $x_1x_2$.",
                                  "c) [NB] Tính $x_1+x_2+x_1x_2$."),
                    dap=r"a) $\Delta=(-5)^2-4\cdot 3\cdot(-1)=37>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$. "
                        r"b) $x_1+x_2=\dfrac{5}{3}$ và $x_1x_2=-\dfrac{1}{3}$. c) Theo câu b), "
                        r"$x_1+x_2+x_1x_2=\dfrac53-\dfrac13=\dfrac43$."),
    "Bài 17.": dict(cu=None, tier="onclass", dang="NB8", level=1, kieu="tl",
                    statement=r"Cho phương trình $x^2-5x+m+2=0$ ($m$ là tham số)."
                              + y(r"a) [NB] Tính $\Delta$ theo $m$.", "b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.",
                                  r"c) [NB] Viết hệ thức $x_1^2+x_2^2=15$ theo $x_1+x_2$ và $x_1x_2$."),
                    dap=r"a) $\Delta=(-5)^2-4\cdot 1\cdot(m+2)=17-4m$ (chỉ tính, rút gọn). b) Khi phương trình có hai "
                        r"nghiệm, theo định lí Viète $x_1+x_2=5$ và $x_1x_2=m+2$. c) $(x_1+x_2)^2-2x_1x_2=15$. "
                        r"KHÔNG tìm $m$."),
    # ───── LT2 (nhãn mới 18–27 = cũ 10–19). Bài 18 (cũ 10) và Bài 25 (cũ 17) GIỮ NGUYÊN ─────
    "Bài 19.": dict(cu="Bài 11.", tier="onclass", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2-7x-1=0$ có hai nghiệm là $x_1$, $x_2$. Không giải phương trình, "
                              r"hãy tính giá trị của biểu thức $A=x_1^2+x_2^2-x_1x_2$. \textit{(HK2 THCS Thăng Long, 2025--2026)}",
                    dap=r"Một ý. Dòng $\Delta=53>0$ (hai nghiệm phân biệt) → Viète $7$ và $-1$ → $A=(x_1+x_2)^2-3x_1x_2$ "
                        r"→ $7^2-3\cdot(-1)=52$ → Vậy $A=52$."),
    "Bài 20.": dict(cu="Bài 12.", tier="onclass", dang="NB6+TH1", level=2, kieu="tl",
                    statement=r"Biết phương trình bậc hai $2x^2-4x+1=0$ có hai nghiệm $x_1$ và $x_2$. Chứng minh $x_1$, "
                              r"$x_2$ khác $0$ và tính tổng nghịch đảo hai nghiệm. \textit{(thi thử vào 10 lần 1, THCS Cầu "
                              r"Giấy, 2025--2026)}"
                              + y(r"a) [NB] Tính $\Delta$.",
                                  r"b) [NB] Viết $\dfrac{1}{x_1}+\dfrac{1}{x_2}$ theo $x_1+x_2$ và $x_1x_2$.",
                                  "c) [TH] Chứng minh $x_1$, $x_2$ khác $0$ và tính tổng nghịch đảo hai nghiệm."),
                    dap=r"a) $\Delta=8>0$, hai nghiệm phân biệt. b) Với $x_1\ne0$, $x_2\ne0$: $\dfrac{x_1+x_2}{x_1x_2}$. "
                        r"c) \"Theo câu a), …\": dòng Viète $x_1+x_2=2$ và $x_1x_2=\dfrac12$ → tích khác $0$ nên "
                        r"$x_1\ne0$, $x_2\ne0$ → theo câu b) tổng nghịch đảo $=2:\dfrac12=4$ → Vậy."),
    "Bài 21.": dict(cu="Bài 13.", tier="onclass", dang="NB6+TH1", level=2, kieu="tl",
                    statement=r"Gọi $x_1$, $x_2$ là hai nghiệm của phương trình $2x^2-x-5=0$. Không giải phương trình, hãy "
                              r"tính giá trị biểu thức $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$. \textit{(HK2 Phòng GD\&ĐT Ba Đình, "
                              r"2024--2025)}"
                              + y(r"a) [NB] Quy đồng $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$.", "b) [TH] Tính giá trị biểu thức."),
                    dap=r"a) Với $x_1\ne0$, $x_2\ne0$: $\dfrac{x_1^2+x_2^2}{x_1x_2}$. b) Đủ nhịp: $\Delta=41>0$ → Viète "
                        r"$\dfrac12$ và $-\dfrac52$ (tích khác $0$ nên $x_1\ne0$, $x_2\ne0$) → $x_1^2+x_2^2=\dfrac{21}{4}$ "
                        r"→ theo câu a) giá trị $=\dfrac{21}{4}:\left(-\dfrac52\right)=-\dfrac{21}{10}$ → Vậy."),
    "Bài 22.": dict(cu="Bài 14.", tier="onclass", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2+4x-6=0$, gọi $x_1$, $x_2$ là hai nghiệm của phương trình. Tính "
                              r"giá trị của biểu thức $A=\dfrac{1}{x_1+3}+\dfrac{1}{x_2+3}$. \textit{(minh hoạ vào 10, THCS "
                              r"Thái Thịnh, 2025--2026)}",
                    dap=r"Một ý: $\Delta=40>0$ → Viète $-4$ và $-6$ → $x=-3$ không là nghiệm ($9-12-6=-9\ne0$) nên mẫu khác "
                        r"$0$ → quy đồng $\dfrac{x_1+x_2+6}{x_1x_2+3(x_1+x_2)+9}$ → $\dfrac{2}{-9}=-\dfrac29$ → Vậy."),
    "Bài 23.": dict(cu="Bài 15.", tier="onclass", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2+5x-1=0$. Tính tổng lập phương hai nghiệm của phương trình. "
                              r"\textit{(minh hoạ vào 10, THCS Thái Thịnh, 2025--2026)}",
                    dap=r"Một ý: $\Delta=29>0$ → Viète $-5$ và $-1$ → $(x_1+x_2)^3-3x_1x_2(x_1+x_2)=-125-15=-140$ → Vậy."),
    "Bài 24.": dict(cu="Bài 16.", tier="onclass", dang="TH2", level=2, kieu="tl",
                    statement=r"[TH] Biết rằng phương trình bậc hai $x^2-3x+a=0$ có một nghiệm là $x=\dfrac{3-\sqrt5}{2}$. "
                              r"Tìm tổng bình phương hai nghiệm của phương trình trên. \textit{(minh hoạ vào 10, Sở GD\&ĐT "
                              r"Hà Nội)}",
                    dap=r"ĐI ĐÚNG KHUÔN VÍ DỤ 6 (KHÔNG thay nghiệm vào phương trình để tìm $a$, KHÔNG tính $\Delta$). "
                        r"Dòng 1: Gọi $x_1=\dfrac{3-\sqrt5}{2}$ và $x_2$ là nghiệm còn lại của phương trình. "
                        r"Dòng 2: Theo định lí Viète, $x_1+x_2=3$, không phụ thuộc vào $a$. "
                        r"Dòng 3: Khi đó $x_2=3-\dfrac{3-\sqrt5}{2}=\dfrac{3+\sqrt5}{2}$. "
                        r"Dòng 4: Ta có $x_1x_2=\dfrac{3-\sqrt5}{2}\cdot\dfrac{3+\sqrt5}{2}=\dfrac{9-5}{4}=1$. "
                        r"Dòng 5: Ta có $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=3^2-2\cdot 1=7$. "
                        r"Dòng 6: Vậy tổng bình phương hai nghiệm của phương trình bằng $7$."),
    "Bài 26.": dict(cu="Bài 18.", tier="onclass", dang="VD1", level=3, kieu="tl",
                    statement=r"[VD] Cho phương trình $x^2-(m+2)x+2m=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai "
                              r"nghiệm $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=7+x_1x_2$. \textit{(HK2 Phòng GD\&ĐT Hoài Đức, "
                              r"2024--2025)}",
                    dap=r"Một ý, đủ nhịp bài thi: $\Delta=(m-2)^2\ge0$ với mọi $m$ nên phương trình luôn có hai nghiệm → "
                        r"Viète $m+2$ và $2m$ → $(x_1+x_2)^2-3x_1x_2=7$ → $(m+2)^2-6m=7$ → $m^2-2m-3=0$ → giải ($\Delta$ "
                        r"của phương trình ẩn $m$ bằng $16$) $m=3$ hoặc $m=-1$ → cả hai thỏa mãn → Vậy."),
    "Bài 27.": dict(cu="Bài 19.", tier="onclass", dang="NB8+VD1", level=3, kieu="tl",
                    statement=r"Cho phương trình $x^2+mx-6=0$. \textit{(HK2 THCS\&THPT M.V. Lômônôxốp, 2024--2025)}"
                              + y(r"a) [NB] Chứng minh rằng phương trình luôn có hai nghiệm phân biệt $x_1$, $x_2$ với mọi "
                                  r"giá trị của $m$.",
                                  r"b) [VD] Tìm giá trị của $m$ để phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn "
                                  r"$x_1^2+x_2^2-x_1x_2=22$."),
                    dap=r"a) $a\cdot c=-6<0$ nên luôn có hai nghiệm phân biệt với mọi $m$. b) \"Theo câu a), …\": Viète "
                        r"$-m$ và $-6$ → $(x_1+x_2)^2-3x_1x_2=22$ → $m^2+18=22$ → $m^2=4$ → $m=2$ hoặc $m=-2$ → thỏa mãn → Vậy."),
    # ───── BTVN (nhãn mới 28–49: 28–29 trắc nghiệm, 30–33 = cũ 20–23, 34–39 NB mới, 40–49 = cũ 24–33) ─────
    "Bài 28.": dict(cu=None, tier="btvn", dang="NB6", level=1, kieu="tn",
                    statement=r"[NB] Với $x_1\ne 0$, $x_2\ne 0$, biểu thức $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$ viết theo "
                              r"$x_1+x_2$ và $x_1x_2$ là",
                    options=[r"$\dfrac{(x_1+x_2)^2}{x_1x_2}$", r"$\dfrac{(x_1+x_2)^2-2x_1x_2}{x_1x_2}$",
                             r"$\dfrac{x_1+x_2}{x_1x_2}$", r"$\dfrac{(x_1+x_2)^2-4x_1x_2}{x_1x_2}$"],
                    dap=r"Chọn B. Lí do: $\dfrac{x_1^2+x_2^2}{x_1x_2}$ và $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2$."),
    "Bài 29.": dict(cu=None, tier="btvn", dang="NB8", level=1, kieu="tn",
                    statement=r"[NB] Đề bài yêu cầu tìm $m$ để phương trình bậc hai có hai nghiệm phân biệt $x_1$, $x_2$. "
                              r"Điều kiện cần đặt là \textit{(câu nhỏ tách từ đề GK2 THCS Mai Dịch, 2024--2025)}",
                    options=[r"$\Delta\ge 0$", r"$\Delta>0$", r"$\Delta\le 0$", r"$\Delta=0$"],
                    dap=r"Chọn B. Lí do: hai nghiệm phân biệt khi $\Delta>0$."),
    "Bài 34.": dict(cu=None, tier="btvn", dang="NB6", level=1, kieu="tl",
                    statement="Cho phương trình $x^2-3x-2=0$."
                              + y(r"a) [NB] Tính $\Delta$.", "b) [NB] Tính $x_1+x_2$ và $x_1x_2$.",
                                  "c) [NB] Tính $x_1+x_2-2x_1x_2$."),
                    dap=r"a) $\Delta=(-3)^2-4\cdot1\cdot(-2)=17>0$, hai nghiệm phân biệt. b) $3$ và $-2$. "
                        r"c) Theo câu b), $3-2\cdot(-2)=7$."),
    "Bài 35.": dict(cu=None, tier="btvn", dang="NB6", level=1, kieu="tl",
                    statement="Quy đồng mẫu các biểu thức sau (các mẫu đều khác $0$)."
                              + y(r"a) [NB] $\dfrac{1}{x_1-2}+\dfrac{1}{x_2-2}$",
                                  r"b) [NB] $\dfrac{x_1}{x_2+1}+\dfrac{x_2}{x_1+1}$"),
                    dap=r"a) $\dfrac{x_2-2+x_1-2}{(x_1-2)(x_2-2)}=\dfrac{x_1+x_2-4}{(x_1-2)(x_2-2)}$. "
                        r"b) $\dfrac{x_1(x_1+1)+x_2(x_2+1)}{(x_1+1)(x_2+1)}$. Chỉ quy đồng, KHÔNG khai triển mẫu."),
    "Bài 36.": dict(cu=None, tier="btvn", dang="NB6", level=1, kieu="tl",
                    statement="Khai triển rồi viết các biểu thức sau theo $x_1+x_2$ và $x_1x_2$."
                              + y("a) [NB] $(x_1+2)(x_2+2)$", "b) [NB] $(x_1-1)(x_2-1)$", "c) [NB] $(2x_1+1)(2x_2+1)$"),
                    dap=r"a) $x_1x_2+2(x_1+x_2)+4$. b) $x_1x_2-(x_1+x_2)+1$. c) $4x_1x_2+2(x_1+x_2)+1$."),
    "Bài 37.": dict(cu=None, tier="btvn", dang="NB7", level=1, kieu="tl",
                    statement=r"Cho phương trình $x^2-4x+m=0$ có một nghiệm $x_1=2-\sqrt5$."
                              + y("a) [NB] Tổng hai nghiệm bằng bao nhiêu?", "b) [NB] Tìm nghiệm còn lại $x_2$.",
                                  "c) [NB] Tính tích hai nghiệm."),
                    dap=r"a) $4$. b) $x_2=4-(2-\sqrt5)=2+\sqrt5$. c) $(2-\sqrt5)(2+\sqrt5)=4-5=-1$."),
    "Bài 38.": dict(cu=None, tier="btvn", dang="NB7", level=1, kieu="tl",
                    statement=r"[NB] Phương trình $x^2+2x+m=0$ có một nghiệm là $-1+\sqrt3$. Dùng tổng hai nghiệm, tìm "
                              r"nghiệm còn lại.",
                    dap=r"$x_1+x_2=-2$ nên $x_2=-2-(-1+\sqrt3)=-1-\sqrt3$. Vậy."),
    "Bài 39.": dict(cu=None, tier="btvn", dang="NB8", level=1, kieu="tl",
                    statement=r"Cho phương trình $x^2-4x+m+1=0$ ($m$ là tham số)."
                              + y(r"a) [NB] Tính $\Delta$ theo $m$.", "b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.",
                                  r"c) [NB] Viết hệ thức $x_1^2+x_2^2-x_1x_2=7$ theo $x_1+x_2$ và $x_1x_2$."),
                    dap=r"a) $\Delta=16-4(m+1)=12-4m$. b) Khi có hai nghiệm: $4$ và $m+1$. c) $(x_1+x_2)^2-3x_1x_2=7$. "
                        r"KHÔNG tìm $m$."),
    "Bài 40.": dict(cu="Bài 24.", tier="btvn", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Gọi $x_1$, $x_2$ là hai nghiệm của phương trình $x^2-4\sqrt3\,x+8=0$. Không giải "
                              r"phương trình, hãy tính $Q=x_1^3+x_2^3$. \textit{(HK2 THCS Chu Văn An, Đà Nẵng, 2025--2026)}",
                    dap=r"$\Delta=16>0$ → $4\sqrt3$ và $8$ → $Q=(4\sqrt3)^3-3\cdot8\cdot4\sqrt3=192\sqrt3-96\sqrt3=96\sqrt3$."),
    "Bài 41.": dict(cu="Bài 25.", tier="btvn", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2-2x-9=0$ có hai nghiệm $x_1$, $x_2$ khác $0$. Không giải phương "
                              r"trình, hãy tính $A=\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$. \textit{(thi thử vào 10, THCS Thái "
                              r"Thịnh, 2026--2027)}",
                    dap=r"Viète $2$ và $-9$ (đề đã cho có hai nghiệm khác $0$) → quy đồng → $\dfrac{4+18}{-9}=-\dfrac{22}{9}$."),
    "Bài 42.": dict(cu="Bài 26.", tier="btvn", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2-5x-3=0$. Biết phương trình có hai nghiệm $x_1$, $x_2$. Không giải "
                              r"phương trình, hãy tính $A=\dfrac{1}{x_1-1}+\dfrac{1}{x_2-1}$. \textit{(GK2 THCS Nguyễn Du, "
                              r"2024--2025)}",
                    dap=r"Viète $5$ và $-3$ → $x=1$ không là nghiệm ($1-5-3=-7\ne0$) → quy đồng, khai triển mẫu "
                        r"$x_1x_2-(x_1+x_2)+1$ → $\dfrac{3}{-7}=-\dfrac37$."),
    "Bài 43.": dict(cu="Bài 27.", tier="btvn", dang="TH1", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $2x^2-13x-6=0$. Với $x_1$, $x_2$ là nghiệm của phương trình, không "
                              r"giải phương trình, hãy tính $A=(x_1+x_2)(x_1+2x_2)-x_2^2$. \textit{(minh hoạ vào 10, THCS Tô "
                              r"Vĩnh Diện, 2025--2026)}",
                    dap=r"$a\cdot c=-12<0$ → Viète $\dfrac{13}{2}$ và $-3$ → $A=x_1^2+x_2^2+3x_1x_2=(x_1+x_2)^2+x_1x_2$ → "
                        r"$\dfrac{169}{4}-3=\dfrac{157}{4}$."),
    "Bài 44.": dict(cu="Bài 28.", tier="btvn", dang="NB6+TH1", level=2, kieu="tl",
                    statement=r"Cho phương trình $x^2+5x-7=0$. \textit{(HK2 THCS Phúc Lợi, 2024--2025)}"
                              + y(r"a) [NB] Chứng minh phương trình có hai nghiệm phân biệt $x_1$, $x_2$.",
                                  r"b) [TH] Tính giá trị của biểu thức $A=x_1^2+x_2^2-2x_1x_2$."),
                    dap=r"a) $a\cdot c=-7<0$. b) \"Theo câu a), …\": Viète $-5$ và $-7$ → $A=(x_1+x_2)^2-4x_1x_2=25+28=53$."),
    "Bài 45.": dict(cu="Bài 29.", tier="btvn", dang="TH2", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2+5x+m=0$, biết một nghiệm là $\dfrac{-\sqrt{13}-5}{2}$. Tìm tổng "
                              r"bình phương hai nghiệm của phương trình. \textit{(thi thử vào 10 lần 3, THCS Thọ Lộc, "
                              r"2025--2026)}",
                    dap=r"Khuôn Ví dụ 6: tổng $-5$ không phụ thuộc $m$ → $x_2=\dfrac{-5+\sqrt{13}}{2}$ → tích $3$ → "
                        r"$25-6=19$."),
    "Bài 46.": dict(cu="Bài 30.", tier="btvn", dang="TH2", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2-x+m=0$ có hai nghiệm $x_1$, $x_2$ và $x_1=\dfrac{1+\sqrt{13}}{2}$. "
                              r"Tính giá trị của biểu thức $A=3x_1^2x_2+3x_1x_2^2$. \textit{(HK2 THCS Đại Áng, 2025--2026)}",
                    dap=r"Tổng $1$ → $x_2=\dfrac{1-\sqrt{13}}{2}$ → tích $-3$ → $A=3x_1x_2(x_1+x_2)=-9$."),
    "Bài 47.": dict(cu="Bài 31.", tier="btvn", dang="TH2", level=2, kieu="tl",
                    statement=r"[TH] Cho phương trình $x^2+4x+m=0$ có hai nghiệm phân biệt $x_1$, $x_2$, trong đó có một "
                              r"nghiệm là $x_1=-\sqrt3$. Tính tổng nghịch đảo hai nghiệm của phương trình. \textit{(GK2 xã "
                              r"Đông Anh, 2025--2026)}",
                    dap=r"Tổng $-4$ → $x_2=-4+\sqrt3$ → tích $4\sqrt3-3$ → $\dfrac{-4}{4\sqrt3-3}=-\dfrac{16\sqrt3+12}{39}$ "
                        r"(trục căn)."),
    "Bài 48.": dict(cu="Bài 32.", tier="btvn", dang="VD1", level=3, kieu="tl",
                    statement=r"[VD] Cho phương trình $x^2-6x-2m+3=0$. Tìm $m$ để phương trình có hai nghiệm phân biệt "
                              r"$x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=20$. \textit{(GK2 THCS Mai Dịch, 2024--2025)}",
                    dap=r"$\Delta=8m+24>0$, $m>-3$ → Viète $6$ và $-2m+3$ → $36-2(-2m+3)=20$ → $m=-\dfrac52$ → thỏa mãn."),
    "Bài 49.": dict(cu="Bài 33.", tier="btvn", dang="VD1", level=3, kieu="tl",
                    statement=r"[VD] Tìm tất cả các giá trị của tham số $m$ để phương trình $x^2-2mx+4m-4=0$ có hai nghiệm "
                              r"$x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2-8=0$. \textit{(thi thử vào 10 lần 2, Phòng GD\&ĐT Thanh "
                              r"Oai, 2025--2026)}",
                    dap=r"$\Delta=4(m-2)^2\ge0$ với mọi $m$ → Viète $2m$ và $4m-4$ → $4m^2-8m=0$ → $m=0$ hoặc $m=2$ → thỏa mãn."),
}

# Thứ tự khối MỚI của LT1 (chặng practice1) và BTVN (chặng reflection): nhãn mới, hoặc ("cũ", nhãn cũ → nhãn mới).
# Bài cũ giữ nguyên chỉ đổi số: LT1 Bài 1–8 giữ số; Bài 9 cũ → Bài 14; LT2 Bài 10 → 18, 17 → 25; BTVN 20–23 → 30–33.
DOI_SO = {"Bài 9.": "Bài 14.", **{f"Bài {i}.": f"Bài {i + 8}." for i in range(10, 20)},
          **{f"Bài {i}.": f"Bài {i + 10}." for i in range(20, 24)},
          **{f"Bài {i}.": f"Bài {i + 16}." for i in range(24, 34)}}
MACH3_CU, MACH3_MOI = "Mạch 3. Ôn quy đồng mẫu", "Mạch 3. Viết biểu thức, hệ thức theo tổng và tích"


def ban_cu(nhans):
    f = json.loads((REPO / SEED).read_text())
    cu = {b["label"]: b for s in f["stages"] for b in s["blocks"] if b.get("label")}
    out = {}
    for nh in nhans:
        v = DE[nh]
        d = {"de_moi": v["statement"], "dap_so_va_chi_dan": v["dap"]}
        if v.get("options"):
            d["options"] = v["options"]
        if v["cu"]:
            d["loi_giai_cu_tham_khao"] = cu[v["cu"]]["solution"]
        out[nh] = d
    return json.dumps(out, ensure_ascii=False, indent=1)


PROMPT_BAI = CHUNG + r'''
## Bổ sung luật (đè lên mẫu ở trên)
- CẤM các chữ "Do đó", "do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy". Thay bằng "nên" trong câu, hoặc mở dòng "Ta có …", "Khi đó …", "Thay vào, ta được …".
- Chỉ dùng $\Delta=b^2-4ac$. Không "⇔", không ";".

## Việc: viết LỜI GIẢI cho các bài dưới đây (giáo viên đã CHỐT ĐỀ — KHÔNG sửa đề một chữ)
Giáo viên áp luật "bớt giàn giáo dần": bài cuối mạch, bài VD, bài đề thi ở bài tập về nhà nay chỉ còn ĐÚNG ý của đề gốc (không còn câu dẫn a) [NB] Tính Δ, b) [NB] Tính tổng tích). Các câu NB đứng riêng (một bước) được thêm ở Luyện tập 1 và đầu bài tập về nhà.
- Bài một ý (đề mở đầu "[TH]" hoặc "[VD]"): lời giải KHÔNG có nhãn "a)", trình bày trọn bài như đi thi theo "dap_so_va_chi_dan": dòng điều kiện có nghiệm ($\Delta$ hoặc $a\cdot c$, trừ khi chỉ dẫn nói khác) → dòng Viète → biến đổi → thay số → dòng "Vậy …" riêng.
- Bài nhiều ý: mỗi ý "a) …", "[[br]]b) …"; ý câu dẫn [NB] trả lời ĐÚNG MỘT việc, một hai dòng; ý cuối [TH]/[VD] mở đầu "Theo câu a), …" (hoặc "Theo câu a) và b), …") và làm nốt các bước chưa làm, kết bằng dòng "Vậy …" riêng.
- Câu [NB] đứng riêng: trả lời một bước, một dòng mỗi ý ("Ta có …"). Trắc nghiệm: "Chọn X." + một dòng lí do (đáp án đúng là chữ ghi trong chỉ dẫn, theo thứ tự options A–D). Bài trả lời ngắn một câu: một hai dòng, dòng "Vậy" nếu là tìm giá trị.
- "loi_giai_cu_tham_khao" (nếu có) là lời giải của bản cũ còn câu dẫn: dùng lại số liệu, câu chữ đã đúng, nhưng sắp lại cho khớp đề mới.
- Số liệu, đáp số trong "dap_so_va_chi_dan" đã được máy kiểm (SymPy) — dùng đúng; vẫn tự tính lại từng dòng, thấy lệch thì ghi vào "ghi_chu". Chữ trong chỉ dẫn là cho người soạn, không chép nguyên câu chỉ dẫn vào lời giải.
- Dòng con "[[br]]\hspace*{1.4em}" ("\hspace*" chỉ đứng ĐẦU dòng), ý mới "[[br]]b) …".
Đầu ra {"sua":[{"label","statement","solution"}…],"ghi_chu":"…"}: "statement" CHÉP NGUYÊN "de_moi", "solution" là lời giải mới. Trả về MỌI bài có dưới đây.

## Đề mới + chỉ dẫn
'''

PROMPT_LT = CHUNG + r'''
## Việc: viết lại chặng "Kiến thức cần nhớ" (4 mục) — LÝ THUYẾT THUẦN SGK, MỖI Ý MỘT DÒNG
Giáo viên duyệt góp ý: mục 1 hiện gài cách làm bài ("trước hết cần tính $\Delta$ … như SGK Ví dụ 1") vào lý thuyết và chưa chính xác. Lý thuyết chỉ là phát biểu SGK + điều kiện áp dụng. Thói quen "tính $\Delta$ trước" để trong ví dụ, lời giải, KHÔNG ở lý thuyết. Mở ảnh SGK được giao (sgk9t2-tr21.png: hộp định lí Viète, sgk9t2-tr23.png: Ví dụ 3 biết một nghiệm, sgk9t2-tr28.png: Luyện tập chung Ví dụ 1) để chép đúng chữ SGK.
Trả 4 phần tử, "label" lần lượt "Mục 1.", "Mục 2.", "Mục 3.", "Mục 4.", "statement" = chuỗi text của đoạn nội dung mục đó (KHÔNG gồm tiêu đề mục — tiêu đề giữ nguyên), "solution":"".
- Mục 1 (tiêu đề "1. Định lí Viète"): dòng 1 = phát biểu SGK tr.21: "Nếu $x_1$, $x_2$ là hai nghiệm của phương trình $ax^2+bx+c=0$ ($a\ne 0$) thì $x_1+x_2=-\dfrac{b}{a}$ và $x_1x_2=\dfrac{c}{a}$." Dòng 2 (dòng mới, "[[br]]") đúng câu: "Định lí chỉ áp dụng khi phương trình có nghiệm ($\Delta\ge 0$)." Cuối cùng " \textit{(SGK Toán 9 tập hai, tr.21)}". Không thêm gì khác.
- Mục 2 (tiêu đề "2. Biết một nghiệm, tìm nghiệm còn lại"): MỘT hoặc hai dòng ngắn, mỗi dòng một công thức: nếu phương trình có một nghiệm $x_1$ thì nghiệm còn lại $x_2=-\dfrac{b}{a}-x_1$ (từ tổng), hoặc $x_2=\dfrac{c}{a\,x_1}$ khi $x_1\ne 0$ (từ tích). Nguồn " \textit{(theo định lí Viète, SGK Ví dụ 3 tr.23)}".
- Mục 3 (tiêu đề "3. Hai nghiệm trái dấu"): MỘT dòng: "Nếu $a$ và $c$ trái dấu ($a\cdot c<0$) thì phương trình có hai nghiệm phân biệt trái dấu ($x_1x_2=\dfrac{c}{a}<0$)." + " \textit{(hệ quả của định lí Viète)}".
- Mục 4 (tiêu đề "4. Biểu thức đối xứng của hai nghiệm viết theo tổng và tích"): CHỈ các công thức KẾT QUẢ, mỗi công thức một dòng (nối bằng "[[br]]"), KHÔNG dòng biến đổi trung gian, KHÔNG chữ "Từ … ta có":
  $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2$ · $(x_1-x_2)^2=(x_1+x_2)^2-4x_1x_2$ · $x_1^3+x_2^3=(x_1+x_2)^3-3x_1x_2(x_1+x_2)$ · $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{x_1x_2}$ (với $x_1x_2\ne 0$) · $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}=\dfrac{x_1^2+x_2^2}{x_1x_2}$ (với $x_1x_2\ne 0$).
  Dòng đầu ghi nguồn " \textit{(SGK tr.28, Ví dụ 1)}", dòng cuối riêng "\textit{(hằng đẳng thức đáng nhớ, quy đồng mẫu — Toán 8)}".
Kiểm tra lại với ảnh SGK; chỗ nào ảnh khác chữ trên thì ghi vào "ghi_chu".
Đầu ra {"sua":[4 phần tử],"ghi_chu":"…"}.
'''


def main():
    lop = [k for k, v in DE.items() if v["tier"] == "onclass"]
    btvn = [k for k, v in DE.items() if v["tier"] == "btvn"]
    viec = [(VID_LT, PROMPT_LT, ANH), (VID_LOP, PROMPT_BAI + ban_cu(lop) + "\n", []),
            (VID_BTVN, PROMPT_BAI + ban_cu(btvn) + "\n", [])]
    for vid, prompt, files in viec:
        v = {"id": vid, "model": MODEL, "prompt": prompt, "files": files,
             "schema": "scripts/gemini/schema/sua-bai-phieu.json", "timeout": "1200s",
             "meta": {"loai": "gian-giao-p2-ch6-9c", "seed": SEED}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
        print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
