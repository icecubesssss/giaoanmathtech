#!/usr/bin/env python3
"""Thuyết minh chương IX lớp 9C — bản 25/11/2026.

Số câu + phút: scripts/chon_cau_ch9_9c.py → chon-cau.json. Chữ dài (mô tả dạng, lý thuyết…): Gemini viết theo khung,
đã soát, lưu ở storage/gemini/ch9-9c-2511/chu-tm.json. Bản cũ: storage/gemini/ch9-9c-2511/cu/.

  .venv/bin/python scripts/tm_ch9_9c.py [--ghi]
"""
import collections
import json
import sys
from pathlib import Path

GOC = Path("inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09/chon-cau.json")
CHU = Path("storage/gemini/ch9-9c-2511/chu-tm.json")
OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/thuyet-minh.json")

PHIEU = {
    "P1": {
        "code": "A",
        "title": "Phiếu 1 — Bài 27: Góc nội tiếp \\& Cốt lõi Bài 28 (Đường tròn ngoại tiếp tam giác vuông)",
        "dich": "Bài 8: tính số đo góc nội tiếp $\\widehat{APB}$ qua góc ở tâm $\\widehat{AOB}$ "
                "(đề thi thử vào 10 Phòng GD\\&ĐT Chương Mỹ, lần 4, 2025--2026, ý b)",
    },
    "P2": {
        "code": "B", "khuon": "chung_minh",
        "title": "Phiếu 2 — Luyện tập trước HK1: Chứng minh bốn điểm cùng thuộc một đường tròn",
        "dich": "Bài 5: chứng minh bốn điểm $O$, $C$, $M$, $F$ cùng thuộc một đường tròn từ hai đường kính vuông góc "
                "và góc nội tiếp chắn nửa đường tròn (đề thi thử vào 10 Phòng GD\\&ĐT Chương Mỹ, lần 5, 2025--2026, ý a)",
    },
    "P3": {
        "code": "C", "khuon": "chung_minh",
        "title": "Phiếu 3 — Sau HK1: Bốn điểm cùng thuộc một đường tròn và tam giác đồng dạng (g-g, c-g-c)",
        "dich": "Bài 4: chứng minh bốn điểm $F$, $N$, $Q$, $E$ cùng thuộc một đường tròn và "
                "$\\triangle FDN \\backsim \\triangle FPE$ (đề thi thử vào 10 THCS Mỹ Đình 2, 2026--2027, ý a và ý b)",
    },
    "P4": {
        "code": "D", "khuon": "chung_minh",
        "title": "Phiếu 4 — Bài 29: Tứ giác nội tiếp, chứng minh hai góc bằng nhau, tia phân giác, song song",
        "dich": "Bài 4: chứng minh tứ giác $BFEC$ nội tiếp và $EH$ là tia phân giác của $\\widehat{DEF}$ "
                "(đề HK2 THCS Đoàn Thị Điểm, 2025--2026, ý a và ý b)",
    },
    "P5": {
        "code": "E", "khuon": "chung_minh",
        "title": "Phiếu 5 — Chứng minh hệ thức tích và hai đường thẳng vuông góc",
        "dich": "Bài 4: chứng minh $AH\\cdot AC = AK\\cdot AD$, tứ giác $ABHK$ nội tiếp và $BD$ là tia phân giác của "
                "$\\widehat{CBK}$ (đề thi thử vào 10 Phòng GD\\&ĐT Quốc Oai, lần 1, 2024--2025, ý a và ý b)",
    },
    "P6": {
        "code": "F", "kiem_tra_phut": 45,
        "title": "Phiếu 6 — Tổng duyệt bài hình đường tròn đề vào 10 (45 phút) \\& Kiểm tra chương IX (45 phút)",
        "mien_sgk": "Buổi tổng duyệt 45 phút trước kiểm tra chương dùng ba đề của Sở GD\\&ĐT Hà Nội "
                    "(minh hoạ 2025, chính thức 2025 và 2026), SGK ở câu nhận biết BTVN.",
        "dich": "Bài 1: chứng minh bốn điểm $E$, $D$, $B$, $K$ cùng thuộc một đường tròn và $EA$ là tia phân giác của "
                "$\\widehat{CEK}$ (đề chính thức tuyển sinh lớp 10 Hà Nội 2025--2026, ý a và phần góc của ý b)",
    },
}

