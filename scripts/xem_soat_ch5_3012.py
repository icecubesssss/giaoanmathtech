#!/usr/bin/env python3
"""In kết quả việc Gemini soát ch.V (30/12): python3 scripts/xem_soat_ch5_3012.py <id>"""
import json, sys
d = json.load(open(f"storage/gemini/xong/{sys.argv[1]}.json")); k = d["ket_qua"]
for i, l in enumerate(k["loi"]):
    print(f"#{i} {l['label']} | {l['truong']} | loại {l['loai']} | {l['nghiem_trong']}\n  MÔ TẢ: {l['mo_ta']}\n  CU: {l['cu'][:400]}\n  MOI: {l['moi'][:400]}\n")
print("ĐỀ XUẤT:"); [print(" -", x) for x in k["de_xuat"]]
print("ĐÃ SOÁT:", k["da_soat"]); print("GHI CHÚ:", k["ghi_chu"])
