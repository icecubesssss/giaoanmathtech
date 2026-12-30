#!/usr/bin/env python3
"""Chuẩn bị dữ liệu soát ch.IV 9C (30/12/2026) cho Gemini: mỗi phiếu một thư mục
storage/preview/soat-ch1-5-9c-3012/ch4/p<k>/ (kt/ cho đề kiểm tra):
  khoi.json   — mọi khối của seed (lý thuyết, ví dụ, bài) + đề gốc ngân hàng của từng bài
  anh-goc/    — ảnh trang đề gốc (render từ PDF nguồn ở trường "file" của bản ghi ngân hàng)
Chỉ ĐỌC seed / thuyết minh / ngân hàng.
    .venv/bin/python scripts/chuan_bi_soat_ch4_3012.py
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CH = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong"
PRE = REPO / "storage/preview/soat-ch1-5-9c-3012/ch4"
BG = {}
for f in glob.glob(str(REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-04/ban-ghi/*.json")):
    for b in json.load(open(f)):
        BG[b["id"]] = b

MAP = {
    1: {"Bài 1.": "gk1-m-v-lomonoxop-2024-TN4", "Bài 2.": "sgk-4.21", "Bài 3.": "sgk-4.24", "Bài 4.": "sgk-4.25",
        "Bài 5.": "sgk-b11-lt3", "Bài 6.": "gk1-phuc-loi-2024-4-2", "Bài 7.": "sgk-b11-lt5", "Ví dụ 1.": "gk1-ngoc-lam-2024-42",
        "Bài 8.": "gk1-phuc-loi-2024-4-1", "Ví dụ 2.": "gk1-hoang-hoa-tham-2025-III1", "Bài 9.": "gk1-phan-chu-trinh-2025-III1",
        "Ví dụ 3.": "gk1-le-quy-don-2024-IV1", "Bài 10.": "gk1-phu-chau-2025-III1", "Bài 11.": "tl-scan-sach--tr011-1",
        "Bài 12.": "cd9-tr082-4", "Bài 13.": "sgk-4.5", "Bài 14.": "sgk-4.6", "Bài 15.": "cd9-tr081-1", "Bài 16.": "sgk-4.1",
        "Bài 17.": "ctst9-tr064-3", "Bài 18.": "gk1-thanh-cong-2024-III1"},
    2: {"Bài 1.": "sgk-4.2", "Bài 2.": "cd9-tr084-1", "Bài 3.": "gk1-m-v-lomonoxop-2024-IV2", "Bài 4.": "gk1-giang-vo-2025-III",
        "Bài 5.": "sgk-4.16", "Ví dụ 1.": "sgk-b12-vd4", "Bài 6.": "gk1-ban-mai-school-2024-4-1", "Ví dụ 2.": "sgk-b12-lt1-1",
        "Bài 7.": "ck1-ba-dinh-2024-IV1", "Ví dụ 3.": "gk1-nghia-tan-2026-d2-III1", "Bài 8.": "ck1-hoang-liet-2025-41",
        "Bài 9.": "cd9-tr084-2", "Bài 10.": "gk1-ngoc-lam-2024-42", "Bài 11.": "gk1-ly-nam-de-2024-IV1",
        "Bài 12.": "tl-1-ti-so-lu-tr006-4", "Bài 13.": "gk1-bat-trang-2025-3-2", "Bài 14.": "ck1-chu-van-an-2024-IV1",
        "Bài 15.": "gk1-van-yen-2025-3"},
    3: {"Bài 1.": "sgk-4.22", "Bài 2.": "sgk-4.23", "Bài 3.": "de-thi-thu-ha-noi-nguyen-tat-thanh-2025-I2", "Bài 4.": "sgk-4.17",
        "Bài 5.": "gk1-thach-ban-2024-IV1", "Bài 6.": "gk1-nghia-tan-2026-d3-III2", "Ví dụ 1.": "gk1-nghia-tan-2024-IV",
        "Bài 7.": "gk1-ngoc-thuy-2025-IV2", "Ví dụ 2.": "gk1-chu-van-an-2024-42", "Bài 8.": "gk1-ngo-sy-lien-2024-d2-3-2",
        "Ví dụ 3.": "gk1-phan-dinh-giot-2024-4", "Bài 9.": "gk1-co-nhue-2-2025-III2", "Bài 10.": "cd9-tr093-2",
        "Bài 11.": "gk1-giang-vo-2024-IV", "Bài 12.": "gk1-ai-mo-2025-d1-IV1", "Bài 13.": "gk1-ngo-sy-lien-2024-d1-III1",
        "Bài 14.": "gk1-bat-trang-2025-3-2", "Bài 15.": "gk1-nguyen-cong-tru-2024-32"},
    4: {"Ví dụ 1.": "sgk-b11-vd3", "Bài 1.": "cd9-tr078-3", "Bài 2.": "ck1-cau-giay-2024-IV1", "Ví dụ 2.": "gk1-van-yen-2025-4",
        "Bài 3.": "gk1-chu-van-an-2024-42", "Bài 4.": "cd9-tr093-3", "Bài 5.": "sgk-4.3", "Bài 6.": "sgk-4.4", "Bài 7.": "sgk-4.7",
        "Bài 8.": "sgk-4.29", "Bài 9.": "gk1-ngo-sy-lien-2024-d1-III1", "Bài 10.": "tl-3-ung-dung-tr002-8",
        "Bài 11.": "gk1-bat-trang-2025-4"},
}

KT = [("Câu 1.", "ctst9-tr075-2"), ("Câu 2.", "ctst9-tr065-3"), ("Câu 3.", "sgk-b11-lt4"),
      ("Câu 4.", "ctst9-tr070-2"), ("Câu 5.", "tl-scan-sach--tr011-11"), ("Câu 6.", "ck1-phuong-ha-dong-2025-41"),
      ("a)", "gk1-thuc-nghiem-khgd-2026-IV"), ("b)", "gk1-thuc-nghiem-khgd-2026-IV"),
      ("c)", "gk1-thuc-nghiem-khgd-2026-IV"), ("Câu 8.", "gk1-van-phuc-2024-41")]


def anh(ref: str, wd: Path, da: dict) -> list[str]:
    b = BG.get(ref)
    if not b or not b.get("file"):
        return []
    m = re.search(r"tr\.PDF\s*(\d+)(?:\s*[–-]\s*(\d+))?", b.get("nguon", ""))
    if not m:
        return []
    a, z = int(m.group(1)), int(m.group(2) or m.group(1))
    ra = []
    for p in range(a, z + 1):
        key = (b["file"], p)
        if key not in da:
            ten = f"goc-{ref}-t{p}"
            subprocess.run(["pdftoppm", "-r", "100", "-png", "-f", str(p), "-l", str(p), "-singlefile",
                            str(REPO / b["file"]), str(wd / "anh-goc" / ten)], check=True)
            da[key] = ten + ".png"
        ra.append(da[key])
    return ra


def de_goc(refs, wd, da):
    out = []
    for r in refs:
        b = BG.get(r, {})
        out.append({"ma": r, "nguon": b.get("nguon", ""), "de_goc": b.get("de", ""), "anh_de_goc": anh(r, wd, da)})
    return out


def chuan(t: str) -> str:
    t = re.sub(r"\[\[nguon:[^\]]*\]\]|\\[a-zA-Z]+|[{}$\\^_]|\[\[br\]\]", " ", t)
    return re.sub(r"\s+", " ", t).lower()[:400]


def giong(a: str, b: str) -> float:
    import difflib
    return difflib.SequenceMatcher(None, a, b[:500]).ratio()


def khoi_seed(seed: dict) -> list[dict]:
    ks = []
    for st in seed["stages"]:
        for b in st.get("blocks", []):
            k = {"stage": st.get("title", ""), "type": b["type"]}
            if b["type"] == "problem":
                k.update(label=b["label"], tier=b.get("tier"), level=b.get("level"))
                for f in ("statement", "options", "answer", "solution", "figure", "hints"):
                    if b.get(f):
                        k[f] = b[f]
            else:
                lab = b.get("title") or b.get("type")
                m = re.match(r"\\textbf\{(Ví dụ \d+\.)\}", b.get("text", ""))
                if m:
                    lab = m.group(1)
                k.update(label=lab, variant=b.get("variant"))
                for f in ("text", "figure", "tikz"):
                    if b.get(f):
                        k[f] = b[f]
            ks.append(k)
    return ks


def main():
    tm = json.loads((CH / "thuyet-minh.json").read_text())
    for i, seed_p in enumerate(sorted(CH.glob("phieu-*.json")), 1):
        wd = PRE / f"p{i}"
        (wd / "anh-goc").mkdir(parents=True, exist_ok=True)
        seed = json.loads(seed_p.read_text())
        ks = khoi_seed(seed)
        rows = tm["phieu"][i - 1]["rows"]
        da = {}
        # Ghép bài ↔ đề gốc: bảng tay (Claude đọc từng bài đối chiếu thuyết minh; nhãn "Bài k." ở TM lệch seed ở P3, P4)
        for k in ks:
            if k.get("label") in MAP[i]:
                k["de_goc_ung_vien"] = de_goc([MAP[i][k["label"]]], wd, da)
        (wd / "khoi.json").write_text(json.dumps({"seed": str(seed_p.relative_to(REPO)), "khoi": ks},
                                                 ensure_ascii=False, indent=1))
        print(f"P{i}: {len(ks)} khối, {len(da)} ảnh gốc")
    # đề kiểm tra + đáp án
    wd = PRE / "kt"
    (wd / "anh-goc").mkdir(parents=True, exist_ok=True)
    de = json.loads((CH / "kiem-tra-chuong/de-kiem-tra-chuong-iv.json").read_text())
    da_an = json.loads((CH / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-iv.json").read_text())
    ks = khoi_seed(de)
    da = {}
    mp = dict(KT)
    for k in ks:
        if k.get("label") in mp:
            k["de_goc_ung_vien"] = de_goc([mp[k["label"]]], wd, da)
    (wd / "khoi.json").write_text(json.dumps({"seed": "kiem-tra-chuong/de-kiem-tra-chuong-iv.json", "khoi": ks,
                                              "dap_an_seed": "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-iv.json",
                                              "dap_an": khoi_seed(da_an)}, ensure_ascii=False, indent=1))
    print(f"KT: {len(ks)} khối, {len(da)} ảnh gốc")


main()
