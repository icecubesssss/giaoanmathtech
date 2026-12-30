#!/usr/bin/env python3
"""Đối chiếu tần suất kỹ thuật trong 149 đề vào 10 HN với số bài ở 12 phiếu chuyên đề 9C (30/12/2026).
Ghi storage/preview/soat-cd-vao10-3012/thanh-thao/dem.json"""
import json, re, collections
from pathlib import Path
R = Path(__file__).resolve().parents[1]
p = json.loads((R/"inputs/refs/ngan-hang-sheet/lop-9/on-thi-vao-10/phan-dang-y.json").read_text())
tm = json.loads((R/"inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json").read_text())
N = p["mau_so"]["Tất cả"]
de_kt = collections.defaultdict(set); de_dang = collections.defaultdict(set); y_kt = collections.Counter()
for y in p["y"]:
    if y.get("ky") == "Đề Sở": pass
    for k in re.findall(r"T-\d+", y.get("kt") or ""):
        de_kt[k].add(y["de_thi"]); y_kt[k] += 1
    if y.get("dang"): de_dang[y["dang"]].add(y["de_thi"])
dem = collections.defaultdict(lambda: {"vidu": 0, "lop": 0, "btvn": 0, "phieu": set()})
for i, ph in enumerate(tm["phieu"], 1):
    for r in ph["rows"]:
        for seg in r["dang"].split(r"\newline"):
            tags = sorted(set(re.findall(r"T-\d+", seg)))
            if not tags: continue
            loai = "vidu" if "Ví dụ" in seg else ("lop" if r.get("onclass") else "btvn")
            for t in tags:
                dem[t][loai] += 1; dem[t]["phieu"].add(i)
out = []
for k, v in p["kt_chi_tiet"].items():
    c = dem.get(k, {"vidu": 0, "lop": 0, "btvn": 0, "phieu": set()})
    out.append({"kt": k, "dang": v[0], "ten": v[1], "muc": v[2], "pct_de": round(100*len(de_kt[k])/N),
                "so_y": y_kt[k], "vidu": c["vidu"], "lop": c["lop"], "btvn": c["btvn"], "phieu": sorted(c["phieu"])})
out.sort(key=lambda x: -x["pct_de"])
dg = {k: [v[0], v[1], round(100*len(de_dang[k])/N)] for k, v in p["dang"].items()}
(R/"storage/preview/soat-cd-vao10-3012/thanh-thao/dem.json").write_text(json.dumps({"kt": out, "dang": dg}, ensure_ascii=False, indent=1))
for x in out:
    print(f'{x["kt"]:5} {x["dang"]:7} {x["pct_de"]:3}% đề  VD{x["vidu"]} lớp{x["lop"]} BTVN{x["btvn"]} P{x["phieu"]}  {x["muc"]} {x["ten"][:60]}')
print()
for k,v in dg.items(): print(k, v[2], "%", v[0][:60], v[1])
