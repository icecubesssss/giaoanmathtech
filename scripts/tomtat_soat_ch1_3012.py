#!/usr/bin/env python3
"""Soát ch.I 9C (30/12): in tóm tắt phiếu k (nhãn, mức, đề rút gọn) để soát mục 4–7."""
import json, glob, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
D = R / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
k = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 260
d = json.load(open(next(D.glob(f"phieu-{k}-*.json"))))
for s in d["stages"]:
    print("=====", s["title"])
    for b in s["blocks"]:
        if b["type"] == "problem":
            st = re.sub(r"\[\[nguon:[^\]]*\]\]", "", b["statement"])
            print(f"{b['label']} L{b['level']} {b.get('tier')} {b.get('dang_id')}: {st[:n]} || {b.get('answer') if b.get('options') else ''}")
        elif b["type"] == "noted" and b.get("variant") == "example":
            print("VD:", b["text"][:n])
        elif b["type"] in ("noted", "para", "opener"):
            print(f"[{b['type']}/{b.get('variant')}]", b.get("text", "")[:n])
