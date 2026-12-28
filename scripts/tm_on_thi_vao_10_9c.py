#!/usr/bin/env python3
"""Thuyết minh cụm 12 Chuyên đề Ôn thi vào 10 lớp 9C — BẢN BÀI HOÀN CHỈNH (theo thống kê 149 đề + 3 Đề Sở).

- MỖI BÀI LÀ BÀI HOÀN CHỈNH nguyên vẹn đúng như đề thi vào 10 (không cắt rời ý lẻ), xếp từ dễ đến khó.
- Trọng số kỹ thuật bám sát thống kê 149 đề Hà Nội + 3 đề Sở GD&ĐT Hà Nội.
- Phần GV giảng = thời gian các câu Ví dụ (không tách mục lý thuyết riêng; bản HS & Slide ẩn lời giải ví dụ).
- Thời lượng 1 buổi 90′ (GV chữa VD + HS tự làm bài hoàn chỉnh ~68–79′ + nghỉ 10′); BTVN ~80–90′.

Chạy:
  .venv/bin/python scripts/tm_on_thi_vao_10_9c.py [--ghi] [-v]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK_PATH = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json"
OUT = ROOT / "inputs/seeds/lop-9/on-thi-vao-10/lop-c/thuyet-minh.json"

BANK = {c["id"]: c for c in json.loads(BANK_PATH.read_text(encoding="utf-8"))["ban_ghi"]}
LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}

_KY = {
    "√": r"$\surd$", "→": r"$\to$", "⇒": r"$\Rightarrow$", "≠": r"$\ne$",
    "≤": r"$\le$", "≥": r"$\ge$", "≈": r"$\approx$", "·": r"$\cdot$",
    "±": r"$\pm$", "∈": r"$\in$", "π": r"$\pi$", "△": r"$\triangle$",
    "Δ": r"$\triangle$", "∠": r"$\angle$", "⊥": r"$\perp$", "∥": r"$\parallel$",
    "∽": r"$\backsim$", "×": r"$\times$", "²": "$^2$", "³": "$^3$",
    "°": r"$^\circ$", "½": r"$\frac12$", "−": "$-$", "′": "$'$",
    "₁": "$_1$", "₂": "$_2$", "₃": "$_3$", "₀": "$_0$",
}


def tex(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("{", r"\{"), ("}", r"\}"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"),
                 ("_", r"\_"), ("^", r"\^{}"), ("$", r"\$"), ("~", r"\~{}")):
        s = s.replace(a, b)
    for a, b in _KY.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def trich_de(ma: str, limit: int = 380) -> str:
    """Lấy đề hoàn chỉnh. Hỗ trợ ghép cặp 'id1+id2' (Câu I.1 + I.2) hoặc cắt bỏ ý cuối nếu có ':12' / ':ab' / ':a'."""
    if "+" in ma:
        parts = [BANK[x]["de"].strip() for x in ma.split("+")]
        de = " | ".join(re.sub(r"\s+", " ", p) for p in parts)
    else:
        g, _, mode = ma.partition(":")
        de = BANK[g]["de"].strip()
        if mode in ("12", "ab", "a"):
            lines = [ln.strip() for ln in de.splitlines() if ln.strip()]
            keep_set = {"1", "2", "a", "b"} if mode in ("12", "ab") else {"1", "a"}
            pat = re.compile(r"^([a-d]|[1-4]|2\.[1-3])[\)\./]\s+")
            kept, cur = [], None
            for ln in lines:
                m = pat.match(ln)
                if m:
                    cur = m.group(1)
                    if cur in keep_set or (mode == "12" and cur in ("2.1", "2.2")):
                        kept.append(ln)
                elif cur is None or cur in keep_set:
                    kept.append(ln)
            if kept:
                de = " ".join(kept)
        de = re.sub(r"\s+", " ", de)
    if len(de) > limit:
        de = de[:limit].rsplit(" ", 1)[0] + " …"
    return de


def nguon_ngan(ma: str) -> str:
    first = ma.split("+")[0].split(":")[0]
    n = BANK[first]["nguon"]
    n = n.replace("Đề KSCL Toán 9 HN", "KSCL").replace("Đề thi thử Vào 10 HN", "Thi thử")
    n = n.replace(" Hà Nội", "")
    if len(n) > 80:
        n = n[:80].rsplit(" ", 1)[0] + " …"
    return tex(n)


def refs(ma: str) -> list[str]:
    if "+" in ma:
        return ma.split("+")
    return [ma.split(":")[0]]


def mo_ta(ma: str, hoi: str) -> str:
    return f"{tex(hoi)}. \\textbf{{Đề:}} {tex(trich_de(ma))} \\textit{{({nguon_ngan(ma)})}}"


# Mỗi mục: (loai, ma, muc, ve_hinh, hoi)
#   loai: "vd" (ví dụ mẫu — thời gian GV giảng) hoặc "bt" (bài tập hoàn chỉnh)
#   ma: mã trong BANK; có thể "id1+id2" (Câu I.1+I.2), "id:12" (Câu II ý 1+2), "id:a" (Câu IV.2a), "id:ab" (Câu IV.2a+b)
PHIEU = [
    # ------------------------------------------------------------------
    # CĐ 1: Câu I hoàn chỉnh (đủ I.1 Bảng/Biểu đồ + I.2 Xác suất — 1,5đ)
    # 70% bảng/biểu đồ ghép nhóm + XS 1 hành động (3/3 Sở); 30% tính ngược + XS 2 hành động
    # ------------------------------------------------------------------
    {
        "so": 1,
        "title": "CĐ 1 — Bài hoàn chỉnh Câu I: Bảng tần số, biểu đồ và Xác suất (1,5 điểm)",
        "khuon": "khong_vd",
        "lop": [
            ("vd", "v10-003-I1+v10-003-I2", "TH", False, "[T-01 + T-06] Bài hoàn chỉnh: đọc bảng ghép nhóm + xác suất 1 hành động (khuôn Đề Sở)"),
            ("bt", "v10-044-I1+v10-044-I2", "TH", False, "[T-01 + T-06] Bài hoàn chỉnh: bảng tần số tương đối ghép nhóm + xác suất 1 hành động"),
            ("bt", "v10-006-I1+v10-006-I2", "TH", False, "[T-02 + T-06] Bài hoàn chỉnh: biểu đồ cột ghép nhóm + xác suất 1 hành động"),
            ("bt", "v10-033-I1+v10-033-I2", "TH", False, "[T-04 + T-06] Bài hoàn chỉnh: tìm tần số thiếu từ bảng/biểu đồ + xác suất 1 hành động"),
            ("vd", "v10-015-I1+v10-015-I2", "TH", False, "[T-02 + T-07] Bài hoàn chỉnh: đọc biểu đồ ghép nhóm + xác suất 2 hành động"),
            ("bt", "v10-016-I1+v10-016-I2", "TH", False, "[T-02 + T-07] Bài hoàn chỉnh: biểu đồ tần số ghép nhóm + xác suất 2 hành động"),
        ],
        "btvn": [
            ("bt", "v10-007-I1+v10-007-I2", "TH", False, "[T-01 + T-06] Bài hoàn chỉnh: bảng thống kê + xác suất quay đĩa 1 hành động"),
            ("bt", "v10-043-I1+v10-043-I2", "TH", False, "[T-02 + T-06] Bài hoàn chỉnh: đọc biểu đồ + xác suất 1 hành động"),
            ("bt", "v10-045-I1+v10-045-I2", "TH", False, "[T-02 + T-06] Bài hoàn chỉnh: lập bảng từ biểu đồ ghép nhóm + xác suất 1 hành động"),
            ("bt", "v10-047-I1+v10-047-I2", "TH", False, "[T-02 + T-06] Bài hoàn chỉnh: đọc biểu đồ ghép nhóm + xác suất 1 hành động"),
            ("bt", "v10-051-I1+v10-051-I2", "TH", False, "[T-04 + T-06] Bài hoàn chỉnh: tìm ẩn x trong bảng ghép nhóm + xác suất 1 hành động"),
            ("bt", "v10-019-I1+v10-019-I2", "TH", False, "[T-01 + T-07] Bài hoàn chỉnh: bảng tần số tương đối ghép nhóm + xác suất 2 hành động"),
            ("bt", "v10-021-I1+v10-021-I2", "TH", False, "[T-01 + T-07] Bài hoàn chỉnh: bảng ghép nhóm + xác suất 2 hành động"),
            ("bt", "v10-018-I1+v10-018-I2", "TH", False, "[T-02 + T-07] Bài hoàn chỉnh: biểu đồ + xác suất 2 hành động sắp xếp"),
            ("bt", "v10-054-I1+v10-054-I2", "TH", False, "[T-04 + T-07] Bài hoàn chỉnh: tìm tần số thiếu + xác suất 2 hành động"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 2: Câu II hoàn chỉnh 2 ý (II.1 Tính giá trị + II.2 Rút gọn — 1,0đ)
    # Giai đoạn ôn thi HS 9C làm nhanh (~7–8′/bài 2 ý): tăng lên 2 VD + 6 bài trên lớp + 12 bài BTVN (0 trùng CĐ 3–5)
    # ------------------------------------------------------------------
    {
        "so": 2,
        "title": "CĐ 2 — Bài hoàn chỉnh Câu II (2 ý): Tính giá trị và Rút gọn biểu thức chứa căn (1,0 điểm)",
        "khuon": "khong_vd",
        "lop": [
            ("vd", "v10-032-I:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: thay x chính phương + chứng minh rút gọn đổi dấu mẫu (4 - x)"),
            ("bt", "v10-018-II:12", "TH", False, "[T-09 + T-11] Bài hoàn chỉnh 2 ý: tính A + chứng minh rút gọn B mẫu chung (x - 1)"),
            ("bt", "v10-019-II:12", "TH", False, "[T-09 + T-11] Bài hoàn chỉnh 2 ý: tính A + chứng minh rút gọn B mẫu chung (x - 9)"),
            ("bt", "v10-017-II:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: tính A + chứng minh rút gọn B đổi dấu mẫu đối"),
            ("bt", "v10-023-II:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: đặt nhân tử chung (x - 2 căn x) kết hợp đổi dấu (2 - căn x)"),
            ("bt", "v10-063-II:12", "TH", False, "[T-09 + T-13] Bài hoàn chỉnh 2 ý: rút gọn biểu thức có phép chia phân thức và HĐT (x - 10 căn x + 25)"),
            ("vd", "v10-044-II:12", "TH", False, "[T-09 + T-13] Bài hoàn chỉnh 2 ý: phân tích mẫu ba hạng tử (x - căn x - 2) rồi quy đồng rút gọn"),
            ("bt", "v10-099-II:12", "TH", False, "[T-09 + T-13] Bài hoàn chỉnh 2 ý: rút gọn biểu thức có mẫu ba hạng tử"),
        ],
        "btvn": [
            ("bt", "v10-014-2:12", "TH", False, "[T-09 + T-11] Bài hoàn chỉnh 2 ý: thay x chính phương + chứng minh B = 2/(căn x + 4)"),
            ("bt", "v10-030-II:12", "TH", False, "[T-09 + T-11] Bài hoàn chỉnh 2 ý: tính A + chứng minh rút gọn B (mẫu x - 4)"),
            ("bt", "v10-034-II:12", "TH", False, "[T-09 + T-11] Bài hoàn chỉnh 2 ý: tính A + chứng minh rút gọn B (mẫu x - 1)"),
            ("bt", "v10-048-II:12", "TH", False, "[T-09 + T-11] Bài hoàn chỉnh 2 ý: tính A + chứng minh rút gọn B (mẫu x - 9)"),
            ("bt", "v10-008-II:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: tính A + rút gọn biểu thức B đổi dấu mẫu đối"),
            ("bt", "v10-022-II:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: tính A + chứng minh B = căn x / (căn x + 3) (đổi dấu mẫu)"),
            ("bt", "v10-029-II:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: tính A + chứng minh N = (căn x + 2)/căn x (đổi dấu mẫu)"),
            ("bt", "v10-040-2:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: tính A + chứng minh B = căn x / (căn x + 2) (đổi dấu mẫu)"),
            ("bt", "v10-067-II:12", "TH", False, "[T-09 + T-12] Bài hoàn chỉnh 2 ý: tính A + chứng minh B = (căn x - 2)/(căn x + 2) (đổi dấu mẫu)"),
            ("bt", "v10-100-II:12", "TH", False, "[T-09 + T-13] Bài hoàn chỉnh 2 ý: chứng minh rút gọn B = 5/(căn x + 3) (mẫu ba hạng tử)"),
            ("bt", "v10-103-II:12", "TH", False, "[T-09 + T-13] Bài hoàn chỉnh 2 ý: rút gọn M = A : B có mẫu ba hạng tử"),
            ("bt", "v10-124-II:12", "TH", False, "[T-09 + T-13] Bài hoàn chỉnh 2 ý: rút gọn biểu thức B có mẫu ba hạng tử"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 3: Câu II hoàn chỉnh ĐỦ 3 Ý — ý 3: So sánh P và BPT chứa căn (1,5đ)
    # ------------------------------------------------------------------
    {
        "so": 3,
        "title": "CĐ 3 — Bài hoàn chỉnh Câu II (đủ 3 ý): So sánh P và bất phương trình chứa căn (1,5 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-003-II", "VD", False, "[T-14] Bài hoàn chỉnh đủ 3 ý: ý 3 giải bất phương trình P >= 2"),
            ("bt", "v10-059-II", "VD", False, "[T-14] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm số tự nhiên x để P = A.B <= 3"),
            ("bt", "v10-065-II", "VD", False, "[T-15] Bài hoàn chỉnh đủ 3 ý: ý 3 so sánh C và C²"),
            ("vd", "v10-027-II", "VD", False, "[T-16] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x để căn(A.B) < 2/3"),
            ("bt", "v10-021-II", "VD", False, "[T-16] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm số nguyên tố x để |P| + P = 0"),
        ],
        "btvn": [
            ("bt", "v10-037-I", "VD", False, "[T-14] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm số nguyên tố x để P = A.B <= -1"),
            ("bt", "v10-157-II", "VD", False, "[T-14] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên lớn nhất để B/A <= 1/2"),
            ("bt", "v10-158-II", "VD", False, "[T-15] Bài hoàn chỉnh đủ 3 ý: ý 3 so sánh P = A.B với 1"),
            ("bt", "v10-076-II", "VD", False, "[T-15] Bài hoàn chỉnh đủ 3 ý: ý 3 so sánh P = A.B với 3"),
            ("bt", "v10-009-II", "VD", False, "[T-16] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x để |P| - P = 0"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 4: Câu II hoàn chỉnh ĐỦ 3 Ý — ý 3: Tìm x để P nhận giá trị nguyên (1,5đ)
    # ------------------------------------------------------------------
    {
        "so": 4,
        "title": "CĐ 4 — Bài hoàn chỉnh Câu II (đủ 3 ý): Tìm x để biểu thức P nhận giá trị nguyên (1,5 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-006-II", "VD", False, "[T-17] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên để P = A.B nguyên (xét ước)"),
            ("bt", "v10-041-II", "VD", False, "[T-17] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên dương để A.B nhận giá trị nguyên"),
            ("vd", "v10-085-II", "VD", False, "[T-18] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x thực để Q = A.B nguyên (chặn khoảng — khuôn Sở 2026)"),
            ("bt", "v10-031-II", "VD", False, "[T-18] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm tất cả giá trị x để P = A.B nguyên"),
            ("bt", "v10-136-II", "VD", False, "[T-18] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x để biểu thức nhận giá trị nguyên lớn nhất"),
        ],
        "btvn": [
            ("bt", "v10-035-II", "VD", False, "[T-17] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên để M nhận giá trị nguyên"),
            ("bt", "v10-156-II", "VD", False, "[T-17] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên để P = A.B nguyên không âm"),
            ("bt", "v10-077-II", "VD", False, "[T-18] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x để M = P.Q là số nguyên tố"),
            ("bt", "v10-057-II", "VD", False, "[T-18] Bài hoàn chỉnh đủ 3 ý: ý 3 chứng minh M = 2A/B không phải số nguyên"),
            ("bt", "v10-064-II", "VD", False, "[T-18] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm tất cả giá trị x để M = A.B nguyên"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 5: Câu II hoàn chỉnh ĐỦ 3 Ý — ý 3: Tìm GTLN, GTNN của biểu thức P (1,5đ)
    # ------------------------------------------------------------------
    {
        "so": 5,
        "title": "CĐ 5 — Bài hoàn chỉnh Câu II (đủ 3 ý): Tìm giá trị lớn nhất, nhỏ nhất của P (1,5 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-039-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 đánh giá GTNN của P = A.B từ căn x >= 0"),
            ("bt", "v10-081-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm GTNN của P = A.B"),
            ("bt", "v10-033-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm GTNN của P với x là số tự nhiên"),
            ("vd", "v10-015-II", "VD", False, "[T-20] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm GTNN bằng đưa về bình phương / Cô-si"),
            ("bt", "v10-101-II", "VD", False, "[T-20] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm GTNN của P = A.B bằng Cô-si"),
        ],
        "btvn": [
            ("bt", "v10-088-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm GTLN của P = A.B"),
            ("bt", "v10-073-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên dương để P + Q đạt GTLN"),
            ("bt", "v10-046-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên để M = B/A đạt GTLN"),
            ("bt", "v10-053-II", "VD", False, "[T-19] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm x nguyên dương để P = A/B đạt GTNN"),
            ("bt", "v10-016-II", "VD", False, "[T-20] Bài hoàn chỉnh đủ 3 ý: ý 3 tìm GTLN của Q = 2/P + căn x bằng Cô-si"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 6: Câu III hoàn chỉnh — Giải bài toán bằng cách lập hệ phương trình (1,0đ)
    # 75% là T-24 (giảm giá %, vượt mức, lãi suất, VAT) + T-23 (hai tổng)
    # ------------------------------------------------------------------
    {
        "so": 6,
        "title": "CĐ 6 — Bài hoàn chỉnh Câu III: Giải bài toán bằng cách lập hệ phương trình (1,0 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-007-III1", "TH", False, "[T-24] Lập hệ có phần trăm: giảm giá niêm yết hai mặt hàng (khuôn Đề Sở 2025)"),
            ("bt", "v10-074-III2", "TH", False, "[T-23] Lập hệ hai tổng khối lượng và số tiền (khuôn Đề Sở 2026)"),
            ("bt", "v10-022-III1", "TH", False, "[T-24] Lập hệ giảm giá phần trăm hai mặt hàng điện máy"),
            ("bt", "v10-044-III1", "TH", False, "[T-24] Lập hệ phần trăm vượt mức kế hoạch — thực tế"),
            ("bt", "v10-058-III1", "TH", False, "[T-24] Lập hệ lãi suất gửi tiết kiệm hai ngân hàng (khuôn Đề Sở MH)"),
            ("vd", "v10-071-III2", "VD", False, "[T-25] Lập hệ bài toán làm chung, làm riêng (hai vòi nước)"),
            ("bt", "v10-006-III2", "VD", False, "[T-25] Lập hệ làm chung, làm riêng: tính thời gian mỗi người thợ"),
        ],
        "btvn": [
            ("bt", "v10-050-III1", "TH", False, "[T-23] Lập hệ hai tổng tính thời gian bơi và chạy bộ"),
            ("bt", "v10-084-III1", "TH", False, "[T-23] Lập hệ hai tổng tính giá vé máy bay người lớn và trẻ em"),
            ("bt", "v10-026-III1", "TH", False, "[T-24] Lập hệ giảm giá niêm yết máy tính cầm tay và quyển vở"),
            ("bt", "v10-027-III1", "TH", False, "[T-24] Lập hệ giảm giá niêm yết máy xay sinh tố và nồi cơm điện"),
            ("bt", "v10-010-III1", "TH", False, "[T-24] Lập hệ thuế VAT hai loại hàng hóa"),
            ("bt", "v10-063-III1", "TH", False, "[T-24] Lập hệ tìm lãi suất theo năm của mỗi ngân hàng"),
            ("bt", "v10-088-III1", "TH", False, "[T-24] Lập hệ phần trăm vượt mức sản phẩm mỗi tổ dệt"),
            ("bt", "v10-080-III1", "TH", False, "[T-26] Lập hệ bài toán kích thước hình chữ nhật"),
            ("bt", "v10-019-III1", "VD", False, "[T-25] Lập hệ làm chung, làm riêng: hai máy cày"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 7: Câu III hoàn chỉnh — Giải bài toán bằng cách lập phương trình (1,0đ)
    # 94% là T-28 (ẩn ở mẫu chuyển động/năng suất) + T-27 (PT bậc nhất khuôn Sở 2025, 2026)
    # ------------------------------------------------------------------
    {
        "so": 7,
        "title": "CĐ 7 — Bài hoàn chỉnh Câu III: Giải bài toán bằng cách lập phương trình (1,0 điểm)",
        "khuon": "khong_vd",
        "lop": [
            ("vd", "v10-075-III1", "TH", False, "[T-27] Lập phương trình bậc nhất bài toán kế hoạch – thực tế (khuôn Đề Sở 2025, 2026)"),
            ("bt", "v10-043-III1", "TH", False, "[T-27] Lập phương trình bậc nhất tính quãng đường Hà Nội – Hải Phòng"),
            ("vd", "v10-006-III1", "TH", False, "[T-28] Lập PT bậc hai từ hiệu hai thời gian (ẩn ở mẫu — chuyển động đi về)"),
            ("bt", "v10-003-III2", "TH", False, "[T-28] Lập PT bậc hai chuyển động ca nô xuôi dòng, ngược dòng"),
            ("bt", "v10-064-III1", "TH", False, "[T-28] Lập PT bậc hai hai ô tô xuất phát cùng lúc, đến sớm hơn"),
            ("vd", "v10-037-II2", "TH", False, "[T-28] Lập PT bậc hai ẩn ở mẫu bài toán năng suất làm sản phẩm theo kế hoạch"),
            ("bt", "v10-038-III2", "TH", False, "[T-28] Lập PT bậc hai năng suất sản xuất theo dự định"),
            ("bt", "v10-017-III1", "TH", False, "[T-28] Lập PT bậc hai bài toán gấp bông sen theo kế hoạch"),
        ],
        "btvn": [
            ("bt", "v10-021-III2", "TH", False, "[T-27] Lập phương trình bậc nhất bài toán năng suất sản xuất"),
            ("bt", "v10-085-III1", "TH", False, "[T-27] Lập phương trình bậc nhất tính độ dài quãng đường AB"),
            ("bt", "v10-059-III1", "TH", False, "[T-27] Lập phương trình bài toán mua áo đồng giá"),
            ("bt", "v10-035-III1", "TH", False, "[T-28] Lập PT bậc hai chuyển động xe đạp đi và về tăng vận tốc"),
            ("bt", "v10-157-III2", "TH", False, "[T-28] Lập PT bậc hai chuyển động tăng tốc độ về sớm 20 phút"),
            ("bt", "v10-014-31", "TH", False, "[T-28] Lập PT bậc hai hai xe trên quãng đường 80 km"),
            ("bt", "v10-009-III1", "TH", False, "[T-28] Lập PT bậc hai ca nô xuôi ngược dòng tìm vận tốc thực"),
            ("bt", "v10-032-II", "TH", False, "[T-28] Lập PT bậc hai tính vận tốc xe máy trên quãng đường AB"),
            ("bt", "v10-048-III1", "TH", False, "[T-28] Lập PT bậc hai tính năng suất dự kiến mỗi giờ của công nhân"),
            ("bt", "v10-151-III2", "TH", False, "[T-29] Lập PT bậc hai tính kích thước mảnh vườn hình chữ nhật"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 8: Câu III.3 hoàn chỉnh — Định lí Viète (0,5đ)
    # Trọng tâm 3 khuôn Đề Sở: T-35 (biết 1 nghiệm), T-33 (hạ bậc), T-36 (PT bằng số tìm m) + T-38
    # ------------------------------------------------------------------
    {
        "so": 8,
        "title": "CĐ 8 — Bài hoàn chỉnh Câu III.3: Định lí Viète tính biểu thức và tìm m (0,5 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-003-III3", "TH", False, "[T-32] Tính giá trị biểu thức đối xứng chứa phân thức không giải PT"),
            ("bt", "v10-009-III3", "TH", False, "[T-35] Biết một nghiệm, dùng Viète tìm nghiệm còn lại và tính biểu thức (khuôn Sở MH)"),
            ("bt", "v10-006-III3", "TH", False, "[T-36] PT đã cho bằng số, tìm tham số m nằm trong hệ thức (khuôn Sở 2025)"),
            ("vd", "v10-019-III3", "VD", False, "[T-33] Biểu thức không đối xứng: thay nghiệm vào PT để hạ bậc (khuôn Sở 2026)"),
            ("bt", "v10-055-III3", "VD", False, "[T-33] Hạ bậc tính giá trị biểu thức không đối xứng của hai nghiệm"),
            ("vd", "v10-041-III3", "VD", False, "[T-36] PT bằng số, tìm m thỏa mãn hệ thức nghiệm (khuôn Sở 2025)"),
            ("bt", "v10-050-III3", "VD", False, "[T-38] PT chứa tham số m: giải hệ thức có trị tuyệt đối |x₁| + |x₂| = 3"),
        ],
        "btvn": [
            ("bt", "v10-158-III3", "TH", False, "[T-32] Thu gọn rồi tính biểu thức đối xứng của hai nghiệm"),
            ("bt", "v10-160-I2", "TH", False, "[T-35] Tìm m khi biết một nghiệm bằng 3 và tìm nghiệm còn lại"),
            ("bt", "v10-077-III3", "VD", False, "[T-35] Biết một nghiệm x₁ = căn 2 + 1, tính K = x₁/x₂ + x₂/x₁"),
            ("bt", "v10-071-III3", "VD", False, "[T-33] Hạ bậc tính biểu thức không đối xứng của hai nghiệm"),
            ("bt", "v10-068-III2", "VD", False, "[T-36] PT bằng số, tìm tham số a thỏa mãn hệ thức phân thức"),
            ("bt", "v10-029-III3", "VD", False, "[T-36] PT bằng số, tìm tham số m thỏa mãn hệ thức trị tuyệt đối"),
            ("bt", "v10-031-III3", "VD", False, "[T-38] PT chứa tham số m: giải hệ thức trị tuyệt đối"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 9: Câu IV.1 hoàn chỉnh ĐỦ CẢ a) VÀ b) — Hình trụ, nón, cầu; thả vật; hộp 3 bóng (1,0đ)
    # ------------------------------------------------------------------
    {
        "so": 9,
        "title": "CĐ 9 — Bài hoàn chỉnh Câu IV.1 (đủ a, b): Hình trụ, nón, cầu; thả vật và hộp bóng (1,0 điểm)",
        "khuon": "khong_vd",
        "lop": [
            ("vd", "v10-023-IV1", "TH", False, "[T-41 + T-42] Bài hoàn chỉnh 2 ý: thể tích thùng nước hình trụ + số lần đổ đầy bể"),
            ("bt", "v10-028-IV1", "TH", False, "[T-41 + T-42] Bài hoàn chỉnh 2 ý: thể tích thùng trụ + số hộp sơn ít nhất"),
            ("vd", "v10-009-IV1", "TH", False, "[T-41 + T-44] Bài hoàn chỉnh 2 ý: nước trong cốc trụ + số bi cầu thả tối đa không tràn (khuôn Sở MH)"),
            ("bt", "v10-024-IV1", "TH", False, "[T-41 + T-44] Bài hoàn chỉnh 2 ý: nước trong ly trụ + xét tràn khi thả 6 viên bi cầu"),
            ("bt", "v10-025-IV1", "TH", False, "[T-41 + T-44] Bài hoàn chỉnh 2 ý: thể tích bi cầu & cốc trụ + mực nước sau khi lấy bi ra"),
            ("vd", "v10-017-IV1", "TH", False, "[T-41 + T-43] Bài hoàn chỉnh 2 ý: quả bóng cầu + phần trống hộp trụ đựng khít 3 quả bóng"),
            ("bt", "v10-026-IV1", "TH", False, "[T-41 + T-43] Bài hoàn chỉnh 2 ý: quả bóng tennis + phần trống hộp trụ đựng 3 bóng"),
        ],
        "btvn": [
            ("bt", "v10-033-IV1", "TH", False, "[T-41 + T-42] Bài hoàn chỉnh 2 ý: thùng nước hình trụ + số thùng ít nhất đổ đầy bể"),
            ("bt", "v10-045-IV1", "TH", False, "[T-41 + T-42] Bài hoàn chỉnh 2 ý: diện tích xung quanh bình trụ + xét đổ 2 lít có tràn không"),
            ("bt", "v10-010-IV1", "TH", False, "[T-41 + T-42] Bài hoàn chỉnh 2 ý: thể tích bồn nước inox trụ + thời gian bơm đầy"),
            ("bt", "v10-003-IV1", "TH", False, "[T-41 + T-44] Bài hoàn chỉnh 2 ý: lượng nước cốc trụ + kiểm tra đủ 2/3 bể hình cầu"),
            ("bt", "v10-034-IV1", "TH", False, "[T-41 + T-44] Bài hoàn chỉnh 2 ý: thể tích cốc nước trụ + nước còn lại sau khi gắp 4 bi"),
            ("bt", "v10-046-IV1", "TH", False, "[T-41 + T-44] Bài hoàn chỉnh 2 ý: xét tràn và tính thể tích nước tràn khi thả 3 bi cầu"),
            ("bt", "v10-041-IV1", "TH", False, "[T-41 + T-43] Bài hoàn chỉnh 2 ý: quả bóng tennis + phần trống hộp trụ đựng 3 bóng"),
            ("bt", "v10-048-IV1", "TH", False, "[T-42 + T-43] Bài hoàn chỉnh 2 ý: thể tích hộp bóng hình trụ + phần trống 3 bóng"),
            ("bt", "v10-018-IV1", "TH", False, "[T-43] Bài hoàn chỉnh 2 ý: diện tích bề mặt và sức chứa bồn xăng trụ ghép hai nửa cầu"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 10: Câu IV.2a hoàn chỉnh (tự vẽ hình + chứng minh 4 điểm thuộc đường tròn — 1,0đ)
    # Tỉ lệ đúng thống kê: T-48 (50%), T-49 (33%), T-50 (17%)
    # ------------------------------------------------------------------
    {
        "so": 10,
        "title": "CĐ 10 — Bài hoàn chỉnh Câu IV.2a: Vẽ hình và Chứng minh bốn điểm cùng thuộc đường tròn (1,0 điểm)",
        "khuon": "khong_vd",
        "lop": [
            ("vd", "v10-021-IV2:a", "TH", False, "[T-48] Tự vẽ hình tam giác nhọn 3 đường cao + chứng minh 4 điểm cùng thuộc đường tròn (khuôn 3/3 Sở)"),
            ("bt", "v10-055-IV2:a", "TH", True, "[T-48] Tự vẽ hình: đường cao tam giác, chứng minh tứ giác AEDB nội tiếp"),
            ("bt", "v10-086-IV2:a", "TH", True, "[T-48] Tự vẽ hình: đường cao tam giác, chứng minh 4 điểm A, E, H, F cùng thuộc đường tròn"),
            ("vd", "v10-076-IV2:a", "TH", False, "[T-49] Tự vẽ hình hai tiếp tuyến + chứng minh 4 điểm cùng thuộc đường tròn"),
            ("bt", "v10-088-IV2:a", "TH", True, "[T-49] Tự vẽ hình: hai tiếp tuyến, chứng minh 4 điểm M, A, O, B cùng thuộc đường tròn"),
            ("vd", "v10-035-IV2:a", "TH", False, "[T-50] Tự vẽ hình: góc vuông phải chứng minh trước (góc nội tiếp chắn nửa đường tròn)"),
        ],
        "btvn": [
            ("bt", "v10-006-IV2:a", "TH", True, "[T-48] Tự vẽ hình: hai đường cao, chứng minh tứ giác BEDC nội tiếp"),
            ("bt", "v10-016-IV2:a", "TH", True, "[T-48] Tự vẽ hình: tam giác nhọn 3 đường cao, chứng minh 4 điểm A, F, H, E cùng thuộc đường tròn"),
            ("bt", "v10-063-IV2:a", "TH", True, "[T-48] Tự vẽ hình: hình chiếu vuông góc, chứng minh 4 điểm A, M, E, F cùng thuộc đường tròn"),
            ("bt", "v10-027-IV2:a", "TH", True, "[T-49] Tự vẽ hình: hai tiếp tuyến, chứng minh tứ giác MAOB nội tiếp"),
            ("bt", "v10-072-IV2:a", "TH", True, "[T-49] Tự vẽ hình: hai tiếp tuyến, chứng minh 4 điểm A, M, B, O cùng thuộc đường tròn"),
            ("bt", "v10-056-IV2:a", "TH", True, "[T-50] Tự vẽ hình: góc nội tiếp chắn nửa đường tròn, chứng minh 4 điểm O, I, E, D cùng thuộc đường tròn"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 11: Câu IV.2 hoàn chỉnh ĐỦ a) + b) — Đẳng thức tích & tam giác đồng dạng (2,5đ)
    # ------------------------------------------------------------------
    {
        "so": 11,
        "title": "CĐ 11 — Bài hoàn chỉnh Câu IV.2 (đủ a, b): Đẳng thức tích và tam giác đồng dạng (2,5 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-055-IV2:ab", "VD", False, "[T-52] Bài hoàn chỉnh a + b: 4 điểm thuộc đường tròn + đường kính AM chứng minh AB.AC = AM.AD"),
            ("bt", "v10-006-IV2:ab", "VD", True, "[T-52] Bài hoàn chỉnh a + b (tự vẽ hình): BEDC nội tiếp + AE.AB = AD.AC"),
            ("bt", "v10-016-IV2:ab", "VD", True, "[T-52] Bài hoàn chỉnh a + b (tự vẽ hình): A, F, H, E thuộc đường tròn + kẻ đường kính AM chứng minh AD.AM = AB.AC"),
            ("vd", "v10-007-IV2:ab", "VD", False, "[T-53] Bài hoàn chỉnh a + b: 4 điểm thuộc đường tròn + bắc cầu 2 cặp đồng dạng CA² = CH.CO = CD.CB"),
            ("bt", "v10-014-42:ab", "VD", True, "[T-53] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + bắc cầu DH.DO = DE.DB"),
        ],
        "btvn": [
            ("bt", "v10-094-IV2:ab", "VD", True, "[T-52] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + AK.AE = AI.AB"),
            ("bt", "v10-025-IV2:ab", "VD", True, "[T-52] Bài hoàn chỉnh a + b (tự vẽ hình): BNMC nội tiếp + AN.AB = AM.AC"),
            ("bt", "v10-015-IV2:ab", "VD", True, "[T-52] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + CH.CA = 2R²"),
            ("bt", "v10-035-IV2:ab", "VD", True, "[T-52] Bài hoàn chỉnh a + b (tự vẽ hình): C, I, H, Q thuộc đường tròn + CI.AI = HI.BI"),
            ("bt", "v10-017-IV2:ab", "VD", True, "[T-53] Bài hoàn chỉnh a + b (tự vẽ hình): M, K, B, H thuộc đường tròn + BH.BA = BK.BC"),
        ],
    },
    # ------------------------------------------------------------------
    # CĐ 12: Câu IV.2 hoàn chỉnh ĐỦ a) + b) — Vuông góc, song song, tam giác cân, phân giác (2,5đ)
    # ------------------------------------------------------------------
    {
        "so": 12,
        "title": "CĐ 12 — Bài hoàn chỉnh Câu IV.2 (đủ a, b): Vuông góc, song song, tam giác cân và phân giác (2,5 điểm)",
        "khuon": "chung_minh",
        "lop": [
            ("vd", "v10-021-IV2:ab", "VD", False, "[T-56] Bài hoàn chỉnh a + b: BFEC nội tiếp + chứng minh OA ⊥ EF (khuôn Đề Sở 2025)"),
            ("bt", "v10-038-IV2:ab", "VD", True, "[T-56] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + chứng minh HP ⊥ MN"),
            ("bt", "v10-044-IV2:ab", "VD", True, "[T-56 + T-57] Bài hoàn chỉnh a + b (tự vẽ hình): BCEF nội tiếp + AP ⊥ EF và IK // AP"),
            ("vd", "v10-037-IV2:ab", "VD", False, "[T-59 + T-55] Bài hoàn chỉnh a + b: ABDE nội tiếp + phân giác EDF và EH = EK"),
            ("bt", "v10-085-IV2:ab", "VD", True, "[T-59] Bài hoàn chỉnh a + b (tự vẽ hình): A, E, D, C thuộc đường tròn + BHKC là hình thang cân"),
        ],
        "btvn": [
            ("bt", "v10-008-IV2:ab", "VD", True, "[T-56 + T-59] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + OI ⊥ AB và tam giác OCH cân"),
            ("bt", "v10-158-IV2:ab", "VD", True, "[T-56 + T-57] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + MN // DE và OC ⊥ MN"),
            ("bt", "v10-067-IV2:ab", "VD", True, "[T-59] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + M là trung điểm BC"),
            ("bt", "v10-091-IV2:ab", "VD", True, "[T-59] Bài hoàn chỉnh a + b (tự vẽ hình): B, F, E, C đồng viên + AKMN là hình bình hành"),
            ("bt", "v10-024-IV2:ab", "VD", True, "[T-55 + T-57] Bài hoàn chỉnh a + b (tự vẽ hình): 4 điểm thuộc đường tròn + EH là phân giác và DF // HE"),
        ],
    },
]

THOILUONG = [
    "Mỗi chuyên đề \\textbf{1 buổi 90 phút} (trừ $10$ phút nghỉ $=$ $80$ phút học thật): \\textbf{phần GV giảng $=$ thời gian chữa các câu Ví dụ mẫu} $+$ HS tự làm các bài hoàn chỉnh.",
    "\\textbf{Nguyên tắc bài hoàn chỉnh:} không cắt rời ý lẻ; mỗi bài giữ nguyên cấu trúc đề thi vào 10 (Câu I đủ 1+2, Câu II đủ 2 ý hoặc 3 ý, Câu IV.1 đủ a+b, Câu IV.2 đủ a+b), xếp từ dễ đến khó.",
    "\\textbf{Trọng số theo thống kê 149 đề $+$ 3 Đề Sở:} dạng cốt lõi (ra ở $40$--$100\\%$ đề và Đề Sở) chiếm $70$--$90\\%$ số bài; dạng phụ ($5$--$15\\%$) chỉ giữ $1$--$2$ bài.",
    "\\textbf{BTVN ngang giờ dạy ($80$--$90$ phút/chuyên đề):} bài hoàn chỉnh để HS rèn đúng nhịp phòng thi tại nhà. Riêng CĐ 2 rút gọn căn đẩy nhịp nhanh hơn ($\\approx 7$--$8$ phút/bài): $6$ bài trên lớp $+$ $12$ bài BTVN.",
    "\\textbf{Tổng 12 buổi $=$ 1080 phút ($= 24$ tiết).} $100\\%$ từ đề KSCL/Thi thử Hà Nội 2025--2026; giữ nguyên $2$ đề Sở 2025, 2026 cho thi thử.",
    "\\textbf{Không dạy (13 dạng bỏ):} V10-08, V10-11, V10-14, V10-17, V10-18, V10-23, ý c hình VDC (V10-25, V10-26) và Câu V (V10-27..31).",
]

KIEN_THUC_NEN = [
    "\\textbf{Thống kê -- Xác suất:} công thức tần số tương đối $f = \\dfrac{m}{N}\\cdot 100\\%$; không gian mẫu một hành động và bảng cặp hai hành động.",
    "\\textbf{Căn thức:} hằng đẳng thức $x - a^2 = (\\sqrt{x}-a)(\\sqrt{x}+a)$, đổi dấu mẫu đối $a^2 - x = -(x - a^2)$, chia đa thức ẩn $\\sqrt{x}$ tách phần nguyên.",
    "\\textbf{Lập PT / hệ PT:} tăng giảm $p\\%$ ($1 \\pm \\dfrac{p}{100}$), $s = v \\cdot t$, đổi phút ra giờ, năng suất làm chung $\\dfrac{1}{x} + \\dfrac{1}{y}$.",
    "\\textbf{Định lí Viète:} điều kiện $\\Delta > 0$; $S = -\\dfrac{b}{a}$, $P = \\dfrac{c}{a}$; hạ bậc bằng phương trình gốc.",
    "\\textbf{Hình khối:} $S_{xq}, V$ hình trụ, nón, cầu; phân biệt đường kính $d = 2R$; nguyên lí vật chìm ($V_{\\text{dâng}} = V_{\\text{vật}}$).",
    "\\textbf{Hình học phẳng:} hai tam giác vuông chung cạnh huyền; tiếp tuyến vuông góc bán kính; góc nội tiếp; tứ giác nội tiếp; tam giác đồng dạng (g.g, c.g.c).",
]

LYTHUYET = [
    "\\textbf{Số liệu khảo sát $149$ đề Hà Nội ($3$ đề Sở $+$ $21$ thi thử $+$ $125$ KSCL 2025--2026):} $18$ dạng Thầy chọn phủ trọn $8{,}5$--$9{,}0$ điểm đề thi chính thức.",
    "\\textbf{Phần GV giảng $=$ thời gian chữa các câu Ví dụ mẫu:} bản Phiếu HS và Slide \\textbf{ẩn lời giải ví dụ} để GV chữa trực tiếp trên bảng; bản Đáp án GV có đủ lời giải chuẩn đi thi.",
    "\\textbf{Bài tập hoàn chỉnh từ dễ đến khó:} HS luyện làm trọn vẹn từng câu đúng như phòng thi (không cắt ý lẻ, không điền khuyết, không gợi ý).",
    "\\textbf{Mục tiêu:} ăn chắc $6{,}5$--$7{,}0$ điểm nền (CĐ 1, 2, 6, 7, 9, 10) và vươn lên $7{,}5$--$8{,}5$ điểm ở các ý phân loại vừa tầm (CĐ 3--5, 8, 11--12).",
]

VIDU = [
    "Mỗi chuyên đề có $1$--$3$ bài Ví dụ mẫu hoàn chỉnh trích từ đề KSCL/Thi thử Hà Nội — đây chính là toàn bộ phần GV giảng tại lớp ($15$--$25$ phút).",
    "Phiếu HS và Slide chỉ in đề bài ví dụ (bỏ phần Lời giải); Đáp án GV in đầy đủ lời giải chuẩn bài thi.",
]

DANG_VD = [
    "\\textbf{CĐ 3--5 (Câu II.3):} So sánh/BPT ($54\\%$, $2/3$ Sở), $P$ nguyên ($26\\%$, Sở 2026), GTLN/GTNN ($15\\%$).",
    "\\textbf{CĐ 6 (Câu III):} Lập hệ làm chung, làm riêng ($8\\%$ đề).",
    "\\textbf{CĐ 8 (Câu III.3):} Viète hạ bậc không đối xứng (Sở 2026), PT bằng số tìm $m$ (Sở 2025), hệ thức trị tuyệt đối ($18\\%$).",
    "\\textbf{CĐ 11--12 (Câu IV.2b):} Đẳng thức tích 1 cặp đồng dạng ($68\\%$, $3/3$ Sở) và 2 cặp bắc cầu ($13\\%$); vuông góc ($23\\%$, Sở 2025/2026), tam giác cân/đoạn bằng nhau ($30\\%$, Sở 2026).",
]

LOISAI = [
    "\\textbf{Câu I:} nhầm tần số với tần số tương đối; tính sai cỡ mẫu $N$; đếm thiếu cặp kết quả 2 hành động.",
    "\\textbf{Câu II:} quên kiểm tra ĐKXĐ; sai dấu $4 - x = -(x - 4)$; quên $P \\ge 0$ khi bình phương $\\sqrt{P} < k$; nhầm $x$ thực với $x$ nguyên.",
    "\\textbf{Câu III:} quên đổi phút ra giờ; quên đối chiếu điều kiện loại nghiệm; quên tính $\\Delta > 0$ trước khi dùng Viète.",
    "\\textbf{Câu IV.1:} thay đường kính vào chỗ bán kính $R$; sai đổi đơn vị $\\text{cm}^3$ sang lít; làm tròn ở bước trung gian.",
    "\\textbf{Câu IV.2:} vẽ hình sai tỉ lệ ($AB < AC$); quên nêu đường kính của đường tròn; dùng thẳng hệ thức lượng thay vì chứng minh đồng dạng.",
]

KIENTHUC_NB = [
    "Đọc bảng/biểu đồ tần số ghép nhóm, công thức $f = \\dfrac{m}{N}\\cdot 100\\%$ và $P(A) = \\dfrac{n(A)}{n(\\Omega)}$.",
    "Điều kiện xác định, hằng đẳng thức $x - a^2$, công thức hình trụ/nón/cầu, dấu hiệu 4 điểm thuộc đường tròn.",
]


def dung_phieu(p: dict) -> list[dict]:
    rows, cho, stt = [], [], 0
    for doan in ("lop", "btvn"):
        seg = "onclass" if doan == "lop" else "btvn"
        for loai, ma, muc, ve, hoi in p[doan]:
            for g in refs(ma):
                assert g in BANK, f"CĐ {p['so']}: mã câu không có trong ngân hàng: {ma}"
                assert not g.startswith("so-hn-"), f"CĐ {p['so']}: không dùng đề Sở chính thức: {ma}"
            if loai == "vd":
                cho.append((ma, muc, hoi))
                continue
            stt += 1
            r = {
                "dang": f"\\textbf{{Bài {stt}{' (BTVN)' if doan == 'btvn' else ''}.}} " + mo_ta(ma, hoi),
                "band": muc,
                "loai": LOAI[muc],
                "decompose": "none",
                "vidu": 0,
                "onclass": 0,
                "btvn": 0,
                "lythuyet": 0,
                "source_refs": refs(ma),
                "gian_giao": "",
            }
            r[seg] = 1
            if ve:
                r["ve_hinh"] = {seg: 1}
            if cho:
                assert all(m == muc for _, m, _ in cho), f"CĐ {p['so']} Bài {stt}: ví dụ khác mức"
                vds = "; ".join(f"{tex(h)} \\textit{{({nguon_ngan(m)})}}" for m, _, h in cho)
                r["dang"] = f"\\textit{{Ví dụ mẫu (GV giảng):}} {vds}. \\newline " + r["dang"]
                r["vidu"] = len(cho)
                r["gian_giao"] = "dien-khuyet"
                r["source_refs"] = [x for m, _, _ in cho for x in refs(m)] + r["source_refs"]
                cho = []
            rows.append(r)
    assert not cho, f"CĐ {p['so']}: ví dụ cuối không có bài đi sau"
    return rows


def dung() -> dict:
    phieu = []
    for p in PHIEU:
        phieu.append({
            "code": f"CD{p['so']}",
            "title": p["title"],
            "so_ca": 1,
            "khuon": p["khuon"],
            "rows": dung_phieu(p),
        })

    return {
        "slug": "on-thi-vao-10-lop-9c",
        "title": "Chương trình 12 Chuyên đề Ôn thi vào 10 — Lớp 9C (Bài hoàn chỉnh, theo thống kê 149 đề)",
        "grade": "lop-9",
        "subject": "hinh-hoc",
        "tier": "C",
        "tuan": "34--45",
        "chuong": "on-thi-vao-10",
        "khong_kiem_tra": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "thoiluong": THOILUONG,
        "kien_thuc_nen": KIEN_THUC_NEN,
        "lythuyet": LYTHUYET,
        "vidu": VIDU,
        "dang_vd": DANG_VD,
        "loisai": LOISAI,
        "kienthuc_nb": KIENTHUC_NB,
        "phieu": phieu,
    }


if __name__ == "__main__":
    spec = dung()
    rates = {
        "vidu": {"NB": 1.5, "TH": 7.0, "VD": 10.0},
        "onclass": {"NB": 2.5, "TH": 10.0, "VD": 16.0},
        "btvn": {"NB": 2.2, "TH": 8.7, "VD": 14.0},
    }
    for p in spec["phieu"]:
        mins = {"vidu": 0.0, "onclass": 0.0, "btvn": 0.0}
        cnts = {"vidu": 0, "onclass": 0, "btvn": 0}
        for r in p["rows"]:
            b = r["band"]
            vh = r.get("ve_hinh", {})
            for seg in ("vidu", "onclass", "btvn"):
                if r[seg]:
                    cnts[seg] += r[seg]
                    mins[seg] += r[seg] * rates[seg][b] + vh.get(seg, 0) * 5.0
        print(
            f"{p['code']:4} | VD:{cnts['vidu']} ({mins['vidu']:4.1f}') "
            f"| Lớp:{cnts['onclass']} ({mins['onclass']:4.1f}') [Tổng {mins['vidu']+mins['onclass']:4.1f}'] "
            f"| BTVN:{cnts['btvn']:2d} ({mins['btvn']:4.1f}')"
        )
    if "--ghi" in sys.argv:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(ROOT))
