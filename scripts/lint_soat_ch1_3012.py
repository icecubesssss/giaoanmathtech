#!/usr/bin/env python3
"""Soát ch.I 9C (30/12): dò máy các mục checklist 4, 7, 8, 10 cho phiếu k."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
D = R / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
k = sys.argv[1]
d = json.load(open(next(D.glob(f"phieu-{k}-*.json"))))
def bo_toan(t):  # bỏ công thức để soi ';' trong chữ
    return re.sub(r"\$[^$]*\$", "$…$", t)
prev = {}
for s in d["stages"]:
    tn = s.get("teacher_note", "")
    if ";" in bo_toan(tn): print(f"[10] teacher_note stage {s.get('title')}: …{[m for m in re.findall(r'[^;]{0,40};[^;]{0,40}', bo_toan(tn))][:4]}")
    for b in s.get("blocks", []):
        t = b.get("text", "")
        if b["type"] in ("noted", "para", "opener") and t:
            v = b.get("variant")
            core = t.split("Lời giải")[0] if v == "example" else t
            semi = re.findall(r"[^;]{0,50};[^;]{0,30}", bo_toan(core))
            if semi and v != "example":
                print(f"[10] {b['type']}/{v}: {semi[:5]}")
            if v == "example":
                lab = re.match(r"\\textbf\{([^}]*)\}", t).group(1)
                lg = t[t.find("Lời giải"):]
                for line in lg.split("[[br]]"):
                    if "Vậy" in line and "[[fill:" not in line:
                        print(f"[8] {lab}: kết luận không khoét: {line.strip()[:120]}")
        if b["type"] == "problem":
            lab, lv, st = b["label"], b.get("level"), b.get("statement", "")
            tier = b.get("tier")
            if lv and lv >= 2 and b.get("hints"):
                print(f"[4] {lab} level {lv} có hints: {b['hints']}")
            tags = re.findall(r"\[(NB|TH|VD|VDC)\]", st)
            sao = {1: "NB", 2: "TH", 3: "VD"}.get(lv)
            if tags and any(t_ != sao and not (sao == "VD" and t_ == "VDC") for t_ in tags):
                print(f"[4] {lab} level {lv} nhưng thẻ {tags}")
            if re.match(r"\s*\[(NB|TH|VD)\]", st) and len(tags) > 1:
                print(f"[7] {lab}: sao đầu bài + sao ở ý {tags}")
            if tier in prev and prev[tier] > (lv or 0):
                print(f"[4] {lab} ({tier}) mức {lv} đứng sau mức {prev[tier]}")
            prev[tier] = max(prev.get(tier, 0), lv or 0)
            if b.get("dang_id") and "+" in b["dang_id"]:
                pass
            if re.search(r"(?<!\\)[%&#]", st + b.get("solution", "")):
                print(f"[3] {lab}: % & # chưa escape")
            for f_ in ("statement", "solution"):
                if (b.get(f_, "").replace("\\$", "").count("$")) % 2:
                    print(f"[3] {lab} {f_}: $ lẻ")
