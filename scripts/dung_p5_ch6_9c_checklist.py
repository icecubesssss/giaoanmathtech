#!/usr/bin/env python3
"""Dựng lại Phiếu 5 Chương VI lớp 9C đạt 100% Checklist 23/11/2026 + thuyet-minh.json mới.

Khắc phục trọn vẹn:
1. Duyệt cũ P6.5: thêm Viète không đối xứng (Ví dụ hạ bậc Nghĩa Tân 2025, Bài trên lớp Lê Ngọc Hân 2024,
   BTVN luyện đề 5), bỏ bài lập phương trình thừa (giữ 1 ví dụ lãi kép + 1 bài lãi kép + 1 TN trên lớp; 2 BTVN).
2. Luật bớt giàn giáo dần: bài VD trên lớp & toàn bộ 10 bài tự luận BTVN để đề nguyên; bù câu NB đứng riêng
   ở đầu chặng / đầu BTVN (đúng thứ tự TN → TLN) khớp 100% dang_id của thuyet-minh.json.
3. Checklist 23/11/2026 (§16): Mở màn Kiểm tra bài cũ 3--5 phút, Lý thuyết đóng khung noted/theory (lấy từ
   bản P1--P4 đã bỏ "biệt thức"), bọc mọi nguồn đề bằng [[nguon:...]].
"""
from __future__ import annotations

import json
import re
from pathlib import Path
import sympy as sp

REPO = Path(__file__).resolve().parents[1]
BASE = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai"
P5_PATH = BASE / "phieu-5-luyen-tap-chung-bai-tap-cuoi-chuong-vi.json"

SRC_PAT = re.compile(r"\\textit\{\(((?:[^{}]|\{[^{}]*\})*)\)\}")
SRC_KW = re.compile(
    r"HK|GK|CK|SGK|THCS|THPT|Phòng|Sở|tách từ|tài liệu|minh ho|thi thử|KSCL|vào 10|cùng dạng|ngân hàng|số liệu",
    re.I,
)


def wrap_nguon(s: str) -> str:
    return SRC_PAT.sub(lambda m: f"[[nguon:{m.group(1)}]]" if SRC_KW.search(m.group(1)) else m.group(0), s)


def strip_scaffolding_head(stmt: str) -> str:
    return wrap_nguon(stmt.split("[[br]]")[0].strip())


def verify_math():
    m = sp.Symbol("m", real=True)
    assert sp.solve_univariate_inequality(-3 * m > 9, m) == (m < -3)
    sol_lnh = sp.solve(sp.Eq((-3 * m - 7) * (2 * m + 5), 2 * m), m)
    assert set(sol_lnh) == {sp.Rational(-5, 3), sp.Rational(-7, 2)}, sol_lnh
    assert sp.Rational(3, -1) + sp.Rational(-1, 3) - 2 == sp.Rational(-16, 3)
    # Đức Giang: x^2 - 2(m+1)x + m^2+2 = 0 => Delta = 8m-4; m=2 => x^2-6x+6=0 => A=(36-12)/6=4
    assert sp.expand(4 * (m + 1) ** 2 - 4 * (m**2 + 2)) == 8 * m - 4
    assert (6**2 - 2 * 6) // 6 == 4


def load_boxed_concept() -> list[dict]:
    items = [
        ("phieu-1-phuong-trinh-bac-hai-bien-luan-so-nghiem.json", "3. Công thức nghiệm", "1. Công thức nghiệm của phương trình bậc hai"),
        ("phieu-1-phuong-trinh-bac-hai-bien-luan-so-nghiem.json", "4. Nhận xét khi", "2. Nhận xét khi $a$ và $c$ trái dấu"),
        ("phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json", "1. Định lí Viète", "3. Định lí Viète"),
        ("phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json", "2. Biết một nghiệm", "4. Biết một nghiệm, tìm nghiệm còn lại"),
        ("phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json", "4. Biểu thức đối xứng", "5. Biểu thức đối xứng của hai nghiệm"),
        ("phieu-4-giai-bai-toan-bang-cach-lap-phuong-trinh.json", "Các bước giải bài toán", "7. Các bước giải bài toán bằng cách lập phương trình"),
    ]
    out = []
    for fn, prefix, new_title in items:
        d = json.loads((BASE / fn).read_text())
        bl = next(st for st in d["stages"] if st["kind"] == "concept")["blocks"]
        hit = next(b for b in bl if b.get("type") == "noted" and b.get("variant") == "theory" and b.get("title", "").startswith(prefix))
        out.append({"type": "noted", "variant": "theory", "title": new_title, "text": hit["text"]})
    out.insert(
        5,
        {
            "type": "noted",
            "variant": "theory",
            "title": "6. Biểu thức không đối xứng (hạ bậc và hệ thức bậc nhất)",
            "text": (
                r"$\bullet$\; Hệ thức bậc nhất $ax_1+bx_2=c$: ghép với $x_1+x_2=-\dfrac ba$ thành hệ tìm $x_1$, $x_2$, rồi thay vào tích $x_1x_2=\dfrac ca$.[[br]]"
                r"$\bullet$\; Hạ bậc: nếu $x_1$ là nghiệm của $ax^2+bx+c=0$ thì $ax_1^2=-bx_1-c$, thay vào biểu thức để đưa về tổng và tích."
            ),
        },
    )
    return out


