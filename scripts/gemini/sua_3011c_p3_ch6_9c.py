#!/usr/bin/env python3
"""Sửa Phiếu 6.3 lượt 4 ngày 30/11/2026 — chạy SAU sua_3011b + bước tách Bài 18.

Tách Bài 8 a) thành tính Delta / chứng minh; Bài 18 chuyển phép biến đổi bình phương xuống ý b);
đưa bài thay ngược GK2 Trưng Vương từ BTVN lên lớp (bù giờ); đổi hệ Bài 4 b) vì trùng đề
luyện 5 đang là Bài 26 của Phiếu 5. Chỉ tách, chuyển dòng đã có nên không gọi Gemini.

    .venv/bin/python scripts/gemini/sua_3011c_p3_ch6_9c.py [--ghi]
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
DIR = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai"
SEED, TM = DIR / "phieu-3-viete-bieu-thuc-khong-doi-xung.json", DIR / "thuyet-minh.json"
BR, H = "[[br]]", r"\hspace*{1.4em}"

x, y, m, a = sp.symbols("x y m a")
assert sp.solve([x+y-4, 3*x+2*y-7]) == {x: -1, y: 5}
u, v = sp.solve(2*x**2-a*x-6, x)
for r, s in ((u, v), (v, u)):
    assert sp.simplify((-3*r+r*s**2-sp.Rational(9, 2)).subs(a, -3)) == 0


def thay(o, khoa, cu, moi):
    assert o[khoa].count(cu) == 1, (cu, o[khoa])
    o[khoa] = o[khoa].replace(cu, moi)


seed = json.loads(SEED.read_text())
B = {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}
b4, b8, b18, tv = B["Bài 4."], B["Bài 8."], B["Bài 18."], B["Bài 31."]
assert "Trưng Vương" in tv["statement"] and tv["tier"] == "btvn"

# Bài 4 b): hệ mới
thay(b4, "statement", r" [[nguon:số liệu lấy từ đề luyện thi vào 10 số 5, Mathtech, 2025--2026]]", "")
thay(b4, "statement", r"x_1+x_2=2\\3x_1+2x_2=7", r"x_1+x_2=4\\3x_1+2x_2=7")
sol = b4["solution"].split(BR)
i = next(i for i, d in enumerate(sol) if d.startswith("b) "))
b4["solution"] = BR.join(sol[:i] + [
    r"b) Từ phương trình thứ nhất, ta có $x_1=4-x_2$.",
    H + r"Thế $x_1=4-x_2$ vào phương trình thứ hai, ta được $3(4-x_2)+2x_2=7$.",
    H + r"Thu gọn vế trái, ta được $12-x_2=7$, nên $x_2=5$.",
    H + r"Thay $x_2=5$ vào $x_1=4-x_2$, ta được $x_1=4-5=-1$.",
    H + r"Vậy hệ phương trình có nghiệm là $x_1=-1$ và $x_2=5$."])


def tach_delta(b, khai_trien, binh_phuong):
    """a) CM + b) yêu cầu  ->  a) tính Delta (dạng khai triển) + b) CM + c) yêu cầu."""
    de = b["statement"].split(BR)
    assert de[1].startswith("a) [NB] Chứng minh") and de[2].startswith("b) [TH]")
    b["statement"] = BR.join([de[0], r"a) [NB] Tính $\Delta$ theo $m$.", "b)" + de[1][2:], "c)" + de[2][2:]])
    thay(b, "solution", "=" + khai_trien + "=" + binh_phuong + "$.", "=" + khai_trien + "$.")
    sol = b["solution"].split(BR)
    assert sol[1].startswith(H + "Vì ") and sol[3].startswith("b) Theo câu a)")
    sol[1] = (r"b) Theo câu a), ta có $\Delta=" + khai_trien + "=" + binh_phuong + "$." + BR + sol[1])
    sol[3] = "c) Theo câu b)" + sol[3][len("b) Theo câu a)"):]
    b["solution"] = BR.join(sol)


tach_delta(b8, "4m^2-16m+16", "4(m-2)^2")
# Bài 18 đã tách 3 ý: chỉ chuyển dòng biến đổi bình phương xuống b)
thay(b18, "solution", "=4m^2-4m+4=(2m-1)^2+3$." + BR + "b)", "=4m^2-4m+4$." + BR + "b)")
thay(b18, "solution", r"b) Theo câu a), ta có $\Delta=(2m-1)^2+3$.",
     r"b) Theo câu a), ta có $\Delta=4m^2-4m+4=(2m-1)^2+3$.")

# GK2 Trưng Vương lên lớp, đứng sau Bài 16 (Mạch 3)
tv.update(tier="onclass", dang_id="NB3+TH5", statement=(
    r"Cho phương trình $2x^2-ax-6=0$. [[nguon:GK2 THCS Trưng Vương, 2025--2026]][[br]]"
    r"a) [NB] Chứng minh phương trình có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]"
    r"b) [TH] Biết $x_1$, $x_2$ thỏa mãn $-3x_1+x_1x_2^2=\dfrac92$. Tính giá trị biểu thức $K=\dfrac{1}{x_1}+\dfrac{1}{x_2}$."))
sol = tv["solution"].split(BR)
assert len(sol) == 6 and sol[1].startswith(H + "Theo định lí Viète")
tv["solution"] = BR.join([
    r"a) Phương trình có $a\cdot c=2\cdot(-6)=-12<0$ nên có hai nghiệm phân biệt $x_1$, $x_2$.",
    r"b) Vì $a\cdot c<0$ nên $x_1x_2<0$, tức là $x_1$, $x_2$ đều khác $0$.", *sol[1:]])
for s in seed["stages"]:
    s["blocks"] = [b for b in s["blocks"] if b is not tv]
lt2 = next(s for s in seed["stages"] if s["kind"] == "practice2")
lt2["blocks"].insert(lt2["blocks"].index(B["Bài 16."]) + 1, tv)

lt1 = next(s for s in seed["stages"] if s["kind"] == "practice1")
thay(lt1, "teacher_note", "Bài 6--8 chỉ còn ý điều kiện và yêu cầu chính, học sinh tự trình bày vào vở.",
     "Bài 6, 7 chỉ còn ý điều kiện và yêu cầu chính, Bài 8 tách riêng bước tính $\\Delta$; học sinh tự trình bày vào vở.")
thay(lt1["blocks"][0], "text", "Bài 20 —", "Bài 21 —")
lt2["teacher_note"] = ("Bài 9--15 hỏi nhanh cả lớp. Cách chính của Mạch 3 và Mạch 5 là thay ngược: tìm trong biểu thức hoặc hệ thức phần bằng $x_1+x_2$ hoặc $x_1x_2$. "
                       "Bài 16--18 chỉ còn ý điều kiện và yêu cầu chính, Bài 19 tách riêng bước tính $\\Delta$, Bài 20--21 để đề nguyên cho học sinh tự giải như đi thi.")
rf = seed["stages"][-1]
thay(rf, "teacher_note", "Bài 21--35", "Bài 22--35")
k = 0
for s in seed["stages"]:
    for b in s["blocks"]:
        if b.get("type") == "problem":
            k += 1
            b["label"] = f"Bài {k}."
assert k == 43 and tv["label"] == "Bài 17." and b18["label"] == "Bài 19."

tm = json.loads(TM.read_text())
R = {r["stt"]: r for r in tm["phieu"][2]["rows"]}
assert (R[2]["onclass"], R[3]["onclass"], R[14]["onclass"], R[14]["btvn"], R[9]["band"]) == (8, 9, 0, 3, "NB")
R[2]["onclass"] += 1                    # Bài 8: thêm ý tính Delta
R[3]["onclass"] += 1                    # ý a) bài Trưng Vương
R[14]["onclass"], R[14]["btvn"] = 1, 2
thay(R[14], "dang", "(đề thi, BTVN)", "(đề thi)")
R[9]["source_refs"] = []                # hệ Bài 4 tự đặt số, không còn mượn đề luyện 5

if "--ghi" in sys.argv:
    SEED.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
    TM.write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n")
    print("ĐÃ GHI")
for b in (b4, b8, tv, b18):
    print("---", b["label"]); print(b["statement"].replace(BR, "\n")); print(b["solution"].replace(BR, "\n"))
