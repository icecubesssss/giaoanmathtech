#!/usr/bin/env python3
"""In kết quả việc Gemini ch1-<v>-soat-3012 để Claude soát. python3 scripts/doc_kq_soat_ch1_3012.py p2 [hau_to]"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
v = sys.argv[1]; h = sys.argv[2] if len(sys.argv) > 2 else ""
k = json.load(open(R / f"storage/gemini/xong/ch1-{v}-soat-3012{h}.json"))
d = k.get("ket_qua") or {}
print("#####", v, k.get("giay"), "s")
for i, x in enumerate(d.get("loi", [])):
    print(f"[{i}] {x['label']} m{x['muc']} {x['chac_chan']} {x['truong']}: {x['mo_ta']}\n    CU: {x['cu'][:300]}\n    MOI: {x['moi'][:300]}")
print("DE XUAT"); [print(" -", x) for x in d.get("de_xuat", [])]
print("DA SOAT", len(d.get("da_soat", []))); print("GHI CHU", d.get("ghi_chu"))
