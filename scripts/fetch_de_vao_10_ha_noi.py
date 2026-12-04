#!/usr/bin/env python3
"""Tải toàn bộ đề thi vào 10, đề thi thử, đề KSCL & tuyển tập Vào 10 HÀ NỘI (2025–2026).

Nguồn quét tự động (đa nguồn):
  1. thcs.toanmath.com (toàn bộ sitemap):
     • Đề chính thức vào 10 Hà Nội cuối năm học 2025–2026 (thi 5–6/2026: Sở HN, KHTN, KHXH&NV)
     • Đề ghi rõ Thi thử vào 10 / KSCL thi vào 10 năm học 2025–2026 (cả Đại trà & Chuyên)
     • Đề Khảo sát chất lượng Toán 9 Hà Nội HK2 (tháng 1–5/2026) & HK1 (tháng 8–12/2025)
     • Đề Kiểm tra HK2 Toán 9 Hà Nội 2025–2026 (ra đúng cấu trúc 5 bài 120′ đề Vào 10 của Sở)
     • Toàn bộ đề Chính thức + Thi thử + KSCL 30 Phòng GD&ĐT Quận/Huyện phục vụ kỳ thi tuyển sinh
       vào lớp 10 mang nhãn "năm học 2025–2026" (thi tháng 6/2025)
  2. mathexpress.vn (CLB Toán Bồi dưỡng Hà Nội — tải từ các link Google Drive công khai, tự khử trùng
     SHA-256 với kho ToanMath): bổ sung Đề chính thức & thi thử Chuyên ĐHSP 2026, Bộ đề minh họa các
     trường THPT Chuyên Hà Nội 2026, và các Tuyển tập đề KSCL / minh họa Vào 10 Hà Nội kèm lời giải.

Dùng:
    .venv/bin/python scripts/fetch_de_vao_10_ha_noi.py
    .venv/bin/python scripts/fetch_de_vao_10_ha_noi.py --moi
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import http.client
import json
from pathlib import Path
import re
import shutil
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.fetch_de_thi_khoi import HOST, UA, quet_sitemap  # noqa: E402

OUT_ROOT = ROOT / "inputs" / "refs" / "de-thi" / "lop-9" / "vao-10-ha-noi-2025-2026"
SEEDS_VAO_10 = ROOT / "inputs" / "seeds" / "lop-9" / "de-thi-vao-10"
EXISTING_DIRS = (
    ROOT / "inputs" / "refs" / "de-thi" / "lop-9" / "thi-thu-vao-10",
    ROOT / "inputs" / "refs" / "de-thi" / "lop-9" / "de-cuoi-ki-2",
    SEEDS_VAO_10 / "de-thi-thu-ha-noi",
)

_URL_RE = re.compile(r"/(\d{4})/(\d{2})/([^/]+)\.html$")
_OTHER_GRADE = re.compile(r"toan-[678](?:-|$)")
_DE_CUONG_HK1 = re.compile(
    r"de-(?:cuong|giua|cuoi|kiem-tra-(?:giua|cuoi))|hoc-ki-1|hoc-ky-1|on-tap-(?:giua|cuoi|hk)"
)
_CUOI_HK2 = re.compile(r"de-(?:cuoi-)?hoc-k[iy]-2-toan-9|de-cuoi-k[iy]-2-toan-9")
_HSG_CLB = re.compile(r"hoc-sinh-gioi|hsg|doi-tuyen|clb-toan|olympic|violympic")


def _is_chuyen_math(slug: str) -> bool:
    """Phân biệt đề Toán CHUYÊN (vòng 2 / môn Toán chuyên) với đề Toán CHUNG của trường chuyên."""
    if "toan-chung" in slug or "de-chung" in slug or "vong-1" in slug or "chuyen-khxhnv" in slug:
        return False
    if "cum-chuyen-mon" in slug:
        return False
    return any(
        k in slug
        for k in (
            "mon-toan-chuyen",
            "chuyen-mon-toan",
            "toan-chuyen",
            "vong-2-nam",
            "vong-2-dot",
            "chuyen-dot-2",
        )
    )


def classify_url(url: str) -> tuple[str, str] | None:
    """Trả (nhóm_thư_mục, slug) nếu URL thuộc bộ đề Vào 10 / Thi thử / KSCL Hà Nội."""
    if "ha-noi" not in url:
        return None
    m = _URL_RE.search(url)
    if not m:
        return None
    yr, mo, slug = int(m.group(1)), int(m.group(2)), m.group(3)
    if _OTHER_GRADE.search(slug) or _HSG_CLB.search(slug):
        return None

    is_tuyen_sinh_chinh_thuc = slug.startswith("de-tuyen-sinh-lop-10") or slug.startswith(
        "de-thi-vao-lop-10"
    )
    is_explicit_vao10 = any(
        k in slug
        for k in ("vao-10", "vao-lop-10", "tuyen-sinh-lop-10", "tuyen-sinh-vao-lop-10")
    )
    is_ks_toan9 = any(
        k in slug
        for k in (
            "de-khao-sat",
            "de-kscl",
            "de-kiem-tra-khao-sat",
            "de-kiem-tra-kscl",
            "de-kiem-tra-lan-",
            "de-thi-thu-lan-",
        )
    ) and ("toan-9" in slug)
    is_ck2_toan9 = bool(_CUOI_HK2.search(slug))

    if _DE_CUONG_HK1.search(slug) and not is_explicit_vao10 and not is_ck2_toan9:
        return None

    # 1. Năm học 2025–2026 (đăng 08/2025 → 07/2026)
    if (yr == 2025 and mo >= 8) or (yr == 2026 and mo <= 7):
        if is_tuyen_sinh_chinh_thuc:
            return ("1-de-chinh-thuc-nam-hoc-2025-2026", slug)
        if is_explicit_vao10:
            sub = "chuyen" if _is_chuyen_math(slug) else "dai-tra"
            return (f"2-thi-thu-vao-10-nam-hoc-2025-2026/{sub}", slug)
        if is_ks_toan9 and yr == 2026 and 1 <= mo <= 6:
            if _is_chuyen_math(slug):
                return ("2-thi-thu-vao-10-nam-hoc-2025-2026/chuyen", slug)
            return ("3-khao-sat-toan-9-hk2-2025-2026", slug)
        if is_ck2_toan9 and yr == 2026:
            return ("3b-cuoi-hk2-cau-truc-vao-10-2025-2026", slug)
        if is_ks_toan9 and yr == 2025 and 8 <= mo <= 12:
            return ("3c-khao-sat-toan-9-hk1-2025-2026", slug)
        return None

    # 2. Kỳ tuyển sinh vào 10 mang nhãn "năm học 2025–2026" (thi tháng 6/2025, đăng 08/2024 → 07/2025)
    if (yr == 2024 and mo >= 8) or (yr == 2025 and mo <= 7):
        if is_tuyen_sinh_chinh_thuc or "de-minh-hoa-tuyen-sinh-lop-10" in slug:
            return ("4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/de-chinh-thuc", slug)
        if is_explicit_vao10:
            sub = "thi-thu-chuyen" if _is_chuyen_math(slug) else "thi-thu-dai-tra"
            return (f"4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/{sub}", slug)
        # KSCL Toán 9 HK2 năm học 2024–2025 của 30 Phòng GD&ĐT Quận/Huyện & trường Hà Nội (tháng 1–6/2025)
        if is_ks_toan9 and yr == 2025 and 1 <= mo <= 6 and not _is_chuyen_math(slug):
            return ("4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/kscl-quan-huyen-truong", slug)
        return None

    return None


def _http_get(url: str, timeout: int = 60) -> tuple[bytes, dict[str, str]]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                hdrs = {k.lower(): v for k, v in resp.headers.items()}
                return resp.read(), hdrs
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 404):
                return b"", {}
            time.sleep(1 + attempt)
        except (http.client.IncompleteRead, urllib.error.URLError, TimeoutError, OSError):
            time.sleep(1 + attempt)
    return b"", {}


def _download_toanmath(slug: str, dest: Path) -> tuple[str, int]:
    if dest.exists() and dest.stat().st_size > 1000 and dest.read_bytes()[:4] == b"%PDF":
        return ("EXIST", dest.stat().st_size)

    for local_dir in EXISTING_DIRS:
        cand = local_dir / f"{slug}.pdf"
        if cand.exists() and cand.stat().st_size > 1000 and cand.read_bytes()[:4] == b"%PDF":
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(cand, dest)
            return ("LOCAL", dest.stat().st_size)

    data, _ = _http_get(f"{HOST}/thcs-pdf/{slug}.pdf?v=1")
    if data and data[:4] == b"%PDF":
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        return ("OK", len(data))
    return ("FAIL", 0)


def _slugify(name: str) -> str:
    s = unicodedata.normalize("NFD", name.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = re.sub(r"\.pdf$", "", s)
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")


def _discover_mathexpress_drive_ids() -> list[tuple[str, str]]:
    """Quét các bài tổng hợp Toán 9 / Vào 10 Hà Nội 2025–2026 trên mathexpress.vn lấy Google Drive IDs."""
    raw, _ = _http_get("https://mathexpress.vn/post-sitemap.xml", timeout=30)
    if not raw:
        return []
    mx_urls = re.findall(r"<loc>([^<]+)</loc>", raw.decode("utf-8", "ignore"))
    skip = (
        "lop-6",
        "khoi-5",
        "khoi-2",
        "tot-nghiep-thpt",
        "lop-10-quy-tac",
        "viet-duc",
        "chon-hoc-sinh-gioi",
        "danh-sach-phong-thi",
        "danh-sach-hoc-sinh",
        "hoc-ky-1-mon-toan-khoi-9-nam-hoc-2024-2025",
    )
    posts = [
        u
        for u in mx_urls
        if any(k in u for k in ("toan-9", "khoi-9", "vao-10", "vao-lop-10", "lop-10"))
        and any(y in u for y in ("2025", "2026"))
        and not any(x in u for x in skip)
    ]
    found: dict[str, str] = {}
    for u in posts:
        html_bytes, _ = _http_get(u, timeout=20)
        if not html_bytes:
            continue
        page = html_bytes.decode("utf-8", "ignore")
        for fid in re.findall(r"drive\.google\.com/file/d/([a-zA-Z0-9_-]+)", page):
            found.setdefault(fid, u)
    return list(found.items())


def _download_gdrive_public(
    fid: str, post_url: str, out_dir: Path, known_hashes: set[str]
) -> dict | None:
    url = f"https://drive.google.com/uc?export=download&id={fid}"
    data, hdrs = _http_get(url, timeout=60)
    if not data or data[:4] != b"%PDF":
        return None
    sha = hashlib.sha256(data).hexdigest()
    if sha in known_hashes:
        return {"status": "DUP", "fid": fid}
    cd = hdrs.get("content-disposition", "")
    m_utf8 = re.search(r"filename\*=UTF-8''([^;\r\n]+)", cd, re.I)
    m_plain = re.search(r'filename="?([^";\r\n]+)"?', cd, re.I)
    if m_utf8:
        orig_name = urllib.parse.unquote(m_utf8.group(1).strip('"'))
    elif m_plain:
        raw_fn = m_plain.group(1)
        try:
            orig_name = raw_fn.encode("latin-1").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            try:
                orig_name = raw_fn.encode("cp1252").decode("utf-8")
            except (UnicodeEncodeError, UnicodeDecodeError):
                orig_name = raw_fn
    else:
        orig_name = f"mathexpress-{fid}"
    slug = _slugify(orig_name) or f"mathexpress-{fid.lower()}"
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / f"{slug}.pdf"
    if dest.exists() and dest.read_bytes() != data:
        dest = out_dir / f"{slug}-{fid[:6].lower()}.pdf"
    dest.write_bytes(data)
    return {
        "status": "OK",
        "sha": sha,
        "slug": dest.stem,
        "orig_name": orig_name,
        "url": post_url,
        "drive_id": fid,
        "file": str(dest.relative_to(ROOT)),
        "bytes": len(data),
    }


def _copy_official_extras() -> list[dict]:
    extras = []
    src = SEEDS_VAO_10 / "dap-an-thang-diem-CHINH-THUC-so-gddt-ha-noi-2025.pdf"
    if src.exists():
        dst = (
            OUT_ROOT
            / "4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025"
            / "de-chinh-thuc"
            / src.name
        )
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(src, dst)
        extras.append(
            {
                "category": "4-ky-tuyen-sinh-2025-2026-thi-thang-6-2025/de-chinh-thuc",
                "slug": src.stem,
                "url": "https://hanoi.edu.vn",
                "file": str(dst.relative_to(ROOT)),
                "status": "LOCAL",
                "bytes": dst.stat().st_size,
            }
        )
    return extras


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--moi", action="store_true", help="quét lại sitemap từ máy chủ")
    ap.add_argument("--workers", type=int, default=8, help="số luồng tải song song")
    args = ap.parse_args(argv[1:])

    print("▶ 1/2: Quét sitemap thcs.toanmath.com…", flush=True)
    urls = quet_sitemap(dung_cache=not args.moi)

    tasks: list[tuple[str, str, str]] = []
    seen_slugs: set[str] = set()
    for u in sorted(urls):
        res = classify_url(u)
        if not res:
            continue
        cat, slug = res
        if slug in seen_slugs:
            continue
        seen_slugs.add(slug)
        tasks.append((cat, slug, u))

    print(f"  → {len(tasks)} đề Hà Nội trên ToanMath. Đang đồng bộ…", flush=True)
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    records: list[dict] = []
    fails: list[tuple[str, str, str]] = []
    known_hashes: set[str] = set()

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        fut_map = {
            pool.submit(_download_toanmath, slug, OUT_ROOT / cat / f"{slug}.pdf"): (cat, slug, u)
            for cat, slug, u in tasks
        }
        for fut in as_completed(fut_map):
            cat, slug, u = fut_map[fut]
            status, size = fut.result()
            dest = OUT_ROOT / cat / f"{slug}.pdf"
            if status in ("OK", "EXIST", "LOCAL") and dest.exists():
                known_hashes.add(hashlib.sha256(dest.read_bytes()).hexdigest())
                records.append(
                    {
                        "category": cat,
                        "slug": slug,
                        "url": u,
                        "file": str(dest.relative_to(ROOT)),
                        "status": status,
                        "bytes": size,
                    }
                )
            else:
                fails.append((status, slug, u))

    records.extend(_copy_official_extras())

    print("▶ 2/2: Quét thêm tuyển tập & đề trường Hà Nội 2025–2026 trên mathexpress.vn…", flush=True)
    mx_items = _discover_mathexpress_drive_ids()
    mx_cat = "5-mathexpress-bo-sung-va-tuyen-tap"
    mx_dir = OUT_ROOT / mx_cat
    # Nếu chạy lại, tránh tự đánh dấu DUP chính file trong thư mục 5
    if mx_dir.exists():
        shutil.rmtree(mx_dir)
    mx_added, mx_dup = 0, 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [
            pool.submit(_download_gdrive_public, fid, post_url, mx_dir, set(known_hashes))
            for fid, post_url in mx_items
        ]
        for fut in as_completed(futs):
            res = fut.result()
            if not res:
                continue
            if res["status"] == "DUP":
                mx_dup += 1
                continue
            if res["sha"] in known_hashes:
                Path(ROOT / res["file"]).unlink(missing_ok=True)
                mx_dup += 1
                continue
            known_hashes.add(res["sha"])
            mx_added += 1
            records.append(
                {
                    "category": mx_cat,
                    "slug": res["slug"],
                    "orig_name": res["orig_name"],
                    "url": res["url"],
                    "drive_id": res["drive_id"],
                    "file": res["file"],
                    "status": "OK",
                    "bytes": res["bytes"],
                }
            )
    print(f"  → MathExpress: thêm {mx_added} file PDF mới (bỏ qua {mx_dup} file trùng với ToanMath).", flush=True)

    records.sort(key=lambda r: (r["category"], r["slug"]))
    by_cat: dict[str, int] = {}
    for r in records:
        by_cat[r["category"]] = by_cat.get(r["category"], 0) + 1

    manifest = {
        "_mo_ta": (
            "Kho tổng hợp đề thi vào 10, đề thi thử, đề KSCL & tuyển tập Vào 10 Hà Nội (2025–2026) "
            "từ ToanMath + MathExpress + Sở GD&ĐT Hà Nội."
        ),
        "tong_so_file": len(records),
        "thong_ke_nhom": by_cat,
        "khong_tai_duoc": [{"status": st, "slug": sl, "url": u} for st, sl, u in fails],
        "danh_sach": records,
    }
    (OUT_ROOT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print("\n=== TỔNG KẾT KHO ĐỀ HÀ NỘI ===", flush=True)
    for cat, cnt in sorted(by_cat.items()):
        print(f"  • {cat}: {cnt} file", flush=True)
    print(
        f"  ⇒ Tổng cộng: {len(records)} file PDF ({sum(r['bytes'] for r in records)/1e6:.1f} MB)",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
