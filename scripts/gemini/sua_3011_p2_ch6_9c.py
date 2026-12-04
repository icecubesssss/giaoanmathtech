#!/usr/bin/env python3
"""Sửa Phiếu 6.2 ch.VI 9C (30/11/2026) theo lượt duyệt 2 trên checklist (cột "NB kiến thức trong nội dung").

- "Các ý vận dụng chia thành a, b, c; sửa câu a: tìm m để PT có hai nghiệm phân biệt / có nghiệm, hoặc
  chứng minh PT luôn có nghiệm với mọi m" ⇒ ý a) là câu như đề thi, bỏ ý giàn giáo "Tính Δ theo m".
- "Đúng số câu / thời gian: Không đạt" + Thầy chốt 25/11 (bỏ 6 NB trùng) ⇒ 38 → 32 NB trên lớp, BTVN giữ 26.
Đề do Claude chốt (bảng DE), Gemini viết lời giải; kiem() tính lại bằng SymPy.

    .venv/bin/python scripts/gemini/sua_3011_p2_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua3011-p2-ch6-9c
    .venv/bin/python scripts/gemini/sua_3011_p2_ch6_9c.py lap [--ghi]
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_dung_p1_ch6_9c import CHUNG, MODEL  # noqa: E402

VID = "sua3011-p2-ch6-9c"
DIR = "inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
SEED = DIR + "phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json"
TM = DIR + "thuyet-minh.json"
BO = ["Bài 3.", "Bài 7."]  # NB trùng (Bài 8 cũng trùng Bài 6)
BO.append("Bài 8.")

CM = r"a) [NB] Chứng minh phương trình có hai nghiệm phân biệt $x_1$, $x_2$."

# nhãn CŨ -> (trường đổi, ghi chú cho thợ)
DE = {
    "Bài 14.": (dict(statement=r"[NB] Quy đồng mẫu rồi cộng: $\dfrac{1}{x_1-4}+\dfrac{1}{x_2-4}$ (với $x_1\ne 4$, $x_2\ne 4$)."),
                "Chỉ quy đồng và thu gọn tử, mẫu: tử $x_1+x_2-8$, mẫu $x_1x_2-4(x_1+x_2)+16$."),
    "Bài 16.": (dict(statement=r"Cho phương trình $3x^2-5x-1=0$.[[br]]" + CM + r"[[br]]b) [NB] Tính $x_1+x_2$ và $x_1x_2$."),
                "a) tính $\\Delta=37>0$ rồi kết luận. b) theo Viète."),
    "Bài 17.": (dict(statement=r"Cho phương trình $x^2-5x+m+2=0$ ($m$ là tham số).[[br]]a) [NB] Tìm $m$ để phương trình có nghiệm.[[br]]b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]c) [NB] Viết hệ thức $x_1^2+x_2^2=15$ theo $x_1+x_2$ và $x_1x_2$."),
                "a) $\\Delta=17-4m$; có nghiệm khi $\\Delta\\ge 0$, $m\\le 17/4$. b), c) giữ ý lời giải cũ."),
    "Bài 18.": (dict(statement=r"Cho phương trình $x^2-5x+2=0$. [[nguon:GK2 THCS Cổ Đông, 2024--2025]][[br]]" + CM + r"[[br]]b) [TH] Không giải phương trình, hãy tính giá trị biểu thức $A=x_1^2+x_2^2$."),
                "b) viết đủ: Viète, biến đổi, thay số, Vậy. $A=21$."),
    "Bài 20.": (dict(statement=r"Cho phương trình $2x^2-4x+1=0$. [[nguon:thi thử vào 10 lần 1, THCS Cầu Giấy, 2025--2026]][[br]]" + CM + r"[[br]]b) [TH] Chứng minh $x_1$, $x_2$ khác $0$ và tính tổng nghịch đảo hai nghiệm."),
                "a) $\\Delta=8>0$. b) Viète, $x_1x_2=1/2\\ne 0$, quy đồng, kết quả 4."),
    "Bài 21.": (dict(statement=r"Cho phương trình $2x^2-x-5=0$. [[nguon:HK2 Phòng GD\&ĐT Ba Đình, 2024--2025]][[br]]" + CM + r"[[br]]b) [TH] Không giải phương trình, hãy tính giá trị biểu thức $A=\dfrac{x_1}{x_2}+\dfrac{x_2}{x_1}$."),
                "$A=-21/10$."),
    "Bài 25.": (dict(statement=r"Cho phương trình $x^2+3x+m=0$ ($m$ là tham số). [[nguon:HK2 THCS Thái Thịnh, 2025--2026]][[br]]a) [NB] Tìm $m$ để phương trình có hai nghiệm $x_1$, $x_2$.[[br]]b) [TH] Tìm $m$ để hai nghiệm đó thỏa mãn $x_1^2+x_2^2=2025$."),
                "a) $\\Delta=9-4m\\ge 0$, $m\\le 9/4$. b) $m=-1008$, đối chiếu điều kiện câu a)."),
    "Bài 26.": (dict(dang_id="NB8+VD1", statement=r"Cho phương trình $x^2-(m+2)x+2m=0$ ($m$ là tham số). [[nguon:HK2 Hoài Đức, 2024--2025]][[br]]a) [NB] Chứng minh phương trình luôn có nghiệm với mọi $m$.[[br]]b) [VD] Tìm $m$ để phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=7+x_1x_2$."),
                "a) $\\Delta=(m-2)^2\\ge 0$. b) $m=-1$ hoặc $m=3$."),
    "Bài 34.": (dict(statement=r"Cho phương trình $x^2-3x-2=0$.[[br]]" + CM + r"[[br]]b) [NB] Tính $x_1+x_2$ và $x_1x_2$."),
                "a) $\\Delta=17>0$."),
    "Bài 36.": (dict(statement=r"Khai triển rồi viết các biểu thức sau theo $x_1+x_2$ và $x_1x_2$.[[br]]a) [NB] $(x_1+2)(x_2+2)$\qquad b) [NB] $(x_1-1)(x_2-1)$"),
                "Hai ý."),
    "Bài 39.": (dict(statement=r"Cho phương trình $x^2-4x+m+1=0$ ($m$ là tham số).[[br]]a) [NB] Tìm $m$ để phương trình có hai nghiệm phân biệt.[[br]]b) [NB] Viết $x_1+x_2$ và $x_1x_2$ theo $m$.[[br]]c) [NB] Viết hệ thức $x_1^2+x_2^2-x_1x_2=7$ theo $x_1+x_2$ và $x_1x_2$."),
                "a) $\\Delta=12-4m>0$, $m<3$. b), c) giữ ý lời giải cũ."),
    "Bài 48.": (dict(dang_id="NB8+VD1", statement=r"Cho phương trình $x^2-6x-2m+3=0$ ($m$ là tham số). [[nguon:GK2 THCS Mai Dịch, 2024--2025]][[br]]a) [NB] Tìm $m$ để phương trình có hai nghiệm phân biệt.[[br]]b) [VD] Tìm $m$ để hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=20$."),
                "a) $m>-3$. b) $m=-5/2$, đối chiếu điều kiện câu a)."),
    "Bài 49.": (dict(dang_id="NB8+VD1", statement=r"Cho phương trình $x^2-2mx+4m-4=0$ ($m$ là tham số). [[nguon:thi thử vào 10 lần 2, Phòng GD\&ĐT Thanh Oai, 2025--2026]][[br]]a) [NB] Chứng minh phương trình luôn có nghiệm với mọi $m$.[[br]]b) [VD] Tìm tất cả các giá trị của $m$ để hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2-8=0$."),
                "a) $\\Delta=4(m-2)^2\\ge 0$. b) $m=0$ hoặc $m=2$."),
}

# Ví dụ 7 (mẫu cho dạng đích): đề tách đúng hai ý như bài tập
VD7 = [
    (r"\textbf{Ví dụ 7.} Cho phương trình $x^2+(1-m)x-m=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=5$.",
     r"\textbf{Ví dụ 7.} Cho phương trình $x^2+(1-m)x-m=0$ ($m$ là tham số).[[br]]a) Tìm $m$ để phương trình có hai nghiệm phân biệt.[[br]]b) Tìm $m$ để hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2+x_2^2=5$."),
    (r"\hspace*{1.4em}Ta có $\Delta=(1-m)^2", r"\hspace*{1.4em}a) Ta có $\Delta=(1-m)^2"),
    (r"\hspace*{1.4em}Theo định lí Viète, ta có $x_1+x_2=m-1$", r"\hspace*{1.4em}b) Theo định lí Viète, ta có $x_1+x_2=m-1$"),
    (r"cả hai đều thỏa mãn $m\ne -1$.", r"cả hai đều thỏa mãn điều kiện $m\ne -1$ ở câu a)."),
]

# thuyết minh Phiếu 2: stt -> (onclass, btvn) mới
TM_SO = {2: (8, 5), 3: (0, 0), 4: (1, 1), 6: (12, 8), 8: (7, 6)}


def kiem():
    x, m = sp.symbols("x m")
    D = lambda p: sp.factor(sp.discriminant(p, x))  # noqa: E731
    assert D(3*x**2-5*x-1) == 37 and D(x**2-5*x+2) == 17 and D(2*x**2-4*x+1) == 8
    assert D(2*x**2-x-5) == 41 and D(x**2-3*x-2) == 17
    for p, d in [(x**2-5*x+m+2, 17-4*m), (x**2+3*x+m, 9-4*m), (x**2-4*x+m+1, 12-4*m),
                 (x**2-(m+2)*x+2*m, (m-2)**2), (x**2-6*x-2*m+3, 24+8*m),
                 (x**2-2*m*x+4*m-4, 4*(m-2)**2), (x**2+(1-m)*x-m, (m+1)**2)]:
        assert sp.expand(sp.discriminant(p, x) - d) == 0, p
    S2 = lambda s, p: s**2-2*p  # noqa: E731
    assert sp.solve(S2(-3, m)-2025, m) == [-1008]
    assert sorted(sp.solve(S2(m+2, 2*m)-7-2*m, m)) == [-1, 3]
    assert sp.solve(S2(6, 3-2*m)-20, m) == [sp.Rational(-5, 2)]
    assert sorted(sp.solve(S2(2*m, 4*m-4)-8, m)) == [0, 2]


def bai(seed):
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def lap_de(b, nhan):
    b.update(DE[nhan][0])


def viec():
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    dong = []
    for n, (_, ghi_chu) in DE.items():
        cu = B[n]["solution"]
        lap_de(B[n], n)
        dong.append(f"- {n}\n    ĐỀ: {B[n]['statement']}\n    LỜI GIẢI CŨ: {cu}\n    GHI CHÚ: {ghi_chu}")
    prompt = CHUNG + r'''
## Việc: viết lại LỜI GIẢI (sổ tay giáo viên) cho các bài dưới đây. Đề giáo viên đã chốt — chép NGUYÊN vào "statement" (giữ cả [[nguon:…]], [[br]], thẻ [NB]/[TH]/[VD]).
- Lời giải trình bày như bài thi. Mỗi ý bắt đầu "a) …", cách nhau [[br]]; dòng con mở đầu [[br]]\hspace*{1.4em} (đúng MỘT \hspace*{1.4em} mỗi dòng). Mỗi mắt xích biến đổi một dòng.
- Chỉ trả lời đúng cái từng ý hỏi, không làm thêm việc của ý sau. Ý sau được dùng kết quả ý trước ("Theo câu a), …").
- Trước khi dùng Viète ở ý b) phải nêu phương trình có nghiệm (dẫn câu a) hoặc điều kiện). Ý cuối của bài TH/VD kết bằng dòng "Vậy …".
- Phương trình bậc hai theo $m$ ở bài VD: giải gọn, đúng, rồi đối chiếu điều kiện.
- KHÔNG dùng "suy ra", "do đó", "chứng tỏ" (viết "nên"). Không dấu ba chấm, không câu cụt, không nháp, không dấu chấm phẩy.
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
    assert len(B) == 49, "seed đã sửa rồi"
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
        B[n]["solution"] = s
        print(f"--- {n}\n   " + s.replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))
    vd = 0
    for s in seed["stages"]:
        s["blocks"] = [b for b in s["blocks"] if not (b.get("type") == "problem" and b["label"] in BO)]
        for b in s["blocks"]:
            if b.get("text", "").startswith(r"\textbf{Ví dụ 7.}"):
                for cu, moi in VD7:
                    assert b["text"].count(cu) == 1, cu
                    b["text"] = b["text"].replace(cu, moi)
                vd += 1
    assert vd == 1
    # đánh số lại liên tục, sửa dòng "Đích của buổi học: Bài N"
    doi, i = {}, 0
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                i += 1
                doi[b["label"]] = f"Bài {i}."
                b["label"] = f"Bài {i}."
    assert i == 46 and doi["Bài 27."] == "Bài 24."
    notes = 0
    for s in seed["stages"]:
        t = s.get("teacher_note", "")
        for cu, moi in GHI_CHU_GV:
            if cu in t:
                t = t.replace(cu, moi)
                notes += 1
        if t:
            s["teacher_note"] = t
    assert notes == len(GHI_CHU_GV), notes
    raw = json.dumps(seed, ensure_ascii=False, indent=2) + "\n"
    assert raw.count(r"Bài 27 — ") == 1
    raw = raw.replace(r"Bài 27 — ", "Bài 24 — ")
    tm = json.loads((REPO / TM).read_text())
    for r in tm["phieu"][1]["rows"]:
        if r["stt"] in TM_SO:
            r["onclass"], r["btvn"] = TM_SO[r["stt"]]
    if ghi:
        (REPO / SEED).write_text(raw)
        (REPO / TM).write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED, TM)


GHI_CHU_GV = [  # số bài trong ghi chú giáo viên (số cũ -> số mới)
    ("Bài 9 chuẩn bị cho Bài 24", "Bài 6 chuẩn bị cho Bài 21"),
    ("Bài 26 và ý b) Bài 27 không gợi ý thêm. Bài 27 (đề đích)", "Ý b) Bài 23 và ý b) Bài 24 không gợi ý thêm. Bài 24 (đề đích)"),
    ("Bài 28–49", "Bài 25–46"),
    ("Bài 48, Bài 49", "Bài 45, Bài 46"),
]

SUA = {}  # Claude sửa tay lời giải sau khi soát (nhãn -> lời giải)

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