def clean_single_sol(raw_sol: str) -> str:
    lines = []
    for idx, seg in enumerate(raw_sol.split("[[br]]")):
        s = re.sub(r"^(?:\\hspace\*\{1\.4em\})?[a-e]\)\s*", "", seg).strip()
        s = re.sub(r"^Theo câu [a-e]\)(?:\s*và\s*câu\s*[a-e]\))?,\s*", "", s)
        if s:
            s = s[0].upper() + s[1:] if s[0].islower() else s
            lines.append(s if idx == 0 else r"\hspace*{1.4em}" + s)
    return "[[br]]".join(lines)


def main():
    verify_math()
    old = json.loads(P5_PATH.read_text())
    old_by_label = {
        b["label"]: b
        for st in old["stages"]
        for b in st["blocks"]
        if b.get("type") == "problem"
    }
    old_ex = {}
    for st in old["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "noted" and b.get("variant") == "example":
                m = re.search(r"\\textbf\{(Ví dụ \d+\.)\}", b["text"])
                if m:
                    old_ex[m.group(1)] = b["text"]

    # ── Stage 1: Review ──────────────────────────────────────────────────────
    st_review = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": "Kiểm tra bài cũ 3--5 phút: ôn nhanh tổng quát ba trụ cột của chương VI (công thức nghiệm, định lí Viète, hạ bậc) trước khi vào tổng ôn và kiểm tra chương.",
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    r"Nhắc nhanh ba công cụ cốt lõi của chương VI trước khi luyện tập chung:[[br]]"
                    r"1) Với phương trình $x^2-3x-4=0$, nhẩm nhanh hai nghiệm và nêu tổng, tích hai nghiệm.[[br]]"
                    r"2) Khi nào được áp dụng định lí Viète cho phương trình $ax^2+bx+c=0$ ($a\ne0$)?[[br]]"
                    r"3) Nếu $x_1$ là nghiệm của phương trình $x^2-4x+2=0$, viết $x_1^2$ theo $x_1$."
                ),
            },
            {"type": "para", "text": r"\textbf{Nhắc lại kiến thức đã học.}"},
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    r"$\bullet$\; Hằng đẳng thức $(a+b)^2=a^2+2ab+b^2$, khai triển và rút gọn biểu thức (Toán 8).[[br]]"
                    r"$\bullet$\; Giải hệ hai phương trình bậc nhất hai ẩn (Chương I).[[br]]"
                    r"$\bullet$\; Công thức chuyển động $s=v\cdot t$, năng suất, lãi suất theo phần trăm."
                ),
            },
        ],
    }

    # ── Stage 2: Concept (7 khung noted/theory) ──────────────────────────────
    st_concept = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": "Hệ thống nhanh 7 khung kiến thức trọng tâm toàn chương VI để học sinh đối chiếu trước khi làm bài tổng hợp và đề kiểm tra.",
        "blocks": load_boxed_concept(),
    }

    # ── Stage 3: Practice 1 — Tổng ôn giải PT và định lí Viète ──────────────
    # Order inside Khởi động: ALL TN first (Bài 1 NB1, Bài 2 NB4, Bài 3 NB6) -> TLN after (Bài 4 NB3, Bài 5 NB8)!
    b1 = dict(old_by_label["Bài 1."])
    b1["label"], b1["dang_id"], b1["statement"] = "Bài 1.", "NB1", wrap_nguon(b1["statement"])
    b2_tn = dict(old_by_label["Bài 3."])
    b2_tn["label"], b2_tn["dang_id"], b2_tn["statement"] = "Bài 2.", "NB4", wrap_nguon(b2_tn["statement"])
    b4_tln = dict(old_by_label["Bài 2."])
    b4_tln["label"], b4_tln["dang_id"], b4_tln["statement"] = "Bài 4.", "NB3", wrap_nguon(b4_tln["statement"])

    vd1 = wrap_nguon(old_ex["Ví dụ 1."])
    vd2_nghiatan = (
        r"\textbf{Ví dụ 2.} Cho phương trình bậc hai $x^2-4x+2=0$. Gọi $x_1$, $x_2$ là hai nghiệm của phương trình. "
        r"Không giải phương trình, hãy tìm các giá trị của tham số $m$ thỏa mãn bất phương trình "
        r"$mx_1(x_1-3)+5>14-m(x_2^2+3x_1-15)$. [[nguon:HK2 THCS Nghĩa Tân, 2025--2026]][[br]]"
        r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
        r"Ta có $a=1$, $b=-4$, $c=2$.[[br]]"
        r"$\Delta=(-4)^2-4\cdot 1\cdot 2=[[fill:8]]>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
        r"Theo định lí Viète, ta có $x_1+x_2=4$ và $x_1x_2=2$.[[br]]"
        r"Vì $x_1$, $x_2$ là nghiệm của phương trình $x^2-4x+2=0$ nên $x_1^2=[[fill:4x_1-2]]$ và $x_2^2=4x_2-2$.[[br]]"
        r"Ta có $x_1(x_1-3)=x_1^2-3x_1=(4x_1-2)-3x_1=[[fill:x_1-2]]$.[[br]]"
        r"Bất phương trình trở thành $m(x_1-2)+5>14-m(4x_2-2+3x_1-15)$.[[br]]"
        r"Chuyển vế và thu gọn, ta được $m\big(4([[fill:x_1+x_2]])-19\big)>9$.[[br]]"
        r"Thay $x_1+x_2=[[fill:4]]$, ta được $m(16-19)>9$, hay $-3m>9$.[[br]]"
        r"Vậy $m<[[fill:-3]]$."
    )

    p1_blocks = [
        {
            "type": "para",
            "text": r"\textbf{Đích của buổi học:} Bài 12 — tìm $m$ để hai nghiệm thỏa mãn hệ thức cho trước và hoàn thiện ôn tập chuẩn bị kiểm tra chương VI.",
        },
        {"type": "para", "variant": "heading", "text": "Mạch 1. Khởi động — Giải phương trình và định lí Viète"},
        b1,
        b2_tn,
        {
            "type": "problem",
            "label": "Bài 3.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB6",
            "statement": r"[NB] Phương trình $x^2-2(m+1)x+m^2+2=0$ có $\Delta=8m-4$. Điều kiện của $m$ để phương trình có hai nghiệm phân biệt là [[nguon:tách từ GK2 THCS Đức Giang, 2025--2026]]",
            "options": [r"$m>\dfrac12$", r"$m\ge\dfrac12$", r"$m<\dfrac12$", r"$m>2$"],
            "answer": "A",
            "solution": r"Chọn A. Phương trình có hai nghiệm phân biệt khi $\Delta=8m-4>0$, hay $m>\dfrac12$.",
        },
        b4_tln,
        {
            "type": "problem",
            "label": "Bài 5.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB8",
            "statement": (
                r"Cho phương trình $x^2+(m+2)x+2m=0$ có hai nghiệm $x_1$, $x_2$. [[nguon:tách từ GK2 THCS Lê Ngọc Hân, 2024--2025]][[br]]"
                r"a) [NB] Tính $\Delta$ theo $m$ và rút gọn thành bình phương.[[br]]"
                r"b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$."
            ),
            "solution": (
                r"a) $\Delta=(m+2)^2-4\cdot 1\cdot 2m=m^2-4m+4=(m-2)^2$.[[br]]"
                r"b) Theo định lí Viète, $x_1+x_2=-(m+2)$ và $x_1x_2=2m$."
            ),
        },
        {"type": "noted", "variant": "example", "text": vd1},
        {
            "type": "problem",
            "label": "Bài 6.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "TH2",
            "statement": (
                r"Cho phương trình $x^2-2(m+1)x+m^2+2=0$ ($m$ là tham số). [[nguon:GK2 THCS Đức Giang, 2025--2026]][[br]]"
                r"a) [TH] Tìm điều kiện của $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
                r"b) [TH] Với $m=2$, không giải phương trình, hãy tính giá trị của biểu thức $A=\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$."
            ),
            "solution": (
                r"a) Ta có $a=1$, $b=-2(m+1)$, $c=m^2+2$.[[br]]"
                r"\hspace*{1.4em}$\Delta=[-2(m+1)]^2-4\cdot 1\cdot(m^2+2)=4m^2+8m+4-4m^2-8=8m-4$.[[br]]"
                r"\hspace*{1.4em}Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $8m-4>0$, hay $m>\dfrac12$.[[br]]"
                r"\hspace*{1.4em}Vậy $m>\dfrac12$.[[br]]"
                r"b) Với $m=2$ (thỏa mãn $m>\dfrac12$), phương trình trở thành $x^2-6x+6=0$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=6$ và $x_1x_2=6\ne0$ (nên $x_1\ne0$, $x_2\ne0$).[[br]]"
                r"\hspace*{1.4em}Ta có $A=\dfrac{x_1^2+x_2^2}{x_1x_2}=\dfrac{(x_1+x_2)^2-2x_1x_2}{x_1x_2}=\dfrac{6^2-2\cdot 6}{6}=\dfrac{24}{6}=4$.[[br]]"
                r"\hspace*{1.4em}Vậy $A=4$."
            ),
        },
        {"type": "para", "variant": "heading", "text": "Mạch 2. Biểu thức không đối xứng (hạ bậc và hệ thức bậc nhất)"},
        {"type": "noted", "variant": "example", "text": vd2_nghiatan},
        {
            "type": "problem",
            "label": "Bài 7.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB8+TH4",
            "statement": (
                r"Cho phương trình bậc hai (ẩn $x$): $x^2+(m+2)x+2m=0$. [[nguon:GK2 THCS Lê Ngọc Hân, 2024--2025]][[br]]"
                r"a) [NB] Biết phương trình có một nghiệm $x=3$, thay $x=3$ tìm $m$ rồi tìm nghiệm còn lại.[[br]]"
                r"b) [NB] Kết hợp $x_1+x_2=-(m+2)$ với $2x_1+3x_2=1$, biểu diễn $x_2$ theo $m$.[[br]]"
                r"c) [TH] Tìm $m$ biết phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $2x_1+3x_2=1$."
            ),
            "solution": (
                r"a) Thay $x=3$ vào phương trình được $9+3(m+2)+2m=0$, hay $5m+15=0$, nên $m=-3$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=-(-3+2)=1$, nên nghiệm còn lại là $1-3=-2$.[[br]]"
                r"b) Nhân hai vế của $x_1+x_2=-(m+2)$ với $2$ được $2x_1+2x_2=-2m-4$.[[br]]"
                r"\hspace*{1.4em}Trừ $2x_1+3x_2=1$ cho phương trình này được $x_2=2m+5$.[[br]]"
                r"c) Ta có $\Delta=(m-2)^2\ge0$ với mọi $m$, nên phương trình luôn có hai nghiệm $x_1$, $x_2$.[[br]]"
                r"\hspace*{1.4em}Theo câu b), $x_2=2m+5$ nên $x_1=-(m+2)-(2m+5)=-3m-7$.[[br]]"
                r"\hspace*{1.4em}Thay vào tích $x_1x_2=2m$, ta được $(-3m-7)(2m+5)=2m$.[[br]]"
                r"\hspace*{1.4em}Thu gọn được $6m^2+31m+35=0$.[[br]]"
                r"\hspace*{1.4em}Ta có $\Delta_m=31^2-4\cdot 6\cdot 35=121$, $\sqrt{\Delta_m}=11$.[[br]]"
                r"\hspace*{1.4em}Phương trình ẩn $m$ có hai nghiệm $m=-\dfrac53$ hoặc $m=-\dfrac72$.[[br]]"
                r"\hspace*{1.4em}Vậy $m=-\dfrac53$ hoặc $m=-\dfrac72$."
            ),
        },
    ]

    st_p1 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Giải PT và định lí Viète",
        "teacher_note": "Bài 1--5 khởi động nhanh cả lớp. Chữa Ví dụ 1, Ví dụ 2 (hạ bậc không đối xứng) rồi học sinh làm Bài 6, Bài 7.",
        "blocks": p1_blocks,
    }

    # ── Stage 4: Practice 2 — Lãi kép & Tìm m tổng hợp ──────────────────────
    b8_sgk = dict(old_by_label["Bài 8."])
    b8_sgk["label"], b8_sgk["dang_id"], b8_sgk["statement"] = "Bài 8.", "NB2", wrap_nguon(b8_sgk["statement"])

    vd3_laikep = wrap_nguon(old_ex["Ví dụ 4."]).replace(r"\textbf{Ví dụ 4.}", r"\textbf{Ví dụ 3.}", 1)
    vd4_lhp = wrap_nguon(old_ex["Ví dụ 5."]).replace(r"\textbf{Ví dụ 5.}", r"\textbf{Ví dụ 4.}", 1)

    old_b9 = old_by_label["Bài 9."]
    old_b10 = old_by_label["Bài 10."]

    b11_sol = old_b9["solution"]
    if "[[br]]d) " in b11_sol:
        parts = b11_sol.split("[[br]]")
        p_a = re.sub(r"^a\)\s*", "", parts[0])
        p_b = re.sub(r"^b\)\s*", "", parts[1])
        p_c = re.sub(r"^c\)\s*", "", parts[2])
        p_d = re.sub(r"^d\)\s*", "", "[[br]]".join(parts[3:]))
        b11_sol = f"a) {p_a} {p_b}[[br]]b) {p_c}[[br]]c) {p_d}".replace("Theo câu c)", "Theo câu b)")

    p2_blocks = [
        {"type": "para", "variant": "heading", "text": r"Mạch 3. Lập phương trình (lãi kép) và tìm $m$ tổng hợp"},
        b8_sgk,
        {
            "type": "problem",
            "label": "Bài 9.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB7",
            "statement": r"[NB] Gửi $100$ triệu đồng kì hạn $1$ năm với lãi suất $x$ mỗi năm ($x>0$). Tổng số tiền cả gốc và lãi sau $1$ năm (triệu đồng) là [[nguon:tách từ SGK Toán 9 tập hai, Bài tập 6{.}51]]",
            "options": [r"$100+x$", r"$100(1+x)$", r"$100x$", r"$100(1-x)$"],
            "answer": "B",
            "solution": r"Chọn B. Tiền lãi sau $1$ năm là $100x$, nên cả gốc và lãi là $100+100x=100(1+x)$ (triệu đồng).",
        },
        {
            "type": "problem",
            "label": "Bài 10.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB5",
            "statement": (
                r"Cho phương trình $x^2+(m+1)x-3=0$ ($m$ là tham số). [[nguon:tách từ HK2 Phòng GD\&ĐT Hà Đông, 2024--2025]][[br]]"
                r"a) [NB] Vì sao phương trình luôn có hai nghiệm phân biệt $x_1$, $x_2$ khác $0$ với mọi $m$?[[br]]"
                r"b) [NB] Viết $\dfrac{1}{x_1}+\dfrac{1}{x_2}$ theo $m$."
            ),
            "solution": (
                r"a) Vì $a\cdot c=1\cdot(-3)=-3<0$ nên phương trình luôn có hai nghiệm phân biệt trái dấu (đều khác $0$).[[br]]"
                r"b) Theo định lí Viète, $x_1+x_2=-(m+1)$ và $x_1x_2=-3$, nên $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{-(m+1)}{-3}=\dfrac{m+1}{3}$."
            ),
        },
        {"type": "noted", "variant": "example", "text": vd3_laikep},
        {
            "type": "problem",
            "label": "Bài 11.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB7+TH3",
            "statement": (
                strip_scaffolding_head(old_b9["statement"])
                + "[[br]]"
                + r"a) [NB] Gọi lãi suất mỗi năm là $x$ ($x>0$). Viết số tiền bác Hương có ngay sau khi gửi thêm $50$ triệu đồng ở cuối năm thứ nhất.[[br]]"
                + r"b) [NB] Viết tổng số tiền bác Hương nhận được sau hai năm theo $x$.[[br]]"
                + r"c) [TH] Lập phương trình, giải phương trình và tìm lãi suất mỗi năm."
            ),
            "solution": b11_sol,
        },
        {"type": "noted", "variant": "example", "text": vd4_lhp},
        {
            "type": "problem",
            "label": "Bài 12.",
            "tier": "onclass",
            "level": 3,
            "dang_id": "VD1",
            "statement": r"[VD] " + strip_scaffolding_head(old_b10["statement"]),
            "solution": clean_single_sol(old_b10["solution"]),
        },
    ]

    st_p2 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Lập PT và bài toán tổng hợp",
        "teacher_note": "Bài 8--10 hỏi nhanh cả lớp. Làm Ví dụ 3 (lãi kép) rồi học sinh làm Bài 11; chữa Ví dụ 4 rồi cho học sinh tự giải trọn Bài 12 không gợi ý.",
        "blocks": p2_blocks,
    }

    # ── Stage 5: Reflection + BTVN (26 NB + 8 TH + 2 VD) ─────────────────────
    def btvn_from_old(old_l: str, new_l: str, dang_id: str, level: int = 2) -> dict:
        ob = old_by_label[old_l]
        tag = "[VD]" if level == 3 else "[TH]"
        return {
            "type": "problem",
            "label": new_l,
            "tier": "btvn",
            "level": level,
            "dang_id": dang_id,
            "statement": f"{tag} {strip_scaffolding_head(ob['statement'])}",
            "solution": clean_single_sol(ob["solution"]),
        }

    btvn_nb = [
        {
            "type": "problem",
            "label": "Bài 13.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB11",
            "statement": (
                r"Cho phương trình $2x(x+3)-x^2+9=0$. [[nguon:tách từ GK1 THCS Ngô Sỹ Liên, 2024--2025]][[br]]"
                r"a) [NB] Khai triển và thu gọn về dạng $ax^2+bx+c=0$.[[br]]"
                r"b) [NB] Viết vế trái vừa thu gọn dưới dạng bình phương của một tổng."
            ),
            "solution": r"a) $2x^2+6x-x^2+9=0$, hay $x^2+6x+9=0$.[[br]]b) $(x+3)^2=0$.",
        },
        {
            "type": "problem",
            "label": "Bài 14.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB12",
            "statement": (
                r"Cho phương trình $2(x-1)^2=-2x+a$. [[nguon:tách từ đề minh họa vào 10, THCS Thịnh Quang, 2025--2026]][[br]]"
                r"a) [NB] Đưa phương trình về dạng $ax^2+bx+c=0$.[[br]]"
                r"b) [NB] Viết tổng hai nghiệm theo định lí Viète."
            ),
            "solution": r"a) $2x^2-4x+2+2x-a=0$, hay $2x^2-2x+2-a=0$.[[br]]b) $x_1+x_2=-\dfrac{-2}{2}=1$.",
        },
        {
            "type": "problem",
            "label": "Bài 15.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB10",
            "statement": (
                r"Cho phương trình $x^2-ax+3=0$ có một nghiệm $x_1=3-\sqrt6$. [[nguon:tách từ đề luyện thi vào 10 số 23, Mathtech, 2025--2026]][[br]]"
                r"a) [NB] Tích hai nghiệm $x_1x_2$ bằng bao nhiêu?[[br]]"
                r"b) [NB] Tìm nghiệm còn lại $x_2=\dfrac{3}{x_1}$."
            ),
            "solution": r"a) $x_1x_2=3$.[[br]]b) $x_2=\dfrac{3}{3-\sqrt6}=\dfrac{3(3+\sqrt6)}{9-6}=3+\sqrt6$.",
        },
        {
            "type": "problem",
            "label": "Bài 16.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB9",
            "statement": (
                r"Cho phương trình $x^2+4x-3=0$ có hai nghiệm $x_1$, $x_2$. [[nguon:tách từ HK2 THCS Nguyễn Du, 2025--2026]][[br]]"
                r"a) [NB] Tính $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"b) [NB] Chuyển vế hệ thức $x_2^2-mx_2=x_1(m-x_1)$ để nhóm thành $x_1^2+x_2^2=m(x_1+x_2)$."
            ),
            "solution": r"a) $x_1+x_2=-4$ và $x_1x_2=-3$.[[br]]b) $x_2^2-mx_2=mx_1-x_1^2$, hay $x_1^2+x_2^2=m(x_1+x_2)$.",
        },
        {
            "type": "problem",
            "label": "Bài 17.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB13",
            "statement": (
                r"Cho phương trình $x^2-2(m+1)x+m-4=0$. [[nguon:tách từ đề minh họa vào 10, THCS Phương Mai, 2025--2026]][[br]]"
                r"a) [NB] Chỉ rõ các hệ số $a$, $b$, $c$.[[br]]"
                r"b) [NB] Tính $\Delta$ theo $m$.[[br]]"
                r"c) [NB] Viết $4m^2+4m+20$ thành dạng $(2m+1)^2+k$."
            ),
            "solution": r"a) $a=1$, $b=-2(m+1)$, $c=m-4$.[[br]]b) $\Delta=4(m+1)^2-4(m-4)=4m^2+4m+20$.[[br]]c) $(2m+1)^2+19$.",
        },
        {
            "type": "problem",
            "label": "Bài 18.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB8",
            "statement": (
                r"Cho phương trình $x^2-2x+m=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $3x_1+2x_2=7$. [[nguon:tách từ đề luyện thi vào 10 số 5, Mathtech, 2025--2026]][[br]]"
                r"a) [NB] Tính $\Delta$ theo $m$.[[br]]"
                r"b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]"
                r"c) [NB] Từ $x_1+x_2=2$ và $3x_1+2x_2=7$, tìm $x_1$ và $x_2$."
            ),
            "solution": (
                r"a) $\Delta=4-4m$.[[br]]"
                r"b) $x_1+x_2=2$ và $x_1x_2=m$.[[br]]"
                r"c) $3x_1+2x_2=2(x_1+x_2)+x_1=4+x_1=7$, nên $x_1=3$ và $x_2=-1$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 19.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB7",
            "statement": (
                r"Thực hiện nhanh từng bước chuẩn bị cho bài lập phương trình:[[br]]"
                r"a) [NB] Đổi $15$ phút ra giờ.[[br]]"
                r"b) [NB] Đổi $1$ giờ $12$ phút ra giờ.[[br]]"
                r"c) [NB] Đi quãng đường $90$ km với vận tốc $x$ (km/h, $x>0$), viết thời gian đi theo $x$.[[br]]"
                r"d) [NB] Về đường dài $100$ km với vận tốc $x+10$ (km/h), viết thời gian về theo $x$.[[br]]"
                r"e) [NB] Khối 9 làm riêng xong công việc trong $x$ giờ ($x>0$), trong $1$ giờ làm được bao nhiêu phần công việc?[[br]]"
                r"f) [NB] Khối 8 làm riêng lâu hơn khối 9 là $1$ giờ, trong $1$ giờ khối 8 làm được bao nhiêu phần công việc?"
            ),
            "solution": (
                r"a) $\dfrac14$ giờ.[[br]]b) $\dfrac65$ giờ.[[br]]c) $\dfrac{90}{x}$ (giờ).[[br]]"
                r"d) $\dfrac{100}{x+10}$ (giờ).[[br]]e) $\dfrac1x$ (công việc).[[br]]f) $\dfrac{1}{x+1}$ (công việc)."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 20.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB5",
            "statement": (
                r"Thực hiện nhanh các bước điều kiện và Viète theo tham số $m$:[[br]]"
                r"a) [NB] Vì sao $x^2-mx-4=0$ luôn có hai nghiệm phân biệt với mọi $m$?[[br]]"
                r"b) [NB] Với $x^2-mx-4=0$, viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]"
                r"c) [NB] Viết $x_1^2+x_2^2$ theo $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"d) [NB] Tính $\Delta$ của phương trình $x^2-3x+m-2=0$ theo $m$.[[br]]"
                r"e) [NB] Tìm điều kiện của $m$ để $x^2-3x+m-2=0$ có hai nghiệm phân biệt.[[br]]"
                r"f) [NB] Viết $x_1^2+x_2^2-3x_1x_2$ theo $x_1+x_2$ và $x_1x_2$."
            ),
            "solution": (
                r"a) $a\cdot c=-4<0$.[[br]]b) $x_1+x_2=m$ và $x_1x_2=-4$.[[br]]c) $(x_1+x_2)^2-2x_1x_2$.[[br]]"
                r"d) $\Delta=9-4(m-2)=17-4m$.[[br]]e) $17-4m>0$, hay $m<\dfrac{17}{4}$.[[br]]f) $(x_1+x_2)^2-5x_1x_2$."
            ),
        },
    ]

    btvn_tl = [
        btvn_from_old("Bài 11.", "Bài 21.", "TH6", 2),
        btvn_from_old("Bài 12.", "Bài 22.", "TH7", 2),
        btvn_from_old("Bài 13.", "Bài 23.", "TH5", 2),
        btvn_from_old("Bài 14.", "Bài 24.", "TH1", 2),
        {
            "type": "problem",
            "label": "Bài 25.",
            "tier": "btvn",
            "level": 2,
            "dang_id": "TH8",
            "statement": r"[TH] Cho phương trình $x^2-2(m+1)x+m-4=0$ ($m$ là tham số). Chứng minh rằng phương trình luôn có hai nghiệm phân biệt với mọi giá trị của $m$. [[nguon:đề minh họa vào 10, THCS Phương Mai, 2025--2026]]",
            "solution": (
                r"Ta có $a=1$, $b=-2(m+1)$, $c=m-4$.[[br]]"
                r"\hspace*{1.4em}$\Delta=[-2(m+1)]^2-4\cdot 1\cdot(m-4)=4m^2+4m+20=(2m+1)^2+19$.[[br]]"
                r"\hspace*{1.4em}Vì $(2m+1)^2\ge0$ với mọi $m$ nên $\Delta=(2m+1)^2+19\ge19>0$ với mọi $m$.[[br]]"
                r"\hspace*{1.4em}Vậy phương trình luôn có hai nghiệm phân biệt với mọi giá trị của $m$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 26.",
            "tier": "btvn",
            "level": 2,
            "dang_id": "TH4",
            "statement": r"[TH] Cho phương trình bậc hai (ẩn $x$): $x^2-2x+m=0$. Biết rằng phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $3x_1+2x_2=7$. Tìm $m$ và tính giá trị của biểu thức $T=\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}-2$. [[nguon:đề luyện thi vào 10 số 5, Mathtech, 2025--2026]]",
            "solution": (
                r"Ta có $\Delta=(-2)^2-4\cdot 1\cdot m=4-4m$.[[br]]"
                r"\hspace*{1.4em}Phương trình có hai nghiệm khi $\Delta\ge0$, hay $m\le 1$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=2$ và $x_1x_2=m$.[[br]]"
                r"\hspace*{1.4em}Ta có $3x_1+2x_2=2(x_1+x_2)+x_1=4+x_1=7$, nên $x_1=3$ và $x_2=2-3=-1$.[[br]]"
                r"\hspace*{1.4em}Thay vào tích $x_1x_2=m$, ta được $m=3\cdot(-1)=-3$ (thỏa mãn $m\le 1$).[[br]]"
                r"\hspace*{1.4em}Khi đó $T=\dfrac{3}{-1}+\dfrac{-1}{3}-2=-3-\dfrac13-2=-\dfrac{16}{3}$.[[br]]"
                r"\hspace*{1.4em}Vậy $m=-3$ và $T=-\dfrac{16}{3}$."
            ),
        },
        btvn_from_old("Bài 17.", "Bài 27.", "TH3", 2),
        btvn_from_old("Bài 18.", "Bài 28.", "TH3", 2),
        btvn_from_old("Bài 19.", "Bài 29.", "VD1", 3),
        btvn_from_old("Bài 20.", "Bài 30.", "VD1", 3),
    ]

    old_ref = next(st for st in old["stages"] if st["kind"] == "reflection")
    mindmap = next(b for b in old_ref["blocks"] if b.get("type") == "mindmap")
    st_ref = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "solution": old_ref.get("solution", ""),
        "teacher_note": "Sơ đồ tư duy 5 phút cuối phần ôn tập; Bài tập về nhà (Bài 13--30) in thành phiếu riêng; dành 90 phút còn lại làm đề kiểm tra chương VI.",
        "blocks": [
            mindmap,
            {"type": "para", "text": r"\textbf{Bài tập về nhà}"},
            *btvn_nb,
            *btvn_tl,
        ],
    }

    old["stages"] = [st_review, st_concept, st_p1, st_p2, st_ref]
    P5_PATH.write_text(json.dumps(old, ensure_ascii=False, indent=2) + "\n")
    print("Wrote:", P5_PATH.relative_to(REPO))


if __name__ == "__main__":
    main()
