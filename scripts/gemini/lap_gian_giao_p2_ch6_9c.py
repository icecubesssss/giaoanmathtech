#!/usr/bin/env python3
"""Ráp việc Gemini gg-p2-ch6-9c-{lt,lop,btvn} (đợt 6, 23/11/2026 — bớt giàn giáo) vào seed Phiếu 2 ch.VI 9C.

    .venv/bin/python scripts/gemini/lap_gian_giao_p2_ch6_9c.py          # soát + in lời giải mới, không ghi
    .venv/bin/python scripts/gemini/lap_gian_giao_p2_ch6_9c.py --ghi    # ghi seed

Seed hiện tại là nguồn sự thật: chỉ chèn bài mới, đổi số, thay đề/lời giải các bài trong viec_gian_giao.DE,
thay 4 đoạn lý thuyết. Soát: SymPy đáp số bài mới, đáp số then chốt có trong lời giải, chữ cấm, nhãn liên tục,
đếm thẻ theo dang_id so thuyet-minh.json.
"""
import collections
import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_gian_giao_p2_ch6_9c import (DE, DOI_SO, MACH3_CU, MACH3_MOI, SEED, VID_BTVN, VID_LOP,  # noqa: E402
                                      VID_LT)

CAM = [r"[Kk]huôn", r"tầng C", r"\bem\b", r"[Cc]ác em", r"[Hh]ôm nay", r"\bnhé\b", r"Leftrightarrow", r"⇔",
       r"\\Delta'", r"Δ′", r"[Dd]o đó", r"[Ss]uy ra", r"Mặt khác", r"Như vậy", r"(?<!\\);", r"\[\[fill",
       r"Viete\b", r"chỉ dẫn", r"dap_so"]

# đáp số then chốt (so sau khi bỏ khoảng trắng, \sqrt{n}→\sqrtn, \dfrac{a}{b}→\dfrac ab)
DAP = {
    "Bài 9.": ["6", r"3+\sqrt2", "7"], "Bài 10.": ["ChọnB"], "Bài 11.": ["ChọnC"], "Bài 12.": ["ChọnC"],
    "Bài 13.": ["ChọnD"], "Bài 15.": ["(x_1+x_2)^2-x_1x_2", "x_1x_2(x_1+x_2)", "x_1x_2+(x_1+x_2)+1",
                                      "x_1x_2-3(x_1+x_2)+9"],
    "Bài 16.": ["37", r"\dfrac53", r"-\dfrac13", r"\dfrac43"], "Bài 17.": ["17-4m", "m+2", "(x_1+x_2)^2-2x_1x_2=15"],
    "Bài 19.": ["53", "52"], "Bài 20.": ["8", "4"], "Bài 21.": ["41", r"-\dfrac{21}{10}"], "Bài 22.": ["40", r"-\dfrac29"],
    "Bài 23.": ["29", "-140"], "Bài 24.": [r"\dfrac{3+\sqrt5}{2}", "=1", "7"],
    "Bài 26.": ["(m-2)^2", "m=-1", "m=3"], "Bài 27.": ["-6<0", "m=2", "m=-2"],
    "Bài 28.": ["ChọnB"], "Bài 29.": ["ChọnB"], "Bài 34.": ["17", "7"],
    "Bài 35.": ["x_1+x_2-4", "x_1(x_1+1)+x_2(x_2+1)"],
    "Bài 36.": ["x_1x_2+2(x_1+x_2)+4", "x_1x_2-(x_1+x_2)+1", "4x_1x_2+2(x_1+x_2)+1"],
    "Bài 37.": ["4", r"2+\sqrt5", "-1"], "Bài 38.": [r"-1-\sqrt3"], "Bài 39.": ["12-4m", "m+1", "(x_1+x_2)^2-3x_1x_2=7"],
    "Bài 40.": [r"96\sqrt3"], "Bài 41.": [r"-\dfrac{22}9"], "Bài 42.": [r"-\dfrac37"], "Bài 43.": [r"\dfrac{157}4"],
    "Bài 44.": ["53"], "Bài 45.": ["19"], "Bài 46.": ["-9"], "Bài 47.": [r"4\sqrt3-3", "39"],
    "Bài 48.": [r"-\dfrac52"], "Bài 49.": ["m=0", "m=2"],
}


