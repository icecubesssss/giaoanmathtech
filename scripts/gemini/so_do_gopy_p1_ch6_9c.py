#!/usr/bin/env python3
"""Sơ đồ sửa Phiếu 1 ch.VI 9C theo góp ý checklist 23/11/2026 (Thầy duyệt hướng sửa).

Claude chốt: thứ tự khối, nhãn mới, đề (DE_MOI), thẻ, dang_id, đáp số (SymPy). Gemini chỉ viết lời giải
và chữ lý thuyết (viec_gopy_p1_ch6_9c.py), lap_gopy_p1_ch6_9c.py ráp vào seed hiện có (seed = nguồn sự thật).

Luật bớt giàn giáo dần (23/11): bài đầu mạch ≤2 câu dẫn, bài sau ≤1, bài cuối mạch + bài đích + BTVN = đúng ý
đề gốc. Thẻ NB bị bỏ ⇒ bù câu NB đứng riêng cùng dang_id. Câu NB đứng riêng trên lớp đặt hết ở Luyện tập 1
(Mạch 3) vì de_den_kho CHẶN bài mức 1 đứng sau bài mức 2 trong Luyện tập 2.

    .venv/bin/python scripts/gemini/so_do_gopy_p1_ch6_9c.py      # SymPy kiểm + đếm thẻ so TM
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SEED = ("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
        "phieu-1-phuong-trinh-bac-hai-bien-luan-so-nghiem.json")
TM = "inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/thuyet-minh.json"

# ── Thứ tự khối mới. ("cu", "Bài N.") = khối cũ (đổi nhãn theo thứ tự) · ("moi", "Bài N.") = bài mới/đổi đề
#    trong DE_MOI · ("vd", "Ví dụ N.") = ví dụ cũ · ("giu", i) = khối không phải bài, giữ nguyên theo chỉ số cũ
#    · ("tieu_de", "…") = tiêu đề mạch mới.
THU_TU = {
    "practice1": [
        ("giu", 0), ("giu", 1), ("vd", "Ví dụ 1."),
        ("cu", "Bài 1.", "Bài 1."), ("cu", "Bài 2.", "Bài 2."), ("moi", "Bài 3."),
        ("cu", "Bài 4.", "Bài 4."), ("cu", "Bài 5.", "Bài 5."),
        ("giu", 8), ("vd", "Ví dụ 2."), ("cu", "Bài 6.", "Bài 6."), ("cu", "Bài 7.", "Bài 7."),
        ("tieu_de", "Mạch 3. Công thức nghiệm và nhận xét về nghiệm"),
        ("moi", "Bài 8."), ("moi", "Bài 9."), ("moi", "Bài 10."), ("moi", "Bài 11."),
        ("moi", "Bài 12."), ("moi", "Bài 13."), ("moi", "Bài 14."), ("cu", "Bài 8.", "Bài 15."),
    ],
    "practice2": [
        ("giu", 0), ("vd", "Ví dụ 3."),
        ("cu", "Bài 9.", "Bài 16."), ("moi", "Bài 17."), ("cu", "Bài 11.", "Bài 18."), ("moi", "Bài 19."),
        ("vd", "Ví dụ 4."), ("moi", "Bài 20."),
        ("giu", 8), ("vd", "Ví dụ 5."), ("cu", "Bài 14.", "Bài 21."), ("cu", "Bài 15.", "Bài 22."), ("moi", "Bài 23."),
        ("giu", 13), ("vd", "Ví dụ 6."), ("moi", "Bài 24."),
        ("giu", 16), ("vd", "Ví dụ 7."), ("cu", "Bài 18.", "Bài 25."), ("moi", "Bài 26."),
    ],
    "reflection": [
        ("giu", 0), ("giu", 1),
        ("cu", "Bài 20.", "Bài 27."), ("cu", "Bài 21.", "Bài 28."), ("cu", "Bài 22.", "Bài 29."),
        ("cu", "Bài 23.", "Bài 30."), ("moi", "Bài 31."), ("moi", "Bài 32."), ("moi", "Bài 33."),
    ] + [("moi", f"Bài {n}.") for n in range(34, 44)],
}
# bài cũ được thay bằng bài mới cùng vị trí (để lấy lời giải cũ làm nền cho Gemini)
GOC = {"Bài 3.": "Bài 3.", "Bài 17.": "Bài 10.", "Bài 19.": "Bài 12.", "Bài 20.": "Bài 13.", "Bài 23.": "Bài 16.",
       "Bài 24.": "Bài 17.", "Bài 26.": "Bài 19.", **{f"Bài {n}.": f"Bài {n - 10}." for n in range(34, 44)}}

ON, BT = "onclass", "btvn"


def B(stmt, dang, level, tier=ON, **kw):
    return {"statement": stmt, "dang_id": dang, "level": level, "tier": tier, **kw}


# ── ĐỀ MỚI (Claude chốt). "dap" = đáp án đúng cho Gemini (không in). ─────────────────────────────────────────
DE_MOI = {
    # Mạch 1 — thay Bài 3 cũ (phương án là đáp số phải giải ⇒ không phải NB): hỏi đúng một bước Δ.
    "Bài 3.": B(r"[NB] Phương trình $x^2+7x+12=0$ có $\Delta$ bằng \textit{(tách từ SGK 6{.}41)}", "NB2", 1,
                options=[r"$49$", r"$97$", r"$1$", r"$-1$"], dap="C ($\\Delta=7^2-4\\cdot1\\cdot12=49-48=1$)"),
    # Mạch 3 — câu NB đứng riêng bù câu dẫn đã bỏ ở Mạch 4–7.
    "Bài 8.": B(r"[NB] Phương trình $ax^2+bx+c=0$ ($a\ne 0$) có $\Delta>0$. Hai nghiệm phân biệt của phương trình là",
                "NB5", 1, options=[
                    r"$x_1=\dfrac{b+\sqrt{\Delta}}{2a}$ và $x_2=\dfrac{b-\sqrt{\Delta}}{2a}$",
                    r"$x_1=\dfrac{-b+\sqrt{\Delta}}{2a}$ và $x_2=\dfrac{-b-\sqrt{\Delta}}{2a}$",
                    r"$x_1=\dfrac{-b+\sqrt{\Delta}}{a}$ và $x_2=\dfrac{-b-\sqrt{\Delta}}{a}$",
                    r"$x_1=\dfrac{-b+\Delta}{2a}$ và $x_2=\dfrac{-b-\Delta}{2a}$"],
                dap="B (công thức nghiệm, SGK tr.13)"),
    "Bài 9.": B(r"[NB] Phương trình $ax^2+bx+c=0$ ($a\ne 0$) có $\Delta=0$. Nghiệm kép của phương trình là",
                "NB5", 1, options=[r"$x_1=x_2=\dfrac{b}{2a}$", r"$x_1=x_2=-\dfrac{b}{a}$",
                                   r"$x_1=x_2=-\dfrac{c}{a}$", r"$x_1=x_2=-\dfrac{b}{2a}$"],
                dap="D (công thức nghiệm, SGK tr.13)"),
    "Bài 10.": B(r"[NB] Cho phương trình $ax^2+bx+c=0$ ($a\ne 0$). Mỗi khẳng định sau đúng hay sai?", "NB6", 1,
                 dung_sai=[r"Nếu $\Delta>0$ thì phương trình có hai nghiệm phân biệt.",
                           r"Nếu $\Delta=0$ thì phương trình vô nghiệm.",
                           r"Điều kiện để phương trình có nghiệm là $\Delta>0$.",
                           r"Điều kiện để phương trình có nghiệm là $\Delta\ge 0$."],
                 dap="a) Đúng · b) Sai (Δ=0 có nghiệm kép) · c) Sai (Δ=0 phương trình vẫn có nghiệm kép, "
                     "điều kiện đúng là Δ≥0) · d) Đúng"),
    "Bài 11.": B(r"[NB] Biết $x=1$ là một nghiệm của phương trình $x^2+x+m=0$. Thay $x=1$ vào phương trình, ta được "
                 r"\textit{(tách từ GK2 THCS Phan Đình Giót, 2024--2025)}", "NB8", 1,
                 options=[r"$1^2+1+m=0$", r"$1^2-1+m=0$", r"$1^2+1-m=0$", r"$1+m=0$"],
                 dap="A (số $x_0$ là nghiệm khi $ax_0^2+bx_0+c=0$)"),
    "Bài 12.": B(r"[NB] Thay $m=5$ vào phương trình $x^2+2(m-3)x-2m+5=0$, ta được phương trình "
                 r"\textit{(tách từ GK2 THCS Nguyễn Trường Tộ, 2025--2026)}", "NB7", 1,
                 options=[r"$x^2+4x+5=0$", r"$x^2-4x-5=0$", r"$x^2+2x-5=0$", r"$x^2+4x-5=0$"],
                 dap="D ($2(5-3)=4$, $-2\\cdot5+5=-5$)"),
    "Bài 13.": B(r"[NB] Phương trình nào sau đây luôn có hai nghiệm phân biệt với mọi giá trị của $m$?", "NB7", 1,
                 options=[r"$x^2+mx+5=0$", r"$x^2+5x+m=0$", r"$x^2+mx-5=0$", r"$-x^2+mx-5=0$"],
                 dap="C ($a=1$, $c=-5$ trái dấu, $ac=-5<0$)"),
    "Bài 14.": B(r"[NB] Một phương trình bậc hai ẩn $x$ ($m$ là tham số) có $\Delta=(2m-1)^2$. Phương trình đó", "NB7", 1,
                 options=[r"luôn có hai nghiệm phân biệt với mọi $m$", r"luôn có nghiệm với mọi $m$",
                          r"vô nghiệm khi $m=\dfrac12$", r"luôn có nghiệm kép"],
                 dap="B ($(2m-1)^2\\ge 0$ với mọi $m$ nên $\\Delta\\ge 0$; khi $m=\\dfrac12$ thì $\\Delta=0$ nên A sai)"),
    # Mạch 4
    "Bài 17.": B(r"Sử dụng công thức nghiệm để giải phương trình $x^2-6x-14=0$. "
                 r"\textit{(HK2 Phòng GD\&ĐT Ba Đình, 2024--2025)}[[br]]a) [NB] Tính $\Delta$.[[br]]b) [TH] Giải phương trình.",
                 "NB5+TH1", 2, dap="a) Δ=92 · b) √Δ=2√23, x₁=3+√23, x₂=3−√23"),
    "Bài 19.": B(r"Giải các phương trình: (1) $6x^2-4x-1=0$, (2) $x^2-\sqrt{3}\,x+\sqrt{3}-1=0$. "
                 r"\textit{(GK2 xã Đông Anh, 2025--2026)}[[br]]a) [TH] Giải phương trình (1).[[br]]"
                 r"b) [NB] Tính $a+b+c$ của phương trình (2) rồi viết hai nghiệm.",
                 "NB5+TH1", 2, dap="a) Δ=40, x=(2±√10)/6 · b) a+b+c=0, x₁=1, x₂=√3−1"),
    "Bài 20.": B(r"[TH] Giải phương trình $(x+2)(x-10)=-36$. \textit{(GK1 THCS Thành Công, 2025--2026)}", "TH1", 2,
                 dap="x²−8x+16=0, Δ=0, nghiệm kép x₁=x₂=4"),
    # Mạch 5 — bài cuối mạch: đúng hai ý đề gốc (Tài liệu Mathtech, Dạng 2, Bài 9).
    "Bài 23.": B(r"Cho phương trình $x^2+(m-5)x-3(m-2)=0$ ($m$ là tham số).[[br]]"
                 r"a) [NB] Chứng minh rằng phương trình luôn có nghiệm $x=3$ với mọi $m$.[[br]]"
                 r"b) [TH] Tìm $m$ để phương trình có nghiệm kép.",
                 "NB6+TH2", 2, dap="a) 9+3(m−5)−3(m−2)=0 với mọi m · b) Δ=(m+1)², nghiệm kép khi m=−1"),
    # Mạch 6 — bài duy nhất = bài cuối mạch: đúng đề gốc.
    "Bài 24.": B(r"[TH] Biết rằng phương trình bậc hai $x^2+x+m=0$ có hai nghiệm là $x_1=1$ và $x_2$. "
                 r"Tính giá trị của biểu thức $A=2024x_1+2025x_2$. \textit{(GK2 THCS Phan Đình Giót, 2024--2025)}",
                 "TH4", 2, dap="m=−2, x²+x−2=0, Δ=9, x₂=−2, A=−2026"),
    # Mạch 7 — BÀI ĐÍCH: đúng đề gốc GK2 Nguyễn Trường Tộ (2 ý).
    "Bài 26.": B(r"Cho phương trình $x^2+2(m-3)x-2m+5=0$. \textit{(GK2 THCS Nguyễn Trường Tộ, 2025--2026)}[[br]]"
                 r"a) [TH] Giải phương trình với $m=5$.[[br]]"
                 r"b) [TH] Chứng minh phương trình luôn có hai nghiệm với mọi $m$.",
                 "TH3", 2, dap="a) x²+4x−5=0, Δ=36, x₁=1, x₂=−5 · b) Δ=4m²−16m+16=4(m−2)²≥0 ∀m "
                               "(m=2 thì Δ=0, hai nghiệm trùng nhau)"),
    # BTVN — câu NB đứng riêng bù câu dẫn bỏ ở Bài 34–43.
    "Bài 31.": B(r"Tính $\Delta$ của mỗi phương trình sau:[[br]]a) [NB] $2x^2-5x+1=0$[[br]]b) [NB] $x^2+8x+16=0$[[br]]"
                 r"c) [NB] $x^2-x+1=0$ \textit{(tách từ SGK Luyện tập 5 tr.14)}[[br]]d) [NB] $x^2-2\sqrt{5}\,x+2=0$[[br]]"
                 r"e) [NB] $4x^2+28x+49=0$[[br]]f) [NB] $3x^2-3\sqrt{2}\,x+1=0$ \textit{(tách từ SGK 6{.}11)}",
                 "NB5", 1, BT, dap="a) 17 · b) 0 · c) −3 · d) 12 · e) 0 · f) 6"),
    "Bài 32.": B(r"Cho phương trình $ax^2+bx+c=0$ ($a\ne 0$). Viết điều kiện của $\Delta$ để phương trình:[[br]]"
                 r"a) [NB] có nghiệm kép[[br]]b) [NB] vô nghiệm[[br]]c) [NB] có nghiệm",
                 "NB6", 1, BT, dap="a) Δ=0 · b) Δ<0 · c) Δ≥0"),
    "Bài 33.": B(r"Trả lời các câu hỏi sau:[[br]]a) [NB] Phương trình $x^2-2mx-3=0$ có $a$ và $c$ cùng dấu hay trái dấu? "
                 r"\textit{(tách từ GK2 THCS Cầu Diễn, 2025--2026)}[[br]]"
                 r"b) [NB] Một phương trình bậc hai ẩn $x$ có $\Delta=(m+3)^2$. Phương trình đó có nghiệm với mọi $m$ không? Vì sao?",
                 "NB7", 1, BT, dap="a) a=1, c=−3, ac=−3<0: trái dấu · b) có, vì (m+3)²≥0 với mọi m nên Δ≥0"),
    "Bài 34.": B(r"[TH] Giải phương trình $3x^2+7x+2=0$. \textit{(GK2 Ban Mai School, 2025--2026)}", "TH1", 2, BT,
                 dap="Δ=25, x₁=−1/3, x₂=−2"),
    "Bài 35.": B(r"[TH] Giải phương trình $3x^2-x-5=0$. \textit{(GK2 THCS Tây Mỗ 3, 2025--2026)}", "TH1", 2, BT,
                 dap="Δ=61, x=(1±√61)/6"),
    "Bài 36.": B(r"[TH] Cho phương trình bậc hai $x^2+3x+m=0$. Giải phương trình trên khi $m=2$. "
                 r"\textit{(CK2 THCS Bế Văn Đàn, 2025--2026)}", "TH1", 2, BT, dap="x²+3x+2=0, Δ=1, x₁=−1, x₂=−2"),
    "Bài 37.": B(r"[TH] Giải phương trình $2x^2-(x+1)^2=x-3$. \textit{(GK2 Ban Mai School, 2025--2026)}", "TH1", 2, BT,
                 dap="x²−3x+2=0, Δ=1, x₁=2, x₂=1"),
    "Bài 38.": B(r"[TH] Giải phương trình $(2x+3)^2=(x-5)^2$. \textit{(GK1 THCS Thạch Bàn, 2024--2025)}", "TH1", 2, BT,
                 dap="3x²+22x−16=0, Δ=676, x₁=2/3, x₂=−8"),
    "Bài 39.": B(r"[TH] Giải phương trình $4x^2=(x-12)^2$. \textit{(GK1 THCS Giảng Võ, 2024--2025)}", "TH1", 2, BT,
                 dap="x²+8x−48=0, Δ=256, x₁=4, x₂=−12"),
    "Bài 40.": B(r"[TH] Cho phương trình $4x^2+4mx+m+6=0$. Tìm $m$ để phương trình có nghiệm kép.", "TH2", 2, BT,
                 dap="Δ=16(m²−m−6), m=3 hoặc m=−2"),
    "Bài 41.": B(r"[TH] Cho phương trình $x^2-2(m+3)x+m^2+3=0$. Tìm $m$ để phương trình có hai nghiệm phân biệt.",
                 "TH2", 2, BT, dap="Δ=24m+24, m>−1"),
    "Bài 42.": B(r"[TH] Cho phương trình $x^2-2mx-3=0$. Chứng minh phương trình luôn có hai nghiệm phân biệt với mọi $m$. "
                 r"\textit{(GK2 THCS Cầu Diễn, 2025--2026)}", "TH3", 2, BT, dap="ac=−3<0 nên a, c trái dấu"),
    "Bài 43.": B(r"[TH] Cho phương trình $x^2-mx+m-1=0$ ($m$ là tham số). Chứng minh rằng phương trình luôn có nghiệm "
                 r"với mọi $m$. \textit{(thi thử vào 10 lần 1, Phòng GD\&ĐT Thanh Oai, 2024--2025)}", "TH3", 2, BT,
                 dap="Δ=m²−4m+4=(m−2)²≥0"),
}


def kiem_sympy():
    import sympy as sp
    x, m = sp.symbols("x m")
    D = lambda a, b, c: sp.expand(b**2 - 4*a*c)  # noqa: E731
    ok = []
    ok.append(D(1, 7, 12) == 1)
    ok.append(D(1, -6, -14) == 92 and sp.sqrt(92) == 2*sp.sqrt(23))
    ok.append(set(sp.solve(x**2 - 6*x - 14)) == {3 + sp.sqrt(23), 3 - sp.sqrt(23)})
    ok.append(D(6, -4, -1) == 40 and set(sp.solve(6*x**2 - 4*x - 1)) == {(2 + sp.sqrt(10))/6, (2 - sp.sqrt(10))/6})
    ok.append(sp.simplify(1 - sp.sqrt(3) + sp.sqrt(3) - 1) == 0
              and set(sp.solve(x**2 - sp.sqrt(3)*x + sp.sqrt(3) - 1)) == {1, sp.sqrt(3) - 1})
    ok.append(sp.expand((x + 2)*(x - 10) + 36) == x**2 - 8*x + 16 and sp.solve(x**2 - 8*x + 16) == [4])
    e = x**2 + (m - 5)*x - 3*(m - 2)
    ok.append(sp.expand(e.subs(x, 3)) == 0 and sp.factor(D(1, m - 5, -3*(m - 2))) == (m + 1)**2)
    ok.append(sp.solve(1 + 1 + m, m) == [-2] and set(sp.solve(x**2 + x - 2)) == {1, -2} and 2024 - 2*2025 == -2026)
    f = x**2 + 2*(m - 3)*x - 2*m + 5
    ok.append(sp.expand(f.subs(m, 5)) == x**2 + 4*x - 5 and set(sp.solve(x**2 + 4*x - 5)) == {1, -5})
    ok.append(sp.factor(D(1, 2*(m - 3), -2*m + 5)) == 4*(m - 2)**2)
    ok.append([D(2, -5, 1), D(1, 8, 16), D(1, -1, 1), sp.expand(D(1, -2*sp.sqrt(5), 2)), D(4, 28, 49),
               sp.expand(D(3, -3*sp.sqrt(2), 1))] == [17, 0, -3, 12, 0, 6])
    ok.append(D(3, 7, 2) == 25 and set(sp.solve(3*x**2 + 7*x + 2)) == {sp.Rational(-1, 3), -2})
    ok.append(D(3, -1, -5) == 61)
    ok.append(set(sp.solve(x**2 + 3*x + 2)) == {-1, -2})
    ok.append(sp.expand(2*x**2 - (x + 1)**2 - x + 3) == x**2 - 3*x + 2)
    ok.append(sp.expand((2*x + 3)**2 - (x - 5)**2) == 3*x**2 + 22*x - 16
              and set(sp.solve(3*x**2 + 22*x - 16)) == {sp.Rational(2, 3), -8})
    ok.append(set(sp.solve(4*x**2 - (x - 12)**2)) == {4, -12})
    ok.append(sp.expand(D(4, 4*m, m + 6) - 16*(m - 3)*(m + 2)) == 0 and set(sp.solve(D(4, 4*m, m + 6), m)) == {3, -2})
    ok.append(sp.expand(D(1, -2*(m + 3), m**2 + 3)) == 24*m + 24)
    ok.append(sp.factor(D(1, -m, m - 1)) == (m - 2)**2)
    # Bài 13: chỉ phương án C có ac<0; A, B, D có Δ không luôn dương
    ok.append([sp.expand(D(1, m, 5)), sp.expand(D(1, 5, m)), sp.expand(D(-1, m, -5))] == [m**2 - 20, 25 - 4*m, m**2 - 20])
    # Bài 14: Δ=(2m−1)² = 0 tại m = 1/2
    ok.append(sp.solve((2*m - 1)**2, m) == [sp.Rational(1, 2)])
    assert all(ok), [i for i, v in enumerate(ok) if not v]
    print(f"SymPy: {len(ok)}/{len(ok)} đáp số đúng.")


def dem_the(blocks):
    tag = re.compile(r"\[(NB|TH|VD|VDC)\]")
    dem = {}
    for b in blocks:
        ma = [s.strip() for s in re.split(r"[+,]", b["dang_id"]) if s.strip()]
        for t in tag.findall(b["statement"]):
            k = next((s for s in ma if re.match(t + r"\d", s)), ma[0])
            dem[(b["tier"], k)] = dem.get((b["tier"], k), 0) + 1
    return dem


def so_tm(dem):
    rows = json.loads((REPO / TM).read_text())["phieu"][0]["rows"]
    c, lech = {}, []
    for r in rows:
        c[r["band"]] = c.get(r["band"], 0) + 1
        k = f"{r['band']}{c[r['band']]}"
        for seg in ("onclass", "btvn"):
            if dem.get((seg, k), 0) != r[seg]:
                lech.append(f"{k} {seg}: {dem.get((seg, k), 0)} / TM {r[seg]}")
    return lech


if __name__ == "__main__":
    kiem_sympy()
    print("DE_MOI:", len(DE_MOI), "bài")
