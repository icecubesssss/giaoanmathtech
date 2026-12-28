#!/usr/bin/env python3
"""Dựng dữ liệu cho trang "Cổng chấm thi thử vào 10" (Claude artifact).

Đọc:
  - inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-XX/*.json   (đề + đáp án/barem từng bài)
  - inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/spec-20-de.json (mã kỹ thuật T-xx từng vị trí)
  - inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json   (bài trong 12 chuyên đề, gắn [T-xx])
  - inputs/refs/ngan-hang-sheet/lop-9/on-thi-vao-10/phan-dang-y.json (tên kỹ thuật, dạng)
  - Drive (thư mục đồng bộ) để lấy file-id PDF qua xattr com.google.drivefs.item-id#S

Ghi: storage/artifacts/cong-thi-thu-vao-10/data/{kho.json, de-01.json … de-20.json}
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BO = ROOT / "inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10"
TM = ROOT / "inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json"
PDY = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/on-thi-vao-10/phan-dang-y.json"
DRIVE = Path.home() / "Library/CloudStorage/GoogleDrive-thaitd.mathtech@gmail.com/My Drive/giaoanmathtech/Lop 9 2026-2027"
OUT = ROOT / "storage/artifacts/cong-thi-thu-vao-10/data"


def drive_id(p: Path) -> str:
    try:
        r = subprocess.run(["xattr", "-p", "com.google.drivefs.item-id#S", str(p)],
                           capture_output=True, text=True, check=True)
        return r.stdout.strip()
    except Exception:
        return ""


def link(p: Path | None) -> str:
    if not p or not p.exists():
        return ""
    i = drive_id(p)
    return f"https://drive.google.com/file/d/{i}/view" if i else ""


def find_pdf(folder: Path, suffix: str) -> Path | None:
    if not folder.exists():
        return None
    for f in folder.glob(f"*{suffix}.pdf"):
        if "Ma-tran" not in f.name:
            return f
    return None


def num(s: str) -> float:
    return float(s.replace(",", ".").strip())


num_ = num


def slot_of(c: str) -> str:
    for s in ["I.1", "I.2", "III.1", "III.2", "III.3", "IV.1", "IV.2", "II", "V"]:
        if c == s or c.startswith(s):
            return s
    return c


def kt_for(c: str, slot: str, kts: list[str]) -> list[str]:
    """Gán mã kỹ thuật cho từng ý trong một vị trí của đề."""
    tail = c[len(slot):].lstrip(".")
    if slot == "II":
        rest = [k for k in kts if k != "T-09"]
        if tail.startswith("1"):
            return ["T-09"]
        if tail.startswith("2"):
            return rest[:1]
        if tail.startswith("3"):
            return rest[1:2]
        return kts
    if slot == "IV.1" and len(kts) == 2:
        return kts[:1] if tail.startswith("a") else kts[1:2]
    if slot == "IV.2":
        idx = {"a": 0, "b": 1, "c": 2}.get(tail[:1], -1)
        return kts[idx:idx + 1] if 0 <= idx < len(kts) else []
    return kts


ROW = re.compile(r"\n?\s*([IV]+(?:\.\d)?[a-d]?)\s*&\s*(.+?)\s*&\s*(NB|TH|VDC|VD)\s*&\s*([\d,]+)\s*&\s*(.*?)\\\\\s*\\hline")


def build_de(spec_de: dict) -> dict:
    so = spec_de["so_de"]
    d = BO / f"de-{so:02d}"
    de = json.loads((d / f"de-thi-thu-vao-10-so-{so:02d}.json").read_text())
    mt = json.loads((d / f"ma-tran-dap-an-de-thi-thu-vao-10-so-{so:02d}.json").read_text())
    table = mt["stages"][0]["blocks"][0]["text"]
    kt_slot = {c["vi_tri"]: c["kt_thuc_te"] for c in spec_de["cau"]}
    y = []
    for m in ROW.finditer(table):
        c, nd, muc, diem, nguon = m.groups()
        s = slot_of(c)
        y.append({"c": c, "nd": nd.strip(), "muc": muc, "diem": num(diem), "slot": s, "ng": nguon.strip(),
                  "kt": kt_for(c, s, kt_slot.get(s, []))})
    bai = []
    for st in de["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "problem":
                bai.append({"label": b.get("label", ""), "de": b.get("statement", ""),
                            "giai": b.get("solution", "")})

    buoc = {}
    for b in bai:
        roman = re.sub(r"^Bài\s*|\.$", "", b["label"].strip())
        parts = re.split(r"\\textbf\{(\d?[a-d]?)\)\s*\(\s*[\d,]+\s*đ\s*\)\}", b["giai"])
        segs = [(roman, parts[0])]
        so_y = ""
        for lab, txt in zip(parts[1::2], parts[2::2]):
            m = re.match(r"(\d?)([a-d]?)", lab)
            if m.group(1):
                so_y = m.group(1)
            segs.append((f"{roman}.{so_y}{m.group(2)}", txt))
        for code, txt in segs:
            pieces = re.split(r"\\hfill\s*\\textit\{\(\s*([\d,]+)\s*đ\s*\)\}", txt)
            for t, d in zip(pieces[0::2], pieces[1::2]):
                t = re.sub(r"^\s*(\[\[br\]\]\s*)+|(\s*\[\[br\]\])+\s*$", "", t).strip()
                buoc.setdefault(code, []).append({"t": t, "d": num_(d)})
    for i in y:
        st = buoc.get(i["c"], [])
        if st and abs(sum(s["d"] for s in st) - i["diem"]) < 1e-6:
            i["buoc"] = st
        else:
            print(f"⚠️ Đề {so:02d} ý {i['c']}: barem bước {sum(s['d'] for s in st)} ≠ {i['diem']} → chỉ tick Đúng/Sai cả ý")
    folder = next(iter(DRIVE.glob(f"Bo 20 de thi thu vao 10/{so:02d} - *")), None)
    tong = round(sum(i["diem"] for i in y), 2)
    return {"so": so, "ten": spec_de["tieu_de"], "chang": spec_de.get("chang_ten", ""),
            "tong": tong, "pdf": {"hs": link(find_pdf(folder, "Phieu-HS")) if folder else "",
                                  "gv": link(find_pdf(folder, "Dap-an-GV")) if folder else ""},
            "y": y, "bai": bai}


BAI = re.compile(r"\\textbf\{Bài (\d+)( \(BTVN\))?\.\}\s*\[([^\]]+)\]\s*(.*?)(?:\\textbf\{Đề:\}\s*(.*))?$", re.S)


def clean_tm(s: str) -> str:
    s = re.sub(r"\\textit\{\((?:KSCL|Thi thử|Đề)[^{}]*?\)\}\.?\s*$", "", s.strip())
    return s.strip()


def build_kho() -> dict:
    pdy = json.loads(PDY.read_text())
    tm = json.loads(TM.read_text())
    kt = {k: {"ten": v[1], "dang": v[0], "muc": v[2]} for k, v in pdy["kt_chi_tiet"].items()}
    dang = {k: v[0] for k, v in pdy["dang"].items()}
    cds = {}
    for ph in tm["phieu"]:
        code = ph["code"]
        n = int(code[2:])
        folder = next(iter(DRIVE.glob(f"C/Chuyen de on thi vao 10/CD-{n:02d} - *")), None)
        bai = []
        for r in ph["rows"]:
            text = r["dang"].split("\\newline")[-1].strip()
            m = BAI.search(text)
            if not m:
                continue
            so, btvn, tags, ten, de = m.groups()
            bai.append({"so": int(so), "btvn": bool(btvn) or bool(r.get("btvn")),
                        "kt": re.findall(r"T-\d+", tags), "ten": ten.strip().rstrip("."),
                        "de": clean_tm(de or "")})
        ten = re.sub(r"^CĐ \d+ — ", "", ph["title"])
        cds[code] = {"ten": ten, "bai": bai,
                     "pdf": {"hs": link(find_pdf(folder, "Phieu-HS")) if folder else "",
                             "btvn": link(find_pdf(folder, "Phieu-BTVN")) if folder else "",
                             "gv": link(find_pdf(folder, "Dap-an-GV")) if folder else ""}}
    return {"kt": kt, "dang": dang, "cd": cds}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    spec = json.loads((BO / "spec-20-de.json").read_text())
    ds = []
    for sd in spec["de"]:
        de = build_de(sd)
        (OUT / f"de-{de['so']:02d}.json").write_text(json.dumps(de, ensure_ascii=False))
        ds.append({"so": de["so"], "ten": de["ten"], "chang": de["chang"], "tong": de["tong"],
                   "so_y": len(de["y"]), "pdf": de["pdf"]})
        if abs(de["tong"] - 10) > 1e-6:
            print(f"⚠️ Đề {de['so']:02d}: tổng ma trận = {de['tong']} (≠ 10), {len(de['y'])} ý")
    kho = build_kho()
    kho["de"] = ds
    (OUT / "kho.json").write_text(json.dumps(kho, ensure_ascii=False))
    nb = sum(len(c["bai"]) for c in kho["cd"].values())
    print(f"20 đề → {OUT}; kho {len(kho['cd'])} CĐ, {nb} bài")
    miss = [c for c, v in kho["cd"].items() if not v["pdf"]["btvn"]]
    if miss:
        print("Thiếu link BTVN:", miss)


if __name__ == "__main__":
    main()
