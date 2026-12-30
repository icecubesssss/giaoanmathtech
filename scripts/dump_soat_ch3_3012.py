#!/usr/bin/env python3
"""In gọn đề + lời giải từng khối phiếu ch.III 9C để Claude soát (30/12/2026).
    .venv/bin/python scripts/dump_soat_ch3_3012.py <k> > storage/preview/soat-ch1-5-9c-3012/ch3/p<k>/dump.txt
"""
import json, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
k = sys.argv[1]
f = D / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-iii.json" if k == "kt" else next(D.glob(f"phieu-{k}-*.json"))
s = json.loads(f.read_text())
for st in s["stages"]:
    for b in st.get("blocks", []):
        if b["type"] == "problem":
            print(f"\n### {b.get('label')} L{b.get('level')} {b.get('tier')} {b.get('dang_id')}")
            print("DE:", b.get("statement", "").replace("[[br]]", "\n"))
            if b.get("hints"): print("HINTS:", b["hints"])
            print("LG:", (b.get("solution") or "").replace("[[br]]", "\n"))
        elif b.get("variant") == "example" or b["type"] in ("para",) and k == "kt":
            print(f"\n### {b.get('type')} {b.get('variant','')}")
            print((b.get("text") or "").replace("[[br]]", "\n"))
        elif b["type"] == "mindmap":
            print("\n### MINDMAP", json.dumps({x: b[x] for x in b if x != "type"}, ensure_ascii=False))
