#!/usr/bin/env python3
"""Thuyết minh chương II 9C (Đại số: PT quy về bậc nhất, BĐT, BPT bậc nhất một ẩn) — dựng lại theo luật 30/11.

Thầy duyệt khung 11/12/2026 ("Oke làm nốt chương II"). Khung:
outputs/lop-9/dai-so/lop-c/chuong-02-.../ke-hoach-refactor-chuong-ii/KHUNG-CHUONG-II-LUAT-30-11.md,
sinh từ scripts/khung_ch2_9c_luat_30_11.py (PHIEU) — script này đọc thẳng PHIEU, không gõ lại (khuôn tm_ch1).

- Mỗi bài một dòng, đúng thứ tự khung (hết NB → hết TH → VD). Ví dụ đi chung dòng với bài đứng sau nó.
- Đề: lấy từ ngân hàng chuong-02.json (rút gọn, escape LaTeX); câu ngoài ngân hàng ghi sách, trang, số bài.
- Phần chữ chung (thời lượng, kiến thức nền, lý thuyết, ví dụ, dạng VD, lỗi sai, kiến thức NB) do Gemini viết
  (scripts/gemini/viec_tm_ch2_9c.py), Claude soát từng dòng → storage/preview/tm-ch2-9c/phan-chung.json.
- TM cũ + phiếu a–d + đề KT cũ sao lưu ở storage/thung-rac/2026-12-11-chuong-02-9c/seed-truoc-dung-lai-luat-30-11/.

  .venv/bin/python scripts/tm_ch2_9c_luat_30_11.py [-v] [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from khung_ch2_9c_luat_30_11 import PHIEU, BANK  # noqa: E402

OUT = ROOT / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh/thuyet-minh.json"
CHUNG = ROOT / "storage/preview/tm-ch2-9c/phan-chung.json"
ROWS = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}
SLUG = "thuyet-minh-lop-9c-chuong-02-bdt-bpt"     # giữ slug TM cũ

LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}
# dòng có mục lý thuyết đi kèm: {phiếu: {mã bài}}
LT = {1: {"gk1-m-v-lomonoxop-2026-2", "ctst9-tr024-2", "so-hn-2026-tr001-1"},
      2: {"ctst9-tr037-1", "ctst9-tr028-6"},
      3: {"tl-hk1bt-tr003-5", "gk1-m-v-lomonoxop-2026-3"}}

TEN = {
    1: "Phiếu 1 — Bài 4: Phương trình quy về phương trình bậc nhất một ẩn (có lập phương trình)",
    2: "Phiếu 2 — Bài 5: Bất đẳng thức và tính chất; chứng minh bất đẳng thức",
    3: "Phiếu 3 — Bài 6: Bất phương trình bậc nhất một ẩn (có lập bất phương trình)",
    4: "Phiếu 4 — Ôn tập chương II \\& kiểm tra chương (90 phút)",
}

_KY = (("√", r"$\surd$"), ("→", r"$\to$"), ("⇒", r"$\Rightarrow$"), ("≠", r"$\ne$"), ("≤", r"$\le$"),
       ("≥", r"$\ge$"), ("·", r"$\cdot$"), ("±", r"$\pm$"), ("∈", r"$\in$"), ("∀", r"$\forall$"),
       ("π", r"$\pi$"), ("ℝ", r"$\mathbb{R}$"), ("ℕ", r"$\mathbb{N}$"),
       ("₀", r"$_0$"), ("₁", r"$_1$"), ("₂", r"$_2$"), ("₃", r"$_3$"), ("₄", r"$_4$"), ("₅", r"$_5$"),
       ("²", r"$^2$"), ("³", r"$^3$"), ("°", r"$^\circ$"))


def tex(s: str) -> str:
    """Chữ ngân hàng (Unicode thô) → an toàn cho LaTeX."""
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("{", r"\{"), ("}", r"\}"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("_", r"\_"),
                 ("^", r"\^{}"), ("$", r"\$"), ("~", r"\~{}")):
        s = s.replace(a, b)
    for a, b in _KY:
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def ghi_tex(s: str) -> str:
    """Ghi chú khung: câu ngoài ngân hàng đã viết LaTeX ($…$) — chỉ escape %; còn lại là Unicode thô."""
    if "$" in s:
        return re.sub(r"(?<!\\)%", r"\%", s)
    return tex(s)


def rut(s: str, n: int = 330) -> str:
    s = re.sub(r"^(Giải (bài toán|các bài toán)[^:.]*[:.]\s*)", "", s.strip())
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0] + " …"


def nguon_ngan(ma: str) -> str:
    n = ROWS[ma.split("/")[0]]["nguon"]
    n = re.sub(r"\s*\((tr\.PDF|tr\.in)[^)]*\)", "", n)
    n = re.sub(r"^Đề (KT|kiểm tra|thi) ", "", n)
    return n[:110]


def mo_ta(ma, muc, ghi):
    if ma.startswith("ngoai:"):
        return f"{ghi_tex(ghi)} \\textit{{(nguyên văn {ma[6:]})}}"
    de = tex(rut(ROWS[ma.split("/")[0]]["de"]))
    y = f" (ý {ma.split('/')[1]})" if "/" in ma else ""
    return f"{ghi_tex(ghi)}. Đề{y}: {de} \\textit{{({tex(nguon_ngan(ma))})}}"


def refs(ma):
    return [] if ma.startswith("ngoai:") else [ma.split("/")[0]]


def dung_phieu(p):
    rows, cho = [], []          # cho = ví dụ chờ gắn vào bài kế tiếp
    stt = 0
    for doan in ("lop", "btvn"):
        for loai, ma, muc, the, ghi in p[doan]:
            if loai == "vd":
                cho.append((ma, ghi))
                continue
            stt += 1
            nhan = f"Bài {stt}" + (" (BTVN)" if doan == "btvn" else "")
            r = {"dang": f"\\textbf{{{nhan}.}} {mo_ta(ma, muc, ghi)}", "band": muc, "loai": LOAI[muc],
                 "decompose": "none", "vidu": 0, "onclass": the if doan == "lop" else 0,
                 "btvn": the if doan == "btvn" else 0,
                 "lythuyet": 1 if (doan == "lop" and ma in LT.get(p["so"], set())) else 0,
                 "source_refs": refs(ma), "gian_giao": ""}
            if cho:
                vds = "; ".join(f"{ghi_tex(g)} \\textit{{({tex(nguon_ngan(m))})}}" for m, g in cho)
                r["dang"] = r["dang"].replace(".}", ".} \\textit{(có ví dụ mẫu: }" + vds + "\\textit{)}", 1)
                r["vidu"] = len(cho)
                r["gian_giao"] = "dien-khuyet"
                r["source_refs"] = [m.split("/")[0] for m, _ in cho] + r["source_refs"]
                cho = []
            rows.append(r)
    assert not cho, f"P{p['so']}: ví dụ cuối không có bài đi sau"
    for i, r in enumerate(rows, 1):
        r["stt"] = i
    return rows


def dung():
    chung = json.loads(CHUNG.read_text(encoding="utf-8"))
    phieu = []
    for p in PHIEU:
        ph = {"code": str(p["so"]), "title": TEN[p["so"]], "so_ca": 1, "rows": dung_phieu(p)}
        if p.get("kt"):
            ph["kiem_tra_phut"] = 90
        phieu.append(ph)
    return {"slug": SLUG,
            "title": "Chương II. Phương trình và bất phương trình bậc nhất một ẩn (Bài 4 – Bài 6 SGK) — bản luật 30/11",
            "grade": "lop-9", "subject": "dai-so", "tier": "C", "tuan": "09-12", "chuong": "chuong-02",
            "luat_16_11": True, "luat_30_11": True,
            "thoiluong": chung["thoiluong"], "kien_thuc_nen": chung["kien_thuc_nen"], "lythuyet": chung["lythuyet"],
            "vidu": chung["vidu"], "dang_vd": chung["dang_vd"], "loisai": chung["loisai"],
            "kienthuc_nb": chung["kienthuc_nb"], "phieu": phieu}


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        oc = sum(r["onclass"] for r in p["rows"])
        bt = sum(r["btvn"] for r in p["rows"])
        vd = sum(r["vidu"] for r in p["rows"])
        print(p["code"], f"| dòng {len(p['rows'])} · ví dụ {vd} · lớp {oc} thẻ · BTVN {bt} thẻ")
        if "-v" in sys.argv:
            for r in p["rows"]:
                print(f"  {r['stt']:2} {r['band']} vd={r['vidu']} oc={r['onclass']} bt={r['btvn']} lt={r['lythuyet']} {r['dang'][:120]}")
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(ROOT))
