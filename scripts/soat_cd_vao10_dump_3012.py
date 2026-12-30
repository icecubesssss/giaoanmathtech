#!/usr/bin/env python3
"""Soát CĐ vào 10 (30/12): in seed phiếu N ra chữ + đề gốc ngân hàng theo thuyết minh.
    python3 scripts/soat_cd_vao10_dump_3012.py N   -> storage/preview/soat-cd-vao10-3012/p<N>/seed.txt, de-goc.txt
"""
import json, sys, glob
from pathlib import Path
R = Path(__file__).resolve().parents[1]
n = int(sys.argv[1])
seed_p = glob.glob(str(R / f"inputs/seeds/lop-9/on-thi-vao-10/lop-c/phieu-{n}-cd{n}-*.json"))[0]
d = json.load(open(seed_p))
out = R / f"storage/preview/soat-cd-vao10-3012/p{n}"; out.mkdir(parents=True, exist_ok=True)
L = [f"SEED {Path(seed_p).name}", f"TITLE {d.get('title')}"]
for s in d["stages"]:
    L.append(f"\n===== STAGE {s.get('kind')} {s.get('number')} {s.get('title')}")
    if s.get("teacher_note"): L.append(f"[teacher_note] {s['teacher_note']}")
    if s.get("solution"): L.append(f"[stage solution] {s['solution']}")
    for b in s.get("blocks", []):
        meta = {k: v for k, v in b.items() if k not in ("type", "label", "statement", "solution", "text", "hints", "options")}
        L.append(f"\n--- {b.get('type')} {b.get('label','')} {json.dumps(meta, ensure_ascii=False)}")
        for k in ("text", "statement", "options", "answer", "solution", "hints"):
            if k in b: L.append(f"[{k}] {b[k]}")
(out / "seed.txt").write_text("\n".join(L))
tm = json.load(open(R / "inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json"))["phieu"][n - 1]
bank = {r["id"]: r for r in json.load(open(R / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json"))["ban_ghi"]}
G, anh = [], []
for r in tm["rows"]:
    G.append("\n##### " + r["dang"][:300])
    for s in r["source_refs"]:
        x = bank[s]; a = x["anh"] if x["anh"].startswith("storage") else "storage/gemini/vao10-hn/" + x["anh"]
        G.append(f"[{s}] nguồn: {x['nguon']} | ảnh: {Path(a).parent.name}-{Path(a).name}\n{x['de']}"); anh.append(a)
(out / "de-goc.txt").write_text("\n".join(G))
(out / "anh-goc.json").write_text(json.dumps(sorted(set(anh)), indent=1))
print(out, len(L), len(set(anh)))
