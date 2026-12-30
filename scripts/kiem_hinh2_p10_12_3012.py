#!/usr/bin/env python3
"""Soát quan hệ hình theo ĐỀ (30/12/2026): đường cao, đường kính, tiếp tuyến, trung điểm, điểm thuộc (O).
    .venv/bin/python scripts/kiem_hinh2_p10_12_3012.py 10 11 12
"""
import json, math, re, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
PRE = REPO / "storage/preview/soat-cd-vao10-3012"
SO = r"-?\d*\.?\d+"

def goc(P, a, b, c):
    u = (P[a][0]-P[b][0], P[a][1]-P[b][1]); v = (P[c][0]-P[b][0], P[c][1]-P[b][1])
    return math.degrees(math.acos(max(-1, min(1, (u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))))

for n in map(int, sys.argv[1:]):
    for b in json.loads((PRE / f"p{n}/khoi.json").read_text()):
        t = b["de_seed"] + b["loi_giai_seed"]
        P = {k: (float(x), float(y)) for k, x, y in re.findall(r"\\coordinate\s*\((\w+)\)\s*at\s*\((" + SO + r"),\s*(" + SO + r")\)", t)}
        R = [float(r) for r in re.findall(r"circle \((" + SO + r")\)", t) if float(r) > 0.5]
        de = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", b["de_seed"])
        de = re.sub(r"\$|\\triangle|\\Delta", "", de)
        out = []
        tg = re.search(r"tam giác ([A-Z])([A-Z])([A-Z])", de)
        if tg and P:
            V = tg.groups()
            for seg in re.findall(r"\b([A-Z])([A-Z])\b", " ".join(re.findall(r"đường cao[^.;]*", de))):
                x, f = seg
                if x in V and x in P and f in P:
                    o = [v for v in V if v != x]
                    if all(v in P for v in o):
                        g1 = goc(P, x, f, o[0]) if P[f] != P[o[0]] else goc(P, x, f, o[1])
                        out.append(f"đường cao {x}{f}: góc={g1:.2f}, thẳng hàng {f} với {o}: {180-goc(P,o[0],f,o[1]) if P[f] not in (P[o[0]],P[o[1]]) else 0:.2f}")
        for x, y in re.findall(r"đường kính ([A-Z])([A-Z])", de):
            if x in P and y in P and "O" in P:
                mx, my = (P[x][0]+P[y][0])/2, (P[x][1]+P[y][1])/2
                out.append(f"đường kính {x}{y}: trung điểm lệch O {math.hypot(mx-P['O'][0], my-P['O'][1]):.3f}")
        for x, y in re.findall(r"tiếp tuyến ([A-Z])([A-Z])", de):
            for m_, a in ((x, y), (y, x)):
                if a in P and m_ in P and "O" in P and abs(math.hypot(*P[a]) - (R[0] if R else 0)) < 0.02:
                    out.append(f"tiếp tuyến {m_}{a}: góc O{a}{m_}={goc(P,'O',a,m_):.2f}")
        if R and "O" in P:
            ngoai = {k: round(math.hypot(P[k][0]-P['O'][0], P[k][1]-P['O'][1]) - R[0], 3) for k in P if k != "O"}
            out.append("d(O)-R: " + ", ".join(f"{k}{v:+.3f}" for k, v in ngoai.items()))
        for mm in re.findall(r"([A-Z]) là trung điểm (?:của )?(?:đoạn )?([A-Z])([A-Z])", de):
            m_, a, c = mm
            if all(k in P for k in mm):
                out.append(f"trung điểm {m_} của {a}{c}: lệch {math.hypot((P[a][0]+P[c][0])/2-P[m_][0], (P[a][1]+P[c][1])/2-P[m_][1]):.3f}")
        for mm in re.findall(r"([A-Z]), ([A-Z]) lần lượt là trung điểm của ([A-Z])([A-Z]), ([A-Z])([A-Z])", de):
            for m_, a, c in ((mm[0], mm[2], mm[3]), (mm[1], mm[4], mm[5])):
                if all(k in P for k in (m_, a, c)):
                    out.append(f"trung điểm {m_} của {a}{c}: lệch {math.hypot((P[a][0]+P[c][0])/2-P[m_][0], (P[a][1]+P[c][1])/2-P[m_][1]):.3f}")
        print(f"P{n} {b['label']}:")
        for o in out:
            print("    ", o)
