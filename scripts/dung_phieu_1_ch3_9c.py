#!/usr/bin/env python3
"""Dựng Phiếu 1 — Chương III Đại số 9C (Bài 7 + Bài 8) theo thuyet-minh.json và luật 30/11 (12/12/2026)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from gop_bai_ch2_9c import gop_bai_cung_lenh

OUT_PATH = (
    ROOT
    / "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba/"
    / "phieu-1-can-bac-hai-va-khai-phuong.json"
)

# ── Hình TikZ minh hoạ (nhãn đặt thoáng, không đè nét) ──────────────────────
TIKZ_VD5_VUON_HOA = (
    r"\begin{tikzpicture}[scale=0.40, >=stealth]"
    r"\fill[brand!10] (0,0) rectangle (4,4);"
    r"\fill[orange!12] (4,0) rectangle (7,3);"
    r"\fill[brand!6] (7,0) rectangle (9,2);"
    r"\draw[thick, brand!80!black] (0,0) rectangle (4,4);"
    r"\draw[thick, brand!80!black] (4,0) rectangle (7,3);"
    r"\draw[thick, brand!80!black] (7,0) rectangle (9,2);"
    r"\node[font=\small\bfseries] at (2,2.45) {$X$};"
    r"\node[font=\footnotesize] at (2,1.55) {$32\text{ m}^2$};"
    r"\node[font=\small\bfseries] at (5.5,1.95) {$Y$};"
    r"\node[font=\footnotesize] at (5.5,1.05) {$18\text{ m}^2$};"
    r"\node[font=\small\bfseries] at (8,1.35) {$Z$};"
    r"\node[font=\footnotesize] at (8,0.65) {$8\text{ m}^2$};"
    r"\end{tikzpicture}"
)

TIKZ_BAI30_KHU_DAT = (
    r"\begin{tikzpicture}[scale=0.42]"
    # Tam giác vuông có hai cạnh góc vuông tỉ lệ 3 (đứng, 18 dam^2) và 4 (ngang, 32 dam^2)
    r"\fill[green!18] (0,0) -- (3.2,0) -- (0,2.4) -- cycle;"
    r"\fill[brand!10] (0,0) rectangle (-2.4,2.4);"
    r"\fill[orange!12] (0,0) rectangle (3.2,-3.2);"
    r"\draw[thick, brand!80!black] (0,0) rectangle (-2.4,2.4);"
    r"\draw[thick, brand!80!black] (0,0) rectangle (3.2,-3.2);"
    r"\draw[thick, green!50!black] (0,0) -- (3.2,0) -- (0,2.4) -- cycle;"
    # Góc vuông tại (0,0)
    r"\draw[thin] (0.35,0) -- (0.35,0.35) -- (0,0.35);"
    r"\node[font=\scriptsize] at (-1.2,1.2) {$18\text{ dam}^2$};"
    r"\node[font=\scriptsize] at (1.6,-1.6) {$32\text{ dam}^2$};"
    r"\end{tikzpicture}"
)

TIKZ_BAI55_TAM_THEP = (
    r"\begin{tikzpicture}[scale=0.52]"
    # Hình vuông lớn cạnh a+b với a=2.0 (24 cm^2), b=2.6 (40 cm^2)
    r"\fill[brand!14] (0,2.6) rectangle (2.0,4.6);"
    r"\fill[orange!16] (2.0,0) rectangle (4.6,2.6);"
    r"\draw[thick, brand!80!black] (0,0) rectangle (4.6,4.6);"
    r"\draw[thick, brand!80!black] (2.0,0) -- (2.0,4.6);"
    r"\draw[thick, brand!80!black] (0,2.6) -- (4.6,2.6);"
    r"\node[font=\footnotesize] at (1.0,3.6) {$24\text{ cm}^2$};"
    r"\node[font=\footnotesize] at (3.3,1.3) {$40\text{ cm}^2$};"
    r"\end{tikzpicture}"
)

TIKZ_BAI56_MANH_VUON = (
    r"\begin{tikzpicture}[scale=0.52]"
    # Tam giác vuông ABC vuông tại A(0,0), B(0,2.4), C(3.2,0)
    r"\fill[green!18] (0,0) -- (3.2,0) -- (0,2.4) -- cycle;"
    r"\fill[brand!10] (0,0) rectangle (-2.4,2.4);"
    r"\fill[orange!12] (0,0) rectangle (3.2,-3.2);"
    r"\draw[thick, brand!80!black] (0,0) rectangle (-2.4,2.4);"
    r"\draw[thick, brand!80!black] (0,0) rectangle (3.2,-3.2);"
    r"\draw[thick, green!50!black] (0,0) -- (3.2,0) -- (0,2.4) -- cycle;"
    r"\draw[thin] (0.35,0) -- (0.35,0.35) -- (0,0.35);"
    r"\node[font=\footnotesize] at (-1.2,1.2) {$72\text{ m}^2$};"
    r"\node[font=\footnotesize] at (1.6,-1.6) {$128\text{ m}^2$};"
    r"\node[font=\footnotesize] at (-0.32,-0.32) {$A$};"
    r"\node[font=\footnotesize, above] at (0,2.45) {$B$};"
    r"\node[font=\footnotesize, right] at (3.25,0.05) {$C$};"
    r"\node[font=\footnotesize, above left] at (-2.4,2.4) {$D$};"
    r"\node[font=\footnotesize, below left] at (-2.4,0) {$E$};"
    r"\node[font=\footnotesize, below right] at (3.2,-3.2) {$F$};"
    r"\node[font=\footnotesize, below left] at (0,-3.2) {$G$};"
    r"\end{tikzpicture}"
)


def build_raw_seed() -> dict:
    # ── Chặng 1: Khám phá ────────────────────────────────────────────────────
    stage1 = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "teacher_note": (
            "Khoảng 5 phút: cho học sinh đọc bài toán sân khấu hình vuông, tự trả lời hai câu hỏi "
            "để thấy nhu cầu biểu diễn cạnh khi $x^2=50$, chưa dạy vội công thức mới. "
            "Nhắc nhanh 4 kiến thức nền lớp 7--8 và chương II để học sinh có công cụ trước khi vào bài."
        ),
        "blocks": [
            {
                "type": "opener",
                "title": "MỞ MÀN THỰC TẾ (3--5 phút)",
                "text": (
                    "Câu lạc bộ âm nhạc của trường chuẩn bị dựng một sân khấu mini hình vuông ngoài sân trường. "
                    "Nếu diện tích mặt sân khấu là $25\\text{ m}^2$ thì độ dài mỗi cạnh bằng bao nhiêu mét?[[br]]"
                    "Nếu ban tổ chức muốn mở rộng sân khấu hình vuông lên diện tích $50\\text{ m}^2$ thì độ dài cạnh $x$ (mét, $x>0$) "
                    "thoả mãn hệ thức nào? Có số nguyên nào bình phương bằng $50$ không?[[br]]"
                    "Làm thế nào để biểu diễn chính xác độ dài cạnh sân khấu đó và so sánh nó với $7\\text{ m}$?"
                ),
            },
            {
                "type": "para",
                "text": "\\textbf{Nhắc lại kiến thức đã học.}",
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "$\\bullet$\\; Căn bậc hai số học của số $a\\ge 0$ là số $x\\ge 0$ sao cho $x^2=a$, kí hiệu $\\sqrt{a}$ (Toán 7).[[br]]"
                    "$\\bullet$\\; Giá trị tuyệt đối của số thực $A$: $|A|=A$ nếu $A\\ge 0$ và $|A|=-A$ nếu $A<0$ (Toán 7).[[br]]"
                    "$\\bullet$\\; Hằng đẳng thức đáng nhớ: $(A\\pm B)^2=A^2\\pm 2AB+B^2$ và $A^2-B^2=(A-B)(A+B)$ (Toán 8).[[br]]"
                    "$\\bullet$\\; Giải bất phương trình bậc nhất một ẩn $ax+b\\ge 0$: chú ý đổi chiều bất đẳng thức khi nhân hoặc chia hai vế cho số âm (Toán 9, Chương II)."
                ),
            },
        ],
    }

    # ── Chặng 2: Kiến thức cần nhớ ──────────────────────────────────────────
    stage2 = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": (
            "Khoảng 15 phút: trình bày 4 thẻ lý thuyết ngắn gọn theo mạch Bài 7 + Bài 8 SGK KNTT. "
            "Nhấn mạnh 3 lỗi hay mất điểm: (1) viết $\\sqrt{9}=\\pm 3$, "
            "(2) bỏ quên dấu giá trị tuyệt đối khi viết $\\sqrt{A^2}=|A|$, "
            "(3) tách sai căn của tổng/hiệu $\\sqrt{a+b}=\\sqrt{a}+\\sqrt{b}$."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Căn bậc hai và căn bậc hai số học",
                "text": (
                    "$\\bullet$\\; Căn bậc hai của số thực không âm $a$ là số thực $x$ sao cho $x^2=a$.[[br]]"
                    "$\\bullet$\\; Mỗi số dương $a$ có đúng hai căn bậc hai đối nhau là $\\sqrt{a}$ (căn bậc hai số học) và $-\\sqrt{a}$; "
                    "số $0$ có đúng một căn bậc hai là $0$; số âm không có căn bậc hai.[[br]]"
                    "$\\bullet$\\; Với hai số không âm $a$, $b$: nếu $a<b$ thì $\\sqrt{a}<\\sqrt{b}$ (và ngược lại).[[br]]"
                    "$\\bullet$\\; Lưu ý: không viết $\\sqrt{9}=\\pm 3$; phải viết $\\sqrt{9}=3$ (căn bậc hai của $9$ mới là $3$ và $-3$)."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "2. Căn thức bậc hai và điều kiện xác định",
                "text": (
                    "$\\bullet$\\; Với $A$ là một biểu thức đại số, $\\sqrt{A}$ gọi là căn thức bậc hai của $A$, còn $A$ gọi là biểu thức lấy căn.[[br]]"
                    "$\\bullet$\\; Điều kiện xác định (ĐKXĐ) của $\\sqrt{A}$ là $A\\ge 0$.[[br]]"
                    "$\\bullet$\\; Nếu căn thức nằm ở mẫu (dạng $\\dfrac{1}{\\sqrt{A}}$ hoặc $\\sqrt{\\dfrac{k}{A}}$ với $k>0$) thì điều kiện là $A>0$."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "3. Hằng đẳng thức $\\sqrt{A^2}=|A|$",
                "text": (
                    "$\\bullet$\\; Với mọi biểu thức $A$, ta có $\\sqrt{A^2}=|A|$: bằng $A$ nếu $A\\ge 0$, bằng $-A$ nếu $A<0$.[[br]]"
                    "$\\bullet$\\; Khi rút gọn $\\sqrt{(a-b)^2}$, luôn viết thành $|a-b|$ trước rồi so sánh $a$ với $b$ để bỏ dấu giá trị tuyệt đối.[[br]]"
                    "$\\bullet$\\; Với $A\\ge 0$, ta có $(\\sqrt{A})^2=A$."
                ),
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "4. Khai căn bậc hai với phép nhân và phép chia",
                "text": (
                    "$\\bullet$\\; Căn bậc hai của một tích: với $A\\ge 0$ và $B\\ge 0$, ta có $\\sqrt{A\\cdot B}=\\sqrt{A}\\cdot\\sqrt{B}$.[[br]]"
                    "$\\bullet$\\; Căn bậc hai của một thương: với $A\\ge 0$ và $B>0$, ta có $\\sqrt{\\dfrac{A}{B}}=\\dfrac{\\sqrt{A}}{\\sqrt{B}}$.[[br]]"
                    "$\\bullet$\\; Lưu ý: không tách căn của tổng hoặc hiệu (viết $\\sqrt{9+16}=\\sqrt{9}+\\sqrt{16}$ là sai)."
                ),
            },
        ],
    }

    # ── Chặng 3: Luyện tập 1 — Nhận biết (21 dòng gốc NB1..NB21 = 32 ý) ─────
    stage3 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Nhận biết",
        "teacher_note": (
            "Khoảng 48 phút: Bài 1--21 ở mức nhận biết, học sinh làm nhanh và chữa trực tiếp tại chỗ. "
            "Chú ý chốt sự khác nhau giữa căn bậc hai và căn bậc hai số học (Bài 1--5), "
            "đổi chiều khi giải ĐKXĐ hệ số âm (Bài 8--11), giữ dấu giá trị tuyệt đối (Bài 12--16) "
            "và tách/gộp tích, thương dưới dấu căn (Bài 17--21)."
        ),
        "blocks": [
            {
                "type": "para",
                "text": (
                    "\\textbf{Đích của buổi học:} Bài 29--30 — rút gọn biểu thức chứa $\\sqrt{A^2}$ xét dấu chia khoảng "
                    "và bài toán thực tế hình học so sánh chu vi bằng căn bậc hai."
                ),
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — căn bậc hai, căn bậc hai số học và so sánh",
            },
            {
                "type": "problem",
                "label": "Bài 1.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB1",
                "statement": "[NB] Căn bậc hai của $16$ là [[nguon:SGK Cánh Diều 9 tập 1, Bài tập cuối chương III, Bài 1]]",
                "options": [
                    "$4$",
                    "$4$ và $-4$",
                    "$256$",
                    "$256$ và $-256$",
                ],
                "solution": (
                    "Vì $4^2=16$ và $(-4)^2=16$ nên $16$ có hai căn bậc hai là $4$ và $-4$.[[br]]"
                    "\\hspace*{1.4em}Vậy chọn B."
                ),
                "hints": [],
                "answer": "B",
            },
            {
                "type": "problem",
                "label": "Bài 2.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB2",
                "statement": "[NB] Nếu $\\sqrt{x}=9$ thì $x$ bằng [[nguon:SGK Cánh Diều 9 tập 1, Bài tập cuối chương III, Bài 2]]",
                "options": [
                    "$3$",
                    "$3$ hoặc $-3$",
                    "$81$",
                    "$81$ hoặc $-81$",
                ],
                "solution": (
                    "Vì $\\sqrt{x}=9$ ($x\\ge 0$) nên $x=9^2=81$.[[br]]"
                    "\\hspace*{1.4em}Vậy chọn C."
                ),
                "hints": [],
                "answer": "C",
            },
            {
                "type": "problem",
                "label": "Bài 3.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB3",
                "statement": (
                    "[NB] Phát biểu sau đúng hay sai? \"Mỗi số dương có đúng hai căn bậc hai là hai số đối nhau.\" "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1, Bài 1a]]"
                ),
                "solution": (
                    "Mỗi số dương $a$ có đúng hai căn bậc hai là $\\sqrt{a}$ và $-\\sqrt{a}$, đây là hai số đối nhau.[[br]]"
                    "\\hspace*{1.4em}Vậy phát biểu đã cho là đúng."
                ),
                "hints": [],
                "answer": "Đúng",
            },
            {
                "type": "problem",
                "label": "Bài 4.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB4",
                "statement": (
                    "Tìm các số thực $x$ sao cho:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright a) [NB] $x^2=9$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright b) [NB] $x^2=25$.} "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1, Hoạt động 1]]"
                ),
                "solution": (
                    "a) Vì $3^2=9$ và $(-3)^2=9$ nên $x=3$ hoặc $x=-3$.[[br]]"
                    "\\hspace*{1.4em}Vậy $x=3$ hoặc $x=-3$.[[br]]"
                    "b) Vì $5^2=25$ và $(-5)^2=25$ nên $x=5$ hoặc $x=-5$.[[br]]"
                    "\\hspace*{1.4em}Vậy $x=5$ hoặc $x=-5$."
                ),
                "hints": [],
                "answer": "a) $x=\\pm 3$ · b) $x=\\pm 5$",
            },
            {
                "type": "problem",
                "label": "Bài 5.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB5",
                "statement": (
                    "Tính:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright a) [NB] $\\sqrt{16}$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright b) [NB] $\\sqrt{0{,}81}$;}[[br]]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}c) [NB] $\\sqrt{\\dfrac{9}{25}}$.} "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 1, Thực hành 3]]"
                ),
                "solution": (
                    "a) Vì $4>0$ và $4^2=16$ nên $\\sqrt{16}=4$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{16}=4$.[[br]]"
                    "b) Vì $0{,}9>0$ và $0{,}9^2=0{,}81$ nên $\\sqrt{0{,}81}=0{,}9$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{0{,}81}=0{,}9$.[[br]]"
                    "c) Vì $\\dfrac{3}{5}>0$ và $\\left(\\dfrac{3}{5}\\right)^2=\\dfrac{9}{25}$ nên $\\sqrt{\\dfrac{9}{25}}=\\dfrac{3}{5}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{\\dfrac{9}{25}}=\\dfrac{3}{5}$."
                ),
                "hints": [],
                "answer": "a) $4$ · b) $0{,}9$ · c) $\\dfrac{3}{5}$",
            },
            {
                "type": "problem",
                "label": "Bài 6.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB6",
                "statement": "[NB] So sánh $4$ và $\\sqrt{17}$. [[nguon:Đề học kì I Phòng GD\\&ĐT Phúc Thọ (Hà Nội) 2024--2025, Bài 1b]]",
                "solution": (
                    "Ta có $4=\\sqrt{16}$.[[br]]"
                    "\\hspace*{1.4em}Vì $16<17$ nên $\\sqrt{16}<\\sqrt{17}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $4<\\sqrt{17}$."
                ),
                "hints": [],
                "answer": "$4<\\sqrt{17}$",
            },
            {
                "type": "problem",
                "label": "Bài 7.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB7",
                "statement": "[NB] So sánh $\\sqrt{\\dfrac{4}{3}}$ và $\\sqrt{\\dfrac{3}{4}}$. [[nguon:SGK Cánh Diều 9 tập 1, §1, Bài 4a]]",
                "solution": (
                    "Ta có $\\dfrac{4}{3}=\\dfrac{16}{12}$ và $\\dfrac{3}{4}=\\dfrac{9}{12}$.[[br]]"
                    "\\hspace*{1.4em}Vì $\\dfrac{16}{12}>\\dfrac{9}{12}$ nên $\\dfrac{4}{3}>\\dfrac{3}{4}$, suy ra $\\sqrt{\\dfrac{4}{3}}>\\sqrt{\\dfrac{3}{4}}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{\\dfrac{4}{3}}>\\sqrt{\\dfrac{3}{4}}$."
                ),
                "hints": [],
                "answer": "$\\sqrt{\\dfrac{4}{3}}>\\sqrt{\\dfrac{3}{4}}$",
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — điều kiện xác định của căn thức bậc hai",
            },
            {
                "type": "problem",
                "label": "Bài 9.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB9",
                "statement": "[NB] Điều kiện xác định của biểu thức $\\sqrt{2x-4}$ là: [[nguon:Chủ đề 3. Căn thức, A. Câu hỏi trắc nghiệm, Câu 2]]",
                "options": [
                    "$x=2$",
                    "$x>2$",
                    "$x\\le 2$",
                    "$x\\ge 2$",
                ],
                "solution": (
                    "Biểu thức $\\sqrt{2x-4}$ xác định khi $2x-4\\ge 0$, tức là $2x\\ge 4$, suy ra $x\\ge 2$.[[br]]"
                    "\\hspace*{1.4em}Vậy chọn D."
                ),
                "hints": [],
                "answer": "D",
            },
            {
                "type": "problem",
                "label": "Bài 8.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB8",
                "statement": "[NB] Tìm điều kiện xác định cho căn thức bậc hai $\\sqrt{3x-24}$. [[nguon:Đề cuối kì I THCS Hát Môn 2025--2026, Bài II.2]]",
                "solution": (
                    "Căn thức $\\sqrt{3x-24}$ xác định khi $3x-24\\ge 0$.[[br]]"
                    "\\hspace*{1.4em}Chuyển vế, ta được $3x\\ge 24$, chia hai vế cho $3$ được $x\\ge 8$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x\\ge 8$."
                ),
                "hints": [],
                "answer": "$x\\ge 8$",
            },
            {
                "type": "problem",
                "label": "Bài 10.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB10",
                "statement": "[NB] Tìm điều kiện xác định cho căn thức bậc hai $\\sqrt{x+1}$. [[nguon:SGK Cánh Diều 9 tập 1, §3, Luyện tập 3a]]",
                "solution": (
                    "Căn thức $\\sqrt{x+1}$ xác định khi $x+1\\ge 0$, tức là $x\\ge -1$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x\\ge -1$."
                ),
                "hints": [],
                "answer": "$x\\ge -1$",
            },
            {
                "type": "problem",
                "label": "Bài 11.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB11",
                "statement": (
                    "Tìm điều kiện xác định cho mỗi căn thức bậc hai sau:[[br]]"
                    "a) [NB] $\\sqrt{x-6}$;\\qquad b) [NB] $\\sqrt{17-x}$;\\qquad c) [NB] $\\sqrt{\\dfrac{1}{x}}$. "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §3, Bài 2]]"
                ),
                "solution": (
                    "a) Căn thức $\\sqrt{x-6}$ xác định khi $x-6\\ge 0$, suy ra $x\\ge 6$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x\\ge 6$.[[br]]"
                    "b) Căn thức $\\sqrt{17-x}$ xác định khi $17-x\\ge 0$, suy ra $x\\le 17$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x\\le 17$.[[br]]"
                    "c) Căn thức $\\sqrt{\\dfrac{1}{x}}$ xác định khi $\\dfrac{1}{x}\\ge 0$ và $x\\ne 0$, suy ra $x>0$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x>0$."
                ),
                "hints": [],
                "answer": "a) $x\\ge 6$ · b) $x\\le 17$ · c) $x>0$",
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — hằng đẳng thức $\\sqrt{A^2}=|A|$",
            },
            {
                "type": "problem",
                "label": "Bài 12.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB12",
                "statement": (
                    "[NB] Kết quả của phép tính $\\sqrt{(-8)^2}+1$ là: "
                    "[[nguon:Đề giữa kì I THCS và THPT M.V. Lô-mô-nô-xốp 2026--2027 (Đề số 03), Phần I Câu 4]]"
                ),
                "options": [
                    "$-7$",
                    "$-63$",
                    "$65$",
                    "$9$",
                ],
                "solution": (
                    "Ta có $\\sqrt{(-8)^2}+1=|-8|+1=8+1=9$.[[br]]"
                    "\\hspace*{1.4em}Vậy chọn D."
                ),
                "hints": [],
                "answer": "D",
            },
            {
                "type": "problem",
                "label": "Bài 14.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB14",
                "statement": (
                    "[NB] Biểu thức nào sau đây có giá trị khác với các biểu thức còn lại? "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài tập cuối chương 3, Câu 1]]"
                ),
                "options": [
                    "$(-\\sqrt{5})^2$",
                    "$\\sqrt{5^2}$",
                    "$\\sqrt{(-5)^2}$",
                    "$-(\\sqrt{5})^2$",
                ],
                "solution": (
                    "Ta có $(-\\sqrt{5})^2=5$, $\\sqrt{5^2}=5$, $\\sqrt{(-5)^2}=|-5|=5$, còn $-(\\sqrt{5})^2=-5$.[[br]]"
                    "\\hspace*{1.4em}Vậy chọn D."
                ),
                "hints": [],
                "answer": "D",
            },
            {
                "type": "problem",
                "label": "Bài 15.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB15",
                "statement": (
                    "So sánh:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright a) [NB] $\\sqrt{4^2}$ và $|4|$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright b) [NB] $\\sqrt{(-5)^2}$ và $|-5|$.} "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §2, Hoạt động 1]]"
                ),
                "solution": (
                    "a) Ta có $\\sqrt{4^2}=\\sqrt{16}=4$ và $|4|=4$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{4^2}=|4|$.[[br]]"
                    "b) Ta có $\\sqrt{(-5)^2}=\\sqrt{25}=5$ và $|-5|=5$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{(-5)^2}=|-5|$."
                ),
                "hints": [],
                "answer": "a) $\\sqrt{4^2}=|4|$ · b) $\\sqrt{(-5)^2}=|-5|$",
            },
            {
                "type": "problem",
                "label": "Bài 13.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB13",
                "statement": "[NB] Tính: $(\\sqrt{102})^2-\\sqrt{98^2}$. [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 1, Bài tập 5b]]",
                "solution": (
                    "Ta có $(\\sqrt{102})^2-\\sqrt{98^2}=102-|98|=102-98=4$.[[br]]"
                    "\\hspace*{1.4em}Vậy giá trị của biểu thức bằng $4$."
                ),
                "hints": [],
                "answer": "$4$",
            },
            {
                "type": "problem",
                "label": "Bài 16.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB16",
                "statement": "[NB] Tính: $\\sqrt{(-0{,}4)^2}$. [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Thực hành 1a]]",
                "solution": (
                    "Ta có $\\sqrt{(-0{,}4)^2}=|-0{,}4|=0{,}4$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{(-0{,}4)^2}=0{,}4$."
                ),
                "hints": [],
                "answer": "$0{,}4$",
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — khai căn tích, thương",
            },
            {
                "type": "problem",
                "label": "Bài 17.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB17",
                "statement": (
                    "[NB] Tính giá trị biểu thức: $\\sqrt{2}\\cdot\\sqrt{50}-\\sqrt{128}:\\sqrt{8}$. "
                    "[[nguon:Đề cuối kì I THCS Giang Biên 2025--2026 (Đề 01), Câu 1.1a]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{2}\\cdot\\sqrt{50}-\\sqrt{128}:\\sqrt{8}=\\sqrt{2\\cdot 50}-\\sqrt{128:8}$.[[br]]"
                    "\\hspace*{1.4em}$=\\sqrt{100}-\\sqrt{16}=10-4=6$.[[br]]"
                    "\\hspace*{1.4em}Vậy giá trị của biểu thức bằng $6$."
                ),
                "hints": [],
                "answer": "$6$",
            },
            {
                "type": "problem",
                "label": "Bài 18.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB18",
                "statement": (
                    "[NB] Tính giá trị biểu thức: $B=\\dfrac{2}{3}\\sqrt{9}-\\dfrac{5}{2}\\sqrt{\\dfrac{4}{25}}+\\sqrt{225}$. "
                    "[[nguon:Đề cuối kì I THCS Hát Môn 2025--2026, Bài II.1b]]"
                ),
                "solution": (
                    "Ta có $B=\\dfrac{2}{3}\\cdot 3-\\dfrac{5}{2}\\cdot\\dfrac{2}{5}+15$.[[br]]"
                    "\\hspace*{1.4em}$=2-1+15=16$.[[br]]"
                    "\\hspace*{1.4em}Vậy $B=16$."
                ),
                "hints": [],
                "answer": "$16$",
            },
            {
                "type": "problem",
                "label": "Bài 19.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB19",
                "statement": (
                    "Áp dụng quy tắc về căn bậc hai của một tích, hãy tính:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}a) [NB] $\\sqrt{25\\cdot 121}$;\\vspace{3pt}}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}b) [NB] $\\sqrt{2}\\cdot\\sqrt{\\dfrac{9}{8}}$;\\vspace{3pt}}[[br]]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright c) [NB] $\\sqrt{10}\\cdot\\sqrt{5{,}2}\\cdot\\sqrt{52}$.} "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §2, Luyện tập 2]]"
                ),
                "solution": (
                    "a) $\\sqrt{25\\cdot 121}=\\sqrt{25}\\cdot\\sqrt{121}=5\\cdot 11=55$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{25\\cdot 121}=55$.[[br]]"
                    "b) $\\sqrt{2}\\cdot\\sqrt{\\dfrac{9}{8}}=\\sqrt{2\\cdot\\dfrac{9}{8}}=\\sqrt{\\dfrac{9}{4}}=\\dfrac{3}{2}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{2}\\cdot\\sqrt{\\dfrac{9}{8}}=\\dfrac{3}{2}$.[[br]]"
                    "c) $\\sqrt{10}\\cdot\\sqrt{5{,}2}\\cdot\\sqrt{52}=\\sqrt{10\\cdot 5{,}2\\cdot 52}=\\sqrt{52\\cdot 52}=\\sqrt{52^2}=52$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{10}\\cdot\\sqrt{5{,}2}\\cdot\\sqrt{52}=52$."
                ),
                "hints": [],
                "answer": "a) $55$ · b) $\\dfrac{3}{2}$ · c) $52$",
            },
            {
                "type": "problem",
                "label": "Bài 20.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB20",
                "statement": (
                    "Tính:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}a) [NB] $\\sqrt{\\dfrac{9}{25}}$;\\vspace{3pt}}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}b) [NB] $\\sqrt{1\\dfrac{9}{16}}$;\\vspace{3pt}}[[br]]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}c) [NB] $\\sqrt{80}:\\sqrt{5}$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}d) [NB] $\\sqrt{\\dfrac{3}{5}}:\\sqrt{\\dfrac{5}{12}}$.} "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Thực hành 6]]"
                ),
                "solution": (
                    "a) $\\sqrt{\\dfrac{9}{25}}=\\dfrac{\\sqrt{9}}{\\sqrt{25}}=\\dfrac{3}{5}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{\\dfrac{9}{25}}=\\dfrac{3}{5}$.[[br]]"
                    "b) $\\sqrt{1\\dfrac{9}{16}}=\\sqrt{\\dfrac{25}{16}}=\\dfrac{\\sqrt{25}}{\\sqrt{16}}=\\dfrac{5}{4}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{1\\dfrac{9}{16}}=\\dfrac{5}{4}$.[[br]]"
                    "c) $\\sqrt{80}:\\sqrt{5}=\\sqrt{80:5}=\\sqrt{16}=4$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{80}:\\sqrt{5}=4$.[[br]]"
                    "d) $\\sqrt{\\dfrac{3}{5}}:\\sqrt{\\dfrac{5}{12}}=\\sqrt{\\dfrac{3}{5}:\\dfrac{5}{12}}=\\sqrt{\\dfrac{3}{5}\\cdot\\dfrac{12}{5}}=\\sqrt{\\dfrac{36}{25}}=\\dfrac{6}{5}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{\\dfrac{3}{5}}:\\sqrt{\\dfrac{5}{12}}=\\dfrac{6}{5}$."
                ),
                "hints": [],
                "answer": "a) $\\dfrac{3}{5}$ · b) $\\dfrac{5}{4}$ · c) $4$ · d) $\\dfrac{6}{5}$",
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Nhận biết — ứng dụng thực tế",
            },
            {
                "type": "problem",
                "label": "Bài 21.",
                "level": 1,
                "tier": "onclass",
                "dang_id": "NB21",
                "statement": (
                    "[NB] Tốc độ $v$ (m/s) của một chiếc ca nô và độ dài $l$ (m) đường sóng nước để lại sau đuôi của nó "
                    "được cho bởi công thức $v=5\\sqrt{l}$. Một ca nô đi từ cảng Ao Tiên đến đảo Quan Lạn để lại đường sóng nước "
                    "sau đuôi dài $36\\text{ m}$. Vận tốc của ca nô là: "
                    "[[nguon:Chủ đề 3. Căn thức, A. Câu hỏi trắc nghiệm, Câu 3]]"
                ),
                "options": [
                    "$30\\text{ m/giây}$",
                    "$180\\text{ m/giây}$",
                    "$90\\text{ m/giây}$",
                    "$40\\text{ m/giây}$",
                ],
                "solution": (
                    "Thay $l=36$ vào công thức $v=5\\sqrt{l}$, ta được $v=5\\sqrt{36}=5\\cdot 6=30$ (m/giây).[[br]]"
                    "\\hspace*{1.4em}Vậy chọn A."
                ),
                "hints": [],
                "answer": "A",
            },
        ],
    }

    # ── Chặng 4: Luyện tập 2 — Thông hiểu và Vận dụng ───────────────────────
    stage4 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Thông hiểu và Vận dụng",
        "teacher_note": (
            "Khoảng 28 phút làm 5 ví dụ mẫu cùng lớp (trên bảng, phiếu HS chỉ in đề) và 72 phút học sinh tự làm "
            "Bài 22--30 (không gợi ý). Ví dụ 1 chuẩn bị cho Bài 22--24; Ví dụ 2 chuẩn bị cho Bài 25--26; "
            "Ví dụ 3 chuẩn bị cho Bài 27--28; Ví dụ 4 chuẩn bị cho Bài 29; Ví dụ 5 chuẩn bị cho Bài 30."
        ),
        "blocks": [
            {
                "type": "para",
                "variant": "heading",
                "text": "Thông hiểu — hằng đẳng thức $\\sqrt{A^2}=|A|$ và tách bình phương",
            },
            {
                "type": "noted",
                "variant": "example",
                "text": (
                    "\\textbf{Ví dụ 1.} Rút gọn các biểu thức sau:[[br]]"
                    "a) $\\sqrt{(1-\\sqrt{2})^2}$;\\qquad b) $\\sqrt{4+2\\sqrt{3}}$;\\qquad c) $\\sqrt{3+2\\sqrt{2}}+\\sqrt{3-2\\sqrt{2}}$. "
                    "[[nguon:Tài liệu MathTech — Căn bậc hai và căn thức bậc hai, Dạng 4, Ví dụ 7]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}a) Ta có $\\sqrt{(1-\\sqrt{2})^2}=[[fill:\\lvert 1-\\sqrt{2}\\rvert]]$.[[br]]"
                    "\\hspace*{1.4em}Vì $1=\\sqrt{1}<\\sqrt{2}$ nên $1-\\sqrt{2}<0$, ta được $|1-\\sqrt{2}|=[[fill:\\sqrt{2}-1]]$.[[br]]"
                    "Vậy $\\sqrt{(1-\\sqrt{2})^2}=[[fill:\\sqrt{2}-1]]$.[[br]]"
                    "\\hspace*{1.4em}b) Ta có $4+2\\sqrt{3}=3+2\\sqrt{3}+1=[[fill:(\\sqrt{3}+1)^2]]$.[[br]]"
                    "\\hspace*{1.4em}Khi đó $\\sqrt{4+2\\sqrt{3}}=\\sqrt{(\\sqrt{3}+1)^2}=|\\sqrt{3}+1|=[[fill:\\sqrt{3}+1]]$ (vì $\\sqrt{3}+1>0$).[[br]]"
                    "Vậy $\\sqrt{4+2\\sqrt{3}}=[[fill:\\sqrt{3}+1]]$.[[br]]"
                    "\\hspace*{1.4em}c) Ta có $3+2\\sqrt{2}=[[fill:(\\sqrt{2}+1)^2]]$ và $3-2\\sqrt{2}=[[fill:(\\sqrt{2}-1)^2]]$.[[br]]"
                    "\\hspace*{1.4em}Khi đó $\\sqrt{3+2\\sqrt{2}}+\\sqrt{3-2\\sqrt{2}}=|\\sqrt{2}+1|+|\\sqrt{2}-1|$.[[br]]"
                    "\\hspace*{1.4em}Vì $\\sqrt{2}+1>0$ và $\\sqrt{2}-1>0$ nên biểu thức bằng $(\\sqrt{2}+1)+(\\sqrt{2}-1)=[[fill:2\\sqrt{2}]]$.[[br]]"
                    "Vậy $\\sqrt{3+2\\sqrt{2}}+\\sqrt{3-2\\sqrt{2}}=[[fill:2\\sqrt{2}]]$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 22.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH1",
                "statement": (
                    "[TH] Rút gọn biểu thức: $\\sqrt{(\\sqrt{3}-2)^2}$. "
                    "[[nguon:Đề học kì I Trường Ban Mai School (Hà Nội) 2024--2025, Mã đề 001, Bài 5a]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{(\\sqrt{3}-2)^2}=|\\sqrt{3}-2|$.[[br]]"
                    "Vì $\\sqrt{3}<\\sqrt{4}=2$ nên $\\sqrt{3}-2<0$, ta được $|\\sqrt{3}-2|=2-\\sqrt{3}$.[[br]]"
                    "Vậy $\\sqrt{(\\sqrt{3}-2)^2}=2-\\sqrt{3}$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 23.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH2",
                "statement": (
                    "[TH] Rút gọn biểu thức: $\\sqrt{(5+\\sqrt{7})^2}-\\sqrt{8-2\\sqrt{7}}$. "
                    "[[nguon:Đề cuối kì I THCS Lý Sơn 2025--2026 (Mã đề 901), Bài I.1b]]"
                ),
                "solution": (
                    "Ta có $8-2\\sqrt{7}=7-2\\sqrt{7}+1=(\\sqrt{7}-1)^2$.[[br]]"
                    "Khi đó $\\sqrt{(5+\\sqrt{7})^2}-\\sqrt{8-2\\sqrt{7}}=|5+\\sqrt{7}|-|\\sqrt{7}-1|$.[[br]]"
                    "Vì $5+\\sqrt{7}>0$ và $\\sqrt{7}>1$ nên biểu thức bằng $(5+\\sqrt{7})-(\\sqrt{7}-1)=6$.[[br]]"
                    "Vậy giá trị của biểu thức bằng $6$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 24.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH3",
                "statement": (
                    "[TH] Rút gọn biểu thức: $\\sqrt{(2-x)^2}-x+7$ với $x\\ge 2$. "
                    "[[nguon:Đề giữa kì I THCS và THPT M.V. Lô-mô-nô-xốp 2026--2027 (Đề số 03), Phần I Câu 6]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{(2-x)^2}-x+7=|2-x|-x+7$.[[br]]"
                    "Vì $x\\ge 2$ nên $2-x\\le 0$, ta được $|2-x|=x-2$.[[br]]"
                    "Khi đó biểu thức bằng $(x-2)-x+7=5$.[[br]]"
                    "Vậy kết quả rút gọn bằng $5$."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Thông hiểu — khai căn tích, thương chứa biểu thức",
            },
            {
                "type": "noted",
                "variant": "example",
                "text": (
                    "\\textbf{Ví dụ 2.} Áp dụng quy tắc về căn thức bậc hai của một tích, hãy rút gọn biểu thức:[[br]]"
                    "a) $\\sqrt{4a^2}$;\\qquad b) $\\sqrt{2a}\\cdot\\sqrt{8a}$ với $a>0$. "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §4, Ví dụ 2]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}a) Ta có $\\sqrt{4a^2}=\\sqrt{4}\\cdot\\sqrt{a^2}=[[fill:2\\lvert a\\rvert]]$.[[br]]"
                    "Vậy $\\sqrt{4a^2}=[[fill:2\\lvert a\\rvert]]$.[[br]]"
                    "\\hspace*{1.4em}b) Với $a>0$, ta có $\\sqrt{2a}\\cdot\\sqrt{8a}=\\sqrt{2a\\cdot 8a}=\\sqrt{[[fill:16a^2]]}=4|a|$.[[br]]"
                    "\\hspace*{1.4em}Vì $a>0$ nên $|a|=a$, ta được $4|a|=[[fill:4a]]$.[[br]]"
                    "Vậy $\\sqrt{2a}\\cdot\\sqrt{8a}=[[fill:4a]]$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 25.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH4",
                "statement": (
                    "[TH] Áp dụng quy tắc về căn bậc hai của một tích, hãy tính $\\sqrt{3+\\sqrt{5}}\\cdot\\sqrt{3-\\sqrt{5}}$. "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §2, Bài 2d]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{3+\\sqrt{5}}\\cdot\\sqrt{3-\\sqrt{5}}=\\sqrt{(3+\\sqrt{5})(3-\\sqrt{5})}$.[[br]]"
                    "Áp dụng hằng đẳng thức hiệu hai bình phương: $=\\sqrt{3^2-(\\sqrt{5})^2}=\\sqrt{9-5}=\\sqrt{4}=2$.[[br]]"
                    "Vậy $\\sqrt{3+\\sqrt{5}}\\cdot\\sqrt{3-\\sqrt{5}}=2$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 26.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH5",
                "statement": (
                    "Áp dụng quy tắc về căn thức bậc hai của một thương, hãy rút gọn biểu thức:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}a) [TH] $\\sqrt{\\dfrac{9}{(x-3)^2}}$ với $x>3$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}b) [TH] $\\dfrac{\\sqrt{48x^3}}{\\sqrt{3x^5}}$ với $x>0$.} "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §4, Luyện tập 3]]"
                ),
                "solution": (
                    "a) Với $x>3$, ta có $x-3>0$ nên $|x-3|=x-3$.[[br]]"
                    "Khi đó $\\sqrt{\\dfrac{9}{(x-3)^2}}=\\dfrac{\\sqrt{9}}{\\sqrt{(x-3)^2}}=\\dfrac{3}{|x-3|}=\\dfrac{3}{x-3}$.[[br]]"
                    "Vậy $\\sqrt{\\dfrac{9}{(x-3)^2}}=\\dfrac{3}{x-3}$.[[br]]"
                    "b) Với $x>0$, ta có $\\dfrac{\\sqrt{48x^3}}{\\sqrt{3x^5}}=\\sqrt{\\dfrac{48x^3}{3x^5}}=\\sqrt{\\dfrac{16}{x^2}}=\\dfrac{4}{|x|}=\\dfrac{4}{x}$.[[br]]"
                    "Vậy $\\dfrac{\\sqrt{48x^3}}{\\sqrt{3x^5}}=\\dfrac{4}{x}$."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Thông hiểu — bài toán thực tế áp dụng căn bậc hai",
            },
            {
                "type": "noted",
                "variant": "example",
                "text": (
                    "\\textbf{Ví dụ 3.} Trong một thí nghiệm, một vật rơi tự do từ độ cao $80\\text{ m}$ so với mặt đất. "
                    "Biết quãng đường dịch chuyển được của vật đó tính theo đơn vị mét được cho bởi công thức $h=5t^2$ "
                    "với $t$ là thời gian vật đó rơi, tính theo đơn vị giây ($t>0$). "
                    "Hỏi sau bao lâu kể từ lúc rơi thì vật đó chạm đất? [[nguon:SGK Cánh Diều 9 tập 1, §1, Ví dụ 6]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Khi vật chạm đất, quãng đường rơi là $h=80\\text{ m}$.[[br]]"
                    "\\hspace*{1.4em}Thay $h=80$ vào công thức $h=5t^2$, ta được $5t^2=[[fill:80]]$.[[br]]"
                    "\\hspace*{1.4em}Chia hai vế cho $5$, ta được $t^2=[[fill:16]]$.[[br]]"
                    "\\hspace*{1.4em}Vì $t>0$ nên $t=\\sqrt{[[fill:16]]}=[[fill:4]]$ (giây).[[br]]"
                    "Vậy sau $[[fill:4]]$ giây kể từ lúc rơi thì vật chạm đất."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 27.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH6",
                "statement": (
                    "[TH] Vận tốc (m/s) của một vật đang bay được cho bởi công thức $v=\\sqrt{\\dfrac{2E}{m}}$, "
                    "trong đó $E$ là động năng của vật (tính bằng Joule, kí hiệu là J) và $m$ (kg) là khối lượng của vật "
                    "(Theo Vật lí đại cương, NXB Giáo dục Việt Nam, 2016). "
                    "Tính vận tốc bay của một vật khi biết vật đó có khối lượng $2{,}5\\text{ kg}$ và động năng $281{,}25\\text{ J}$. "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Luyện tập chung, Bài 3.16]]"
                ),
                "solution": (
                    "Thay $m=2{,}5$ và $E=281{,}25$ vào công thức $v=\\sqrt{\\dfrac{2E}{m}}$, ta được:[[br]]"
                    "$v=\\sqrt{\\dfrac{2\\cdot 281{,}25}{2{,}5}}=\\sqrt{\\dfrac{562{,}5}{2{,}5}}=\\sqrt{225}=15$ (m/s).[[br]]"
                    "Vậy vận tốc bay của vật là $15\\text{ m/s}$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 28.",
                "level": 2,
                "tier": "onclass",
                "dang_id": "TH7",
                "statement": (
                    "[TH] Công suất $P$ (W), hiệu điện thế $U$ (V), điện trở $R$ ($\\Omega$) trong đoạn mạch một chiều "
                    "liên hệ với nhau theo công thức $U=\\sqrt{PR}$. Nếu công suất tăng gấp $8$ lần, điện trở giảm $2$ lần "
                    "thì tỉ số giữa hiệu điện thế lúc đó và hiệu điện thế ban đầu bằng bao nhiêu? "
                    "[[nguon:SGK Toán 9 tập 1 KNTT, Bài 8, Vận dụng]]"
                ),
                "solution": (
                    "Gọi hiệu điện thế ban đầu là $U_1=\\sqrt{PR}$ ($P>0$, $R>0$).[[br]]"
                    "Khi công suất tăng gấp $8$ lần và điện trở giảm $2$ lần, hiệu điện thế lúc đó là:[[br]]"
                    "$U_2=\\sqrt{(8P)\\cdot\\dfrac{R}{2}}=\\sqrt{4PR}=\\sqrt{4}\\cdot\\sqrt{PR}=2U_1$.[[br]]"
                    "Tỉ số cần tìm là $\\dfrac{U_2}{U_1}=2$.[[br]]"
                    "Vậy tỉ số giữa hiệu điện thế lúc đó và hiệu điện thế ban đầu bằng $2$."
                ),
                "hints": [],
            },
            {
                "type": "para",
                "variant": "heading",
                "text": "Vận dụng — rút gọn biểu thức xét dấu và bài toán thực tế hình học",
            },
            {
                "type": "noted",
                "variant": "example",
                "text": (
                    "\\textbf{Ví dụ 4.} Rút gọn biểu thức $A=\\dfrac{x-1}{\\sqrt{y}-1}\\cdot\\sqrt{\\dfrac{y-2\\sqrt{y}+1}{(x-1)^4}}$ "
                    "với $x\\ne 1$, $y\\ge 0$, $y\\ne 1$. "
                    "[[nguon:Tài liệu MathTech — Liên hệ giữa phép nhân và phép chia với phép khai phương, Dạng 2, Bài 2 ý 7]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Ta có $y-2\\sqrt{y}+1=[[fill:(\\sqrt{y}-1)^2]]$ và $(x-1)^4=\\left((x-1)^2\\right)^2$.[[br]]"
                    "\\hspace*{1.4em}Khi đó $A=\\dfrac{x-1}{\\sqrt{y}-1}\\cdot\\dfrac{|\\sqrt{y}-1|}{[[fill:(x-1)^2]]}=\\dfrac{|\\sqrt{y}-1|}{(x-1)(\\sqrt{y}-1)}$.[[br]]"
                    "\\hspace*{1.4em}Trường hợp 1: nếu $y>1$ thì $\\sqrt{y}-1>0$ nên $|\\sqrt{y}-1|=\\sqrt{y}-1$, ta được $A=[[fill:\\dfrac{1}{x-1}]]$.[[br]]"
                    "\\hspace*{1.4em}Trường hợp 2: nếu $0\\le y<1$ thì $\\sqrt{y}-1<0$ nên $|\\sqrt{y}-1|=1-\\sqrt{y}$, ta được $A=[[fill:\\dfrac{1}{1-x}]]$.[[br]]"
                    "Vậy $A=[[fill:\\dfrac{1}{x-1}]]$ khi $y>1$ và $A=[[fill:\\dfrac{1}{1-x}]]$ khi $0\\le y<1$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 29.",
                "level": 3,
                "tier": "onclass",
                "dang_id": "VD1",
                "statement": (
                    "[VD] Rút gọn biểu thức $\\sqrt{a^2-6a+9}-2\\sqrt{a^2+8a+16}$ với $a\\le 3$. "
                    "[[nguon:Tài liệu MathTech — Căn bậc hai và căn thức bậc hai, Dạng 4, Bài 1 ý 10]]"
                ),
                "solution": (
                    "Đặt $M=\\sqrt{a^2-6a+9}-2\\sqrt{a^2+8a+16}=\\sqrt{(a-3)^2}-2\\sqrt{(a+4)^2}=|a-3|-2|a+4|$.[[br]]"
                    "Vì $a\\le 3$ nên $a-3\\le 0$, ta được $|a-3|=3-a$.[[br]]"
                    "Trường hợp 1: nếu $-4\\le a\\le 3$ thì $a+4\\ge 0$, ta được $|a+4|=a+4$.[[br]]"
                    "Khi đó $M=(3-a)-2(a+4)=3-a-2a-8=-3a-5$.[[br]]"
                    "Trường hợp 2: nếu $a<-4$ thì $a+4<0$, ta được $|a+4|=-a-4$.[[br]]"
                    "Khi đó $M=(3-a)-2(-a-4)=3-a+2a+8=a+11$.[[br]]"
                    "Vậy biểu thức rút gọn bằng $-3a-5$ khi $-4\\le a\\le 3$ và bằng $a+11$ khi $a<-4$."
                ),
                "hints": [],
            },
            {
                "type": "noted",
                "variant": "example",
                "figure": {
                    "tikz": TIKZ_VD5_VUON_HOA,
                    "caption": "Vườn hoa gồm ba thửa hình vuông $X$, $Y$, $Z$",
                    "width": "0.34",
                },
                "text": (
                    "\\textbf{Ví dụ 5.} Một vườn hoa gồm ba thửa hình vuông $X$, $Y$, $Z$ đặt liền kề nhau theo thứ tự từ trái sang phải, "
                    "thẳng hàng ở cạnh đáy, có diện tích lần lượt là $32\\text{ m}^2$, $18\\text{ m}^2$, $8\\text{ m}^2$ như hình vẽ. "
                    "Tính chu vi của vườn hoa đó. "
                    "[[nguon:Tài liệu MathTech — Biến đổi đơn giản biểu thức chứa căn thức bậc hai, Bài 5]][[br]]"
                    "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"
                    "\\hspace*{1.4em}Độ dài cạnh thửa $X$ là $\\sqrt{32}=\\sqrt{16\\cdot 2}=[[fill:4\\sqrt{2}]]$ (m).[[br]]"
                    "\\hspace*{1.4em}Độ dài cạnh thửa $Y$ là $\\sqrt{18}=\\sqrt{9\\cdot 2}=[[fill:3\\sqrt{2}]]$ (m).[[br]]"
                    "\\hspace*{1.4em}Độ dài cạnh thửa $Z$ là $\\sqrt{8}=\\sqrt{4\\cdot 2}=[[fill:2\\sqrt{2}]]$ (m).[[br]]"
                    "\\hspace*{1.4em}Tổng chiều dài cạnh đáy của vườn hoa là $[[fill:4\\sqrt{2}]]+[[fill:3\\sqrt{2}]]+[[fill:2\\sqrt{2}]]=[[fill:9\\sqrt{2}]]$ (m).[[br]]"
                    "\\hspace*{1.4em}Tổng độ dài các đoạn nằm ngang phía trên bằng chiều dài cạnh đáy; tổng độ dài các đoạn thẳng đứng bên phải "
                    "bằng chiều cao thửa $X$ là $[[fill:4\\sqrt{2}]]$ (m).[[br]]"
                    "\\hspace*{1.4em}Chu vi của vườn hoa là $2\\cdot([[fill:9\\sqrt{2}]]+[[fill:4\\sqrt{2}]])=[[fill:26\\sqrt{2}]]$ (m).[[br]]"
                    "\\hspace*{1.4em}Vậy chu vi của vườn hoa là $[[fill:26\\sqrt{2}]]\\text{ m}$."
                ),
            },
            {
                "type": "problem",
                "label": "Bài 30.",
                "level": 3,
                "tier": "onclass",
                "dang_id": "VD2",
                "figure": {
                    "tikz": TIKZ_BAI30_KHU_DAT,
                    "caption": "Khu đất tam giác vuông tiếp giáp hai thửa ruộng hình vuông",
                    "pos": "right",
                    "width": "0.28",
                },
                "statement": (
                    "[VD] Một khu đất hình tam giác vuông tiếp giáp với hai thửa ruộng hình vuông có diện tích $18\\text{ dam}^2$ "
                    "và $32\\text{ dam}^2$ như hình bên. Khu đất hình tam giác vuông có chu vi bằng chu vi thửa ruộng bé không? "
                    "Kiểm tra bằng cách nào? [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 4, Khởi động]]"
                ),
                "solution": (
                    "Độ dài cạnh thửa ruộng bé (cũng là một cạnh góc vuông của khu đất) là $\\sqrt{18}=\\sqrt{9\\cdot 2}=3\\sqrt{2}$ (dam).[[br]]"
                    "Độ dài cạnh thửa ruộng lớn (cạnh góc vuông còn lại) là $\\sqrt{32}=\\sqrt{16\\cdot 2}=4\\sqrt{2}$ (dam).[[br]]"
                    "Áp dụng định lí Pythagore cho khu đất hình tam giác vuông, bình phương cạnh huyền bằng $18+32=50$ ($\\text{dam}^2$).[[br]]"
                    "Độ dài cạnh huyền là $\\sqrt{50}=\\sqrt{25\\cdot 2}=5\\sqrt{2}$ (dam).[[br]]"
                    "Chu vi khu đất hình tam giác vuông là $3\\sqrt{2}+4\\sqrt{2}+5\\sqrt{2}=12\\sqrt{2}$ (dam).[[br]]"
                    "Chu vi thửa ruộng bé là $4\\cdot 3\\sqrt{2}=12\\sqrt{2}$ (dam).[[br]]"
                    "Vậy chu vi khu đất hình tam giác vuông bằng chu vi thửa ruộng bé (cùng bằng $12\\sqrt{2}\\text{ dam}$)."
                ),
                "hints": [],
            },
        ],
    }

    # ── Chặng 5: Tổng kết & BTVN (NB22..NB38 = 28 ý, TH8..TH14 = 7 ý, VD3..VD4 = 2 ý) ─
    stage5 = {
        "kind": "reflection",
        "number": 5,
        "title": "Tổng kết",
        "teacher_note": (
            "Khoảng 3 phút cho học sinh điền sơ đồ tư duy tổng kết 4 nội dung trọng tâm của Bài 7 và Bài 8. "
            "Giao BTVN in phiếu riêng (khoảng 90 phút); buổi sau chữa nhanh các bài rút gọn tách bình phương và hai bài hình thực tế."
        ),
        "solution": (
            "Đáp án sơ đồ tư duy: hai · $\\sqrt{a}$ · $A\\ge 0$ · $A>0$ · $|A|$ · $-A$ · "
            "$\\sqrt{A}\\cdot\\sqrt{B}$ · $\\dfrac{\\sqrt{A}}{\\sqrt{B}}$"
        ),
        "blocks": [
            {
                "type": "mindmap",
                "caption": "Điền các ô trống để tự tóm tắt buổi học",
                "root": "Căn bậc hai và khai căn",
                "branches": [
                    {
                        "label": "Căn bậc hai",
                        "children": [
                            {"label": "Số dương $a$ có [[blank:1.8cm]] căn bậc hai"},
                            {"label": "Căn bậc hai số học kí hiệu [[blank:1.8cm]]"},
                        ],
                    },
                    {
                        "label": "Điều kiện xác định",
                        "children": [
                            {"label": "$\\sqrt{A}$ xác định khi [[blank:1.8cm]]"},
                            {"label": "$\\dfrac{1}{\\sqrt{A}}$ xác định khi [[blank:1.8cm]]"},
                        ],
                    },
                    {
                        "label": "Hằng đẳng thức",
                        "children": [
                            {"label": "$\\sqrt{A^2}=$ [[blank:1.8cm]]"},
                            {"label": "Khi $A<0$ thì $|A|=$ [[blank:1.8cm]]"},
                        ],
                    },
                    {
                        "label": "Khai căn tích, thương",
                        "children": [
                            {"label": "$\\sqrt{A\\cdot B}=$ [[blank:2.4cm]]"},
                            {"label": "$\\sqrt{\\dfrac{A}{B}}=$ [[blank:2.4cm]]"},
                        ],
                    },
                ],
            },
            {
                "type": "para",
                "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp.",
            },
            # ── BTVN NB (NB36 trắc nghiệm lên đầu, sau đó NB22..NB38) ────────
            {
                "type": "problem",
                "label": "Bài 45.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB36",
                "statement": (
                    "[NB] Biết rằng $2{,}6^2=6{,}76$, giá trị của biểu thức $\\sqrt{0{,}0676}$ bằng "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài tập cuối chương 3, Câu 5]]"
                ),
                "options": [
                    "$0{,}0026$",
                    "$0{,}026$",
                    "$0{,}26$",
                    "$2{,}6$",
                ],
                "solution": (
                    "Ta có $\\sqrt{0{,}0676}=\\sqrt{\\dfrac{6{,}76}{100}}=\\dfrac{\\sqrt{6{,}76}}{\\sqrt{100}}=\\dfrac{2{,}6}{10}=0{,}26$.[[br]]"
                    "Vậy chọn C."
                ),
                "hints": [],
                "answer": "C",
            },
            {
                "type": "problem",
                "label": "Bài 31.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB22",
                "statement": (
                    "Tìm căn bậc hai của:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright a) [NB] $289$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright b) [NB] $0{,}81$;}[[br]]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}c) [NB] $1{,}69$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}d) [NB] $\\dfrac{49}{121}$.} "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1, Bài 2]]"
                ),
                "solution": (
                    "a) Vì $17^2=289$ và $(-17)^2=289$ nên căn bậc hai của $289$ là $17$ và $-17$.[[br]]"
                    "b) Vì $0{,}9^2=0{,}81$ và $(-0{,}9)^2=0{,}81$ nên căn bậc hai của $0{,}81$ là $0{,}9$ và $-0{,}9$.[[br]]"
                    "c) Vì $1{,}3^2=1{,}69$ và $(-1{,}3)^2=1{,}69$ nên căn bậc hai của $1{,}69$ là $1{,}3$ và $-1{,}3$.[[br]]"
                    "d) Vì $\\left(\\dfrac{7}{11}\\right)^2=\\dfrac{49}{121}$ và $\\left(-\\dfrac{7}{11}\\right)^2=\\dfrac{49}{121}$ "
                    "nên căn bậc hai của $\\dfrac{49}{121}$ là $\\dfrac{7}{11}$ và $-\\dfrac{7}{11}$."
                ),
                "hints": [],
                "answer": "a) $\\pm 17$ · b) $\\pm 0{,}9$ · c) $\\pm 1{,}3$ · d) $\\pm\\dfrac{7}{11}$",
            },
            {
                "type": "problem",
                "label": "Bài 32.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB23",
                "statement": (
                    "Tính:\\\\*[3pt]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright a) [NB] $\\sqrt{100}$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright b) [NB] $\\sqrt{225}$;}[[br]]"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}c) [NB] $\\sqrt{2{,}25}$;}\\hfill"
                    "\\parbox[t]{0.48\\linewidth}{\\raggedright \\rule{0pt}{14pt}d) [NB] $\\sqrt{\\dfrac{16}{225}}$.} "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 1, Bài tập 2]]"
                ),
                "solution": (
                    "a) Vì $10>0$ và $10^2=100$ nên $\\sqrt{100}=10$.[[br]]"
                    "b) Vì $15>0$ và $15^2=225$ nên $\\sqrt{225}=15$.[[br]]"
                    "c) Vì $1{,}5>0$ và $1{,}5^2=2{,}25$ nên $\\sqrt{2{,}25}=1{,}5$.[[br]]"
                    "d) Vì $\\dfrac{4}{15}>0$ và $\\left(\\dfrac{4}{15}\\right)^2=\\dfrac{16}{225}$ nên $\\sqrt{\\dfrac{16}{225}}=\\dfrac{4}{15}$."
                ),
                "hints": [],
                "answer": "a) $10$ · b) $15$ · c) $1{,}5$ · d) $\\dfrac{4}{15}$",
            },
            {
                "type": "problem",
                "label": "Bài 33.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB24",
                "statement": "[NB] So sánh $\\sqrt{41}$ và $6$. [[nguon:Tài liệu MathTech — Căn bậc hai và căn thức bậc hai, Dạng 2, Bài 1 ý 5]]",
                "solution": (
                    "Ta có $6=\\sqrt{36}$.[[br]]"
                    "\\hspace*{1.4em}Vì $41>36$ nên $\\sqrt{41}>\\sqrt{36}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\sqrt{41}>6$."
                ),
                "hints": [],
                "answer": "$\\sqrt{41}>6$",
            },
            {
                "type": "problem",
                "label": "Bài 44.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB35",
                "statement": "[NB] So sánh $\\dfrac{\\sqrt{52}}{\\sqrt{2}}$ và $5$. [[nguon:SGK Cánh Diều 9 tập 1, §2, Bài 6b]]",
                "solution": (
                    "Ta có $\\dfrac{\\sqrt{52}}{\\sqrt{2}}=\\sqrt{\\dfrac{52}{2}}=\\sqrt{26}$ và $5=\\sqrt{25}$.[[br]]"
                    "\\hspace*{1.4em}Vì $26>25$ nên $\\sqrt{26}>\\sqrt{25}$.[[br]]"
                    "\\hspace*{1.4em}Vậy $\\dfrac{\\sqrt{52}}{\\sqrt{2}}>5$."
                ),
                "hints": [],
                "answer": "$\\dfrac{\\sqrt{52}}{\\sqrt{2}}>5$",
            },
            {
                "type": "problem",
                "label": "Bài 34.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB25",
                "statement": (
                    "Cho căn thức bậc hai $\\sqrt{x-1}$. Biểu thức đó có xác định hay không tại mỗi giá trị sau?[[br]]"
                    "a) [NB] $x=0$;\\qquad b) [NB] $x=1$;\\qquad c) [NB] $x=2$. "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §3, Hoạt động 2]]"
                ),
                "solution": (
                    "a) Tại $x=0$, biểu thức lấy căn là $0-1=-1<0$ nên $\\sqrt{x-1}$ không xác định.[[br]]"
                    "b) Tại $x=1$, biểu thức lấy căn là $1-1=0\\ge 0$ nên $\\sqrt{x-1}$ xác định.[[br]]"
                    "c) Tại $x=2$, biểu thức lấy căn là $2-1=1\\ge 0$ nên $\\sqrt{x-1}$ xác định."
                ),
                "hints": [],
                "answer": "a) Không · b) Có · c) Có",
            },
            {
                "type": "problem",
                "label": "Bài 35.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB26",
                "statement": "[NB] Tìm điều kiện xác định cho căn thức bậc hai $\\sqrt{-7x+1}$. [[nguon:Tài liệu MathTech — Căn bậc hai và căn thức bậc hai, Dạng 3, Bài 1 ý 3]]",
                "solution": (
                    "Căn thức $\\sqrt{-7x+1}$ xác định khi $-7x+1\\ge 0$.[[br]]"
                    "\\hspace*{1.4em}Chuyển vế, ta được $-7x\\ge -1$, chia hai vế cho $-7$ (đổi chiều) được $x\\le\\dfrac{1}{7}$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x\\le\\dfrac{1}{7}$."
                ),
                "hints": [],
                "answer": "$x\\le\\dfrac{1}{7}$",
            },
            {
                "type": "problem",
                "label": "Bài 36.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB27",
                "statement": "[NB] Tìm điều kiện xác định cho căn thức bậc hai $\\sqrt{5-2x}$. [[nguon:Tài liệu MathTech — Căn bậc hai và căn thức bậc hai, Dạng 3, Bài 3a]]",
                "solution": (
                    "Căn thức $\\sqrt{5-2x}$ xác định khi $5-2x\\ge 0$.[[br]]"
                    "\\hspace*{1.4em}Chuyển vế, ta được $-2x\\ge -5$, chia hai vế cho $-2$ (đổi chiều) được $x\\le\\dfrac{5}{2}$.[[br]]"
                    "\\hspace*{1.4em}Vậy điều kiện xác định là $x\\le\\dfrac{5}{2}$."
                ),
                "hints": [],
                "answer": "$x\\le\\dfrac{5}{2}$",
            },
            {
                "type": "problem",
                "label": "Bài 37.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB28",
                "statement": "[NB] Tính: $\\sqrt{\\left(-\\dfrac{7}{9}\\right)^2}$. [[nguon:SGK Cánh Diều 9 tập 1, §2, Luyện tập 1b]]",
                "solution": (
                    "Ta có $\\sqrt{\\left(-\\dfrac{7}{9}\\right)^2}=\\left|-\\dfrac{7}{9}\\right|=\\dfrac{7}{9}$.[[br]]"
                    "\\hspace*{1.4em}Vậy kết quả bằng $\\dfrac{7}{9}$."
                ),
                "hints": [],
                "answer": "$\\dfrac{7}{9}$",
            },
            {
                "type": "problem",
                "label": "Bài 38.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB29",
                "statement": "[NB] Tính: $\\sqrt{25^2}$. [[nguon:SGK Cánh Diều 9 tập 1, §2, Bài 1a]]",
                "solution": (
                    "Ta có $\\sqrt{25^2}=|25|=25$.[[br]]"
                    "\\hspace*{1.4em}Vậy kết quả bằng $25$."
                ),
                "hints": [],
                "answer": "$25$",
            },
            {
                "type": "problem",
                "label": "Bài 39.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB30",
                "statement": "[NB] Tính: $\\sqrt{(-9)^2}$. [[nguon:SGK Cánh Diều 9 tập 1, §4, Hoạt động 1b]]",
                "solution": (
                    "Ta có $\\sqrt{(-9)^2}=|-9|=9$.[[br]]"
                    "\\hspace*{1.4em}Vậy kết quả bằng $9$."
                ),
                "hints": [],
                "answer": "$9$",
            },
            {
                "type": "problem",
                "label": "Bài 40.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB31",
                "statement": "[NB] Tính: $\\sqrt{(-10)^2}$. [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Bài tập 1a]]",
                "solution": (
                    "Ta có $\\sqrt{(-10)^2}=|-10|=10$.[[br]]"
                    "\\hspace*{1.4em}Vậy kết quả bằng $10$."
                ),
                "hints": [],
                "answer": "$10$",
            },
            {
                "type": "problem",
                "label": "Bài 41.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB32",
                "statement": "[NB] Tính: $\\sqrt{(-4{,}9)^2}$. [[nguon:Tài liệu MathTech — Căn bậc hai và căn thức bậc hai, Dạng 1, Bài 3c]]",
                "solution": (
                    "Ta có $\\sqrt{(-4{,}9)^2}=|-4{,}9|=4{,}9$.[[br]]"
                    "\\hspace*{1.4em}Vậy kết quả bằng $4{,}9$."
                ),
                "hints": [],
                "answer": "$4{,}9$",
            },
            {
                "type": "problem",
                "label": "Bài 42.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB33",
                "statement": (
                    "[NB] Tính: $\\sqrt{8}\\cdot\\sqrt{50}-\\sqrt{432}:\\sqrt{12}$. "
                    "[[nguon:Đề cuối kì I THCS Giang Biên 2025--2026 (Đề 02), Bài 1.1a]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{8}\\cdot\\sqrt{50}-\\sqrt{432}:\\sqrt{12}=\\sqrt{400}-\\sqrt{36}=20-6=14$.[[br]]"
                    "\\hspace*{1.4em}Vậy kết quả bằng $14$."
                ),
                "hints": [],
                "answer": "$14$",
            },
            {
                "type": "problem",
                "label": "Bài 43.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB34",
                "statement": (
                    "Tính:[[br]]"
                    "a) [NB] $\\sqrt{16\\cdot 0{,}25}$;\\qquad b) [NB] $\\sqrt{2^4\\cdot(-7)^2}$;[[br]]"
                    "c) [NB] $\\sqrt{0{,}9}\\cdot\\sqrt{1000}$;\\qquad d) [NB] $\\sqrt{2}\\cdot\\sqrt{5}\\cdot\\sqrt{40}$. "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Bài tập 3]]"
                ),
                "solution": (
                    "a) $\\sqrt{16\\cdot 0{,}25}=\\sqrt{4}=2$.[[br]]"
                    "b) $\\sqrt{2^4\\cdot(-7)^2}=\\sqrt{2^4}\\cdot\\sqrt{(-7)^2}=4\\cdot 7=28$.[[br]]"
                    "c) $\\sqrt{0{,}9}\\cdot\\sqrt{1000}=\\sqrt{0{,}9\\cdot 1000}=\\sqrt{900}=30$.[[br]]"
                    "d) $\\sqrt{2}\\cdot\\sqrt{5}\\cdot\\sqrt{40}=\\sqrt{2\\cdot 5\\cdot 40}=\\sqrt{400}=20$."
                ),
                "hints": [],
                "answer": "a) $2$ · b) $28$ · c) $30$ · d) $20$",
            },
            {
                "type": "problem",
                "label": "Bài 46.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB37",
                "statement": (
                    "[NB] Cho hình hộp chữ nhật có chiều dài $\\sqrt{12}\\text{ cm}$, chiều rộng $\\sqrt{8}\\text{ cm}$, "
                    "chiều cao $\\sqrt{6}\\text{ cm}$. Tính thể tích của hình hộp chữ nhật đó. "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài tập cuối chương 3, Bài 17a]]"
                ),
                "solution": (
                    "Thể tích của hình hộp chữ nhật là:[[br]]"
                    "\\hspace*{1.4em}$V=\\sqrt{12}\\cdot\\sqrt{8}\\cdot\\sqrt{6}=\\sqrt{12\\cdot 8\\cdot 6}=\\sqrt{576}=24$ ($\\text{cm}^3$).[[br]]"
                    "\\hspace*{1.4em}Vậy thể tích của hình hộp chữ nhật là $24\\text{ cm}^3$."
                ),
                "hints": [],
                "answer": "$24\\text{ cm}^3$",
            },
            {
                "type": "problem",
                "label": "Bài 47.",
                "level": 1,
                "tier": "btvn",
                "dang_id": "NB38",
                "statement": (
                    "[NB] Một bàn cờ vua có dạng hình vuông gồm $64$ ô vuông nhỏ. "
                    "Hỏi mỗi cạnh của bàn cờ gồm bao nhiêu cạnh ô vuông nhỏ? "
                    "[[nguon:SGK Cánh Diều 9 tập 1, §1, Mở đầu]]"
                ),
                "solution": (
                    "Số cạnh ô vuông nhỏ trên mỗi cạnh của bàn cờ là $\\sqrt{64}=8$.[[br]]"
                    "\\hspace*{1.4em}Vậy mỗi cạnh của bàn cờ gồm $8$ cạnh ô vuông nhỏ."
                ),
                "hints": [],
                "answer": "$8$ cạnh ô vuông nhỏ",
            },
            # ── BTVN TH (TH8..TH14) ─────────────────────────────────────────
            {
                "type": "problem",
                "label": "Bài 48.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH8",
                "statement": (
                    "[TH] Tính: $\\sqrt{(\\sqrt{3}+2)^2}+\\sqrt{(\\sqrt{3}-4)^2}$. "
                    "[[nguon:Đề KSCL giữa học kì I Hệ thống giáo dục Newton -- Pascal 2026--2027, Bài Ic]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{(\\sqrt{3}+2)^2}+\\sqrt{(\\sqrt{3}-4)^2}=|\\sqrt{3}+2|+|\\sqrt{3}-4|$.[[br]]"
                    "Vì $\\sqrt{3}+2>0$ và $\\sqrt{3}<\\sqrt{16}=4$ nên biểu thức bằng $(\\sqrt{3}+2)+(4-\\sqrt{3})=6$.[[br]]"
                    "Vậy giá trị của biểu thức bằng $6$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 49.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH9",
                "statement": (
                    "[TH] Tính: $\\sqrt{9-4\\sqrt{5}}-\\sqrt{9+4\\sqrt{5}}$. "
                    "[[nguon:Đề học kì I Trường Ban Mai School (Hà Nội) 2024--2025, Mã đề 001, Bài 5b ý a]]"
                ),
                "solution": (
                    "Ta có $9-4\\sqrt{5}=5-4\\sqrt{5}+4=(\\sqrt{5}-2)^2$ và $9+4\\sqrt{5}=(\\sqrt{5}+2)^2$.[[br]]"
                    "Khi đó $\\sqrt{9-4\\sqrt{5}}-\\sqrt{9+4\\sqrt{5}}=|\\sqrt{5}-2|-|\\sqrt{5}+2|$.[[br]]"
                    "Vì $\\sqrt{5}>2$ nên biểu thức bằng $(\\sqrt{5}-2)-(\\sqrt{5}+2)=-4$.[[br]]"
                    "Vậy giá trị của biểu thức bằng $-4$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 50.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH10",
                "statement": (
                    "[TH] Tính: $\\sqrt{(\\sqrt{3}-1)^2}-\\sqrt{(4-\\sqrt{3})^2}$. "
                    "[[nguon:Đề giữa kì I THCS và THPT M.V. Lô-mô-nô-xốp 2026--2027 (Đề số 03), Phần II Bài III.2]]"
                ),
                "solution": (
                    "Ta có $\\sqrt{(\\sqrt{3}-1)^2}-\\sqrt{(4-\\sqrt{3})^2}=|\\sqrt{3}-1|-|4-\\sqrt{3}|$.[[br]]"
                    "Vì $\\sqrt{3}>1$ và $4>\\sqrt{3}$ nên biểu thức bằng $(\\sqrt{3}-1)-(4-\\sqrt{3})=2\\sqrt{3}-5$.[[br]]"
                    "Vậy giá trị của biểu thức bằng $2\\sqrt{3}-5$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 51.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH11",
                "statement": "[TH] Tính: $\\sqrt{\\dfrac{13^2-12^2}{81}}$. [[nguon:SGK Cánh Diều 9 tập 1, §2, Bài 3b]]",
                "solution": (
                    "Áp dụng hằng đẳng thức hiệu hai bình phương ở tử số: $(13-12)(13+12)=1\\cdot 25=25$.[[br]]"
                    "Khi đó biểu thức bằng $\\dfrac{\\sqrt{25}}{\\sqrt{81}}=\\dfrac{5}{9}$.[[br]]"
                    "Vậy giá trị của biểu thức bằng $\\dfrac{5}{9}$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 52.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH12",
                "statement": "[TH] Rút gọn biểu thức: $\\sqrt{5a}\\cdot\\sqrt{45a}-3a$ với $a\\ge 0$. [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Bài tập 4c]]",
                "solution": (
                    "Với $a\\ge 0$, ta có $\\sqrt{5a}\\cdot\\sqrt{45a}-3a=\\sqrt{225a^2}-3a=15|a|-3a$.[[br]]"
                    "Vì $a\\ge 0$ nên $|a|=a$, ta được $15a-3a=12a$.[[br]]"
                    "Vậy kết quả rút gọn là $12a$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 53.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH13",
                "statement": "[TH] Rút gọn biểu thức: $\\dfrac{\\sqrt{24a^3}}{\\sqrt{6a}}$ với $a>0$. [[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Bài tập 6b]]",
                "solution": (
                    "Với $a>0$, ta có $\\dfrac{\\sqrt{24a^3}}{\\sqrt{6a}}=\\sqrt{\\dfrac{24a^3}{6a}}=\\sqrt{4a^2}=2|a|=2a$.[[br]]"
                    "Vậy kết quả rút gọn là $2a$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 54.",
                "level": 2,
                "tier": "btvn",
                "dang_id": "TH14",
                "statement": (
                    "[TH] Quãng đường đi của một vật rơi tự do không vận tốc ban đầu được cho bởi công thức $s=\\dfrac{1}{2}gt^2$, "
                    "trong đó $g\\approx 9{,}8\\text{ m/s}^2$, $t$ (giây) là thời gian rơi tự do, $s$ (m) là quãng đường rơi tự do. "
                    "Một vận động viên nhảy dù nhảy khỏi máy bay ở độ cao $3\\,160\\text{ m}$. "
                    "Hỏi sau thời gian bao nhiêu giây thì vận động viên cần mở dù khi còn cách mặt đất $1\\,200\\text{ m}$? "
                    "[[nguon:Chủ đề 3. Căn thức, B. Bài tập tự luận, Bài 7]]"
                ),
                "solution": (
                    "Quãng đường vận động viên rơi tự do trước khi mở dù là $s=3\\,160-1\\,200=1\\,960$ (m).[[br]]"
                    "Thay $s=1\\,960$ và $g=9{,}8$ vào công thức $s=\\dfrac{1}{2}gt^2$, ta được $\\dfrac{1}{2}\\cdot 9{,}8\\cdot t^2=1\\,960$.[[br]]"
                    "Rút gọn, ta được $4{,}9t^2=1\\,960$, chia hai vế cho $4{,}9$ được $t^2=400$.[[br]]"
                    "Vì $t>0$ nên $t=\\sqrt{400}=20$ (giây).[[br]]"
                    "Vậy sau $20$ giây vận động viên cần mở dù."
                ),
                "hints": [],
            },
            # ── BTVN VD (VD3..VD4) ──────────────────────────────────────────
            {
                "type": "problem",
                "label": "Bài 55.",
                "level": 3,
                "tier": "btvn",
                "dang_id": "VD3",
                "figure": {
                    "tikz": TIKZ_BAI55_TAM_THEP,
                    "caption": "Tấm thép hình vuông cắt ra hai mảnh hình vuông",
                    "pos": "right",
                },
                "statement": (
                    "[VD] Từ một tấm thép hình vuông, người thợ cắt ra hai mảnh hình vuông có diện tích lần lượt là "
                    "$24\\text{ cm}^2$ và $40\\text{ cm}^2$ như hình bên. Tính diện tích phần còn lại của tấm thép. "
                    "[[nguon:SGK Chân trời sáng tạo 9 tập 1, Bài 3, Bài tập 8]]"
                ),
                "solution": (
                    "Độ dài cạnh mảnh hình vuông nhỏ là $\\sqrt{24}$ (cm); độ dài cạnh mảnh hình vuông lớn là $\\sqrt{40}$ (cm).[[br]]"
                    "Phần còn lại của tấm thép gồm hai hình chữ nhật bằng nhau, mỗi hình có chiều rộng $\\sqrt{24}\\text{ cm}$ "
                    "và chiều dài $\\sqrt{40}\\text{ cm}$.[[br]]"
                    "Diện tích phần còn lại của tấm thép là $S=2\\cdot\\sqrt{24}\\cdot\\sqrt{40}=2\\sqrt{24\\cdot 40}=2\\sqrt{960}=16\\sqrt{15}$ ($\\text{cm}^2$).[[br]]"
                    "Vậy diện tích phần còn lại của tấm thép là $16\\sqrt{15}\\text{ cm}^2$."
                ),
                "hints": [],
            },
            {
                "type": "problem",
                "label": "Bài 56.",
                "level": 3,
                "tier": "btvn",
                "dang_id": "VD4",
                "figure": {
                    "tikz": TIKZ_BAI56_MANH_VUON,
                    "caption": "Mảnh vườn tam giác vuông $ABC$ tiếp giáp hai thửa ruộng",
                    "pos": "right",
                },
                "statement": (
                    "[VD] Một mảnh vườn hình tam giác vuông $ABC$ (vuông tại $A$) tiếp giáp với hai thửa ruộng hình vuông "
                    "$ABDE$ có diện tích $72\\text{ m}^2$ và $ACFG$ có diện tích $128\\text{ m}^2$ như hình bên. "
                    "So sánh chu vi của mảnh vườn với chu vi của thửa ruộng nhỏ hơn. "
                    "[[nguon:Chủ đề 3. Căn thức, B. Bài tập tự luận, Bài 8]]"
                ),
                "solution": (
                    "Độ dài cạnh $AB=\\sqrt{72}=\\sqrt{36\\cdot 2}=6\\sqrt{2}$ (m); độ dài cạnh $AC=\\sqrt{128}=\\sqrt{64\\cdot 2}=8\\sqrt{2}$ (m).[[br]]"
                    "Xét $\\triangle ABC$ vuông tại $A$, theo định lí Pythagore ta có $BC^2=AB^2+AC^2=72+128=200$.[[br]]"
                    "Độ dài cạnh $BC=\\sqrt{200}=\\sqrt{100\\cdot 2}=10\\sqrt{2}$ (m).[[br]]"
                    "Chu vi của mảnh vườn là $6\\sqrt{2}+8\\sqrt{2}+10\\sqrt{2}=24\\sqrt{2}$ (m).[[br]]"
                    "Chu vi của thửa ruộng nhỏ hơn $ABDE$ là $4\\cdot 6\\sqrt{2}=24\\sqrt{2}$ (m).[[br]]"
                    "Vậy chu vi của mảnh vườn bằng chu vi của thửa ruộng nhỏ hơn (cùng bằng $24\\sqrt{2}\\text{ m}$)."
                ),
                "hints": [],
            },
        ],
    }

    return {
        "slug": "phieu-1-can-bac-hai-va-khai-phuong",
        "title": "Bài 7 + Bài 8. Căn bậc hai, căn thức bậc hai và khai căn bậc hai với phép nhân, phép chia",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG III · PHIẾU 1",
        "grade_label": "Lớp 9 • Ôn vào 10",
        "class_tier": "C",
        "chuong": "chuong-03-can-bac-hai-can-bac-ba",
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "don_trang": True,
        "stages": [stage1, stage2, stage3, stage4, stage5],
    }


def main() -> None:
    seed = build_raw_seed()

    nhom_gop = [
        # Trên lớp — NB
        {
            "labels": ["Bài 6.", "Bài 7."],
            "lenh": "So sánh:",
            "strip_re": r"^So\s+sánh\s*",
        },
        {
            "labels": ["Bài 8.", "Bài 10.", "Bài 11."],
            "lenh": "Tìm điều kiện xác định cho mỗi căn thức bậc hai sau:",
            "strip_re": r"^Tìm\s+điều\s+kiện\s+xác\s+định\s+cho\s+(?:mỗi\s+)?căn\s+thức\s+bậc\s+hai(?:\s+sau)?\s*:?\s*",
        },
        {
            "labels": ["Bài 13.", "Bài 16."],
            "lenh": "Tính:",
            "strip_re": r"^Tính\s*:\s*",
        },
        {
            "labels": ["Bài 17.", "Bài 18."],
            "lenh": "Tính giá trị của các biểu thức sau:",
            "strip_re": r"^Tính\s+giá\s+trị\s+biểu\s+thức\s*:\s*",
        },
        # Trên lớp — TH
        {
            "labels": ["Bài 22.", "Bài 23.", "Bài 24."],
            "lenh": "Rút gọn các biểu thức sau:",
            "strip_re": r"^Rút\s+gọn\s+biểu\s+thức\s*:\s*",
        },
        # BTVN — NB
        {
            "labels": ["Bài 33.", "Bài 44."],
            "lenh": "So sánh:",
            "strip_re": r"^So\s+sánh\s*",
        },
        {
            "labels": ["Bài 35.", "Bài 36."],
            "lenh": "Tìm điều kiện xác định cho mỗi căn thức bậc hai sau:",
            "strip_re": r"^Tìm\s+điều\s+kiện\s+xác\s+định\s+cho\s+căn\s+thức\s+bậc\s+hai\s*",
        },
        {
            "labels": ["Bài 37.", "Bài 38.", "Bài 39.", "Bài 40.", "Bài 41."],
            "lenh": "Tính:",
            "strip_re": r"^Tính\s*:\s*",
        },
        {
            "labels": ["Bài 42.", "Bài 43."],
            "lenh": "Tính:",
            "strip_re": r"^Tính\s*:\s*",
        },
        # BTVN — TH
        {
            "labels": ["Bài 48.", "Bài 49.", "Bài 50.", "Bài 51."],
            "lenh": "Tính giá trị của các biểu thức sau:",
            "strip_re": r"^Tính\s*:\s*",
        },
        {
            "labels": ["Bài 52.", "Bài 53."],
            "lenh": "Rút gọn các biểu thức sau:",
            "strip_re": r"^Rút\s+gọn\s+biểu\s+thức\s*:\s*",
        },
    ]

    seed = gop_bai_cung_lenh(seed, nhom_gop)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
