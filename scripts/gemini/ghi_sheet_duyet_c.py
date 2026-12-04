#!/usr/bin/env python3
"""Dựng dữ liệu ghi cột lượt 2 (AA:AW) tab checklist 8C/6C từ kết quả thợ (lượt 2 + bổ sung), đã qua Claude soát.

Chạy: python3 scripts/gemini/ghi_sheet_duyet_c.py 8c <hien-trang.json>
  hien-trang.json = giá trị hiện có AA:AW của các dòng (lấy bằng Sheets get_values), dạng {"5": [...], ...}
  ⇒ in ra storage/gemini/duyet-c/ghi-sheet-<lop>.json: [{"range": "'tab'!AA5:AW5", "values": [[...]]}, ...]
Claude gửi từng range bằng Sheets update_values. Không ghi đè ô người khác đã điền (khác "Chưa duyệt"/rỗng);
ghi chú cũ được giữ ở đầu ô.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from viec_duyet_c_khoi68 import GOC, MUC, REPO  # noqa: E402

XONG = REPO / "storage" / "gemini" / "xong"
TAB = {"8c": "TrinhTT- Checklist duyệt phiếu chi tiết 8C", "6c": "NhungVH - Checklist duyệt phiếu chi tiết 6C"}
DONG = {
    "8c": {"tm-6": 4, "p6.1": 5, "p6.2": 6, "p6.3": 7, "p6.4": 8, "kt-6": 9,
           "tm-7": 10, "p7.1": 11, "p7.2": 12, "p7.3": 13, "p7.4": 14, "kt-7": 15},
    "6c": {"tm-6": 4, **{f"p6.{i}": 4 + i for i in range(1, 9)}, "kt-6": 13,
           "tm-7": 14, **{f"p7.{i}": 14 + i for i in range(1, 6)}, "kt-7": 20},
}
# AA..AW = 23 ô. (vị trí trong mảng, khoá tiêu chí) ; ô ghi chú: (vị trí, nhóm)
O_TICK = {0: "lt_dung_sgk", 1: "lt_hinh_minh_hoa", 2: "mo_man", 4: "vd_dung_muc", 5: "vd_de_thi", 6: "vd_thoi_gian",
          8: "th_dung_muc", 9: "th_thoi_gian", 11: "thvd_dung_muc", 12: "thvd_thoi_gian", 13: "thvd_tach_hop_ly",
          15: "nb_dung_muc", 16: "nb_so_cau_thoi_gian", 18: "nbcu_dung_muc", 19: "nbcu_so_cau_thoi_gian",
          20: "nbcu_du_kien_thuc"}
O_NOTE = {3: ["lt_dung_sgk", "lt_hinh_minh_hoa", "mo_man"], 7: ["vd_dung_muc", "vd_de_thi", "vd_thoi_gian"],
          10: ["th_dung_muc", "th_thoi_gian"], 14: ["thvd_dung_muc", "thvd_thoi_gian", "thvd_tach_hop_ly"],
          17: ["nb_dung_muc", "nb_so_cau_thoi_gian"], 21: ["nbcu_dung_muc", "nbcu_so_cau_thoi_gian", "nbcu_du_kien_thuc"]}
# tiêu chí bổ sung (nhận xét Thầy 03/12) → ô ghi chú + ô tick bị hạ
BS_NOTE = {3: [("khoang_trang", "Khoảng trắng"), ("trinh_bay_tiet_kiem", "Trình bày"),
               ("de_hs_hieu_nham", "Đề dễ hiểu nhầm"), ("btvn_tach_rieng", "BTVN")],
           7: [("vd_trong_tam", "Trọng tâm VD"), ("vd_luyen_du", "Luyện VD"), ("thieu_dang", "Thiếu dạng")],
           10: [("dien_khuyet_muc_do", "Điền khuyết")],
           17: [("nb_phan_dang", "NB phân dạng")]}
BS_HA = {"vd_trong_tam": 5, "vd_luyen_du": 6, "thieu_dang": 5, "nb_phan_dang": 15, "dien_khuyet_muc_do": 8}
DUYET_DAT = 22
# nhận định của thợ Claude đã gạt khi soát (khớp chuỗi trong mo_ta) hoặc chờ Thầy chốt
BO = [r"luat_30_11", r"khai cờ", r"chưa khai", r"Pythagore", r"nguồn đề", r"Hát Môn", r"THCS .* trong (bản|phiếu) HS",
      # bảng tần suất trích thiếu chương II: "chứng minh không phụ thuộc biến" có ~37% đề CK2 lớp 8 ⇒ không lạc trọng tâm
      r"không phụ thuộc.*(lạc trọng tâm|không thấy)", r"(lạc trọng tâm|không thấy).*không phụ thuộc",
      # KT-7 quy đổi 60′: chờ Thầy chốt phút/câu cho đề kiểm tra
      r"60 ?(′|phút)"]


MAX_DONG, MAX_CHU = 5, 170


def ngan(t: str) -> str:
    """Cắt một lỗi về câu đầu (≤ MAX_CHU chữ) cho ô sheet gọn; bản đủ nằm ở báo cáo."""
    t = t.split(" → ")[0]
    if len(t) <= MAX_CHU:
        return t
    cat = t[:MAX_CHU]
    i = max(cat.rfind(". "), cat.rfind("; "))
    return (cat[:i + 1] if i > 60 else cat.rsplit(" ", 1)[0]) + " …"


def bo(mo_ta: str) -> bool:
    return any(re.search(p, mo_ta, re.I) for p in BO)


def dong_loi(l) -> str:
    vt = re.sub(r"(de-dap-an-gv|ma-tran|phieu-hs|dap-an-gv)-trang-([\d.]+)\.png", r"\1 tr.\2", l["vi_tri"])
    s = f"• {vt}: {l['mo_ta']}"
    if l.get("de_xuat"):
        s += f" → {l['de_xuat']}"
    return s


def nap(f: Path):
    return json.loads(f.read_text())["ket_qua"] if f.exists() else None


def main() -> int:
    lop, hien = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    ra = []
    for ma, loai, _tm, _ten, _ in MUC[lop]["ds"]:
        id_ = ma.replace(".", "-")
        k2, kb = nap(XONG / f"duyet-{lop}-{id_}.json"), nap(XONG / f"bs-{lop}-{id_}.json")
        if not k2 and not kb:
            continue
        r = DONG[lop][ma]
        cu = (hien.get(str(r)) or []) + [""] * 23
        moi = list(cu[:23])
        tc = (k2 or {}).get("tieu_chi", {})
        # 1) tick lượt 2 — chỉ điền ô còn trống / "Chưa duyệt", và chỉ ở dòng phiếu/KT (dòng TM không có ô chọn)
        if loai != "tm":
            for i, khoa in O_TICK.items():
                if cu[i] not in ("", "Chưa duyệt"):
                    continue
                kl = tc.get(khoa, {}).get("ket_luan")
                if kl == "Đạt":
                    moi[i] = "Đạt"
                elif kl == "Chưa đạt":
                    moi[i] = "Không đạt"
            for khoa, i in BS_HA.items():
                if kb and kb.get(khoa, {}).get("ket_luan") == "Chưa đạt" and cu[i] in ("", "Chưa duyệt"):
                    moi[i] = "Không đạt"
        # 2) ghi chú
        HANG = {"nặng": 0, "vừa": 1, "nhẹ": 2}
        for i, khoa_ds in O_NOTE.items():
            dong = []  # (hạng, chữ) — đáp số sai trước, rồi nặng → vừa → nhẹ
            if i == 3 and k2:
                dong += [(-1, f"• [ĐÁP SỐ SAI] {d['vi_tri']}: GV ghi {d['dap_an_goc']}, đúng là {d['tu_tinh']}")
                         for d in k2.get("dap_so", []) if not d.get("khop")]
                dong += [(HANG[l["muc"]], f"• [Luật 30/11] {dong_loi(l)[2:]}")
                         for l in k2.get("luat_30_11", {}).get("loi", []) if not bo(l["mo_ta"])]
            dong += [(HANG[l["muc"]], dong_loi(l)) for x in khoa_ds for l in tc.get(x, {}).get("loi", [])
                     if not bo(l["mo_ta"])]
            for khoa, nhan in BS_NOTE.get(i, []):
                dong += [(HANG[l["muc"]], f"• [{nhan}] {dong_loi(l)[2:]}")
                         for l in (kb or {}).get(khoa, {}).get("loi", []) if not bo(l["mo_ta"])]
            if not dong:
                continue
            dong.sort(key=lambda t: t[0])
            nhe = sum(h == 2 for h, _ in dong)  # lỗi nhẹ: chỉ đếm, chi tiết ở báo cáo (ô gọn cho người sửa đọc)
            chinh = [t for h, t in dong if h < 2]
            con = len(chinh) - MAX_DONG + nhe
            chinh = [ngan(t) for t in chinh[:MAX_DONG]]
            dong = chinh + ([f"• (+{con} lỗi khác — xem báo cáo duyệt chi tiết)"] if con > 0 else [])
            txt = "[Duyệt lượt 2 – 03/12]\n" + "\n".join(dong)
            moi[i] = (cu[i].rstrip() + "\n" + txt) if cu[i].strip() else txt
        if loai != "tm" and cu[DUYET_DAT] in ("", "Chưa duyệt"):
            dat = (k2 or {}).get("ket_luan_chung") == "Đạt" and not any(
                (kb or {}).get(x, {}).get("ket_luan") == "Chưa đạt" for x in BS_HA)
            moi[DUYET_DAT] = "Đạt" if dat else "Không đạt"
        ra.append({"range": f"'{TAB[lop]}'!AA{r}:AW{r}", "ma": ma, "values": [moi]})
    dich = GOC / f"ghi-sheet-{lop}.json"
    dich.write_text(json.dumps(ra, ensure_ascii=False, indent=1))
    print(f"→ {dich.relative_to(REPO)}: {len(ra)} dòng")
    return 0


if __name__ == "__main__":
    sys.exit(main())
