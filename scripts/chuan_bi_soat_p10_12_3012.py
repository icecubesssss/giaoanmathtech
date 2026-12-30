#!/usr/bin/env python3
"""Chuẩn bị dữ liệu soát phiếu CĐ10–12 vào 10 9C (30/12/2026).

Mỗi phiếu: bóc các khối (Ví dụ, Bài) của seed, dò đề gốc ngân hàng khớp nhất,
chép ảnh đề gốc + render ảnh PDF hiện có vào storage/preview/soat-cd-vao10-3012/p<N>/.
    .venv/bin/python scripts/chuan_bi_soat_p10_12_3012.py 10 11 12
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
OUT = REPO / "outputs/lop-9/on-thi-vao-10/lop-c"
PRE = REPO / "storage/preview/soat-cd-vao10-3012"
BANK = json.loads((REPO / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json").read_text())["ban_ghi"]
TM = json.loads((D / "thuyet-minh.json").read_text())["phieu"]


def chuan(s: str) -> str:
    s = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", " ", s, flags=re.S)
    s = re.sub(r"\[\[fill:([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+|[{}$\\\[\]^_]", " ", s)
    return re.sub(r"\s+", " ", s.lower()).strip()


def ngram(s, n=4):
    s = chuan(s)
    return {s[i:i + n] for i in range(max(0, len(s) - n + 1))}


def khop(text, uu_tien):
    g = ngram(text)
    best = []
    for b in BANK:
        if not b.get("de"):
            continue
        h = ngram(b["de"])
        if not h:
            continue
        sc = len(g & h) / (len(g) or 1)
        if b["id"] in uu_tien:
            sc += 0.05
        best.append((sc, b))
    best.sort(key=lambda x: -x[0])
    return best[:2]


def main():
    for n in map(int, sys.argv[1:]):
        seed_p = next(D.glob(f"phieu-{n}-cd{n}-*.json"))
        seed = json.loads(seed_p.read_text())
        uu = {sid for r in TM[n - 1]["rows"] for sid in r.get("source_refs", [])}
        p = PRE / f"p{n}"
        (p / "anh-goc").mkdir(parents=True, exist_ok=True)
        (p / "anh-pdf").mkdir(parents=True, exist_ok=True)
        khoi = []
        for st in seed["stages"]:
            for b in st.get("blocks", []):
                if b.get("type") == "problem":
                    lab, de, lg = b["label"], b["statement"], b.get("solution", "")
                elif b.get("type") == "noted" and b.get("variant") == "example":
                    m = re.match(r"\\textbf\{(Ví dụ \d+\.)\}", b["text"])
                    lab = m.group(1) if m else "Ví dụ ?"
                    de, _, lg = b["text"].partition("Lời giải}")
                else:
                    continue
                cand = khop(de, uu)
                goc = []
                for sc, bb in cand:
                    anh = bb.get("anh") or ""
                    ten = ""
                    src = REPO / anh if anh else None
                    if src and not src.exists():
                        src = REPO / "storage/gemini/vao10-hn" / anh
                    if src and src.exists():
                        ten = f"goc-{bb['id']}-{src.stem}.png"
                        shutil.copy2(src, p / "anh-goc" / ten)
                    goc.append({"id": bb["id"], "do_khop": round(sc, 2), "nguon": bb["nguon"],
                                "de_goc": bb["de"], "anh_de_goc": ten})
                khoi.append({"label": lab, "tier": b.get("tier", "vi_du"), "khoi": b["type"],
                             "de_seed": de, "loi_giai_seed": lg, "de_goc_ung_vien": goc})
        (p / "khoi.json").write_text(json.dumps(khoi, ensure_ascii=False, indent=1))
        for pdf in sorted((OUT / seed_p.stem).glob("*.pdf")):
            if "Slide" in pdf.name:
                continue
            loai = pdf.stem.rsplit("-", 2)[-2] + "-" + pdf.stem.rsplit("-", 1)[-1]
            subprocess.run(["pdftoppm", "-r", "80", "-png", str(pdf), str(p / "anh-pdf" / loai)], check=True)
        print(n, seed_p.name, len(khoi), "khối")
        for k in khoi:
            print("  ", k["label"], k["tier"], [(g["id"], g["do_khop"], bool(g["anh_de_goc"])) for g in k["de_goc_ung_vien"]])


main()
