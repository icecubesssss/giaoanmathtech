#!/usr/bin/env python3
"""Soát ch.I 9C (30/12): in seed ra chữ để đọc. python3 scripts/dump_soat_ch1_3012.py <k|kt>"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
D = R / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
k = sys.argv[1]
seed = D / "kiem-tra-chuong/de-kiem-tra-chuong-i.json" if k == "kt" else next(D.glob(f"phieu-{k}-*.json"))
d = json.load(open(seed))
L = [f"SEED {seed.name}", f"TITLE {d.get('title')}"]
for s in d["stages"]:
    L.append(f"\n===== STAGE {s.get('kind')} {s.get('title')}")
    if s.get("teacher_note"): L.append(f"[teacher_note] {s['teacher_note']}")
    for b in s.get("blocks", []):
        meta = {x: v for x, v in b.items() if x not in ("type", "label", "statement", "solution", "text", "hints", "options", "answer")}
        L.append(f"\n--- {b.get('type')} {b.get('variant','')} {b.get('label','')} {json.dumps(meta, ensure_ascii=False)}")
        for x in ("text", "statement", "options", "answer", "solution", "hints"):
            if b.get(x): L.append(f"[{x}] {b[x]}")
out = R / f"storage/preview/soat-ch1-5-9c-3012/ch1/{'kt' if k=='kt' else 'p'+k}/seed.txt"
out.write_text("\n".join(L).replace("[[br]]", "\n   ").replace("\\hspace*{1.4em}", ""))
print(out, len(L))
