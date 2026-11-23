#!/usr/bin/env python3
"""Dựng lại Phiếu 3 Chương VI lớp 9C đạt 100% Checklist 23/11/2026 + thuyet-minh.json mới.

Khắc phục trọn vẹn:
1. Duyệt cũ P6.3: đổi Ví dụ 3 (Văn Điển), bỏ dạng căn xuống Làm thêm (dùng Ví dụ 4 tl-67 thuần |x|),
   kéo tl-38 lên Ví dụ 2 và Quốc Oai xuống bài trên lớp, thêm NB đúng kiến thức bài (bỏ NB giải PT rời).
2. Luật bớt giàn giáo dần: bài đầu mạch ≤ 2 câu dẫn, bài 2 ≤ 1, bài VD (Sở HN) & toàn bộ BTVN tự luận = đề nguyên;
   bù thẻ NB thành câu NB đứng riêng ở đầu chặng / đầu BTVN (đúng thứ tự TN/ĐS → TLN).
3. Checklist 23/11/2026 (§16): Mở màn Kiểm tra bài cũ 3--5 phút, Lý thuyết đóng khung noted/theory,
   bọc mọi nguồn đề bằng [[nguon:...]] để ẩn trên Phiếu HS & BTVN và chỉ hiện trên Sổ tay GV.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
import sympy as sp

REPO = Path(__file__).resolve().parents[1]
BASE = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai"
P3_PATH = BASE / "phieu-3-viete-bieu-thuc-khong-doi-xung.json"

SRC_PAT = re.compile(r"\\textit\{\(((?:[^{}]|\{[^{}]*\})*)\)\}")
SRC_KW = re.compile(
    r"HK|GK|CK|SGK|THCS|THPT|Phòng|Sở|tách từ|tài liệu|minh ho|thi thử|KSCL|vào 10|cùng dạng|ngân hàng|số liệu",
    re.I,
)


def wrap_nguon(s: str) -> str:
    return SRC_PAT.sub(lambda m: f"[[nguon:{m.group(1)}]]" if SRC_KW.search(m.group(1)) else m.group(0), s)


def verify_math():
    """Kiểm tra SymPy các bài mới/đổi chỗ của Phiếu 3."""
    m = sp.Symbol("m", real=True)
    x2 = (2 * m + 3) / 5
    assert set(sp.solve(sp.Eq(4 * x2**2, 2 * (m + 1)), m)) == {sp.Integer(1), sp.Rational(-7, 8)}
    assert set(sp.solve(sp.Eq(3 * ((m - 1) / 2) ** 2, 2 * m - 3), m)) == {sp.Integer(3), sp.Rational(5, 3)}
    assert 3 * 3 + 5 == 14
    assert sp.solve(sp.Eq(-2 * (m + 1), -6), m) == [2]
    assert sp.solve(sp.Eq(3 * m - 11, -2), m) == [3]
    S, P = 2 * (m + 3), 2 * m + 1
    assert set(sp.solve(sp.Eq(S**2 - 2 * P - 2 * S, 10), m)) == {sp.Integer(-1), sp.Integer(-3)}


def strip_scaffolding_head(stmt: str) -> str:
    return wrap_nguon(stmt.split("[[br]]")[0].strip())


def main():
    verify_math()
    old = json.loads(P3_PATH.read_text())
    old_by_label = {
        b["label"]: b
        for st in old["stages"]
        for b in st["blocks"]
        if b.get("type") == "problem"
    }
    old_examples = {}
    for st in old["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "noted" and b.get("variant") == "example":
                m = re.search(r"\\textbf\{(Ví dụ \d+\.)\}", b["text"])
                if m:
                    old_examples[m.group(1)] = b["text"]

    # ── Stage 1: Review (Kiểm tra bài cũ 3--5 phút) ──────────────────────────
    st_review = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": "Kiểm tra bài cũ 3--5 phút: ôn nhanh tổng, tích hai nghiệm và biểu thức đối xứng $x_1^2+x_2^2$ của Phiếu 2, rồi đặt câu hỏi về biểu thức không đối xứng $A=x_1^2+3x_2$.",
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": (
                    r"Xét phương trình $x^2-3x-5=0$.[[br]]"
                    r"1) Vì sao phương trình có hai nghiệm phân biệt $x_1$, $x_2$? Tính $x_1+x_2$ và $x_1x_2$.[[br]]"
                    r"2) Tính $x_1^2+x_2^2$.[[br]]"
                    r"Nếu đề bài yêu cầu tính $A=x_1^2+3x_2$ (không đổi vai trò $x_1$ và $x_2$ cho nhau được), ta không viết ngay theo $x_1+x_2$ và $x_1x_2$ như bài trước — cần thêm cách xử lí nào?"
                ),
            },
            {"type": "para", "text": r"\textbf{Nhắc lại kiến thức đã học.}"},
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    r"$\bullet$\; Giải hệ hai phương trình bậc nhất hai ẩn bằng phương pháp thế hoặc phương pháp cộng đại số (Chương I).[[br]]"
                    r"$\bullet$\; Định lí Viète: nếu phương trình $ax^2+bx+c=0$ ($a\ne0$) có hai nghiệm $x_1$, $x_2$ thì $x_1+x_2=-\dfrac{b}{a}$ và $x_1x_2=\dfrac{c}{a}$.[[br]]"
                    r"$\bullet$\; Giá trị tuyệt đối (Toán 7): $|A|=A$ nếu $A\ge 0$, $|A|=-A$ nếu $A<0$."
                ),
            },
        ],
    }

    # ── Stage 2: Concept (4 thẻ noted/theory đóng khung trực quan) ──────────
    st_concept = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": "Trình bày ngắn gọn 4 khung lí thuyết: tính chất nghiệm để hạ bậc, định lí Viète, dấu hai nghiệm, và bỏ dấu giá trị tuyệt đối.",
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Nghiệm của phương trình bậc hai (hạ bậc)",
                "text": (
                    r"Nếu $x_1$ là nghiệm của phương trình $ax^2+bx+c=0$ ($a\ne0$) thì $ax_1^2+bx_1+c=0$.[[br]]"
                    r"Khi đó $ax_1^2=-bx_1-c$, giúp hạ bậc $x_1^2$ (và $x_1^3=x_1\cdot x_1^2$) về bậc nhất theo $x_1$."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Định lí Viète",
                "text": (
                    r"Nếu $x_1$, $x_2$ là hai nghiệm của phương trình $ax^2+bx+c=0$ ($a\ne0$) thì $x_1+x_2=-\dfrac{b}{a}$ và $x_1x_2=\dfrac{c}{a}$.[[br]]"
                    r"Định lí chỉ áp dụng khi phương trình có nghiệm ($\Delta\ge0$). \textit{(SGK Toán 9 tập hai, tr.21)}"
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "3. Dấu của hai nghiệm",
                "text": (
                    r"$\bullet$\; Nếu $a\cdot c<0$ thì phương trình có hai nghiệm phân biệt trái dấu ($x_1x_2=\dfrac{c}{a}<0$).[[br]]"
                    r"$\bullet$\; Nếu $\Delta\ge0$ và $x_1x_2>0$ thì hai nghiệm cùng dấu: cùng dương khi $x_1+x_2>0$, cùng âm khi $x_1+x_2<0$."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "4. Giá trị tuyệt đối và cách bỏ dấu giá trị tuyệt đối",
                "text": (
                    r"$\bullet$\; $|A|=A$ nếu $A\ge0$.[[br]]"
                    r"$\bullet$\; $|A|=-A$ nếu $A<0$. \textit{(Toán 7)}"
                ),
            },
        ],
    }

    # ── Stage 3: Practice 1 — Hệ thức bậc nhất & x1 = kx2 (10 NB2 + 4 TH1) ──
    vd1_text = wrap_nguon(old_examples["Ví dụ 1."])
    vd2_text = (
        r"\textbf{Ví dụ 2.} Cho phương trình $x^2-(2m+3)x+2(m+1)=0$ (ẩn $x$, tham số $m$). "
        r"Tìm $m$ để phương trình có hai nghiệm phân biệt mà nghiệm này gấp $4$ lần nghiệm kia. "
        r"[[nguon:tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright, Dạng 2, Bài 2]][[br]]"
        r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
        r"Ta có $a=1$, $b=-(2m+3)$, $c=2(m+1)$.[[br]]"
        r"$\Delta=[-(2m+3)]^2-4\cdot 1\cdot 2(m+1)=4m^2+4m+1=([[fill:2m+1]])^2$.[[br]]"
        r"Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $m\ne[[fill:-\dfrac12]]$.[[br]]"
        r"Theo định lí Viète, ta có $x_1+x_2=[[fill:2m+3]]$ và $x_1x_2=[[fill:2(m+1)]]$.[[br]]"
        r"Gọi hai nghiệm là $x_1$, $x_2$ với $x_1=4x_2$.[[br]]"
        r"Thay $x_1=4x_2$ vào tổng hai nghiệm, ta được $[[fill:5x_2]]=2m+3$, nên $x_2=\dfrac{2m+3}{5}$ và $x_1=\dfrac{4(2m+3)}{5}$.[[br]]"
        r"Thay vào tích hai nghiệm, ta được $\dfrac{4(2m+3)^2}{25}=2(m+1)$, thu gọn thành $[[fill:8m^2-m-7]]=0$.[[br]]"
        r"Giải phương trình ẩn $m$ được $m=1$ hoặc $m=-\dfrac78$ (cả hai đều thỏa mãn $m\ne-\dfrac12$).[[br]]"
        r"Vậy $m=[[fill:1]]$ hoặc $m=[[fill:-\dfrac78]]$."
    )

    # NB2 in LT1: Bài 1 (TN=1) + Bài 2 (TN=1) + Bài 3 (DS 1 câu=1) + Bài 4 (TLN 3 ý=3) + Bài 5 (2) + Bài 6 (1) + Bài 7 (1) = 10 NB2!
    p1_blocks = [
        {
            "type": "para",
            "text": r"\textbf{Đích của buổi học:} Bài 20 — tính giá trị một biểu thức không đối xứng của hai nghiệm mà không giải phương trình.[[br]]Mạch 1--2 luyện hệ thức bậc nhất; Mạch 3--5 luyện hạ bậc và giá trị tuyệt đối; Mạch 6 là bài vận dụng tổng hợp.",
        },
        {"type": "para", "variant": "heading", "text": "Khởi động — Nhận biết hệ thức bậc nhất"},
        {
            "type": "problem",
            "label": "Bài 1.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB2",
            "statement": r"[NB] Phương trình $x^2-3x+m=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1-2x_2=6$. Hệ phương trình tìm $x_1$, $x_2$ từ định lí Viète và hệ thức đề bài là [[nguon:tách từ GK2 THCS Ba Đình, 2024--2025]]",
            "options": [
                r"$\begin{cases}x_1+x_2=3\\x_1-2x_2=6\end{cases}$",
                r"$\begin{cases}x_1+x_2=-3\\x_1-2x_2=6\end{cases}$",
                r"$\begin{cases}x_1x_2=3\\x_1-2x_2=6\end{cases}$",
                r"$\begin{cases}x_1+x_2=m\\x_1-2x_2=6\end{cases}$",
            ],
            "answer": "A",
            "solution": r"Chọn A. Theo định lí Viète, $x_1+x_2=-\dfrac{-3}{1}=3$, ghép với $x_1-2x_2=6$ được hệ ở phương án A.",
        },
        {
            "type": "problem",
            "label": "Bài 2.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB2",
            "statement": r"[NB] Với phương trình $x^2-3x+m=0$, sau khi giải hệ được $x_1=4$ và $x_2=-1$, để tìm $m$ ta thay $x_1$, $x_2$ vào hệ thức nào sau đây? [[nguon:tách từ GK2 THCS Ba Đình, 2024--2025]]",
            "options": [r"$x_1+x_2=3$", r"$x_1x_2=m$", r"$x_1-x_2=m$", r"$x_1^2+x_2^2=m$"],
            "answer": "B",
            "solution": r"Chọn B. Theo định lí Viète, $x_1x_2=\dfrac{c}{a}=m$, thay $x_1=4$, $x_2=-1$ tìm được $m=-4$.",
        },
        {
            "type": "problem",
            "label": "Bài 3.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB2",
            "statement": r"[NB] Khẳng định sau đúng hay sai? Vì sao?",
            "dung_sai": [
                r"Sau khi tìm được $m$ từ tích $x_1x_2$ trong bài hệ thức bậc nhất, không cần đối chiếu lại điều kiện $\Delta$.",
            ],
            "answer": "Sai",
            "solution": r"Sai. Luôn phải đối chiếu giá trị $m$ tìm được với điều kiện $\Delta\ge0$ (hoặc $\Delta>0$ nếu đề yêu cầu hai nghiệm phân biệt).",
        },
        {
            "type": "problem",
            "label": "Bài 4.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB2",
            "statement": (
                r"Cho phương trình $x^2-5x+m=0$ có hai nghiệm $x_1$, $x_2$ nên $x_1+x_2=5$.[[br]]"
                r"a) [NB] Nếu $x_1=4x_2$, thay vào $x_1+x_2=5$ để tìm $x_2$.[[br]]"
                r"b) [NB] Nếu $2x_1+x_2=7$, trừ hai phương trình $2x_1+x_2=7$ và $x_1+x_2=5$ để tìm $x_1$.[[br]]"
                r"c) [NB] Để phương trình có hai nghiệm phân biệt, cần đặt điều kiện gì cho $\Delta$?"
            ),
            "solution": (
                r"a) Thay $x_1=4x_2$ vào $x_1+x_2=5$ được $5x_2=5$, nên $x_2=1$.[[br]]"
                r"b) Trừ vế theo vế $(2x_1+x_2)-(x_1+x_2)=7-5$, được $x_1=2$.[[br]]"
                r"c) Cần đặt điều kiện $\Delta>0$."
            ),
        },
        {"type": "para", "variant": "heading", "text": r"Mạch 1. Hệ thức bậc nhất $ax_1+bx_2=c$"},
        {"type": "noted", "variant": "example", "text": vd1_text},
        {
            "type": "problem",
            "label": "Bài 5.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB2+TH1",
            "statement": (
                strip_scaffolding_head(old_by_label["Bài 1."]["statement"])
                + "[[br]]"
                + r"a) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]"
                + r"b) [NB] Lập hệ phương trình tìm $x_1$, $x_2$ từ tổng hai nghiệm và $x_1-2x_2=6$.[[br]]"
                + r"c) [TH] Tìm $m$."
            ),
            "solution": (
                r"a) Khi phương trình có hai nghiệm phân biệt, theo định lí Viète ta có $x_1+x_2=3$ và $x_1x_2=m$.[[br]]"
                r"b) Kết hợp với đề bài, ta có hệ phương trình $\begin{cases}x_1+x_2=3\\x_1-2x_2=6\end{cases}$.[[br]]"
                r"c) Ta có $\Delta=(-3)^2-4\cdot 1\cdot m=9-4m$. Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $9-4m>0$, hay $m<\dfrac94$.[[br]]"
                r"\hspace*{1.4em}Giải hệ phương trình ở câu b): trừ hai phương trình theo từng vế được $3x_2=-3$, nên $x_2=-1$, khi đó $x_1=3-(-1)=4$.[[br]]"
                r"\hspace*{1.4em}Thay $x_1=4$, $x_2=-1$ vào $x_1x_2=m$, ta được $m=4\cdot(-1)=-4$ (thỏa mãn $m<\dfrac94$).[[br]]"
                r"\hspace*{1.4em}Vậy $m=-4$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 6.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB2+TH1",
            "statement": (
                strip_scaffolding_head(old_by_label["Bài 2."]["statement"])
                + "[[br]]"
                + r"a) [NB] Lập hệ phương trình tìm $x_1$, $x_2$ từ tổng hai nghiệm và hệ thức $2x_1-5x_2=-8$.[[br]]"
                + r"b) [TH] Tìm $m$."
            ),
            "solution": (
                r"a) Theo định lí Viète, $x_1+x_2=3$, kết hợp với đề bài ta có hệ $\begin{cases}x_1+x_2=3\\2x_1-5x_2=-8\end{cases}$.[[br]]"
                r"b) Ta có $\Delta=(-3)^2-4\cdot 1\cdot(m-1)=13-4m$. Phương trình có hai nghiệm khi $\Delta\ge0$, hay $m\le\dfrac{13}{4}$.[[br]]"
                r"\hspace*{1.4em}Từ hệ phương trình ở câu a), rút $x_1=3-x_2$ thế vào phương trình thứ hai: $2(3-x_2)-5x_2=-8$, hay $-7x_2=-14$, nên $x_2=2$ và $x_1=1$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1x_2=m-1$, thay $x_1=1$, $x_2=2$ được $m-1=2$, nên $m=3$ (thỏa mãn $m\le\dfrac{13}{4}$).[[br]]"
                r"\hspace*{1.4em}Vậy $m=3$."
            ),
        },
        {"type": "para", "variant": "heading", "text": r"Mạch 2. Hệ thức tỉ lệ $x_1=kx_2$"},
        {"type": "noted", "variant": "example", "text": vd2_text},
        {
            "type": "problem",
            "label": "Bài 7.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB2+TH1",
            "statement": (
                r"Cho phương trình $x^2-2(m-1)x+2m-3=0$ ($m$ là tham số). [[nguon:thi thử vào 10 lần 1, Phòng GD\&ĐT Quốc Oai, 2024--2025]][[br]]"
                r"a) [NB] Tính $\Delta$ theo $m$.[[br]]"
                r"b) [TH] Chứng minh phương trình luôn có hai nghiệm với mọi giá trị của $m$.[[br]]"
                r"c) [TH] Tìm $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1=3x_2$."
            ),
            "solution": (
                r"a) Ta có $a=1$, $b=-2(m-1)$, $c=2m-3$.[[br]]"
                r"\hspace*{1.4em}$\Delta=[-2(m-1)]^2-4\cdot 1\cdot(2m-3)=4m^2-16m+16=4(m-2)^2$.[[br]]"
                r"b) Theo câu a), vì $(m-2)^2\ge0$ với mọi $m$ nên $\Delta=4(m-2)^2\ge0$ với mọi $m$.[[br]]"
                r"\hspace*{1.4em}Vậy phương trình luôn có hai nghiệm với mọi giá trị của $m$.[[br]]"
                r"c) Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $4(m-2)^2>0$, hay $m\ne 2$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=2(m-1)$ và $x_1x_2=2m-3$.[[br]]"
                r"\hspace*{1.4em}Thay $x_1=3x_2$ vào $x_1+x_2=2(m-1)$, ta được $4x_2=2(m-1)$, nên $x_2=\dfrac{m-1}{2}$ và $x_1=\dfrac{3(m-1)}{2}$.[[br]]"
                r"\hspace*{1.4em}Thay vào $x_1x_2=2m-3$, ta được $\dfrac{3(m-1)^2}{4}=2m-3$, thu gọn thành $3m^2-14m+15=0$.[[br]]"
                r"\hspace*{1.4em}Ta có $\Delta_m=(-14)^2-4\cdot 3\cdot 15=16$, $\sqrt{\Delta_m}=4$.[[br]]"
                r"\hspace*{1.4em}Phương trình ẩn $m$ có hai nghiệm $m=3$ hoặc $m=\dfrac53$ (cả hai đều thỏa mãn $m\ne 2$).[[br]]"
                r"\hspace*{1.4em}Vậy $m=3$ hoặc $m=\dfrac53$."
            ),
        },
    ]

    st_p1 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Hệ thức bậc nhất",
        "teacher_note": "Bài 1--4 hỏi nhanh cả lớp để nắm nhịp lập hệ theo tổng hai nghiệm rồi thay vào tích. Làm Ví dụ 1, 2 cùng lớp; Bài 5 giữ 2 câu dẫn, Bài 6--7 bớt dần câu dẫn.",
        "blocks": p1_blocks,
    }

    # ── Stage 4: Practice 2 — Hạ bậc, trị tuyệt đối và vận dụng ──────────────
    # Exact counts: NB1=1, NB3=11 (8 standalone + 2 B15 + 1 B16), NB4=2 (1 standalone + 1 B17),
    #               NB5=8 (6 standalone + 2 B18), TH2=2, TH3=1, TH4=1, VD2=1, VD4=1
    # Order inside Khởi động: ALL TN/DS FIRST (Bài 8..11) -> ALL TLN AFTER (Bài 12..14)
    vd3_text = (
        r"\textbf{Ví dụ 3.} Cho phương trình $x^2-3x-5=0$.[[br]]"
        r"a) Chứng minh phương trình luôn có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
        r"b) Không giải phương trình, tính giá trị của biểu thức $A=x_1^2+3x_2$. "
        r"[[nguon:HK2 THCS Thị trấn Văn Điển, 2024--2025]][[br]]"
        r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
        r"a) Phương trình có $a=1$, $b=-3$, $c=-5$.[[br]]"
        r"\hspace*{1.4em}Ta có $a\cdot c=1\cdot(-5)=[[fill:-5]]<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
        r"b) Theo định lí Viète, ta có $x_1+x_2=3$.[[br]]"
        r"\hspace*{1.4em}Vì $x_1$ là nghiệm của phương trình $x^2-3x-5=0$ nên $x_1^2-3x_1-5=0$, hay $x_1^2=[[fill:3x_1+5]]$.[[br]]"
        r"\hspace*{1.4em}Thay vào biểu thức $A$, ta được $A=(3x_1+5)+3x_2=3([[fill:x_1+x_2]])+5=3\cdot [[fill:3]]+5$.[[br]]"
        r"\hspace*{1.4em}Vậy $A=[[fill:14]]$."
    )
    vd4_text = (
        r"\textbf{Ví dụ 4.} Cho phương trình $x^2-2(m+1)x-9=0$ (ẩn $x$, tham số $m$). "
        r"Tìm các giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ sao cho $x_1<x_2$ và $|x_1|-|x_2|=-6$. "
        r"[[nguon:tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright, Dạng 5, Bài 10]][[br]]"
        r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]"
        r"Phương trình có $a=1$, $b=-2(m+1)$, $c=-9$.[[br]]"
        r"Vì $a\cdot c=1\cdot(-9)=-9<0$ nên phương trình luôn có hai nghiệm phân biệt trái dấu $x_1$, $x_2$ với mọi $m$.[[br]]"
        r"Vì $x_1<x_2$ và hai nghiệm trái dấu nên $x_1<[[fill:0]]<x_2$.[[br]]"
        r"Khi đó $|x_1|=[[fill:-x_1]]$ và $|x_2|=[[fill:x_2]]$.[[br]]"
        r"Theo định lí Viète, ta có $x_1+x_2=[[fill:2(m+1)]]$.[[br]]"
        r"Hệ thức $|x_1|-|x_2|=-6$ trở thành $-x_1-x_2=-6$, hay $-(x_1+x_2)=-6$.[[br]]"
        r"Thay tổng hai nghiệm, ta được $-2(m+1)=-6$, nên $m+1=[[fill:3]]$.[[br]]"
        r"Vậy $m=[[fill:2]]$."
    )
    vd5_text = wrap_nguon(old_examples["Ví dụ 5."])

    b6_stmt = old_by_label["Bài 6."]["statement"]
    b6_sol = old_by_label["Bài 6."]["solution"]
    b16_sol = (
        r"a) Vì $x_1$ là nghiệm của phương trình $x^2-3x-1=0$ nên $x_1^2=3x_1+1$. "
        r"Nhân hai vế với $x_1$ được $x_1^3=3x_1^2+x_1=3(3x_1+1)+x_1=10x_1+3$.[[br]]"
        + "b) "
        + re.sub(r"^.*?[cd]\)\s*", "", b6_sol.split("[[br]]d) ")[-1] if "[[br]]d) " in b6_sol else b6_sol)
    )
    b16_sol = b16_sol.replace("Theo câu b) và câu c)", "Theo câu a)").replace("Theo câu c)", "Theo câu a)")
    if "x_1+x_2=3" not in b16_sol:
        b16_sol = b16_sol.replace("b) ", r"b) Theo định lí Viète, $x_1+x_2=3$ và $x_1x_2=-1$.[[br]]\hspace*{1.4em}", 1)

    p2_blocks = [
        {"type": "para", "variant": "heading", "text": "Khởi động — Nhận biết hạ bậc và giá trị tuyệt đối"},
        {
            "type": "problem",
            "label": "Bài 8.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB1",
            "statement": r"[NB] Với $x_2<0$, biểu thức $|x_2|$ bằng [[nguon:tách từ thi thử vào 10, Cụm trường THCS công lập, 2026--2027]]",
            "options": [r"$x_2$", r"$-x_2$", r"$x_2^2$", r"$0$"],
            "answer": "B",
            "solution": r"Chọn B. Với $A<0$ thì $|A|=-A$, nên $x_2<0$ thì $|x_2|=-x_2$.",
        },
        {
            "type": "problem",
            "label": "Bài 9.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB3",
            "statement": r"[NB] Với $x_1$ là nghiệm của $x^2-3x-1=0$, từ $x_1^2=3x_1+1$ nhân hai vế với $x_1$ rồi thay lại $x_1^2=3x_1+1$, ta viết được $x_1^3$ bằng [[nguon:tách từ thi thử vào 10, THCS Mỹ Đình 2, 2026--2027]]",
            "options": [r"$3x_1+1$", r"$10x_1+3$", r"$9x_1+1$", r"$10x_1-3$"],
            "answer": "B",
            "solution": r"Chọn B. Ta có $x_1^3=3x_1^2+x_1=3(3x_1+1)+x_1=10x_1+3$.",
        },
        {
            "type": "problem",
            "label": "Bài 10.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB4",
            "statement": r"[NB] Phương trình $x^2-8x-5=0$ có hai nghiệm $x_1>x_2$. Vì $a\cdot c=-5<0$ nên dấu của hai nghiệm là [[nguon:tách từ thi thử vào 10, Cụm trường THCS công lập, 2026--2027]]",
            "options": [r"$x_1>x_2>0$", r"$x_2<x_1<0$", r"$x_1>0>x_2$", r"$x_1=x_2$"],
            "answer": "C",
            "solution": r"Chọn C. Vì $a\cdot c<0$ nên hai nghiệm trái dấu, mà $x_1>x_2$ nên $x_1>0>x_2$.",
        },
        {
            "type": "problem",
            "label": "Bài 11.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB5",
            "statement": r"[NB] Khẳng định sau về phương trình $x^2+8x-6=0$ đúng hay sai? Vì sao? [[nguon:tách từ đề tuyển sinh lớp 10 THPT Hà Nội, 2025--2026]]",
            "dung_sai": [
                r"Theo định lí Viète, tổng hai nghiệm của phương trình là $x_1+x_2=8$.",
            ],
            "answer": "Sai",
            "solution": r"Sai. Hệ số $a=1$, $b=8$ nên $x_1+x_2=-\dfrac{b}{a}=-8$.",
        },
        {
            "type": "problem",
            "label": "Bài 12.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB3",
            "statement": (
                r"Dùng tính chất nghiệm của phương trình bậc hai để hạ bậc:[[br]]"
                r"a) [NB] $x_1$ là nghiệm của $x^2-3x-5=0$. Viết $x_1^2$ theo $x_1$.[[br]]"
                r"b) [NB] $x_2$ là nghiệm của $4x^2-2x-1=0$. Viết $4x_2^2$ theo $x_2$.[[br]]"
                r"c) [NB] $x_1$ là nghiệm của $x^2-3x-1=0$. Viết $x_1^2$ theo $x_1$.[[br]]"
                r"d) [NB] $x_2$ là nghiệm của $x^2-3x+1=0$. Viết $3x_2-1$ theo $x_2^2$."
            ),
            "solution": (
                r"a) Vì $x_1^2-3x_1-5=0$ nên $x_1^2=3x_1+5$.[[br]]"
                r"b) Vì $4x_2^2-2x_2-1=0$ nên $4x_2^2=2x_2+1$.[[br]]"
                r"c) Vì $x_1^2-3x_1-1=0$ nên $x_1^2=3x_1+1$.[[br]]"
                r"d) Vì $x_2^2-3x_2+1=0$ nên $3x_2-1=x_2^2$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 13.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB3",
            "statement": (
                r"Viết các biểu thức sau theo $x_1+x_2$ và $x_1x_2$ (với $x_1x_2\ne0$):[[br]]"
                r"a) [NB] $3x_1+3x_2+5$.[[br]]"
                r"b) [NB] $\dfrac12 x_2+\dfrac12 x_1-2x_1x_2$.[[br]]"
                r"c) [NB] $\dfrac{x_2^2}{x_1}+\dfrac{x_1^2}{x_2}$."
            ),
            "solution": (
                r"a) $3(x_1+x_2)+5$.[[br]]"
                r"b) $\dfrac12(x_1+x_2)-2x_1x_2$.[[br]]"
                r"c) Quy đồng được $\dfrac{x_1^3+x_2^3}{x_1x_2}=\dfrac{(x_1+x_2)^3-3x_1x_2(x_1+x_2)}{x_1x_2}$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 14.",
            "tier": "onclass",
            "level": 1,
            "dang_id": "NB5",
            "statement": (
                r"Thực hiện nhanh từng bước chuẩn bị cho bài tìm $m$ bằng hạ bậc:[[br]]"
                r"a) [NB] Với phương trình $x^2-3x+1=0$, tính $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"b) [NB] Khai triển $(x_1-1)(x_2-1)$ theo $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"c) [NB] Với $x_1$ là nghiệm của $x^2-3x+1=0$, viết $x_1^2$ theo $x_1$.[[br]]"
                r"d) [NB] Vì sao phương trình $x^2+8x-6=0$ có hai nghiệm phân biệt khác $0$?[[br]]"
                r"e) [NB] Với $x_2\ne0$, nhân hai vế của $\dfrac{70-mx_1^2}{x_2}=x_1+mx_2$ với $x_2$ để khử mẫu."
            ),
            "solution": (
                r"a) Theo định lí Viète, $x_1+x_2=3$ và $x_1x_2=1$.[[br]]"
                r"b) $(x_1-1)(x_2-1)=x_1x_2-(x_1+x_2)+1$.[[br]]"
                r"c) Vì $x_1$ là nghiệm nên $x_1^2-3x_1+1=0$, hay $x_1^2=3x_1-1$.[[br]]"
                r"d) Vì $a\cdot c=1\cdot(-6)=-6<0$ nên hai nghiệm trái dấu và đều khác $0$.[[br]]"
                r"e) Nhân hai vế với $x_2$ được $70-mx_1^2=x_1x_2+mx_2^2$."
            ),
        },
        {"type": "para", "variant": "heading", "text": "Mạch 3. Hạ bậc nhờ nghiệm của phương trình"},
        {"type": "noted", "variant": "example", "text": vd3_text},
        {
            "type": "problem",
            "label": "Bài 15.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB3+TH2",
            "statement": (
                r"Cho phương trình $4x^2-2x-1=0$ có hai nghiệm là $x_1$, $x_2$. Không giải phương trình, hãy tính giá trị của biểu thức $A=(x_1-x_2)^2-x_1\left(x_1-\dfrac12\right)$. "
                r"[[nguon:HK2 THCS Phúc Đồng, 2025--2026]][[br]]"
                r"a) [NB] Khai triển và rút gọn $A$ để khử $x_1^2$.[[br]]"
                r"b) [NB] Từ $4x_2^2-2x_2-1=0$, viết $x_2^2$ theo $x_2$.[[br]]"
                r"c) [TH] Tính giá trị của $A$."
            ),
            "solution": (
                r"a) Ta có $A=x_1^2-2x_1x_2+x_2^2-x_1^2+\dfrac12 x_1=x_2^2-2x_1x_2+\dfrac12 x_1$.[[br]]"
                r"b) Vì $x_2$ là nghiệm của $4x^2-2x-1=0$ nên $4x_2^2-2x_2-1=0$, hay $x_2^2=\dfrac12 x_2+\dfrac14$.[[br]]"
                r"c) Phương trình có $a\cdot c=4\cdot(-1)=-4<0$ nên có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=\dfrac12$ và $x_1x_2=-\dfrac14$.[[br]]"
                r"\hspace*{1.4em}Theo câu a) và câu b), $A=\left(\dfrac12 x_2+\dfrac14\right)-2x_1x_2+\dfrac12 x_1=\dfrac12(x_1+x_2)+\dfrac14-2x_1x_2$.[[br]]"
                r"\hspace*{1.4em}Thay số, $A=\dfrac12\cdot\dfrac12+\dfrac14-2\cdot\left(-\dfrac14\right)=\dfrac14+\dfrac14+\dfrac12=1$.[[br]]"
                r"\hspace*{1.4em}Vậy $A=1$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 16.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB3+TH2",
            "statement": (
                strip_scaffolding_head(b6_stmt)
                + "[[br]]"
                + r"a) [NB] Dùng $x_1^2=3x_1+1$ để viết $x_1^3$ theo $x_1$.[[br]]"
                + r"b) [TH] Tính giá trị của biểu thức $A$."
            ),
            "solution": b16_sol,
        },
        {"type": "para", "variant": "heading", "text": "Mạch 4. Biểu thức chứa giá trị tuyệt đối"},
        {"type": "noted", "variant": "example", "text": vd4_text},
        {
            "type": "problem",
            "label": "Bài 17.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB4+TH3",
            "statement": (
                strip_scaffolding_head(old_by_label["Bài 8."]["statement"])
                + "[[br]]"
                + r"a) [NB] Từ $x_1>0>x_2$, viết $|x_1|-|x_2|$ không còn dấu giá trị tuyệt đối.[[br]]"
                + r"b) [TH] Tính giá trị biểu thức $T$."
            ),
            "solution": (
                r"a) Vì $a\cdot c=1\cdot(-5)=-5<0$ nên hai nghiệm trái dấu, mà $x_1>x_2$ nên $x_1>0>x_2$. Khi đó $|x_1|-|x_2|=x_1-(-x_2)=x_1+x_2$.[[br]]"
                r"b) Theo định lí Viète, $x_1+x_2=8$ và $x_1x_2=-5$.[[br]]"
                r"\hspace*{1.4em}Ta có $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=8^2-2\cdot(-5)=74$.[[br]]"
                r"\hspace*{1.4em}Theo câu a), $T=\dfrac{x_1+x_2}{x_1^2+x_2^2}=\dfrac{8}{74}=\dfrac{4}{37}$.[[br]]"
                r"\hspace*{1.4em}Vậy $T=\dfrac{4}{37}$."
            ),
        },
        {"type": "para", "variant": "heading", "text": r"Mạch 5. Tìm $m$ bằng cách hạ bậc"},
        {"type": "noted", "variant": "example", "text": vd5_text},
        {
            "type": "problem",
            "label": "Bài 18.",
            "tier": "onclass",
            "level": 2,
            "dang_id": "NB5+TH4",
            "statement": (
                r"Cho phương trình $x^2-3x+1=0$ có hai nghiệm phân biệt $x_1$, $x_2$. "
                r"Tính giá trị của $m$ thỏa mãn $\dfrac{m(x_1-1)(x_2-1)}{x_1^2+3x_2}=m+1$. "
                r"[[nguon:đề luyện thi vào 10 số 19, Mathtech, 2025--2026]][[br]]"
                r"a) [NB] Tính $(x_1-1)(x_2-1)$ theo tổng và tích hai nghiệm.[[br]]"
                r"b) [NB] Thay $x_1^2=3x_1-1$ vào mẫu thức $x_1^2+3x_2$ để tính giá trị của mẫu thức.[[br]]"
                r"c) [TH] Tìm giá trị của $m$."
            ),
            "solution": (
                r"a) Theo định lí Viète, $x_1+x_2=3$ và $x_1x_2=1$. Khi đó $(x_1-1)(x_2-1)=x_1x_2-(x_1+x_2)+1=1-3+1=-1$.[[br]]"
                r"b) Vì $x_1$ là nghiệm của phương trình $x^2-3x+1=0$ nên $x_1^2=3x_1-1$. "
                r"Khi đó $x_1^2+3x_2=(3x_1-1)+3x_2=3(x_1+x_2)-1=3\cdot 3-1=8$.[[br]]"
                r"c) Theo câu a) và câu b), hệ thức đề bài trở thành $\dfrac{-m}{8}=m+1$.[[br]]"
                r"\hspace*{1.4em}Nhân hai vế với $8$, ta được $-m=8m+8$, hay $9m=-8$, nên $m=-\dfrac89$.[[br]]"
                r"\hspace*{1.4em}Vậy $m=-\dfrac89$."
            ),
        },
        {"type": "para", "variant": "heading", "text": "Mạch 6. Vận dụng tổng hợp"},
        {
            "type": "problem",
            "label": "Bài 19.",
            "tier": "onclass",
            "level": 3,
            "dang_id": "VD4",
            "statement": r"[VD] " + strip_scaffolding_head(old_by_label["Bài 10."]["statement"]),
            "solution": (
                r"Ta có $a=1$, $b=8$, $c=-6$.[[br]]"
                r"\hspace*{1.4em}Vì $a\cdot c=-6<0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=-8$ và $x_1x_2=-6\ne 0$, nên $x_2\ne 0$.[[br]]"
                r"\hspace*{1.4em}Nhân hai vế của hệ thức đề bài với $x_2$, ta được $70-mx_1^2=x_1x_2+mx_2^2$.[[br]]"
                r"\hspace*{1.4em}Chuyển vế thu được $70=x_1x_2+m(x_1^2+x_2^2)$.[[br]]"
                r"\hspace*{1.4em}Ta có $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=(-8)^2-2\cdot(-6)=76$.[[br]]"
                r"\hspace*{1.4em}Thay vào trên được $70=-6+76m$, hay $76m=76$, nên $m=1$.[[br]]"
                r"\hspace*{1.4em}Vậy $m=1$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 20.",
            "tier": "onclass",
            "level": 3,
            "dang_id": "VD2",
            "statement": r"[VD] " + strip_scaffolding_head(old_by_label["Bài 11."]["statement"]),
            "solution": (
                r"Ta có $a=1$, $b=-3$, $c=1$.[[br]]"
                r"\hspace*{1.4em}$\Delta=(-3)^2-4\cdot 1\cdot 1=5>0$ nên phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=3$ và $x_1x_2=1\ne 0$, nên $x_1\ne 0$ và $x_2\ne 0$.[[br]]"
                r"\hspace*{1.4em}Vì $x_1$, $x_2$ là nghiệm của phương trình nên $3x_2-1=x_2^2$ và $3x_1-1=x_1^2$.[[br]]"
                r"\hspace*{1.4em}Khi đó $\dfrac{3x_2-1}{x_1}=\dfrac{x_2^2}{x_1}$ và $\dfrac{3x_1}{x_2}-x_1=\dfrac{3x_1-x_1x_2}{x_2}=\dfrac{3x_1-1}{x_2}=\dfrac{x_1^2}{x_2}$.[[br]]"
                r"\hspace*{1.4em}Ta có $Q=\dfrac{x_2^2}{x_1}+\dfrac{x_1^2}{x_2}=\dfrac{x_1^3+x_2^3}{x_1x_2}=\dfrac{(x_1+x_2)^3-3x_1x_2(x_1+x_2)}{x_1x_2}$.[[br]]"
                r"\hspace*{1.4em}Thay số, $Q=\dfrac{3^3-3\cdot 1\cdot 3}{1}=27-9=18$.[[br]]"
                r"\hspace*{1.4em}Vậy $Q=18$."
            ),
        },
    ]

    st_p2 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Hạ bậc, trị tuyệt đối và VD",
        "teacher_note": "Bài 8--14 hỏi nhanh cả lớp. Mỗi mạch làm ví dụ mẫu trước khi học sinh làm bài; Bài 19--20 để đề nguyên cho học sinh tự giải như đi thi.",
        "blocks": p2_blocks,
    }

    # ── Stage 5: Reflection + BTVN (26 NB + 8 TH + 2 VD) + Làm thêm (5) ─────
    # BTVN NB counts exact: NB6=15 (1 DS + 1 TN + 6 TLN + 7 TLN), NB2=3, NB7=2, NB8=6
    # Order inside BTVN: TN/DS FIRST (Bài 21, 22) -> TLN (Bài 23..26) -> TL (Bài 27..36)
    def btvn_plain(old_label: str, new_label: str, dang_id: str, level: int = 2) -> dict:
        ob = old_by_label[old_label]
        head = strip_scaffolding_head(ob["statement"])
        tag = "[VD]" if level == 3 else "[TH]"
        raw_sol = ob["solution"]
        lines = []
        for idx, seg in enumerate(raw_sol.split("[[br]]")):
            s = re.sub(r"^(?:\\hspace\*\{1\.4em\})?[a-e]\)\s*", "", seg).strip()
            s = re.sub(r"^Theo câu [a-e]\)(?:\s*và\s*câu\s*[a-e]\))?,\s*", "", s)
            if s:
                s = s[0].upper() + s[1:] if s[0].islower() else s
                lines.append(s if idx == 0 else r"\hspace*{1.4em}" + s)
        return {
            "type": "problem",
            "label": new_label,
            "tier": "btvn",
            "level": level,
            "dang_id": dang_id,
            "statement": f"{tag} {head}",
            "solution": "[[br]]".join(lines),
        }

    btvn_nb = [
        {
            "type": "problem",
            "label": "Bài 21.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB6",
            "statement": r"[NB] Điều kiện để phương trình $x^2-6x+m-1=0$ có hai nghiệm phân biệt khác $0$ là [[nguon:tách từ GK2 Phòng GD\&ĐT Cầu Giấy, 2024--2025]]",
            "options": [r"$m<10$", r"$m<10$ và $m\ne 1$", r"$m\le 10$ và $m\ne 1$", r"$m>10$"],
            "answer": "B",
            "solution": r"Chọn B. Ta có $\Delta=40-4m>0$ nên $m<10$, và tích $x_1x_2=m-1\ne 0$ nên $m\ne 1$.",
        },
        {
            "type": "problem",
            "label": "Bài 22.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB6",
            "statement": r"[NB] Khẳng định sau đúng hay sai? Vì sao? [[nguon:tách từ tài liệu Mathtech, Dạng 1, Bài 15]]",
            "dung_sai": [
                r"Phương trình $x^2-2(m+3)x+2m+1=0$ có tổng hai nghiệm là $x_1+x_2=-(2m+6)$.",
            ],
            "answer": "Sai",
            "solution": r"Sai. Hệ số $a=1$, $b=-2(m+3)$ nên $x_1+x_2=-\dfrac{b}{a}=2(m+3)=2m+6$.",
        },
        {
            "type": "problem",
            "label": "Bài 23.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB2",
            "statement": (
                r"Cho phương trình $x^2-x+3m-11=0$ có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $2023x_1+2024x_2=2025$. "
                r"[[nguon:tách từ tài liệu Mathtech, Dạng 2, Bài 1]][[br]]"
                r"a) [NB] Tính $\Delta$ theo $m$.[[br]]"
                r"b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]"
                r"c) [NB] Tách $2023x_1+2024x_2=2023(x_1+x_2)+x_2$ để tìm $x_2$."
            ),
            "solution": (
                r"a) $\Delta=(-1)^2-4(3m-11)=45-12m$.[[br]]"
                r"b) Theo định lí Viète, $x_1+x_2=1$ và $x_1x_2=3m-11$.[[br]]"
                r"c) Thay $x_1+x_2=1$ vào $2023(x_1+x_2)+x_2=2025$ được $2023+x_2=2025$, nên $x_2=2$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 24.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB6",
            "statement": (
                r"Thực hiện nhanh từng bước biến đổi Viète sau:[[br]]"
                r"a) [NB] Phương trình $2x^2-ax-6=0$ có tích hai nghiệm $x_1x_2$ bằng bao nhiêu?[[br]]"
                r"b) [NB] Thay $x_1x_2=-3$ vào $x_1x_2^2=(x_1x_2)x_2$, viết $-3x_1+x_1x_2^2$ theo $x_1+x_2$.[[br]]"
                r"c) [NB] Với $x_1x_2\ne0$, viết $\dfrac{1}{x_1}+\dfrac{1}{x_2}$ theo $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"d) [NB] Viết $x_1^2+x_2^2-2x_1-2x_2$ theo $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"e) [NB] Cho $x^2+kx+1-5k=0$, viết $x_1+x_2$ và $x_1x_2$ theo $k$.[[br]]"
                r"f) [NB] Tính $\Delta$ của phương trình $x^2-(2m-1)x-m=0$ theo $m$.[[br]]"
                r"g) [NB] Vì sao phương trình $x^2-(2m-1)x-m=0$ luôn có hai nghiệm phân biệt với mọi $m$?"
            ),
            "solution": (
                r"a) $x_1x_2=\dfrac{-6}{2}=-3$.[[br]]"
                r"b) $-3x_1-3x_2=-3(x_1+x_2)$.[[br]]"
                r"c) $\dfrac{x_1+x_2}{x_1x_2}$.[[br]]"
                r"d) $(x_1+x_2)^2-2x_1x_2-2(x_1+x_2)$.[[br]]"
                r"e) $x_1+x_2=-k$ và $x_1x_2=1-5k$.[[br]]"
                r"f) $\Delta=(2m-1)^2-4(-m)=4m^2+1$.[[br]]"
                r"g) Vì $4m^2\ge0$ với mọi $m$ nên $\Delta=4m^2+1\ge 1>0$ với mọi $m$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 25.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB6",
            "statement": (
                r"Tính nhanh tổng, tích và giá trị biểu thức đối xứng:[[br]]"
                r"a) [NB] Viết $x_1+x_2$ và $x_1x_2$ của $x^2-6x+m-1=0$.[[br]]"
                r"b) [NB] Viết $x_1+x_2$ và $x_1x_2$ của $x^2-(2m-1)x-m=0$.[[br]]"
                r"c) [NB] Viết $x_1+x_2$ và $x_1x_2$ của $x^2-2(m+3)x+2m+1=0$.[[br]]"
                r"d) [NB] Với $x_1+x_2=-5$ và $x_1x_2=-24$, tính $x_1^2+x_2^2$.[[br]]"
                r"e) [NB] Với $x_1+x_2=1$ và $x_1x_2=-1$, tính $x_1^2+x_2^2$.[[br]]"
                r"f) [NB] Với $x_1+x_2=3$ và $x_1x_2=-3$, tính $(x_1-x_2)^2$."
            ),
            "solution": (
                r"a) $x_1+x_2=6$ và $x_1x_2=m-1$.[[br]]"
                r"b) $x_1+x_2=2m-1$ và $x_1x_2=-m$.[[br]]"
                r"c) $x_1+x_2=2m+6$ và $x_1x_2=2m+1$.[[br]]"
                r"d) $(-5)^2-2\cdot(-24)=73$.[[br]]"
                r"e) $1^2-2\cdot(-1)=3$.[[br]]"
                r"f) $3^2-4\cdot(-3)=21$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 26.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB7",
            "statement": (
                r"Cho phương trình $x^2-2x-2=0$ có hai nghiệm $x_1$, $x_2$. [[nguon:tách từ đề luyện thi vào 10 số 20, Mathtech, 2025--2026]][[br]]"
                r"a) [NB] Tính $x_1+x_2$ và $x_1x_2$.[[br]]"
                r"b) [NB] Tính $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$."
            ),
            "solution": (
                r"a) Theo định lí Viète, $x_1+x_2=2$ và $x_1x_2=-2$.[[br]]"
                r"b) Ta có $\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}=\dfrac{(x_1+x_2)^2-2x_1x_2}{x_1x_2}=\dfrac{4+4}{-2}=-4$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 27.",
            "tier": "btvn",
            "level": 1,
            "dang_id": "NB8",
            "statement": (
                r"Tìm nhanh nghiệm còn lại hoặc tổng, tích hai nghiệm:[[br]]"
                r"a) [NB] $x^2-mx-1=0$ có $x_1=\dfrac{1-\sqrt5}{2}$. Tích hai nghiệm bằng bao nhiêu?[[br]]"
                r"b) [NB] Từ câu a), tính $x_2=\dfrac{-1}{x_1}$ (trục căn thức ở mẫu).[[br]]"
                r"c) [NB] $x^2-3x+m=0$ có $x_1=\dfrac{3-\sqrt{13}}{2}$. Tổng hai nghiệm bằng bao nhiêu?[[br]]"
                r"d) [NB] Từ câu c), tìm nghiệm còn lại $x_2$.[[br]]"
                r"e) [NB] $x^2-ax-3=0$ có $x_1=\dfrac{3+\sqrt{21}}{2}$. Tích hai nghiệm bằng bao nhiêu?[[br]]"
                r"f) [NB] Từ câu e), tính $x_2=\dfrac{-3}{x_1}$."
            ),
            "solution": (
                r"a) $x_1x_2=-1$.[[br]]"
                r"b) $x_2=\dfrac{-2}{1-\sqrt5}=\dfrac{1+\sqrt5}{2}$.[[br]]"
                r"c) $x_1+x_2=3$.[[br]]"
                r"d) $x_2=3-\dfrac{3-\sqrt{13}}{2}=\dfrac{3+\sqrt{13}}{2}$.[[br]]"
                r"e) $x_1x_2=-3$.[[br]]"
                r"f) $x_2=\dfrac{-6}{3+\sqrt{21}}=\dfrac{3-\sqrt{21}}{2}$."
            ),
        },
    ]

    btvn_tl = [
        btvn_plain("Bài 12.", "Bài 28.", "TH7", 2),
        btvn_plain("Bài 13.", "Bài 29.", "TH7", 2),
        {
            "type": "problem",
            "label": "Bài 30.",
            "tier": "btvn",
            "level": 2,
            "dang_id": "TH7",
            "statement": r"[TH] Biết rằng phương trình bậc hai $x^2-ax-3=0$ có một nghiệm là $x=\dfrac{3+\sqrt{21}}{2}$. Tìm bình phương của hiệu hai nghiệm của phương trình trên. [[nguon:HK2 THCS Phúc Đồng, mã đề 901, 2024--2025]]",
            "solution": (
                r"Phương trình có hệ số của $x^2$ là $1$ và hệ số tự do là $-3$, tích $1\cdot(-3)=-3<0$ nên có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
                r"\hspace*{1.4em}Đặt $x_1=\dfrac{3+\sqrt{21}}{2}$. Theo định lí Viète, $x_1x_2=-3$.[[br]]"
                r"\hspace*{1.4em}Khi đó $x_2=\dfrac{-3}{x_1}=\dfrac{-6}{3+\sqrt{21}}=\dfrac{-6(\sqrt{21}-3)}{21-9}=\dfrac{3-\sqrt{21}}{2}$.[[br]]"
                r"\hspace*{1.4em}Ta có $x_1-x_2=\dfrac{3+\sqrt{21}}{2}-\dfrac{3-\sqrt{21}}{2}=\sqrt{21}$.[[br]]"
                r"\hspace*{1.4em}Khi đó $(x_1-x_2)^2=21$.[[br]]"
                r"\hspace*{1.4em}Vậy bình phương của hiệu hai nghiệm của phương trình trên là $21$."
            ),
        },
        btvn_plain("Bài 14.", "Bài 31.", "TH6", 2),
        btvn_plain("Bài 15.", "Bài 32.", "TH5", 2),
        btvn_plain("Bài 17.", "Bài 33.", "TH5", 2),
        btvn_plain("Bài 18.", "Bài 34.", "TH5", 2),
        btvn_plain("Bài 19.", "Bài 35.", "TH5", 2),
        {
            "type": "problem",
            "label": "Bài 36.",
            "tier": "btvn",
            "level": 3,
            "dang_id": "VD1",
            "statement": r"[VD] Cho phương trình $x^2-x+3m-11=0$ (ẩn $x$, tham số $m$). Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ sao cho $2023x_1+2024x_2=2025$. [[nguon:tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright, Dạng 2, Bài 1]]",
            "solution": (
                r"Ta có $a=1$, $b=-1$, $c=3m-11$.[[br]]"
                r"\hspace*{1.4em}$\Delta=(-1)^2-4\cdot 1\cdot(3m-11)=45-12m$.[[br]]"
                r"\hspace*{1.4em}Phương trình có hai nghiệm phân biệt khi $\Delta>0$, tức là $45-12m>0$, hay $m<\dfrac{15}{4}$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=1$ và $x_1x_2=3m-11$.[[br]]"
                r"\hspace*{1.4em}Ta có $2023x_1+2024x_2=2023(x_1+x_2)+x_2=2023\cdot 1+x_2=2025$.[[br]]"
                r"\hspace*{1.4em}Tìm được $x_2=2$ và $x_1=1-2=-1$.[[br]]"
                r"\hspace*{1.4em}Thay vào $x_1x_2=3m-11$, ta được $3m-11=-2$, hay $3m=9$, nên $m=3$ (thỏa mãn $m<\dfrac{15}{4}$).[[br]]"
                r"\hspace*{1.4em}Vậy $m=3$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 37.",
            "tier": "btvn",
            "level": 3,
            "dang_id": "VD5",
            "statement": r"[VD] Cho phương trình $x^2-2(m+3)x+2m+1=0$ (ẩn $x$, tham số $m$). Tìm tất cả các giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2-2x_1-2x_2=10$. [[nguon:tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright, Dạng 1, Bài 15]]",
            "solution": (
                r"Ta có $a=1$, $b=-2(m+3)$, $c=2m+1$.[[br]]"
                r"\hspace*{1.4em}$\Delta=4(m+3)^2-4(2m+1)=4(m^2+4m+8)=4[(m+2)^2+4]>0$ với mọi $m$.[[br]]"
                r"\hspace*{1.4em}Phương trình luôn có hai nghiệm phân biệt $x_1$, $x_2$ với mọi $m$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=2(m+3)$ và $x_1x_2=2m+1$.[[br]]"
                r"\hspace*{1.4em}Hệ thức đề bài trở thành $(x_1+x_2)^2-2x_1x_2-2(x_1+x_2)=10$.[[br]]"
                r"\hspace*{1.4em}Thay số, ta được $4(m+3)^2-2(2m+1)-4(m+3)=10$.[[br]]"
                r"\hspace*{1.4em}Thu gọn được $4m^2+16m+12=0$, hay $m^2+4m+3=0$.[[br]]"
                r"\hspace*{1.4em}Vì $1-4+3=0$ nên $m=-1$ hoặc $m=-3$ (cả hai đều thỏa mãn).[[br]]"
                r"\hspace*{1.4em}Vậy $m=-1$ hoặc $m=-3$."
            ),
        },
    ]

    ext_parabola = []
    for old_l, new_l, did in (("Bài 22.", "Bài 38.", "TH8"), ("Bài 23.", "Bài 39.", "TH9"), ("Bài 24.", "Bài 40.", "VD6")):
        ob = dict(old_by_label[old_l])
        ob["label"] = new_l
        ob["dang_id"] = did
        ob["statement"] = wrap_nguon(ob["statement"])
        ext_parabola.append(ob)

    ext_can = [
        {
            "type": "problem",
            "label": "Bài 41.",
            "tier": "extend",
            "level": 3,
            "dang_id": "VD7",
            "statement": r"[VD] Cho phương trình $x^2-3x-2025=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1<x_2$. Không giải phương trình, hãy tính giá trị biểu thức $P=\sqrt{x_1+2026}-(x_2+2027)$. [[nguon:thi thử vào 10 lần 4, THCS Thọ Lộc, 2025--2026]]",
            "solution": (
                r"Ta có $a\cdot c=1\cdot(-2025)=-2025<0$ nên phương trình có hai nghiệm phân biệt trái dấu.[[br]]"
                r"\hspace*{1.4em}Vì $x_1<x_2$ nên $x_1<0<x_2$.[[br]]"
                r"\hspace*{1.4em}Theo định lí Viète, $x_1+x_2=3$.[[br]]"
                r"\hspace*{1.4em}Vì $x_1$ là nghiệm nên $x_1^2-3x_1-2025=0$, hay $2025=x_1^2-3x_1$.[[br]]"
                r"\hspace*{1.4em}Khi đó $x_1+2026=x_1+(x_1^2-3x_1)+1=x_1^2-2x_1+1=(x_1-1)^2$.[[br]]"
                r"\hspace*{1.4em}Vì $x_1<0$ nên $x_1-1<0$, nên $\sqrt{x_1+2026}=|x_1-1|=1-x_1$.[[br]]"
                r"\hspace*{1.4em}Ta có $P=(1-x_1)-(x_2+2027)=-(x_1+x_2)-2026=-3-2026=-2029$.[[br]]"
                r"\hspace*{1.4em}Vậy $P=-2029$."
            ),
        },
        {
            "type": "problem",
            "label": "Bài 42.",
            "tier": "extend",
            "level": 3,
            "dang_id": "VD8",
            "statement": r"[VD] " + strip_scaffolding_head(old_by_label["Bài 7."]["statement"]),
            "solution": (
                r"Theo định lí Viète, $x_1+x_2=-10$ và $x_1x_2=4$.[[br]]"
                r"\hspace*{1.4em}Vì $x_1$ là nghiệm của phương trình $x^2+10x+4=0$ nên $x_1^2=-10x_1-4$.[[br]]"
                r"\hspace*{1.4em}Khi đó $-16x_1+5=x_1^2-6x_1+9=(x_1-3)^2$.[[br]]"
                r"\hspace*{1.4em}Vì hai nghiệm đều âm nên $x_1<0$, khi đó $x_1-3<0$ và $\sqrt{-16x_1+5}=|x_1-3|=3-x_1$.[[br]]"
                r"\hspace*{1.4em}Ta có $A=(3-x_1)-x_2=3-(x_1+x_2)=3-(-10)=13$.[[br]]"
                r"\hspace*{1.4em}Vậy $A=13$."
            ),
        },
    ]

    st_ref = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "solution": r"Đáp án sơ đồ tư duy: $x_1+x_2=-\dfrac ba$, $x_1x_2=\dfrac ca$ · $ax_1^2=-bx_1-c$ · $|A|=-A$ nếu $A<0$ · $a\cdot c<0$ thì hai nghiệm trái dấu.",
        "teacher_note": "Sơ đồ tư duy 5 phút cuối buổi; Bài tập về nhà in thành phiếu riêng (Bài 21--37); Bài 38--42 là bài làm thêm (không tính vào quỹ giờ chính khóa).",
        "blocks": [
            {
                "type": "mindmap",
                "caption": "Điền các ô trống để tự tóm tắt buổi học",
                "root": r"Biểu thức không đối xứng[[br]]của hai nghiệm $x_1$, $x_2$",
                "branches": [
                    {
                        "label": "Hệ thức bậc nhất",
                        "children": [
                            {"label": r"Ghép với $x_1+x_2=[[blank:1.4cm]]$ thành hệ"},
                            {"label": r"Thay $x_1$, $x_2$ vào $x_1x_2=[[blank:1.2cm]]$"},
                        ],
                    },
                    {"label": r"$x_1$ là nghiệm", "children": [{"label": r"$ax_1^2=[[blank:2.2cm]]$"}]},
                    {
                        "label": "Giá trị tuyệt đối",
                        "children": [
                            {"label": r"Nếu $A<0$ thì $|A|=[[blank:1.2cm]]$"},
                            {"label": r"$a\cdot c<0$: hai nghiệm [[blank:1.6cm]]"},
                        ],
                    },
                ],
            },
            {"type": "para", "text": r"\textbf{Bài tập về nhà}"},
            *btvn_nb,
            *btvn_tl,
            {"type": "para", "text": r"\textbf{Bài tập mở rộng (tự chọn)}"},
            *ext_parabola,
            *ext_can,
        ],
    }

    old["stages"] = [st_review, st_concept, st_p1, st_p2, st_ref]
    P3_PATH.write_text(json.dumps(old, ensure_ascii=False, indent=2) + "\n")
    print("Wrote:", P3_PATH.relative_to(REPO))


if __name__ == "__main__":
    main()
