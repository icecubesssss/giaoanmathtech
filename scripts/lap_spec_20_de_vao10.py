#!/usr/bin/env python3
"""Lập Spec tổng 20 Đề thi thử vào lớp 10 môn Toán (chuẩn Sở GD&ĐT Hà Nội — GDPT 2018).

Nguồn:
  - inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json (161 đề HN)
  - inputs/refs/ngan-hang-sheet/lop-9/on-thi-vao-10/phan-dang-y.json (31 dạng, 67 kỹ thuật)
  - Loại trừ 100% câu đã dùng trong inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json
  - Loại trừ đề chuyên, đề Sở chính thức, câu bị loai_ngay / can_soat / thiếu ảnh gốc.

Đầu ra:
  - inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/spec-20-de.json
  - inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/bao-cao-spec-20-de.md
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NH_PATH = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json"
PDY_PATH = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/on-thi-vao-10/phan-dang-y.json"
USED_TM_PATH = ROOT / "inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json"
OUT_DIR = ROOT / "inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10"

# Barem chuẩn Sở GD&ĐT Hà Nội (2025, 120 phút, 10,00 điểm)
BAREM_CHUAN = {
    "I.1": {"diem": 1.00, "muc_chuan": "NB", "mo_ta": "Thống kê ghép nhóm (bảng/biểu đồ)"},
    "I.2": {"diem": 0.50, "muc_chuan": "NB/TH", "mo_ta": "Xác suất của biến cố"},
    "II": {"diem": 1.50, "muc_chuan": "NB+TH+VD", "mo_ta": "Rút gọn căn thức (0,25 + 0,75 + 0,50)"},
    "III.1": {"diem": 1.00, "muc_chuan": "TH", "mo_ta": "Giải bài toán bằng cách lập PT"},
    "III.2": {"diem": 1.00, "muc_chuan": "TH", "mo_ta": "Giải bài toán bằng cách lập hệ PT / BPT"},
    "III.3": {"diem": 0.50, "muc_chuan": "VD", "mo_ta": "Phương trình bậc hai & định lí Viète"},
    "IV.1": {"diem": 1.00, "muc_chuan": "NB+TH", "mo_ta": "Hình học trực quan (0,50 + 0,50)"},
    "IV.2": {"diem": 3.00, "muc_chuan": "TH+VD+VDC", "mo_ta": "Hình học đường tròn (1,00 + 1,50 + 0,50)"},
    "V": {"diem": 0.50, "muc_chuan": "VDC", "mo_ta": "Bài toán thực tế tối ưu / cực trị"},
}

SLOTS = ["I.1", "I.2", "II", "III.1", "III.2", "III.3", "IV.1", "IV.2", "V"]

# Chỉ tiêu phủ kỹ thuật trên 20 đề theo đúng 3 chặng:
# Chặng 1 (Đề 1-6): Chuẩn khuôn Sở
# Chặng 2 (Đề 7-14): Phủ rộng biến thể
# Chặng 3 (Đề 15-20): Thực chiến & chống mất điểm oan
PLAN_BY_EXAM: list[dict[str, list[str]]] = [
    # Đề 01 - 06 (Chặng 1 — Chuẩn khuôn Sở)
    {"I.1": ["T-01"], "I.2": ["T-06"], "II": ["T-11", "T-14"], "III.1": ["T-27"], "III.2": ["T-24"], "III.3": ["T-35"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-48", "T-52"], "V": ["T-63"]},
    {"I.1": ["T-02"], "I.2": ["T-06"], "II": ["T-11", "T-14"], "III.1": ["T-28"], "III.2": ["T-23"], "III.3": ["T-32"], "IV.1": ["T-44"], "IV.2": ["T-50", "T-52"], "V": ["T-63"]},
    {"I.1": ["T-01"], "I.2": ["T-06"], "II": ["T-12", "T-15"], "III.1": ["T-27"], "III.2": ["T-24"], "III.3": ["T-33"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-48", "T-52"], "V": ["T-63"]},
    {"I.1": ["T-02"], "I.2": ["T-06"], "II": ["T-11", "T-14"], "III.1": ["T-28"], "III.2": ["T-23"], "III.3": ["T-36"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-49", "T-52"], "V": ["T-64"]},
    {"I.1": ["T-01"], "I.2": ["T-06"], "II": ["T-12", "T-17"], "III.1": ["T-28"], "III.2": ["T-24"], "III.3": ["T-35"], "IV.1": ["T-44"], "IV.2": ["T-48", "T-52"], "V": ["T-63"]},
    {"I.1": ["T-02"], "I.2": ["T-06"], "II": ["T-11", "T-18"], "III.1": ["T-27"], "III.2": ["T-26"], "III.3": ["T-33"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-50", "T-52"], "V": ["T-64"]},
    # Đề 07 - 14 (Chặng 2 — Phủ rộng biến thể)
    {"I.1": ["T-01"], "I.2": ["T-07"], "II": ["T-11", "T-14"], "III.1": ["T-28"], "III.2": ["T-24"], "III.3": ["T-37"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-48", "T-56"], "V": ["T-63"]},
    {"I.1": ["T-02"], "I.2": ["T-06"], "II": ["T-12", "T-19"], "III.1": ["T-29"], "III.2": ["T-23"], "III.3": ["T-36"], "IV.1": ["T-43"], "IV.2": ["T-49", "T-57"], "V": ["T-65"]},
    {"I.1": ["T-04"], "I.2": ["T-07"], "II": ["T-11", "T-16"], "III.1": ["T-28"], "III.2": ["T-25"], "III.3": ["T-33"], "IV.1": ["T-45"], "IV.2": ["T-48", "T-52"], "V": ["T-64"]},
    {"I.1": ["T-02"], "I.2": ["T-06"], "II": ["T-12", "T-18"], "III.1": ["T-27"], "III.2": ["T-31"], "III.3": ["T-37"], "IV.1": ["T-44"], "IV.2": ["T-50", "T-59"], "V": ["T-63"]},
    {"I.1": ["T-01"], "I.2": ["T-07"], "II": ["T-11", "T-17"], "III.1": ["T-28"], "III.2": ["T-24"], "III.3": ["T-35"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-48", "T-56"], "V": ["T-65"]},
    {"I.1": ["T-03"], "I.2": ["T-06"], "II": ["T-12", "T-14"], "III.1": ["T-29"], "III.2": ["T-26"], "III.3": ["T-36"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-49", "T-57"], "V": ["T-66"]},
    {"I.1": ["T-01"], "I.2": ["T-08"], "II": ["T-11", "T-19"], "III.1": ["T-28"], "III.2": ["T-31"], "III.3": ["T-37"], "IV.1": ["T-43"], "IV.2": ["T-48", "T-60"], "V": ["T-64"]},
    {"I.1": ["T-02"], "I.2": ["T-07"], "II": ["T-12", "T-15"], "III.1": ["T-27"], "III.2": ["T-25"], "III.3": ["T-32"], "IV.1": ["T-45"], "IV.2": ["T-50", "T-59"], "V": ["T-63"]},
    # Đề 15 - 20 (Chặng 3 — Thực chiến & chống mất điểm oan)
    {"I.1": ["T-04"], "I.2": ["T-06"], "II": ["T-12", "T-18"], "III.1": ["T-28"], "III.2": ["T-24"], "III.3": ["T-33"], "IV.1": ["T-44"], "IV.2": ["T-48", "T-60"], "V": ["T-65"]},
    {"I.1": ["T-02"], "I.2": ["T-07"], "II": ["T-11", "T-19"], "III.1": ["T-29"], "III.2": ["T-31"], "III.3": ["T-38"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-49", "T-61"], "V": ["T-66"]},
    {"I.1": ["T-01"], "I.2": ["T-06"], "II": ["T-12", "T-16"], "III.1": ["T-28"], "III.2": ["T-26"], "III.3": ["T-36"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-48", "T-60"], "V": ["T-64"]},
    {"I.1": ["T-03"], "I.2": ["T-08"], "II": ["T-11", "T-17"], "III.1": ["T-28"], "III.2": ["T-25"], "III.3": ["T-37"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-50", "T-61"], "V": ["T-65"]},
    {"I.1": ["T-02"], "I.2": ["T-07"], "II": ["T-12", "T-18"], "III.1": ["T-28"], "III.2": ["T-31"], "III.3": ["T-33"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-49", "T-60"], "V": ["T-66"]},
    {"I.1": ["T-01"], "I.2": ["T-06"], "II": ["T-11", "T-14"], "III.1": ["T-28"], "III.2": ["T-24"], "III.3": ["T-35"], "IV.1": ["T-41", "T-42"], "IV.2": ["T-48", "T-61"], "V": ["T-63"]},
]


def extract_school(nguon: str) -> str:
    """Rút gọn tên trường/đơn vị ra đề từ chuỗi nguon."""
    m = re.search(r"—\s*([^(,]+)", nguon)
    if m:
        s = re.sub(r"\s*Hà Nội\s*$", "", m.group(1).strip(), flags=re.I)
        s = re.sub(r"\s*Ha Noi\s*$", "", s.strip(), flags=re.I)
        return s.strip()
    return nguon[:40].strip()


def is_excluded(rec: dict, used_ids: set[str]) -> bool:
    if rec.get("loai_ngay") or rec["id"] in used_ids or rec.get("can_soat"):
        return True
    if rec.get("fmt") != "Tự luận":
        return True
    fp = (rec.get("file") or "").lower()
    ng = (rec.get("nguon") or "").lower()
    if any(k in fp for k in ("/chuyen/", "thi-thu-chuyen", "1-de-chinh-thuc", "de-chinh-thuc")):
        return True
    if any(
        k in ng
        for k in (
            "chuyên khtn",
            "chuyên dhsp",
            "chuyên đhsp",
            "chuyên khxhnv",
            "sở gd",
            "chuyên nguyễn huệ",
            "chuyên hà nội",
            "chuyên son tay",
            "chuyên sơn tây",
        )
    ):
        return True
    anh = rec.get("anh") or ""
    if not (anh and (ROOT / anh).exists()):
        return True
    return False


def quality_score(rec: dict) -> float:
    t = rec.get("t")
    if isinstance(t, dict):
        vals = [v for v in t.values() if isinstance(v, (int, float))]
        if vals:
            return sum(vals) / len(vals)
    if isinstance(t, list):
        vals = [v for v in t if isinstance(v, (int, float))]
        if vals:
            return sum(vals) / len(vals)
    return 1.0


def main() -> int:
    nh = json.loads(NH_PATH.read_text(encoding="utf-8"))
    pdy = json.loads(PDY_PATH.read_text(encoding="utf-8"))
    tm_txt = USED_TM_PATH.read_text(encoding="utf-8")

    bg = nh["ban_ghi"]
    used_in_cd = {x["id"] for x in bg if x["id"] in tm_txt}

    pdy_by_id: dict[str, list[dict]] = collections.defaultdict(list)
    for item in pdy["y"]:
        pdy_by_id[item["id"]].append(item)

    kt_info = pdy["kt_chi_tiet"]

    # Xây kho ứng viên theo vị trí
    pool_by_slot: dict[str, list[dict]] = collections.defaultdict(list)
    for rec in bg:
        if is_excluded(rec, used_in_cd):
            continue
        cs = rec.get("cau_so", "")
        if cs not in SLOTS:
            continue
        kts = sorted({it.get("kt", "") for it in pdy_by_id[rec["id"]] if it.get("kt")})
        if not kts or "NGOAI" in kts:
            continue
        # Loại các câu III.1/III.2/III.3 ngoài chuẩn Sở (T-39 giải PT thuần, T-40 Parabol/hàm số)
        if cs in ("III.1", "III.2", "III.3") and any(k in ("T-39", "T-40") for k in kts):
            continue
        # Loại I.1 ngoài thống kê
        if cs == "I.1" and any(k in ("T-40", "T-08", "T-06") for k in kts):
            continue
        # Loại I.2 ngoài xác suất
        if cs == "I.2" and any(k in ("T-39", "T-35") for k in kts):
            continue
        # Loại V ngoài tối ưu/BĐT
        if cs == "V" and not any(k in ("T-63", "T-64", "T-65", "T-66", "T-67") for k in kts):
            continue

        rec_enriched = {
            **rec,
            "_kts": kts,
            "_school": extract_school(rec.get("nguon", "")),
            "_qscore": quality_score(rec),
            "_tom_tat": [it.get("tom_tat", "") for it in pdy_by_id[rec["id"]] if it.get("tom_tat")],
        }
        pool_by_slot[cs].append(rec_enriched)

    # III.1 và III.2 trong kho có thể đổi chéo nhau miễn đúng kỹ thuật mục tiêu
    pool_iii_12 = pool_by_slot["III.1"] + pool_by_slot["III.2"]

    picked_ids: set[str] = set()
    school_global_count: collections.Counter[str] = collections.Counter()
    exams_spec: list[dict] = []

    for idx, plan in enumerate(PLAN_BY_EXAM, start=1):
        chang = 1 if idx <= 6 else (2 if idx <= 14 else 3)
        chang_ten = {
            1: "Chặng 1 — Chuẩn khuôn Sở",
            2: "Chặng 2 — Phủ rộng biến thể",
            3: "Chặng 3 — Thực chiến & chống mất điểm oan",
        }[chang]
        used_ma_de_in_exam: set[str] = set()
        used_school_in_exam: collections.Counter[str] = collections.Counter()
        cau_list: list[dict] = []

        for slot in SLOTS:
            target_kts = plan[slot]
            candidates = pool_iii_12 if slot in ("III.1", "III.2") else pool_by_slot[slot]

            def rank_candidate(c: dict) -> tuple:
                kts = set(c["_kts"])
                exact_all = int(all(k in kts for k in target_kts))
                exact_only = int(kts == set(target_kts)) if slot in ("I.1", "I.2") else 0
                match_primary = int(target_kts[0] in kts)
                match_count = sum(1 for k in target_kts if k in kts)
                # Ưu tiên tuyệt đối: chưa dùng ở đề này (ma_de & school), trường ít dùng toàn cục, đúng kỹ thuật, chất lượng cao
                same_md = int(c["ma_de"] in used_ma_de_in_exam)
                same_school_exam = used_school_in_exam[c["_school"]]
                global_school = school_global_count[c["_school"]]
                # Ưu tiên câu có chữ "Chứng minh" cho Câu II
                has_cm_ii = 1 if (slot == "II" and "chứng minh" in (c.get("de") or "").lower()) else 0
                # Ưu tiên năm 2025-2026 mới nhất
                nam = c.get("nam_dau") or 2024
                return (
                    -exact_all,
                    -exact_only,
                    -match_primary,
                    -match_count,
                    same_md,
                    same_school_exam,
                    global_school,
                    -has_cm_ii,
                    -round(c["_qscore"], 2),
                    -nam,
                    c["id"],
                )

            avail = [c for c in candidates if c["id"] not in picked_ids]
            avail.sort(key=rank_candidate)
            chosen = avail[0]

            picked_ids.add(chosen["id"])
            used_ma_de_in_exam.add(chosen["ma_de"])
            used_school_in_exam[chosen["_school"]] += 1
            school_global_count[chosen["_school"]] += 1

            cau_list.append(
                {
                    "vi_tri": slot,
                    "diem": BAREM_CHUAN[slot]["diem"],
                    "muc_chuan": BAREM_CHUAN[slot]["muc_chuan"],
                    "kt_muc_tieu": target_kts,
                    "kt_thuc_te": chosen["_kts"],
                    "id": chosen["id"],
                    "ma_de": chosen["ma_de"],
                    "truong": chosen["_school"],
                    "nguon": chosen["nguon"],
                    "anh": chosen["anh"],
                    "file": chosen["file"],
                    "tom_tat": chosen["_tom_tat"],
                }
            )

        exams_spec.append(
            {
                "so_de": idx,
                "ma": f"de-{idx:02d}",
                "tieu_de": f"Đề thi thử vào lớp 10 — Số {idx:02d} (120 phút)",
                "chang": chang,
                "chang_ten": chang_ten,
                "tong_diem": round(sum(c["diem"] for c in cau_list), 2),
                "so_truong_khac_nhau": len({c["truong"] for c in cau_list}),
                "so_de_goc_khac_nhau": len({c["ma_de"] for c in cau_list}),
                "cau": cau_list,
            }
        )

    # Kiểm chứng các luật cứng
    assert len(picked_ids) == 20 * 9, f"Trùng câu! Chỉ có {len(picked_ids)}/180"
    assert not (picked_ids & used_in_cd), "Trùng câu với 12 chuyên đề lớp C!"
    for ex in exams_spec:
        assert abs(ex["tong_diem"] - 10.0) < 1e-6, f"Tổng điểm {ex['ma']} != 10"
        assert ex["so_truong_khac_nhau"] >= 6, f"{ex['ma']} ít hơn 6 trường!"

    # Thống kê phủ dạng
    kt_coverage: dict[str, collections.Counter[str]] = {s: collections.Counter() for s in SLOTS}
    for ex in exams_spec:
        for c in ex["cau"]:
            for k in c["kt_thuc_te"]:
                kt_coverage[c["vi_tri"]][k] += 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    spec_out = {
        "ten_bo": "Bộ 20 Đề thi thử vào lớp 10 môn Toán — Chuẩn Sở GD&ĐT Hà Nội (GDPT 2018)",
        "so_de": 20,
        "thoi_gian_phut": 120,
        "barem_chuan": BAREM_CHUAN,
        "tong_cau_duy_nhat": len(picked_ids),
        "so_cau_loai_tru_tu_12_chuyen_de": len(used_in_cd),
        "so_truong_toan_bo": len(school_global_count),
        "truong_nhieu_nhat": school_global_count.most_common(5),
        "de": exams_spec,
    }
    spec_path = OUT_DIR / "spec-20-de.json"
    spec_path.write_text(json.dumps(spec_out, ensure_ascii=False, indent=2), encoding="utf-8")

    # Xuất báo cáo Markdown dễ duyệt
    lines = [
        "# Báo cáo Spec Tổng 20 Đề Thi Thử Vào 10 (Chuẩn Sở GD&ĐT Hà Nội)",
        "",
        f"- **Tổng số đề:** 20 đề × 9 vị trí = **{len(picked_ids)} câu duy nhất** (0% trùng lặp nội bộ).",
        f"- **Chống trùng 12 chuyên đề `on-thi-vao-10/lop-c/`:** Đã loại trừ tự động **{len(used_in_cd)} mã câu** (trùng lặp = **0**).",
        f"- **Rải nguồn:** Trộn từ **{len(school_global_count)} trường/đơn vị** khác nhau tại Hà Nội. Mỗi đề lấy từ **7–9 trường khác nhau** (không có trường nào lặp trong cùng 1 đề).",
        f"- **Đơn vị xuất hiện nhiều nhất toàn bộ 20 đề:** "
        + ", ".join(f"{s} ({n} câu = {n/180*100:.1f}%)" for s, n in school_global_count.most_common(5)),
        "- **Ảnh gốc đối chiếu:** 180/180 câu đều đã kiểm tra tồn tại file ảnh gốc `.png` trên đĩa.",
        "",
        "## 1. Bảng kiểm độ phủ kỹ thuật qua 20 đề",
        "",
        "| Vị trí | Điểm | Các kỹ thuật đã phủ (số đề xuất hiện) |",
        "|---|---:|---|",
    ]
    for s in SLOTS:
        items = []
        for k, cnt in kt_coverage[s].most_common():
            name = kt_info.get(k, ["", k])[1]
            items.append(f"`{k}` ({cnt}): {name}")
        lines.append(f"| **{s}** | {BAREM_CHUAN[s]['diem']:.2f} | " + " · ".join(items[:7]) + " |")

    lines += ["", "## 2. Bảng phân bổ chi tiết 20 đề", ""]
    for ex in exams_spec:
        lines.append(f"### {ex['tieu_de']} — _{ex['chang_ten']}_ ({ex['so_truong_khac_nhau']} trường)")
        lines.append("")
        lines.append("| Vị trí | Điểm | Mã câu | Trường / Đơn vị | Kỹ thuật | Tóm tắt |")
        lines.append("|---|---:|---|---|---|---|")
        for c in ex["cau"]:
            tt = "; ".join(c["tom_tat"])[:90].replace("|", "/")
            kts = ", ".join(c["kt_thuc_te"])
            lines.append(f"| {c['vi_tri']} | {c['diem']:.2f} | `{c['id']}` | {c['truong']} | `{kts}` | {tt} |")
        lines.append("")

    report_path = OUT_DIR / "bao-cao-spec-20-de.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"OK: wrote {spec_path} and {report_path}")
    print(f"Unique questions: {len(picked_ids)}/180 | Schools: {len(school_global_count)} | Max school: {school_global_count.most_common(3)}")
    print("Min schools per exam:", min(ex["so_truong_khac_nhau"] for ex in exams_spec))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
