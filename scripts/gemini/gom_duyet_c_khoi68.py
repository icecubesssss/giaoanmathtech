#!/usr/bin/env python3
"""Gom kết quả thợ Gemini duyệt lượt 2 (viec_duyet_c_khoi68.py) thành bảng lỗi cho Thầy xem.

Chạy: python3 scripts/gemini/gom_duyet_c_khoi68.py 8c   ⇒ storage/gemini/duyet-c/bao-cao-8c.md
Bảng xếp theo thứ tự dòng của tab checklist; cột ghi chú khớp nhóm cột lượt 2 trên sheet
(AD LT & Mở màn · AH VD · AK TH · AO TH ghép VD · AR NB · AV NB cũ). Chưa ghi gì lên sheet.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
XONG = REPO / "storage" / "gemini" / "xong"
sys.path.insert(0, str(Path(__file__).parent))
from viec_duyet_c_khoi68 import MUC  # noqa: E402

NHOM = [  # (tên nhóm trên sheet, cột ghi chú, các khoá tiêu chí)
    ("LT & Mở màn", "AD", ["lt_dung_sgk", "lt_hinh_minh_hoa", "mo_man"]),
    ("Vận dụng", "AH", ["vd_dung_muc", "vd_de_thi", "vd_thoi_gian"]),
    ("TH trong nội dung", "AK", ["th_dung_muc", "th_thoi_gian"]),
    ("TH ghép VD", "AO", ["thvd_dung_muc", "thvd_thoi_gian", "thvd_tach_hop_ly"]),
    ("NB trong nội dung", "AR", ["nb_dung_muc", "nb_so_cau_thoi_gian"]),
    ("NB kiến thức cũ", "AV", ["nbcu_dung_muc", "nbcu_so_cau_thoi_gian", "nbcu_du_kien_thuc"]),
]
KY = {"Đạt": "✓", "Chưa đạt": "✗", "Không áp dụng": "–"}


def main() -> int:
    lop = (sys.argv[1:] or ["8c"])[0]
    out = [f"# Duyệt lượt 2 — {MUC[lop]['lop']}", ""]
    tom = ["| Mục | Kết luận | Đáp số lệch | Lỗi nặng | Luật 30/11 | Tóm tắt |", "|---|---|---|---|---|---|"]
    chi_tiet = []
    for ma, loai, _tm, ten, _ in MUC[lop]["ds"]:
        f = XONG / f"duyet-{lop}-{ma.replace('.', '-')}.json"
        if not f.exists():
            tom.append(f"| {ma} | (chưa chạy) | | | | |")
            continue
        k = json.loads(f.read_text())["ket_qua"]
        tc = k["tieu_chi"]
        lech = [d for d in k.get("dap_so", []) if not d.get("khop")]
        tat_ca = [l for o in list(tc.values()) + [k["luat_30_11"]] for l in o["loi"]]
        nang = sum(l["muc"] == "nặng" for l in tat_ca)
        tom.append(f"| {ma} | {k['ket_luan_chung']} | {len(lech)}/{len(k.get('dap_so', []))} | {nang} | "
                   f"{KY[k['luat_30_11']['ket_luan']]} | {k['tom_tat'][:220]} |")
        c = [f"## {ma} — {ten}", "", f"**{k['ket_luan_chung']}.** {k['tom_tat']}", ""]
        for nhom, cot, khoa in NHOM:
            o_list = [(x, tc[x]) for x in khoa if x in tc]
            dau = " ".join(f"{x}{KY[o['ket_luan']]}" for x, o in o_list)
            loi = [l for _, o in o_list for l in o["loi"]]
            c.append(f"- **{nhom}** (ghi chú cột {cot}): {dau}")
            c += [f"    - [{l['muc']}] {l['vi_tri']}: {l['mo_ta']}" + (f" → *{l['de_xuat']}*" if l.get("de_xuat") else "")
                  for l in loi]
        c.append(f"- **Luật 30/11**: {k['luat_30_11']['ket_luan']}")
        c += [f"    - [{l['muc']}] {l['vi_tri']}: {l['mo_ta']}" for l in k["luat_30_11"]["loi"]]
        if lech:
            c.append("- **Đáp số lệch (CLAUDE PHẢI TÍNH LẠI)**")
            c += [f"    - {d['vi_tri']}: GV `{d['dap_an_goc']}` · thợ `{d['tu_tinh']}` {d.get('ghi_chu', '')}" for d in lech]
        if k.get("loi_trinh_bay"):
            c.append("- **Trình bày**")
            c += [f"    - {l['vi_tri']}: {l['mo_ta']}" for l in k["loi_trinh_bay"]]
        if k.get("nghi_ngo"):
            c.append("- **Thợ không chắc**")
            c += [f"    - {s}" for s in k["nghi_ngo"]]
        dc = k.get("dem_cau", {})
        c += [f"- Đếm: trên lớp {dc.get('tren_lop')} ({dc.get('phut_tren_lop')}′) · BTVN {dc.get('btvn')} "
              f"({dc.get('phut_btvn')}′) · {dc.get('ti_le_nb_th_vd')}", ""]
        chi_tiet += c
    out += tom + [""] + chi_tiet
    dich = REPO / "storage" / "gemini" / "duyet-c" / f"bao-cao-{lop}.md"
    dich.write_text("\n".join(out))
    print(f"→ {dich.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
