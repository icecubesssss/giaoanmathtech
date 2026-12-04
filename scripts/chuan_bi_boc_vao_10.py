#!/usr/bin/env python3
"""Tiền xử lý kho đề Vào 10 Hà Nội: khử trùng với Sheet cũ, tách trang ĐỀ (bỏ HDC), xuất ảnh PNG & chia lô.

Đầu vào:
  • inputs/refs/de-thi/lop-9/vao-10-ha-noi-2025-2026/manifest.json
  • inputs/refs/ngan-hang-sheet/lop-9/doi-soat-inputs.csv (loại mọi file MD5/stem đã quét trên Sheet)

Đầu ra (nằm trong storage/gemini/vao10-hn/ — đã được .gitignore bỏ qua file tạm):
  • storage/gemini/vao10-hn/anh/<ma_de>/trang-1.png, trang-2.png, ...
  • storage/gemini/vao10-hn/ds_de.json   — danh sách đề sạch + metadata nguồn
  • storage/gemini/vao10-hn/ds_lo.json   — chia cụm (mặc định 7 đề/lô) để workflow chạy song song

Dùng:
    .venv/bin/python scripts/chuan_bi_boc_vao_10.py
    .venv/bin/python scripts/chuan_bi_boc_vao_10.py --co-lo 7 --dpi 130
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "inputs" / "refs" / "de-thi" / "lop-9" / "vao-10-ha-noi-2025-2026" / "manifest.json"
DOI_SOAT_CSV = ROOT / "inputs" / "refs" / "ngan-hang-sheet" / "lop-9" / "doi-soat-inputs.csv"
WORK_DIR = ROOT / "storage" / "gemini" / "vao10-hn"
ANH_DIR = WORK_DIR / "anh"

KEEP_CATEGORIES = {
    "1-de-chinh-thuc-nam-hoc-2025-2026",
    "2-thi-thu-vao-10-nam-hoc-2025-2026/dai-tra",
    "3-khao-sat-toan-9-hk2-2025-2026",
    "3b-cuoi-hk2-cau-truc-vao-10-2025-2026",
    "4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/de-chinh-thuc",
    "4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/thi-thu-dai-tra",
    "4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/kscl-quan-huyen-truong",
    "5-mathexpress-bo-sung-va-tuyen-tap",
}

_HDC_HEADER = re.compile(
    r"HƯỚNG\s*DẪN\s*CHẤM|ĐÁP\s*ÁN\s*(?:VÀ|[-–])\s*(?:THANG\s*ĐIỂM|BIỂU\s*ĐIỂM)|"
    r"BIỂU\s*ĐIỂM\s*CHẤM|HƯỚNG\s*DẪN\s*GIẢI\s*CHI\s*TIẾT|LỜI\s*GIẢI\s*CHI\s*TIẾT",
    re.I,
)
_HET_MARKER = re.compile(r"(?:^|\n)\s*[-–—*]*\s*HẾT\s*[-–—*]*\s*(?:\n|$)", re.I)


def _load_already_scanned() -> tuple[set[str], set[str]]:
    md5s: set[str] = set()
    stems: set[str] = set()
    if not DOI_SOAT_CSV.exists():
        return md5s, stems
    with open(DOI_SOAT_CSV, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row.get("Trạng thái") == "Đã quét" and row.get("MD5"):
                md5s.add(row["MD5"].strip())
                stems.add(Path(row["Đường dẫn"]).stem)
    return md5s, stems


def _pdf_page_count(pdf_path: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    return 1


def _detect_exam_pages(pdf_path: Path, total_pages: int) -> tuple[int, str]:
    """Xác định trang cuối của phần ĐỀ (loại bỏ các trang Hướng dẫn chấm / Đáp án phía sau)."""
    if total_pages <= 2:
        return total_pages, "ngan_1_2_trang"

    page_texts: list[str] = []
    has_text_layer = False
    for p in range(1, min(total_pages, 12) + 1):
        txt = subprocess.run(
            ["pdftotext", "-f", str(p), "-l", str(p), str(pdf_path), "-"],
            capture_output=True,
        ).stdout.decode("utf-8", "ignore")
        if len(re.sub(r"\s+", "", txt)) >= 80:
            has_text_layer = True
        page_texts.append(txt)

    if not has_text_layer:
        # Đề scan ảnh thuần: đề Vào 10 / KSCL 5 bài tự luận luôn gói gọn trong 1–3 trang đầu (lấy tối đa 4 trang cho an toàn)
        return min(total_pages, 4), "scan_anh_lay_toi_da_4_trang"

    # Tìm trang đầu tiên bắt đầu phần Hướng dẫn chấm / Đáp án hoặc ngay sau chữ --- HẾT ---
    for idx, txt in enumerate(page_texts):
        p_num = idx + 1
        top_chunk = "\n".join(txt.splitlines()[:18])
        if p_num >= 2 and _HDC_HEADER.search(top_chunk):
            return p_num - 1, f"cat_truoc_hdc_trang_{p_num}"
        if _HET_MARKER.search(txt):
            # Kiểm tra trang kế tiếp có phải HDC / Đáp án không
            if p_num < len(page_texts):
                next_top = "\n".join(page_texts[p_num].splitlines()[:20])
                if _HDC_HEADER.search(next_top) or re.search(r"Câu\s*[1I].*0[.,]\d+\s*đ", next_top, re.I):
                    return p_num, f"cat_tai_het_trang_{p_num}"
            elif p_num == total_pages:
                return p_num, "het_cuoi_file"

    return min(total_pages, 4), "gioi_han_4_trang_dau"


def _human_source_info(slug: str, category: str, orig_name: str = "") -> tuple[str, str, int]:
    """Suy ra (Tên nguồn chuẩn dễ đọc, Loại nguồn cột W, Năm đầu của năm học)."""
    if "1-de-chinh-thuc" in category or "de-chinh-thuc" in category:
        loai_nguon = "Đề chính thức Vào 10 HN"
    elif "3b-cuoi-hk2" in category or "cuoi-hoc-ki-2" in slug:
        loai_nguon = "Đề Cuối HK2 Toán 9 HN"
    elif "khao-sat" in category or "kscl" in category or "khao-sat" in slug or "kscl" in slug:
        loai_nguon = "Đề KSCL Toán 9 HN"
    else:
        loai_nguon = "Đề thi thử Vào 10 HN"

    m_nam2 = re.search(r"nam-(?:hoc-)?(20\d\d)-(20\d\d)", slug)
    m_nam1 = re.search(r"nam-(20\d\d)", slug)
    if m_nam2:
        nam_hoc = f"{m_nam2.group(1)}–{m_nam2.group(2)}"
        nam_dau = int(m_nam2.group(1))
    elif m_nam1:
        y = int(m_nam1.group(1))
        nam_dau = y - 1
        nam_hoc = f"{y - 1}–{y}"
    elif "2025-2026" in category and "thi-thang-6-2025" not in category:
        nam_dau = 2025
        nam_hoc = "2025–2026"
    else:
        nam_dau = 2024
        nam_hoc = "2024–2025"

    # Rút tên đơn vị (trường / phường / xã / phòng GD&ĐT / sở)
    m_dv = re.search(
        r"(so-gddt-.+|phong-gddt-.+|phuong-.+|xa-.+|cum-.+|lien-truong-.+|truong-.+?)(?:-ha-noi.*)?$",
        slug,
    )
    dv_raw = m_dv.group(1) if m_dv else (orig_name or slug)
    dv = (
        dv_raw.replace("so-gddt", "Sở GD&ĐT")
        .replace("phong-gddt", "PGD&ĐT")
        .replace("truong-thcs-thpt", "THCS&THPT")
        .replace("truong-thpt-chuyen", "THPT Chuyên")
        .replace("truong-chuyen", "THPT Chuyên")
        .replace("truong-thpt", "THPT")
        .replace("truong-thcs", "THCS")
        .replace("truong-", "Trường ")
        .replace("phuong-", "Phường ")
        .replace("xa-", "Xã ")
        .replace("cum-chuyen-mon-so-", "Cụm CM số ")
        .replace("cum-truong-thcs-quan-", "Cụm THCS Quận ")
        .replace("cum-thcs-cong-lap", "Cụm THCS Công lập")
        .replace("lien-truong-thcs", "Liên trường THCS")
        .replace("-", " ")
    )
    dv = " ".join(w.capitalize() if w.islower() else w for w in dv.split())

    lan_m = re.search(r"(?:lan|dot)-(\d+)", slug)
    thang_m = re.search(r"thang-0?(\d+)", slug)
    phu = []
    if lan_m:
        phu.append(f"Lần {lan_m.group(1)}")
    if thang_m:
        phu.append(f"Tháng {thang_m.group(1)}")
    phu_str = f" ({', '.join(phu)})" if phu else ""

    nguon_ten = f"{loai_nguon}{phu_str} — {dv} Hà Nội ({nam_hoc})"
    return nguon_ten, loai_nguon, nam_dau


def _render_exam_pngs(item: dict, dpi: int) -> dict:
    pdf_path = ROOT / item["file"]
    total_pages = _pdf_page_count(pdf_path)
    exam_pages, cut_reason = _detect_exam_pages(pdf_path, total_pages)
    out_dir = ANH_DIR / item["ma_de"]
    out_dir.mkdir(parents=True, exist_ok=True)

    png_files: list[str] = []
    for p in range(1, exam_pages + 1):
        target = out_dir / f"trang-{p}.png"
        if not target.exists() or target.stat().st_size < 1000:
            subprocess.run(
                [
                    "pdftoppm",
                    "-png",
                    "-r",
                    str(dpi),
                    "-f",
                    str(p),
                    "-l",
                    str(p),
                    "-singlefile",
                    str(pdf_path),
                    str(target.with_suffix("")),
                ],
                capture_output=True,
                check=True,
            )
        if target.exists():
            png_files.append(str(target.relative_to(ROOT)))

    return {
        **item,
        "tong_trang_pdf": total_pages,
        "so_trang_de": len(png_files),
        "ly_do_cat_trang": cut_reason,
        "anh_trang_de": png_files,
    }


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--co-lo", type=int, default=7, help="số đề mỗi lô giao 1 subagent (mặc định 7)")
    ap.add_argument("--dpi", type=int, default=130, help="độ phân giải ảnh PNG (mặc định 130)")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args(argv[1:])

    da_quet_md5, da_quet_stem = _load_already_scanned()
    man = json.loads(MANIFEST.read_text(encoding="utf-8"))

    candidates: list[dict] = []
    skipped_dup = 0
    for r in man["danh_sach"]:
        cat = r["category"]
        slug = r["slug"]
        if cat not in KEEP_CATEGORIES:
            continue
        if any(
            k in slug
            for k in (
                "mon-toan-chuyen",
                "toan-chuyen",
                "vong-2",
                "dap-an-thang-diem",
                "thang-9-nam-2025",
            )
        ):
            continue
        if slug.startswith("bo-de-") or "he-thong-de-minh-hoa" in slug or "tuyen-tap-" in slug:
            continue
        p = ROOT / r["file"]
        md5 = hashlib.md5(p.read_bytes()).hexdigest()
        if md5 in da_quet_md5 or slug in da_quet_stem:
            skipped_dup += 1
            continue
        nguon_ten, loai_nguon, nam_dau = _human_source_info(slug, cat, r.get("orig_name", ""))
        candidates.append(
            {
                "slug": slug,
                "category": cat,
                "file": r["file"],
                "md5": md5,
                "nguon_ten": nguon_ten,
                "loai_nguon": loai_nguon,
                "nam_dau": nam_dau,
            }
        )

    candidates.sort(key=lambda x: (x["category"], x["slug"]))
    for idx, c in enumerate(candidates, 1):
        c["ma_de"] = f"v10-{idx:03d}"

    print(
        f"▶ Chọn được {len(candidates)} đề lẻ Đại trà mới (đã loại {skipped_dup} đề trùng trên Sheet cũ).",
        flush=True,
    )
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    (WORK_DIR / "ban-ghi").mkdir(parents=True, exist_ok=True)

    processed: list[dict] = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(_render_exam_pngs, c, args.dpi): c["ma_de"] for c in candidates}
        for fut in as_completed(futs):
            processed.append(fut.result())

    processed.sort(key=lambda x: x["ma_de"])
    tong_pdf = sum(x["tong_trang_pdf"] for x in processed)
    tong_anh = sum(x["so_trang_de"] for x in processed)

    batches: list[dict] = []
    for i in range(0, len(processed), args.co_lo):
        chunk = processed[i : i + args.co_lo]
        lo_id = f"lo-{(i // args.co_lo) + 1:02d}"
        batches.append(
            {
                "lo_id": lo_id,
                "so_de": len(chunk),
                "so_anh": sum(x["so_trang_de"] for x in chunk),
                "out_json": f"storage/gemini/vao10-hn/ban-ghi/{lo_id}.json",
                "de": chunk,
            }
        )

    (WORK_DIR / "ds_de.json").write_text(
        json.dumps(processed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (WORK_DIR / "ds_lo.json").write_text(
        json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        f"✓ Đã xuất {tong_anh} ảnh trang ĐỀ (cắt gọn từ {tong_pdf} trang PDF gốc — tiết kiệm "
        f"{100 * (1 - tong_anh / max(tong_pdf, 1)):.1f}% số trang!).",
        flush=True,
    )
    print(f"✓ Đã chia thành {len(batches)} lô ({args.co_lo} đề/lô) tại storage/gemini/vao10-hn/ds_lo.json", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