THOILUONG = [
    "Buổi 1 (tuần 18 — Bài 27 $+$ Cốt lõi Bài 28): 1 ca $=$ 90 phút (GV giảng 25′ $+$ trên lớp 55′ $+$ giải lao 10′, BTVN 40′).",
    "Buổi 2 (tuần 19 — trước HK1, bốn điểm cùng thuộc một đường tròn): 1 ca $=$ 90 phút.",
    "Buổi 3 (tuần 23 — sau HK1, tam giác đồng dạng g-g và c-g-c): 1 ca $=$ 90 phút.",
    "Buổi 4 (tuần 24 — Bài 29, tứ giác nội tiếp, góc bằng nhau, song song): 1 ca $=$ 90 phút.",
    "Buổi 5 (tuần 25 — hệ thức tích và hai đường thẳng vuông góc): 1 ca $=$ 90 phút.",
    "Buổi 6 (tuần 26 — tổng duyệt đề Sở Hà Nội \\& kiểm tra chương IX): 1 ca $=$ 90 phút (45′ tổng duyệt $+$ 45′ kiểm tra chương).",
    "\\textbf{Tổng 6 ca $=$ 540 phút} (12 tiết thực dạy) trên PPCT SGV 13 tiết.",
    "\\textbf{10 dạng chốt dạy:} C9-01, C9-02, C9-04, C9-05, C9-07, C9-08, C9-09, C9-10, C9-11, C9-12 (C9-12 dạy phần vuông góc).",
    "\\textbf{Không dạy:} C9-03 (tam giác đều $R, r$), C9-06 (5 điểm, góc không vuông), C9-13, C9-14 (ý c VDC), C9-15 (Bài 30), "
    "phần tiếp tuyến của C9-12 (86 đề chỉ có 1 ý mức VD, còn lại ở ý c).",
]

LYTHUYET = {"P1|NB_A": 1, "P2|NB_A": 1, "P3|NB_B": 2, "P4|NB_A": 2, "P5|NB_B": 2, "P6|NB_A": 1}
VE_HINH = {"P1|NB_E", "P2|NB_C", "P3|NB_C", "P4|NB_B", "P5|NB_B", "P6|NB_A"}
RANK = {"NB": 0, "TH": 1, "VD": 2}
SEG = {"Ví dụ": "vidu", "Trên lớp": "onclass", "BTVN": "btvn"}


def nhom(rows):
    """{phiếu: OrderedDict khoá dòng → list dòng chọn câu}, đúng thứ tự NB → TH → VD."""
    out = {}
    for p in PHIEU:
        g = collections.OrderedDict()
        for r in (x for x in rows if x["phieu"] == p):
            g.setdefault(r["dong_tm"], []).append(r)
        ks = sorted(g, key=lambda k: (RANK[k[:2]], k))
        out[p] = collections.OrderedDict((k, g[k]) for k in ks)
    return out


def ma_dang(rows=None):
    """{(phiếu, khoá dòng): 'NB1'/'TH2'/'VD1'} — mã dang_id phiếu phải khai."""
    rows = rows or json.loads(GOC.read_text(encoding="utf-8"))
    out = {}
    for p, g in nhom(rows).items():
        dem = collections.Counter()
        for k in g:
            dem[k[:2]] += 1
            out[(p, k)] = f"{k[:2]}{dem[k[:2]]}"
    return out


def dung():
    rows = json.loads(GOC.read_text(encoding="utf-8"))
    chu = json.loads(CHU.read_text(encoding="utf-8")) if CHU.exists() else collections.defaultdict(list, d_text={})
    phieu = []
    for p, g in nhom(rows).items():
        meta = PHIEU[p]
        ph = {"code": meta["code"], "title": meta["title"], "so_ca": 1, "dich": meta["dich"], "rows": []}
        for f in ("khuon", "kiem_tra_phut", "mien_sgk"):
            if meta.get(f):
                ph[f] = meta[f]
        for i, (k, its) in enumerate(g.items(), 1):
            key = f"{p}|{k}"
            band = its[0]["muc"]
            dang = sorted({r["dang"] for r in its})
            n = {v: sum(r["so_y"] + r["so_nb"] for r in its if SEG[r["vai"]] == v) for v in SEG.values()}
            vt = {v: s for v in SEG.values() if (s := sum(r["ve_tiep"] for r in its if SEG[r["vai"]] == v))}
            txt = chu["d_text"].get(key, "TODO " + key)
            row = {
                "dang": f"{txt} \\textit{{({', '.join(dang)})}}", "band": band, "loai": its[0]["loai"],
                "decompose": "none", **n, "lythuyet": LYTHUYET.get(key, 0),
                "source_refs": list(dict.fromkeys(r["ma"] for r in its)),
                "gian_giao": "ve-hinh" if key in VE_HINH else ("dien-khuyet" if band == "NB" and n["vidu"] else ""),
            }
            if vt:
                row["ve_tiep"] = vt
            row["stt"] = i
            ph["rows"].append(row)
        phieu.append(ph)
    return {
        "slug": "thuyet-minh-lop-9c-chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
        "title": "Chương IX. Đường tròn ngoại tiếp và đường tròn nội tiếp (Bài 27 – Bài 29 SGK · Gộp cốt lõi Bài 28)",
        "grade": "lop-9", "subject": "hinh-hoc", "tier": "C", "tuan": "18-19, 23-26", "chuong": "chuong-09",
        "luat_16_11": True, "thoiluong": THOILUONG,
        **{f: chu[f] for f in ("kien_thuc_nen", "lythuyet", "vidu", "dang_vd", "loisai", "kienthuc_nb")},
        "phieu": phieu,
    }


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        print(p["code"], p["title"])
        for r in p["rows"]:
            print(f"  {r['stt']:2} {r['band']} {r['loai']:16} vd={r['vidu']} oc={r['onclass']} bt={r['btvn']} lt={r['lythuyet']} "
                  f"vt={r.get('ve_tiep', {})} {r['dang'][:70]}")
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
