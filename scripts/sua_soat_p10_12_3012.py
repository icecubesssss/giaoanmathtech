#!/usr/bin/env python3
"""Áp các sửa KHÁCH QUAN đã kiểm sau soát Gemini (cd10/11/12-soat-3012), 30/12/2026.
Mỗi sửa: (phiếu, nhãn khối, trường, cũ, mới) — cũ phải xuất hiện đúng 1 lần trong trường đó.
    .venv/bin/python scripts/sua_soat_p10_12_3012.py [--ghi]
"""
import json, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
SUA = [
    (10, "Bài 1.", "statement", "Cho tam giác $ABC$ nhọn nội tiếp", "Cho tam giác $ABC$ nội tiếp"),
    (10, "Bài 3.", "solution", "(A)--(B) (B)--(D) (M)--(O);", "(A)--(B) (B)--(I) (M)--(O);"),
    (10, "Bài 7.", "solution", "(A)--(B) (B)--(D) (M)--(O);", "(A)--(B) (B)--(I) (M)--(O);"),
    (12, "THEORY", "text", "Hai tam giác vuông chung cạnh huyền, hoặc tổng hai góc đối bằng $180^\\circ$.",
     "Hai tam giác vuông chung cạnh huyền."),
    (12, "Bài 8.", "solution", "\\node[below left=1pt] at (O) {$O$};", "\\node[below left=3pt] at (O) {$O$};"),
    (12, "Bài 8.", "solution", "\\node[below left=2pt] at (E) {$E$};", "\\node[below right=2pt] at (E) {$E$};"),
]


def khoi(seed, nhan):
    for st in seed["stages"]:
        for b in st.get("blocks", []):
            if nhan == "THEORY" and b.get("variant") == "theory":
                return b
            if b.get("label") == nhan:
                return b


ghi = "--ghi" in sys.argv
seeds = {}
for n, nhan, tr, cu, moi in SUA:
    sp = next(D.glob(f"phieu-{n}-cd{n}-*.json"))
    seed = seeds.setdefault(sp, json.loads(sp.read_text()))
    b = khoi(seed, nhan)
    so = b[tr].count(cu)
    print(f"P{n} {nhan} {tr}: {so} lần — {cu[:50]} → {moi[:50]}")
    assert so == 1, "cũ phải xuất hiện đúng 1 lần"
    b[tr] = b[tr].replace(cu, moi)
if ghi:
    for sp, seed in seeds.items():
        sp.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", sp.name)
