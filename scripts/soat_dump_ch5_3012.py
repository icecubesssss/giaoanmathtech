#!/usr/bin/env python3
"""Soát ch.V 9C (30/12): in seed phiếu k ra chữ + đề gốc ngân hàng theo thuyết minh.
    python3 scripts/soat_dump_ch5_3012.py k   (k=1..5, kt)
    -> storage/preview/soat-ch1-5-9c-3012/ch5/p<k>/seed.txt, de-goc.txt
"""
import json, sys, glob, re
from pathlib import Path
R = Path(__file__).resolve().parents[1]
D = R / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2"
k = sys.argv[1]
if k == "kt":
    seed_p = D / "kiem-tra-chuong/de-kiem-tra-chuong-v.json"; out = R / "storage/preview/soat-ch1-5-9c-3012/ch5/kt"
else:
    seed_p = Path(glob.glob(str(D / f"phieu-{k}-*.json"))[0]); out = R / f"storage/preview/soat-ch1-5-9c-3012/ch5/p{k}"
out.mkdir(parents=True, exist_ok=True)
d = json.load(open(seed_p))
L = [f"SEED {seed_p.name}", f"TITLE {d.get('title')}"]
refs = []
def walk(blocks, ind=""):
    for b in blocks:
        meta = {x: v for x, v in b.items() if x not in ("type", "label", "statement", "solution", "text", "hints", "options", "figure", "blocks", "items")}
        L.append(f"\n{ind}--- {b.get('type')} {b.get('label','')} {json.dumps(meta, ensure_ascii=False)[:400]}")
        for x in ("text", "statement", "options", "answer", "solution", "hints", "items"):
            if x in b: L.append(f"{ind}[{x}] {b[x]}")
        if b.get("figure"): L.append(f"{ind}[figure] {json.dumps(b['figure'], ensure_ascii=False)[:1500]}")
        for x in ("source_ref", "source_refs", "ma", "nguon"):
            v = b.get(x)
            if v: refs.extend(v if isinstance(v, list) else [v])
        if b.get("blocks"): walk(b["blocks"], ind + "  ")
for s in d.get("stages", []):
    L.append(f"\n===== STAGE {s.get('kind')} {s.get('number')} {s.get('title')}")
    for x in ("teacher_note", "solution", "text"):
        if s.get(x): L.append(f"[stage {x}] {s[x]}")
    walk(s.get("blocks", []))
if "questions" in d or "cau" in d:
    L.append(json.dumps({x: d[x] for x in d if x not in ("stages",)}, ensure_ascii=False, indent=1))
(out / "seed.txt").write_text("\n".join(L))
bank = {r["ma"]: r for r in json.load(open(R / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-05.json"))["rows"]}
G = []
if k != "kt":
    tm = json.load(open(D / "thuyet-minh.json"))["phieu"][int(k) - 1]
    for r in tm["rows"]:
        G.append(f"\n##### [{r['band']}] lop={r.get('onclass')} btvn={r.get('btvn')} vidu={r.get('vidu')} " + r["dang"][:700])
        for s in r.get("source_refs", []):
            x = bank.get(re.sub(r"\.[a-z]$", "", s.split("/")[0]))
            G.append(f"[{s}] " + (f"nguồn: {x['nguon']} | band {x['band']}\n{x['de']}" if x else "KHÔNG có trong ngân hàng"))
else:
    for s in sorted(set(refs)):
        x = bank.get(str(s).split("/")[0])
        G.append(f"[{s}] " + (f"nguồn: {x['nguon']}\n{x['de']}" if x else "KHÔNG có trong ngân hàng"))
(out / "de-goc.txt").write_text("\n".join(G))
print(out, len(L), len(G), refs[:5])
