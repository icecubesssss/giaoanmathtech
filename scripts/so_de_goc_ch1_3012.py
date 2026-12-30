#!/usr/bin/env python3
"""Soát ch.I 9C (30/12): so đề seed với đề ngân hàng theo thuyết minh (độ giống chữ), in câu lệch để soi ảnh gốc.
    .venv/bin/python scripts/so_de_goc_ch1_3012.py <k> [nguong=0.93]"""
import json, re, sys, difflib, glob
from pathlib import Path
R = Path(__file__).resolve().parents[1]
D = R / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
k = sys.argv[1]; ng = float(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else 0.93
bank = {r["ma"]: r for r in json.load(open(R / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json"))["rows"]}
tm = json.load(open(D / "thuyet-minh.json"))["phieu"][int(k) - 1]
d = json.load(open(next(D.glob(f"phieu-{k}-*.json"))))
def norm(s):
    s = re.sub(r"\[\[nguon:[^\]]*\]\]|\[\[br\]\]|\\textbf\{[^}]*\}|\[(NB|TH|VD)\]", " ", s)
    s = re.sub(r"\\[a-zA-Z]+|[{}$\\~]", "", s)
    s = s.replace("−", "-").replace(",", ".")
    return re.sub(r"\s+", "", s).lower()
khoi = {}
for s in d["stages"]:
    for b in s["blocks"]:
        if b["type"] == "problem":
            khoi[b["label"]] = b["statement"] + " " + " ".join(b.get("options") or [])
        elif b["type"] == "noted" and b.get("variant") == "example":
            m = re.match(r"\\textbf\{([^}]*)\}", b["text"]); t = b["text"]
            khoi[m.group(1)] = re.split(r"\{\\sffamily\\bfseries", t)[0]
refs = [x for r in tm["rows"] for x in r.get("source_refs", [])]
for lab, txt in khoi.items():
    a = norm(txt)
    if len(a) < 25: continue
    tot = sorted(((difflib.SequenceMatcher(None, a, norm(bank[x]["de"])).ratio(), x) for x in (refs if "--tm" in sys.argv else bank)), reverse=True)[0]
    q, ref = tot
    if q < ng:
        b = norm(bank[ref]["de"]); sm = difflib.SequenceMatcher(None, a, b)
        diff = [(op, a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
        print(f"{lab:9} {ref:34} {q:.2f}  seed|bank: {diff[:10]}")