def kiem_sympy():
    """Đáp số các bài MỚI / đổi cách giải, tính trên nghiệm thật."""
    x, m = sp.symbols("x m")
    loi = []

    def bang(ten, a, b):
        if sp.simplify(sp.sympify(a) - sp.sympify(b)) != 0:
            loi.append(f"{ten}: {a} ≠ {b}")

    def mot_nghiem(ten, pt, x1, S, x2, P):
        a, b, c = sp.Poly(pt, x).all_coeffs()
        bang(ten + " tổng", -b / a, S)
        bang(ten + " x2", -b / a - x1, x2)
        bang(ten + " tích", x1 * (-b / a - x1), P)

    mot_nghiem("B9", x**2 - 6 * x + 7, 3 - sp.sqrt(2), 6, 3 + sp.sqrt(2), 7)      # m = x1·x2 = 7
    mot_nghiem("B37", x**2 - 4 * x - 1, 2 - sp.sqrt(5), 4, 2 + sp.sqrt(5), -1)
    bang("B38", -2 - (-1 + sp.sqrt(3)), -1 - sp.sqrt(3))
    r = sp.solve(3 * x**2 - 5 * x - 1, x)
    bang("B16 Δ", 25 + 12, 37); bang("B16 S", sum(r), sp.Rational(5, 3)); bang("B16 P", r[0] * r[1], -sp.Rational(1, 3))
    bang("B16 c", sum(r) + r[0] * r[1], sp.Rational(4, 3))
    bang("B17 Δ", sp.expand(25 - 4 * (m + 2)), 17 - 4 * m)
    r = sp.solve(x**2 - 3 * x - 2, x)
    bang("B34 Δ", 9 + 8, 17); bang("B34 c", sum(r) - 2 * r[0] * r[1], 7)
    bang("B39 Δ", sp.expand(16 - 4 * (m + 1)), 12 - 4 * m)
    # Bài 24 (Sở HN) theo đường Viète: tổng 3 ⇒ x2 ⇒ tích 1 ⇒ 7; đối chiếu: a = tích = 1 thì x1 đúng là nghiệm
    x1 = (3 - sp.sqrt(5)) / 2
    x2 = 3 - x1
    bang("B24 x2", x2, (3 + sp.sqrt(5)) / 2); bang("B24 tích", x1 * x2, 1); bang("B24 kq", x1**2 + x2**2, 7)
    bang("B24 nghiệm thật", x1**2 - 3 * x1 + 1, 0)
    # khai triển / viết theo S, P (Bài 15, 35, 36)
    a, b = sp.symbols("a b")
    S, P = a + b, a * b
    for ten, bt, kq in [("B15a", a**2 + b**2 + a * b, S**2 - P), ("B15b", a**2 * b + a * b**2, P * S),
                        ("B15c", (a + 1) * (b + 1), P + S + 1), ("B15d", (a - 3) * (b - 3), P - 3 * S + 9),
                        ("B36a", (a + 2) * (b + 2), P + 2 * S + 4), ("B36b", (a - 1) * (b - 1), P - S + 1),
                        ("B36c", (2 * a + 1) * (2 * b + 1), 4 * P + 2 * S + 1), ("B10", (a - b)**2, S**2 - 4 * P),
                        ("B11", a**3 + b**3, S**3 - 3 * P * S), ("B28", a / b + b / a, (S**2 - 2 * P) / P),
                        ("B17c", a**2 + b**2, S**2 - 2 * P), ("B39c", a**2 + b**2 - a * b, S**2 - 3 * P)]:
        bang(ten, sp.expand(bt), sp.expand(kq))
    return loi


def lay(vid):
    k = json.loads((REPO / "storage/gemini/xong" / f"{vid}.json").read_text())
    d = k.get("ket_qua") or k.get("json") or k
    return {x["label"]: x for x in d["sua"]}, d.get("ghi_chu", "")


