#!/usr/bin/env python3
"""Sửa Phiếu 1 ch.VI 9C (27/11/2026) theo góp ý duyệt cũ (checklist AX5) + luật 25/11 Thầy chốt cho P3/P5.

- Bài 3 sai mức (trắc nghiệm phương án là SỐ ⇒ phải tự tính): phương án là biểu thức thay số vào công thức Δ.
- Bài 5 NB ba bước (xác định hệ số + tính Δ + kết luận) ⇒ cho sẵn Δ, chỉ hỏi số nghiệm (một bước).
- NB lộ bài sau: Bài 11 (cùng PT Bài 24), Bài 12 (thay m=5 vào PT đích Bài 26) ⇒ số liệu khác.
- BTVN trùng đề trên lớp: Bài 30c,d (= Bài 15b,d), Bài 33a (= PT Bài 42) ⇒ đổi phương trình.
- Lời giải Bài 2, 6 bỏ "suy ra", "do đó". Lí thuyết mục 6 bỏ chú "(suy ra từ công thức nghiệm)".
Đề do Claude chốt (bảng DE), Gemini viết lời giải; kiem() tính lại bằng SymPy.

    .venv/bin/python scripts/gemini/sua_2711_p1_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua2711-p1-ch6-9c
    .venv/bin/python scripts/gemini/sua_2711_p1_ch6_9c.py lap [--ghi]
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_dung_p1_ch6_9c import CHUNG, MODEL, SEED  # noqa: E402

VID = "sua2711-p1-ch6-9c"

DE = {
    "Bài 2.": ({}, "Giữ đề. Chọn C. Một dòng lí do: $a$, $c$ trái dấu nên $ac<0$, nên $-4ac>0$, nên $\\Delta=b^2-4ac>0$. KHÔNG dùng chữ \"suy ra\", \"do đó\" (viết \"nên\")."),
    "Bài 3.": (dict(
        statement=r"[NB] $\Delta$ của phương trình $x^2+7x+12=0$ được tính bằng biểu thức nào? [[nguon:tách từ SGK 6{.}41]]",
        options=[r"$7^2+4\cdot 1\cdot 12$", r"$12^2-4\cdot 1\cdot 7$", r"$7-4\cdot 1\cdot 12$", r"$7^2-4\cdot 1\cdot 12$"]),
        "Chọn D. Phương trình có $a=1$, $b=7$, $c=12$ nên $\\Delta=b^2-4ac=7^2-4\\cdot 1\\cdot 12$. KHÔNG tính ra số."),
    "Bài 5.": (dict(
        statement=r"Cho biết số nghiệm của mỗi phương trình sau:[[br]]a) [NB] Phương trình $11x^2+13x-1=0$ có $\Delta=213$[[br]]b) [NB] Phương trình $9x^2+42x+49=0$ có $\Delta=0$[[br]]c) [NB] Phương trình $x^2-2x+3=0$ có $\Delta=-8$"),
        "a) $\\Delta=213>0$ nên phương trình có hai nghiệm phân biệt. b) $\\Delta=0$ nên phương trình có nghiệm kép. c) $\\Delta=-8<0$ nên phương trình vô nghiệm. Mỗi ý một dòng, không tính lại $\\Delta$."),
    "Bài 6.": ({}, "Giữ đề. Chọn C. Một dòng: $x^2-2x=x(x-2)=0$ nên $x=0$ hoặc $x=2$. KHÔNG dùng chữ \"suy ra\"."),
    "Bài 11.": (dict(
        statement=r"[NB] Biết $x=2$ là một nghiệm của phương trình $x^2-7x+m=0$. Thay $x=2$ vào phương trình, ta được",
        options=[r"$2^2+7\cdot 2+m=0$", r"$2^2-7\cdot 2+m=0$", r"$2^2-7+m=0$", r"$2-7\cdot 2+m=0$"]),
        "Chọn B. Thay $x=2$ vào phương trình $x^2-7x+m=0$, ta được $2^2-7\\cdot 2+m=0$. KHÔNG giải tiếp tìm $m$."),
    "Bài 12.": (dict(
        statement=r"[NB] Thay $m=2$ vào phương trình $x^2-2(m+1)x+m^2-3=0$, ta được phương trình",
        options=[r"$x^2+6x+1=0$", r"$x^2-4x+1=0$", r"$x^2-6x+1=0$", r"$x^2-6x-1=0$"]),
        "Chọn C. Thay $m=2$, ta được $x^2-2(2+1)x+2^2-3=0$, tức là $x^2-6x+1=0$."),
    "Bài 30.": (dict(
        statement=r"Tính nhẩm nghiệm của các phương trình sau:[[br]]a) [NB] $x^2-6x+5=0$[[br]]b) [NB] $5x^2+14x+9=0$[[br]]c) [NB] $2x^2+7x+5=0$[[br]]d) [NB] $7x^2-9x+2=0$[[br]]e) [NB] $x^2-(1+\sqrt{2})x+\sqrt{2}=0$"),
        "Giữ đúng khuôn ba dòng mỗi ý (dòng hệ số, dòng $a+b+c$ hoặc $a-b+c$, dòng Vậy). a) $a+b+c=0$, $x_1=1$, $x_2=5$. b) $a-b+c=0$, $x_1=-1$, $x_2=-\\dfrac95$. c) $a=2$, $b=7$, $c=5$, $a-b+c=2-7+5=0$, $x_1=-1$, $x_2=-\\dfrac52$. d) $a=7$, $b=-9$, $c=2$, $a+b+c=7+(-9)+2=0$, $x_1=1$, $x_2=\\dfrac27$. e) $a+b+c=1-(1+\\sqrt2)+\\sqrt2=0$, $x_1=1$, $x_2=\\sqrt2$."),
    "Bài 33.": (dict(
        statement=r"Trả lời các câu hỏi sau:[[br]]a) [NB] Phương trình $-2x^2+mx+5=0$ có $a$ và $c$ cùng dấu hay trái dấu?[[br]]b) [NB] Một phương trình bậc hai ẩn $x$ có $\Delta=(m+3)^2$. Phương trình đó có nghiệm với mọi $m$ không? Vì sao?"),
        "a) $a=-2$, $c=5$ nên $a\\cdot c=-10<0$, dòng Vậy: $a$ và $c$ trái dấu. b) câu đầy đủ, KHÔNG mở đầu bằng \"Vì\" cụt: \"Ta có $\\Delta=(m+3)^2\\ge 0$ với mọi $m$.\" rồi dòng Vậy: có nghiệm với mọi $m$."),
}

# khối lí thuyết: (tiêu đề, chuỗi cũ, chuỗi mới)
KHOI = [("6. Biện luận nghiệm theo $m$", r" \textit{(suy ra từ công thức nghiệm)}", r" \textit{(SGK Toán 9 tập hai, tr.13)}")]


def kiem():
    x, m = sp.symbols("x m")
    D = lambda p: sp.expand(sp.discriminant(p, x))  # noqa: E731
    R = sp.Rational
    assert D(x**2+7*x+12) == 7**2-4*1*12
    assert D(11*x**2+13*x-1) == 213 and D(9*x**2+42*x+49) == 0 and D(x**2-2*x+3) == -8
    assert sp.expand((x**2-7*x+m).subs(x, 2)) == sp.expand(2**2-7*2+m)
    assert sp.expand((x**2-2*(m+1)*x+m**2-3).subs(m, 2)) == x**2-6*x+1
    assert set(sp.solve(2*x**2+7*x+5, x)) == {-1, R(-5, 2)} and set(sp.solve(7*x**2-9*x+2, x)) == {1, R(2, 7)}
    assert set(sp.solve(x**2-6*x+5, x)) == {1, 5} and set(sp.solve(5*x**2+14*x+9, x)) == {-1, R(-9, 5)}
    assert set(sp.solve(x**2-(1+sp.sqrt(2))*x+sp.sqrt(2), x)) == {1, sp.sqrt(2)}
    assert sp.solve(x**2-2*x, x) == [0, 2]


def bai(seed):
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def lap_de(b, nhan):
    for tr, v in DE[nhan][0].items():
        b[tr] = v


def viec():
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    dong = []
    for n in DE:
        lap_de(B[n], n)
        them = f"\n    options: {json.dumps(B[n]['options'], ensure_ascii=False)}" if B[n].get("options") else ""
        dong.append(f"- {n}\n    ĐỀ: {B[n]['statement']}{them}\n    LỜI GIẢI CŨ: {B[n]['solution']}\n    GHI CHÚ: {DE[n][1]}")
    prompt = CHUNG + r'''
## Việc: viết lại LỜI GIẢI (sổ tay giáo viên) cho các bài dưới đây. Đề giáo viên đã chốt — chép NGUYÊN vào "statement" (giữ cả [[nguon:…]], [[br]], thẻ [NB]).
- Câu [NB]: chỉ một bước, trả lời đúng cái được hỏi, không làm thêm. Trắc nghiệm mở đầu "Chọn X." rồi một câu lí do (phương án theo thứ tự A, B, C, D như "options").
- Bài có ý a), b), c): mỗi ý bắt đầu "a) …", cách nhau [[br]]; dòng con mở đầu [[br]]\hspace*{1.4em} (đúng MỘT \hspace*{1.4em} mỗi dòng).
- KHÔNG dùng "suy ra", "do đó", "chứng tỏ" (viết "nên"). Không dấu ba chấm, không câu cụt, không nháp.
Đầu ra {"sua":[{"label","statement","solution"}…],"ghi_chu":"…"} — đủ mọi bài, đúng nhãn.

## Sơ đồ
''' + "\n".join(dong) + "\n"
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": SEED, "labels": list(DE)}}
    (REPO / f"storage/gemini/hang-doi/{VID}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print(VID, len(DE), "bài", len(prompt) // 1000, "k ký tự")


def lap(ghi):
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    kq = json.loads((REPO / f"storage/gemini/xong/{VID}.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    sol = {r["label"].rstrip(".") + ".": r["solution"] for r in data["sua"]}
    assert set(sol) == set(DE), set(DE) ^ set(sol)
    print("## ghi chú thợ:", data["ghi_chu"])
    for n in DE:
        lap_de(B[n], n)
        s = SUA.get(n, sol[n])
        s = re.sub(r"(\\hspace\*\{1\.4em\}){2,}", lambda _: r"\hspace*{1.4em}", s)
        assert "⇒" not in s and "]]]" not in s and ";" not in s.replace(r"\;", ""), n
        assert not re.search(r"[Dd]o đó|[Ss]uy ra|[Cc]hứng tỏ|nháp|…", s), n
        if B[n].get("options"):
            dap = {"Bài 2.": "C", "Bài 3.": "D", "Bài 6.": "C", "Bài 11.": "B", "Bài 12.": "C"}[n]
            assert s.startswith(f"Chọn {dap}."), (n, s[:20])
        B[n]["solution"] = s
        print(f"--- {n}\n   " + s.replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))
    for s in seed["stages"]:
        for b in s["blocks"]:
            for tieu_de, cu, moi in KHOI:
                if b.get("title") == tieu_de and moi not in b["text"]:
                    assert b["text"].count(cu) == 1, cu
                    b["text"] = b["text"].replace(cu, moi)
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED)


SUA = {  # Claude sửa tay lời giải sau khi soát (nhãn -> lời giải)
    "Bài 2.": r"Chọn C. Vì $a$ và $c$ trái dấu nên $ac<0$, tức là $-4ac>0$. Mà $b^2\ge 0$ nên $\Delta=b^2-4ac>0$.",
}

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
