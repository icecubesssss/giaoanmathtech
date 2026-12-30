#!/usr/bin/env python3
"""Soát số hình TikZ phiếu CĐ10–12 (30/12/2026): điểm gần đường tròn mà lệch, góc gần vuông mà lệch,
ba điểm gần thẳng hàng mà lệch. In ra để Claude đối chiếu với đề.
    .venv/bin/python scripts/kiem_hinh_p10_12_3012.py 10 11 12
"""
import itertools, json, math, re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
SO = r"-?\d*\.?\d+"


def hinh(seed):
    for st in seed["stages"]:
        for b in st.get("blocks", []):
            ten = b.get("label") or b.get("text", "")[:25]
            for k in ("statement", "solution", "text", "tikz"):
                for m in re.finditer(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", b.get(k, "") or "", re.S):
                    yield ten, k, m.group(0)


def soat(t):
    P = {n: (float(x), float(y)) for n, x, y in re.findall(r"\\coordinate\s*\((\w+)\)\s*at\s*\((" + SO + r"),\s*(" + SO + r")\)", t)}
    tron = re.findall(r"\\draw\[[^\]]*\]\s*\((" + SO + r"),(" + SO + r")\)\s*circle\s*\((" + SO + r")\)", t)
    tron += [(str(P[n][0]), str(P[n][1]), r) for n, r in re.findall(r"\\draw\[[^\]]*\]\s*\((\w+)\)\s*circle\s*\((" + SO + r")\)", t) if n in P]
    loi = []
    for cx, cy, r in tron:
        cx, cy, r = float(cx), float(cy), float(r)
        for n, (x, y) in P.items():
            d = math.hypot(x - cx, y - cy)
            if 0.005 * r < abs(d - r) < 0.08 * r:
                loi.append(f"{n} lệch đường tròn tâm ({cx},{cy}) r={r}: d={d:.3f}")
    for a, b, c in itertools.permutations(P, 3):
        if a > c:
            continue
        (ax, ay), (bx, by), (cx_, cy_) = P[a], P[b], P[c]
        u, v = (ax - bx, ay - by), (cx_ - bx, cy_ - by)
        nu, nv = math.hypot(*u), math.hypot(*v)
        if nu < 0.05 or nv < 0.05:
            continue
        g = math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / nu / nv))))
        if 0.6 < abs(g - 90) < 4:
            loi.append(f"góc {a}{b}{c} = {g:.2f}° (gần vuông)")
        if 0.4 < 180 - g < 3:
            loi.append(f"{a},{b},{c} gần thẳng hàng: góc tại {b} = {g:.2f}°")
    return P, loi


for n in map(int, sys.argv[1:]):
    seed = json.loads(next(D.glob(f"phieu-{n}-cd{n}-*.json")).read_text())
    print("=" * 20, n)
    for ten, k, t in hinh(seed):
        P, loi = soat(t)
        if loi:
            print(f"-- {ten} [{k}] {len(P)} điểm")
            for l in loi:
                print("    ", l)