def chuan(s):
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"\\sqrt\{(\w)\}", r"\\sqrt\1", s)
    s = re.sub(r"\\dfrac\{(\w)\}\{(\w)\}", r"\\dfrac\1\2", s)
    s = re.sub(r"\\dfrac\{(\w+)\}\{(\w)\}", r"\\dfrac{\1}\2", s)
    s = re.sub(r"\\dfrac\{(\w)\}\{(\w+)\}", r"\\dfrac\1{\2}", s)
    return s.replace("\\,", "")


def khoi_moi(nh, v, giai):
    b = {"dang_id": v["dang"], "label": nh, "level": v["level"], "tier": v["tier"], "type": "problem",
         "statement": v["statement"], "hints": [], "solution": giai}
    if v.get("options"):
        b["options"] = v["options"]
    return b


def main():
    ghi = "--ghi" in sys.argv
    loi = kiem_sympy()
    lt, gc_lt = lay(VID_LT)
    lop, gc_lop = lay(VID_LOP)
    btvn, gc_btvn = lay(VID_BTVN)
    giai = {**lop, **btvn}
    for nh, v in DE.items():
        if nh not in giai:
            loi.append(f"{nh}: Gemini bỏ sót"); continue
        if giai[nh]["statement"].strip() != v["statement"].strip():
            loi.append(f"{nh}: Gemini đổi đề")
    if loi:
        print("\n".join("✗ " + l for l in loi)); return 1

    seed_p = REPO / SEED
    f = json.loads(seed_p.read_text())
    st = {s["kind"]: s for s in f["stages"]}

    # A. lý thuyết: đoạn nội dung sau mỗi tiêu đề "N. …"
    bl = st["concept"]["blocks"]
    for i, b in enumerate(bl):
        mt = re.match(r"(\d)\. ", b.get("text", "")) if b.get("variant") == "heading" else None
        if mt:
            bl[i + 1]["text"] = lt[f"Mục {mt.group(1)}."]["statement"]

    # đổi số các bài cũ (một lượt, theo nhãn gốc)
    for s in f["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem" and b["label"] in DOI_SO:
                b["label"] = DOI_SO[b["label"]]
    # thay đề + lời giải các bài cũ có trong DE
    for s in f["stages"]:
        for b in s["blocks"]:
            v = DE.get(b.get("label"))
            if b.get("type") == "problem" and v and v["cu"]:
                b.update(dang_id=v["dang"], level=v["level"], tier=v["tier"], statement=v["statement"],
                         solution=giai[b["label"]]["solution"], hints=[])
                b.pop("options", None); b.pop("dung_sai", None)

    moi = lambda nh: khoi_moi(nh, DE[nh], giai[nh]["solution"])  # noqa: E731
    # LT1: Bài 9 (NB7) cuối Mạch 2; Mạch 3 đổi tên, 4 trắc nghiệm trước Bài 14 (cũ 9), sau là 15–17
    bl = st["practice1"]["blocks"]
    i3 = next(i for i, b in enumerate(bl) if b.get("text") == MACH3_CU)
    bl[i3]["text"] = MACH3_MOI
    i14 = next(i for i, b in enumerate(bl) if b.get("label") == "Bài 14.")
    bl[i14 + 1:i14 + 1] = [moi("Bài 15."), moi("Bài 16."), moi("Bài 17.")]
    bl[i14:i14] = [moi(f"Bài {k}.") for k in (10, 11, 12, 13)]
    bl[i3:i3] = [moi("Bài 9.")]
    # BTVN: 28–29 trắc nghiệm đầu, 34–39 sau Bài 33 (cũ 23)
    bl = st["reflection"]["blocks"]
    i30 = next(i for i, b in enumerate(bl) if b.get("label") == "Bài 30.")
    i33 = next(i for i, b in enumerate(bl) if b.get("label") == "Bài 33.")
    bl[i33 + 1:i33 + 1] = [moi(f"Bài {k}.") for k in range(34, 40)]
    bl[i30:i30] = [moi("Bài 28."), moi("Bài 29.")]

    # tham chiếu số bài trong chữ dẫn
    op = st["review"]["blocks"][0]
    assert "là Bài 19 ở cuối Luyện tập 2" in op["text"]
    op["text"] = op["text"].replace("là Bài 19 ở cuối Luyện tập 2", "là Bài 27 ở cuối Luyện tập 2")
    dich = st["practice1"]["blocks"][0]
    assert dich["text"].startswith(r"\textbf{Đích của buổi học:} Bài 19 ")
    dich["text"] = dich["text"].replace("Bài 19 ", "Bài 27 ", 1)
    st["practice1"]["teacher_note"] = (
        "Khoảng 45 phút — Các câu nhỏ Đúng/Sai, trắc nghiệm, trả lời ngắn, mỗi câu một bước, gọi nhiều học sinh trả lời "
        "miệng, chữa nhanh. Ví dụ 1 giáo viên làm cùng lớp, học sinh điền ô. Bài 9 chuẩn bị cho Bài 24, Mạch 3 chuẩn bị "
        "các công thức dùng ở Luyện tập 2.")
    st["practice2"]["teacher_note"] = (
        "Khoảng 85 phút — Mỗi mạch giáo viên làm ví dụ cùng lớp rồi học sinh làm bài ngay sau. Bài đầu mạch còn câu "
        "dẫn, bài cuối mạch chỉ còn ý của đề gốc: học sinh tự trình bày vào vở như đi thi. Bài 26 và ý b) Bài 27 "
        "không gợi ý thêm. Bài 27 (đề đích) làm cá nhân rồi gọi lên bảng.")
    tn = st["reflection"]["teacher_note"]
    assert "Bài 20–33" in tn and "Bài 32, Bài 33" in tn
    st["reflection"]["teacher_note"] = tn.replace("Bài 20–33", "Bài 28–49").replace("Bài 32, Bài 33", "Bài 48, Bài 49")

    # ── soát ──
    probs = [(s["kind"], b) for s in f["stages"] for b in s["blocks"] if b.get("type") == "problem"]
    nhan = [b["label"] for _, b in probs]
    if nhan != [f"Bài {i}." for i in range(1, len(nhan) + 1)]:
        loi.append(f"nhãn không liên tục: {nhan}")
    for _, b in probs:
        nh, g = b["label"], b["solution"]
        for pat in CAM:
            for k in ("statement", "solution"):
                if re.search(pat, b.get(k, "")):
                    loi.append(f"{nh} {k}: chữ cấm /{pat}/")
        for d in DAP.get(nh, []):
            if chuan(d) not in chuan(g):
                loi.append(f"{nh}: thiếu đáp số {d}")
        if b["level"] == 3 and b.get("hints"):
            loi.append(f"{nh}: VD có hints")
    for s in f["stages"]:
        if s["kind"] == "concept":
            for b in s["blocks"]:
                for pat in CAM[:14]:
                    if re.search(pat, b.get("text", "")):
                        loi.append(f"lý thuyết: chữ cấm /{pat}/")
    # đếm thẻ theo dang_id so TM
    tm = json.loads((seed_p.parent / "thuyet-minh.json").read_text())["phieu"][1]["rows"]
    ma, dem_b = {}, collections.Counter()
    for r in tm:
        dem_b[r["band"]] += 1
        ma[f"{r['band']}{dem_b[r['band']]}"] = (r["onclass"], r["btvn"])
    dem = collections.Counter()
    for _, b in probs:
        cs = b["dang_id"].split("+")
        for t in re.findall(r"\[(NB|TH|VD)\]", b["statement"]):
            dem[(next(c for c in cs if re.match(rf"{t}\d", c)), b["tier"])] += 1
    for c, (lo, bt) in ma.items():
        for tier, want in (("onclass", lo), ("btvn", bt)):
            if dem[(c, tier)] != want:
                loi.append(f"{c} {tier}: phiếu {dem[(c, tier)]}, TM {want}")
    band = collections.Counter()
    for (c, tier), n in dem.items():
        band[(c[:2], tier)] += n
    print("thẻ:", dict(sorted(band.items())))

    for nh in DE:
        print(f"\n=== {nh}\n{giai[nh]['solution']}")
    print("\nGhi chú Gemini:", gc_lt, "|", gc_lop, "|", gc_btvn)
    for l in loi:
        print("✗", l)
    if loi:
        return 1
    if ghi:
        seed_p.write_text(json.dumps(f, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", seed_p.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
