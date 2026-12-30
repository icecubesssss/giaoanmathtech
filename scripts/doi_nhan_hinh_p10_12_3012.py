#!/usr/bin/env python3
"""Dời nhãn điểm bị nét vẽ đè (cổng nhan_hinh) trong seed CĐ10–12 vào 10 9C (30/12/2026).
Không đổi toạ độ điểm — chỉ đổi hướng/khoảng cách node nhãn, thử 8 hướng × 3 khoảng, chọn hướng
xa trọng tâm hình nhất mà cổng không còn kêu và không chồng nhãn khác / chấm điểm khác.
    .venv/bin/python scripts/doi_nhan_hinh_p10_12_3012.py 11 12 [--ghi]
"""
import json, math, re, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from src.validators.nhan_hinh_gate import nhan_bi_de, _hop_chu, _COORD_DEF, _DIEM, _doc_diem  # noqa: E402

D = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
HUONG = {"above": (0, 1), "below": (0, -1), "left": (-1, 0), "right": (1, 0),
         "above left": (-.7, .7), "above right": (.7, .7), "below left": (-.7, -.7), "below right": (.7, -.7)}
NODE = re.compile(r"\\node\s*(\[[^\]]*\])?\s*at\s*(\([^()]*\))\s*\{(\$[A-Z]'?\$)\}")


def diem(body):
    ten = {}
    for c in _COORD_DEF.finditer(body):
        mp = _DIEM.match("(" + c.group(2) + ")")
        p = _doc_diem(mp, ten) if mp else None
        if p is not None:
            ten[c.group(1)] = p
    return ten


def chong(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def sua_tikz(tikz):
    bi = set(nhan_bi_de(tikz))
    if not bi:
        return tikz, []
    ten = diem(tikz)
    cx = sum(p[0] for p in ten.values()) / len(ten); cy = sum(p[1] for p in ten.values()) / len(ten)
    doi = []
    for chu in sorted(bi):
        m = next((m for m in NODE.finditer(tikz) if m.group(3).strip() == chu), None)
        X = chu.strip("$")
        if not m or X not in ten:
            doi.append(f"{chu}: KHÔNG tự dời được"); continue
        p = ten[X]
        v = (p[0] - cx, p[1] - cy); nv = math.hypot(*v) or 1
        thu = sorted(HUONG, key=lambda h: -(HUONG[h][0] * v[0] + HUONG[h][1] * v[1]) / nv)
        ok = None
        cand = [(f"\\node[{h}={kc}] at ({X}) {{{chu}}}", f"[{h}={kc}]", f"[{h}={kc}]", p) for kc in ("1pt", "2pt", "3pt", "5pt") for h in thu]
        goc_thu = sorted(range(0, 360, 20), key=lambda a: -(math.cos(math.radians(a)) * v[0] + math.sin(math.radians(a)) * v[1]) / nv)
        for r in (0.22, 0.27, 0.32, 0.38):
            for a in goc_thu:
                q = (round(p[0] + r * math.cos(math.radians(a)), 3), round(p[1] + r * math.sin(math.radians(a)), 3))
                cand.append((f"\\node at ({q[0]:.3f},{q[1]:.3f}) {{{chu}}}", "", f"tại ({q[0]:.3f},{q[1]:.3f})", q))
        for moi, opt, mo_ta, pos in cand:
            if True:
                h, kc = mo_ta, ""
                t2 = tikz[:m.start()] + moi + tikz[m.end():]
                if chu in nhan_bi_de(t2):
                    continue
                hop = _hop_chu(pos, opt, chu, "small")
                khac = [_hop_chu(_doc_diem(_DIEM.match(n.group(2)), ten) or (99, 99), n.group(1) or "", n.group(3), "small")
                        for n in NODE.finditer(t2) if n.group(3).strip() != chu]
                if any(chong(hop, k) for k in khac):
                    continue
                if any(hop[0] < q[0] < hop[2] and hop[1] < q[1] < hop[3] for k, q in ten.items() if k != X):
                    continue
                ok = (t2, f"{chu}: {m.group(0)[:60]} → {mo_ta}"); break
        if ok:
            tikz = ok[0]; doi.append(ok[1])
        else:
            doi.append(f"{chu}: KHÔNG tìm được chỗ trống")
    return tikz, doi


def main():
    ghi = "--ghi" in sys.argv
    for n in [int(a) for a in sys.argv[1:] if a.isdigit()]:
        sp = next(D.glob(f"phieu-{n}-cd{n}-*.json"))
        seed = json.loads(sp.read_text())
        for st in seed["stages"]:
            for b in st.get("blocks", []):
                for o, k in [(b, "statement"), (b, "solution"), (b, "text"), (b, "tikz"), (b.get("figure") or {}, "tikz")]:
                    s = o.get(k)
                    if not isinstance(s, str) or "tikzpicture" not in s:
                        continue
                    def rep(mm):
                        t, doi = sua_tikz(mm.group(0))
                        for d in doi:
                            print(f"P{n} {b.get('label') or b.get('text','')[:20]} [{k}] {d}")
                        return t
                    o[k] = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", rep, s, flags=re.S)
        if ghi:
            sp.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
            print("Đã ghi", sp.name)


main()
