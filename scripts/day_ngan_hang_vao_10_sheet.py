#!/usr/bin/env python3
"""Gộp, kiểm định & đẩy ngân hàng đề Vào 10 Hà Nội lên tab 47 cột của Google Sheet 'Phân dạng lớp 9'.

Sheet đích: 1OuzuBOhfWQu5RQJ7BxRRpP98bs6aOin2xvN0udz8yqg
Tab mới:    'Ngân hàng Vào 10 HN' (chuẩn 47 cột A..AU, giữ nguyên trọng số & công thức tự tính điểm lớp C/B/X
            như tab 'Ngân hàng câu').

Dùng:
    .venv/bin/python scripts/day_ngan_hang_vao_10_sheet.py --dry-run   # kiểm định & xem thống kê, chưa ghi Sheet
    .venv/bin/python scripts/day_ngan_hang_vao_10_sheet.py --push      # kiểm định + lưu snapshot + đẩy lên Sheet
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
WORK_DIR = ROOT / "storage" / "gemini" / "vao10-hn"
BAN_GHI_DIR = WORK_DIR / "ban-ghi"
SNAP_OUT = ROOT / "inputs" / "refs" / "ngan-hang-sheet" / "lop-9" / "ngan-hang-vao-10-hn-2025-2026.json"

SPREADSHEET_ID = "1OuzuBOhfWQu5RQJ7BxRRpP98bs6aOin2xvN0udz8yqg"
TAB_TITLE = "Ngân hàng Vào 10 HN"

# Bảng 43 mã dạng chuẩn hóa từ tab 'Danh mục dạng chuẩn' → (Nhãn chương, Tên dạng chuẩn, Bài SGK, Chuyên đề 9C)
DANG_CHUAN: dict[str, tuple[str, str, str, str]] = {
    "D01": ("[I]", "Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn", "Bài 1", "Nền Hệ PT"),
    "D02": ("[I]", "Giải hệ phương trình bậc nhất hai ẩn", "Bài 2", "Luyện đề · Giải hệ PT"),
    "D03": ("[I]", "Giải hệ phương trình quy về bậc nhất (đặt ẩn phụ)", "Bài 2", "Luyện đề · Giải hệ đặt ẩn phụ"),
    "D04": ("[I]", "Giải bài toán bằng cách lập hệ phương trình", "Bài 3", "CĐ 6 · Câu III.2 (Lập hệ PT)"),
    "D05": ("[I]", "Hệ phương trình và đường thẳng chứa tham số", "Bài 2", "Nâng cao Hệ PT tham số"),
    "D06": ("[II]", "Giải phương trình bậc nhất một ẩn", "Bài 4", "Nền PT bậc nhất"),
    "D07": ("[II]", "Giải phương trình tích", "Bài 4", "Nền PT tích"),
    "D08": ("[II]", "Giải phương trình chứa ẩn ở mẫu", "Bài 4", "Nền PT chứa ẩn ở mẫu"),
    "D09": ("[II]", "Bất đẳng thức và tính chất (Cực trị / Tối ưu)", "Bài 5", "CĐ 15 · Câu V (Tối ưu / BĐT)"),
    "D10": ("[II]", "Giải bất phương trình bậc nhất một ẩn và bài toán thực tế", "Bài 6", "CĐ 10 · BPT & Thực tế"),
    "D11": ("[III]", "Khái niệm và tính chất căn bậc hai, căn bậc ba", "Bài 7, 10", "CĐ 4 · ĐKXĐ & Căn thức"),
    "D12": ("[III]", "Biến đổi và tính giá trị biểu thức số chứa căn", "Bài 8, 9", "CĐ 4 · Biểu thức căn số"),
    "D13": ("[III]", "Rút gọn biểu thức chứa căn thức bậc hai", "Bài 9", "CĐ 4 · Câu II.2 (Rút gọn căn)"),
    "D14": ("[III]", "Câu hỏi phụ sau rút gọn biểu thức chứa căn", "Bài 9", "CĐ 9, 10, 14 · Câu II.1 & II.3"),
    "D15": ("[III]", "Giải phương trình chứa căn thức bậc hai", "Bài 9", "Luyện đề · PT chứa căn"),
    "D16": ("[IV]", "Hệ thức lượng về cạnh và đường cao trong tam giác vuông", "Ôn tập Ch.IV", "Nền Hình Câu IV"),
    "D17": ("[IV]", "Tỉ số lượng giác của góc nhọn", "Bài 11", "Nền Hình Câu IV"),
    "D18": ("[IV]", "Hệ thức giữa cạnh và góc - Giải tam giác vuông", "Bài 12", "Nền Hình Câu IV"),
    "D19": ("[IV]", "Ứng dụng thực tế tỉ số lượng giác và hệ thức lượng", "Bài 12", "Toán thực tế TSLG"),
    "D20": ("[V]", "Khái niệm đường tròn, tính chất đối xứng và liên hệ đường kính - dây cung", "Bài 13, 14", "CĐ 7–8 · Đường tròn"),
    "D21": ("[V]", "Vị trí tương đối của đường thẳng và đường tròn - Tiếp tuyến", "Bài 16", "CĐ 13 · Tiếp tuyến"),
    "D22": ("[V]", "Tính chất của hai tiếp tuyến cắt nhau", "Bài 16", "CĐ 13 · Hai tiếp tuyến cắt nhau"),
    "D23": ("[V]", "Vị trí tương đối của hai đường tròn", "Bài 17", "Đường tròn nâng cao"),
    "D24": ("[V]", "Bài toán hình học tổng hợp về đường tròn", "Bài 16 (tổng hợp)", "CĐ 12, 13, 15 · Câu IV.2"),
    "D25": ("[VI]", "Hàm số y = ax² (a ≠ 0) và đồ thị (Parabol)", "Bài 18", "Hàm số y = ax²"),
    "D26": ("[VI]", "Sự tương giao giữa Parabol và đường thẳng", "Bài 18", "Ngoài cấu trúc Sở 2025+ (Tương giao cũ)"),
    "D27": ("[VI]", "Giải phương trình bậc hai một ẩn", "Bài 19", "Phiếu 6.1 · Giải PT bậc hai"),
    "D28": ("[VI]", "Định lí Viète và ứng dụng", "Bài 20", "Phiếu 6.2–6.3 · Câu III.3 (Viète)"),
    "D29": ("[VI]", "Giải bài toán bằng cách lập phương trình bậc hai", "Bài 21", "CĐ 5 · Câu III.1 (Lập PT bậc hai)"),
    "D30": ("[VII]", "Bảng tần số và bảng tần số tương đối", "Bài 22, 23", "CĐ 2–3 · Câu I.1 (Thống kê)"),
    "D31": ("[VII]", "Biểu diễn dữ liệu bằng biểu đồ tần số và tần số tương đối", "Bài 22, 23", "CĐ 2–3 · Câu I.1 (Đọc biểu đồ)"),
    "D32": ("[VII]", "Bảng tần số và biểu đồ tần số ghép nhóm", "Bài 24", "CĐ 2–3 · Câu I.1 (Tần số ghép nhóm)"),
    "D33": ("[VII]", "Phân tích và so sánh các mẫu số liệu thống kê", "Bài 24", "CĐ 2–3 · Câu I.1 (Thống kê)"),
    "D34": ("[VIII]", "Không gian mẫu và biến cố trong mô hình xác suất", "Bài 25", "CĐ 2–3 · Câu I.2 (Xác suất)"),
    "D35": ("[VIII]", "Tính xác suất của biến cố trong mô hình xác suất", "Bài 26", "CĐ 2–3 · Câu I.2 (Xác suất)"),
    "D36": ("[VIII]", "Xác suất thực nghiệm và ứng dụng thực tế", "Bài 26", "Xác suất thực nghiệm"),
    "D37": ("[IX]", "Đường tròn ngoại tiếp và đường tròn nội tiếp tam giác", "Bài 28", "CĐ 7–8 · Đường tròn ngoại/nội tiếp"),
    "D38": ("[IX]", "Tứ giác nội tiếp đường tròn", "Bài 29", "CĐ 7–8, 12 · Câu IV.2a/b (Tứ giác nội tiếp)"),
    "D39": ("[IX]", "Đa giác đều và các hình học phẳng liên quan", "Bài 30", "Đa giác đều"),
    "D40": ("[X]", "Hình trụ (diện tích xung quanh, thể tích và bài toán thực tế)", "Bài 31", "Phiếu 10.2 (CĐ 1) · Câu IV.1 (Hình trụ)"),
    "D41": ("[X]", "Hình nón (diện tích xung quanh, thể tích và bài toán thực tế)", "Bài 31", "Phiếu 10.2 (CĐ 1) · Câu IV.1 (Hình nón)"),
    "D42": ("[X]", "Hình cầu (diện tích mặt cầu, thể tích và bài toán thực tế)", "Bài 32", "Phiếu 10.2 (CĐ 1) · Câu IV.1 (Hình cầu)"),
    "D43": ("[X]", "Khối ghép và bài toán tối ưu hình học không gian", "Bài 31, 32", "Phiếu 10.2 (CĐ 1) · Câu IV.1 (Khối ghép)"),
}

VALID_MUC = {"NB", "TH", "VD", "VDC"}
MUC_RANK = {"NB": 1, "TH": 2, "VD": 3, "VDC": 4}
PHUT_TL = {"NB": 5, "TH": 6, "VD": 10, "VDC": 13}
PHUT_NGAN = {"NB": 1, "TH": 2, "VD": 3, "VDC": 4}
VALID_FMT = {
    "Tự luận",
    "Trắc nghiệm chọn đáp án",
    "Trắc nghiệm đúng sai",
    "Trả lời ngắn",
    "Điền khuyết",
}

HEADER_ROWS_1_TO_5: list[list] = [
    [
        "NGÂN HÀNG CÂU HỎI ĐỀ THI & ĐỀ THI THỬ VÀO 10 HÀ NỘI (2025–2026) — CHUẨN 47 CỘT (BÓC TỪ ẢNH GỐC)"
    ]
    + [""] * 46,
    [
        "Phục vụ xây dựng 13 Chuyên đề Vào 10 (CĐ 2–17) & 20 Đề thi thử (TT01–TT20). Lọc cột O (Câu Sở), cột F (Chuyên đề), cột AC (Chương), cột AR = 'Đưa vào bài'."
    ]
    + [""] * 29
    + ["Trọng số lớp C", 3, 1, 2, 1, 2, 2, 2, 0, "", "", "", "Ngưỡng VD, VDC", 7, "", "", ""],
    [
        "Chấm điểm: T1–T8 (0, 1, 2) ở AF:AM. Điểm lớp C/B/X, ngưỡng và kết luận tự động tính bằng công thức y hệt tab 'Ngân hàng câu'."
    ]
    + [""] * 29
    + ["Trọng số lớp B", 2, 2, 2, 3, 2, 1, 3, 1, "", "", "", "Ngưỡng TH", 6, "", "", ""],
    [
        "Cột R = 'Đã soi' (100% bóc trực tiếp từ ảnh PNG trang đề). Câu dính tương giao Parabol cũ (D26) tự động gắn mã L2 ở cột Q."
    ]
    + [""] * 29
    + ["Trọng số lớp X", 1, 3, 1, 2, 1, 1, 2, 3, "", "", "", "Ngưỡng NB", 5, "", "", ""],
    [
        "Bài cụ thể",
        "Nguồn trong input",
        "Mức độ",
        "Dạng bài",
        "Ưu tiên",
        "Phân loại vào phiếu",
        "Thời lượng (phút)",
        "Thực tế",
        "Format",
        "Mức độ từng ý",
        "Bài học SGK",
        "Ghi chú",
        "Mã câu",
        "Phân loại câu",
        "Đề xuất thuyết minh",
        "Trạng thái",
        "Loại ngay (L1-L5)",
        "Đã soi ảnh",
        "Lớp C",
        "Lớp B",
        "Lớp X",
        "Chọn tay",
        "Loại nguồn",
        "Có hình · ảnh chụp",
        "Mã bài gốc",
        "Dạng từng ý trong đề thật",
        "T7 gợi ý",
        "Kỹ thuật giải",
        "Chương",
        "Nhóm nghi trùng",
        "Cần soát đề",
        "T1 Trọng tâm SGK",
        "T2 Ý toán",
        "T3 Bối cảnh",
        "T4 Phân hoá ý con",
        "T5 Lỗi sai kinh điển",
        "T6 Vừa sức, nghiệm đẹp",
        "T7 Dạng đề thi",
        "T8 Mở rộng",
        "Điểm lớp C",
        "Điểm lớp B",
        "Điểm lớp X",
        "Ngưỡng theo mức",
        "Kết luận lớp C",
        "THẦY DUYỆT (Chờ duyệt / Hay / Không hay)",
        "Lí do chấm",
        "Năm đầu của năm học đề",
    ],
]


def _safe_sheet_text(s: str) -> str:
    s = str(s or "").strip()
    if s.startswith(("=", "+", "-", "@")):
        return "'" + s
    return s


def _calc_minutes(rec: dict) -> int:
    fmt = rec.get("fmt", "Tự luận")
    ys = rec.get("y") or [{"nhan": "", "muc": rec.get("muc", "TH")}]
    if fmt != "Tự luận":
        if fmt == "Trắc nghiệm đúng sai":
            return max(4, len(ys))
        return sum(PHUT_NGAN.get(y.get("muc", "NB"), 2) for y in ys)
    total = sum(PHUT_TL.get(y.get("muc", "TH"), 6) for y in ys)
    # Bài hình phẳng tổng hợp ≥ 2 ý mà HS tự dựng hình: +5 phút vẽ hình
    ch_main = DANG_CHUAN.get(rec.get("ma_dang_chinh", ""), ("", "", "", ""))[0]
    if ch_main in ("[V]", "[IX]") and len(ys) >= 2:
        total += 5
    return total


def _loai_4b(muc: str, ys: list[dict]) -> str:
    if muc in ("VD", "VDC"):
        return "VD lẻ" if len(ys) <= 1 else "TH ghép bài"
    if muc == "TH":
        return "TH ghép bài" if len(ys) >= 2 else "TH lẻ LT"
    return "NB lẻ LT"


def validate_and_normalize(records: list[dict]) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    seen_ids: Counter[str] = Counter(r.get("id", "") for r in records)
    normed: list[dict] = []

    for idx, r in enumerate(records, 1):
        rid = str(r.get("id", "")).strip()
        if not rid:
            errors.append(f"Bản ghi #{idx}: thiếu 'id'")
            continue
        if seen_ids[rid] > 1:
            errors.append(f"ID trùng: {rid}")

        de_txt = str(r.get("de", "")).strip()
        if len(de_txt) < 8:
            errors.append(f"{rid}: đề quá ngắn hoặc rỗng")
        if re.search(r"\\frac|\\sqrt|\\widehat|\\begin\{", de_txt):
            errors.append(f"{rid}: còn sót mã LaTeX thô trong đề")

        ys = r.get("y") or []
        if not isinstance(ys, list) or not ys:
            ys = [
                {
                    "nhan": "",
                    "muc": r.get("muc", "TH"),
                    "ma_dang": r.get("ma_dang_chinh", "D13"),
                    "cau_so": r.get("cau_so", "Khác"),
                }
            ]

        for y in ys:
            if y.get("muc") not in VALID_MUC:
                errors.append(f"{rid}: mức ý lạ '{y.get('muc')}'")
            if y.get("ma_dang") not in DANG_CHUAN:
                errors.append(f"{rid}: mã dạng ý lạ '{y.get('ma_dang')}'")

        ma_chinh = r.get("ma_dang_chinh") or ys[-1].get("ma_dang", "")
        if ma_chinh not in DANG_CHUAN:
            errors.append(f"{rid}: ma_dang_chinh lạ '{ma_chinh}'")

        muc_chinh = r.get("muc") or max(
            (y.get("muc", "TH") for y in ys), key=lambda m: MUC_RANK.get(m, 2)
        )
        if muc_chinh not in VALID_MUC:
            errors.append(f"{rid}: mức chính lạ '{muc_chinh}'")

        fmt = r.get("fmt", "Tự luận")
        if fmt not in VALID_FMT:
            fmt = "Tự luận"

        ts = r.get("t") or []
        if not isinstance(ts, list) or len(ts) != 8 or not all(isinstance(x, int) and 0 <= x <= 2 for x in ts):
            errors.append(f"{rid}: mảng điểm 't' phải gồm đúng 8 số nguyên 0..2 (nhận được {ts})")

        loai_ngay = str(r.get("loai_ngay", "")).strip()
        if ma_chinh == "D26" and not loai_ngay:
            loai_ngay = "L2"

        normed.append(
            {
                **r,
                "id": rid,
                "de": de_txt,
                "fmt": fmt,
                "muc": muc_chinh,
                "ma_dang_chinh": ma_chinh,
                "y": ys,
                "loai_ngay": loai_ngay,
            }
        )

    # Sắp xếp: theo Câu đề Sở (I.1 -> V), sau đó mức độ cao xuống thấp
    normed.sort(key=lambda x: (str(x.get("cau_so", "Z")), -MUC_RANK.get(x["muc"], 0), x["id"]))
    return normed, errors


def build_sheet_rows(records: list[dict]) -> list[list]:
    rows: list[list] = list(HEADER_ROWS_1_TO_5)
    for offset, r in enumerate(records):
        row_no = 6 + offset
        ys = r["y"]
        ma_chinh = r["ma_dang_chinh"]
        ch_main, ten_dang, bai_sgk, cd_phuc_vu = DANG_CHUAN[ma_chinh]

        # Tập hợp tất cả chương xuất hiện trong các ý
        chuongs = []
        for y in ys:
            ch = DANG_CHUAN[y["ma_dang"]][0]
            if ch not in chuongs:
                chuongs.append(ch)
        if ch_main not in chuongs:
            chuongs.insert(0, ch_main)
        chuong_str = " · ".join(chuongs)

        if len(ys) == 1 and not ys[0].get("nhan"):
            muc_y_str = ys[0]["muc"]
            dang_y_str = f"{ys[0]['ma_dang']} ({DANG_CHUAN[ys[0]['ma_dang']][1]}) [{ys[0]['muc']}]"
        else:
            muc_y_str = " · ".join(
                f"{y['nhan']}) {y['muc']}" if y.get("nhan") else y["muc"] for y in ys
            )
            dang_y_str = " · ".join(
                f"{y['nhan']}) {y['ma_dang']} [{y['muc']}]" if y.get("nhan") else f"{y['ma_dang']} [{y['muc']}]"
                for y in ys
            )

        cau_so_set = []
        for y in ys:
            cs = y.get("cau_so") or r.get("cau_so", "")
            if cs and cs not in cau_so_set:
                cau_so_set.append(cs)
        cau_so_str = " · ".join(cau_so_set) if cau_so_set else str(r.get("cau_so", ""))

        co_hinh_str = f"Có hình ({r.get('anh', '')})" if r.get("co_hinh") else ""
        ts = r["t"]
        t7_goi_y = ts[6]

        rows.append(
            [
                _safe_sheet_text(r["de"]),                                  # A: Bài cụ thể
                _safe_sheet_text(r.get("nguon", "")),                       # B: Nguồn trong input
                r["muc"],                                                   # C: Mức độ
                f"{ma_chinh} — {ten_dang}",                                 # D: Dạng bài
                "Ưu tiên 1: Đề thi",                                        # E: Ưu tiên
                cd_phuc_vu,                                                 # F: Phân loại vào phiếu (Chuyên đề)
                _calc_minutes(r),                                           # G: Thời lượng (phút)
                "Có" if r.get("thuc_te") else "Không",                      # H: Thực tế
                r["fmt"],                                                   # I: Format
                muc_y_str,                                                  # J: Mức độ từng ý
                bai_sgk,                                                    # K: Bài học SGK
                _safe_sheet_text(r.get("ghi_chu", "")),                     # L: Ghi chú
                r["id"],                                                    # M: Mã câu
                _loai_4b(r["muc"], ys),                                     # N: Phân loại câu
                f"Câu {cau_so_str}" if cau_so_str else "",                  # O: Đề xuất thuyết minh (Vị trí câu Sở)
                "Chờ chọn",                                                 # P: Trạng thái
                r.get("loai_ngay", ""),                                     # Q: Loại ngay (L1-L5)
                "Đã soi",                                                   # R: Đã soi ảnh
                f'=IF(AN{row_no}="","",IF(AND($Q{row_no}="",AN{row_no}>=$AQ{row_no}),"x",""))',  # S: Lớp C
                f'=IF(AO{row_no}="","",IF(AND($Q{row_no}="",AO{row_no}>=$AQ{row_no}),"x",""))',  # T: Lớp B
                f'=IF(AP{row_no}="","",IF(AND($Q{row_no}="",AP{row_no}>=$AQ{row_no}),"x",""))',  # U: Lớp X
                "",                                                         # V: Chọn tay
                r.get("loai_nguon", "Đề thi thử Vào 10 HN"),                # W: Loại nguồn
                co_hinh_str,                                                # X: Có hình · ảnh chụp
                r["id"],                                                    # Y: Mã bài gốc
                dang_y_str,                                                 # Z: Dạng từng ý trong đề thật
                t7_goi_y,                                                   # AA: T7 gợi ý
                _safe_sheet_text(r.get("ky_thuat", "")),                    # AB: Kỹ thuật giải
                chuong_str,                                                 # AC: Chương
                "",                                                         # AD: Nhóm nghi trùng
                _safe_sheet_text(r.get("can_soat", "")),                    # AE: Cần soát đề
                ts[0],                                                      # AF: T1
                ts[1],                                                      # AG: T2
                ts[2],                                                      # AH: T3
                ts[3],                                                      # AI: T4
                ts[4],                                                      # AJ: T5
                ts[5],                                                      # AK: T6
                ts[6],                                                      # AL: T7
                ts[7],                                                      # AM: T8
                f'=IF(COUNT($AF{row_no}:$AM{row_no})<8,"",ROUND(SUMPRODUCT($AF{row_no}:$AM{row_no},$AF$2:$AM$2)/(2*SUM($AF$2:$AM$2))*10,1))',  # AN
                f'=IF(COUNT($AF{row_no}:$AM{row_no})<8,"",ROUND(SUMPRODUCT($AF{row_no}:$AM{row_no},$AF$3:$AM$3)/(2*SUM($AF$3:$AM$3))*10,1))',  # AO
                f'=IF(COUNT($AF{row_no}:$AM{row_no})<8,"",ROUND(SUMPRODUCT($AF{row_no}:$AM{row_no},$AF$4:$AM$4)/(2*SUM($AF$4:$AM$4))*10,1))',  # AP
                f'=IF($C{row_no}="TH",$AR$3,IF($C{row_no}="NB",$AR$4,$AR$2))',  # AQ
                f'=IF($Q{row_no}<>"","Loại ("&$Q{row_no}&")",IF($AN{row_no}="","Chưa chấm",IF($AN{row_no}>=$AQ{row_no},"Đưa vào bài",IF($AN{row_no}>=5,"Dự phòng / sửa","Loại hoặc sửa"))))',  # AR
                "Chờ duyệt",                                                # AS: THẦY DUYỆT
                _safe_sheet_text(r.get("ly_do_cham", "")),                  # AT: Lí do chấm
                r.get("nam_dau", 2025),                                     # AU: Năm đầu của năm học đề
            ]
        )
    return rows


def _run_gsheets(*cmd_args: str) -> str:
    res = subprocess.run(["gsheets", *cmd_args], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gsheets {' '.join(cmd_args[:4])} lỗi: {res.stderr or res.stdout}")
    return res.stdout


def push_to_google_sheet(rows: list[list]) -> None:
    sheets_json = json.loads(_run_gsheets("readonly", "list-sheets", SPREADSHEET_ID, "--json"))
    sheet_id: int | None = None
    for s in sheets_json:
        if s.get("title") == TAB_TITLE:
            sheet_id = int(s.get("sheetId", s.get("id")))
            break

    if sheet_id is None:
        _run_gsheets("mutate", "add-sheet", SPREADSHEET_ID, "--title", TAB_TITLE)
        sheets_json = json.loads(_run_gsheets("readonly", "list-sheets", SPREADSHEET_ID, "--json"))
        sheet_id = next(int(s.get("sheetId", s.get("id"))) for s in sheets_json if s.get("title") == TAB_TITLE)
        print(f"  ✓ Đã tạo tab mới '{TAB_TITLE}' (sheetId={sheet_id})", flush=True)
    else:
        print(f"  ✓ Cập nhật tab '{TAB_TITLE}' (sheetId={sheet_id})", flush=True)

    # Mở rộng kích thước lưới đủ số dòng × 47 cột
    target_rows = len(rows) + 25
    raw_init = {
        "requests": [
            {
                "updateSheetProperties": {
                    "properties": {
                        "sheetId": sheet_id,
                        "gridProperties": {
                            "rowCount": target_rows,
                            "columnCount": 47,
                            "frozenRowCount": 5,
                            "frozenColumnCount": 1,
                        },
                    },
                    "fields": "gridProperties(rowCount,columnCount,frozenRowCount,frozenColumnCount)",
                }
            }
        ]
    }
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        json.dump(raw_init, tf, ensure_ascii=False)
        tf_path = tf.name
    _run_gsheets("mutate", "raw-batch", SPREADSHEET_ID, "-f", tf_path)
    Path(tf_path).unlink(missing_ok=True)

    # Xoá dữ liệu cũ nếu có rồi ghi theo từng khối 200 dòng
    _run_gsheets("mutate", "clear", SPREADSHEET_ID, f"'{TAB_TITLE}'!A1:AU{target_rows}")
    chunk_size = 200
    for start in range(0, len(rows), chunk_size):
        sub = rows[start : start + chunk_size]
        r1 = start + 1
        r2 = start + len(sub)
        ops = [{"op": "write", "range": f"'{TAB_TITLE}'!A{r1}:AU{r2}", "data": sub}]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
            json.dump(ops, tf, ensure_ascii=False)
            op_path = tf.name
        _run_gsheets("mutate", "batch", SPREADSHEET_ID, "-f", op_path)
        Path(op_path).unlink(missing_ok=True)
        print(f"  ✓ Đã ghi dòng {r1}..{r2}/{len(rows)}", flush=True)

    # Định dạng tiêu đề + màu quy chuẩn (Cam nhạt VD/VDC, Vàng kem Chọn tay, Xanh lá Đưa vào bài, Hồng Loại)
    def _rgb(h: str) -> dict:
        h = h.lstrip("#")
        return {
            "red": int(h[0:2], 16) / 255.0,
            "green": int(h[2:4], 16) / 255.0,
            "blue": int(h[4:6], 16) / 255.0,
        }

    style_reqs = {
        "requests": [
            {
                "repeatCell": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 0, "endColumnIndex": 47},
                    "cell": {
                        "userEnteredFormat": {
                            "backgroundColor": _rgb("#1F4E78"),
                            "textFormat": {"bold": True, "fontSize": 12, "foregroundColor": _rgb("#FFFFFF")},
                        }
                    },
                    "fields": "userEnteredFormat(backgroundColor,textFormat)",
                }
            },
            {
                "repeatCell": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 4, "endRowIndex": 5, "startColumnIndex": 0, "endColumnIndex": 47},
                    "cell": {
                        "userEnteredFormat": {
                            "backgroundColor": _rgb("#D9E1F2"),
                            "textFormat": {"bold": True, "fontSize": 10},
                            "wrapStrategy": "WRAP",
                            "horizontalAlignment": "CENTER",
                        }
                    },
                    "fields": "userEnteredFormat(backgroundColor,textFormat,wrapStrategy,horizontalAlignment)",
                }
            },
            {
                "repeatCell": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 5, "endRowIndex": len(rows), "startColumnIndex": 21, "endColumnIndex": 22},
                    "cell": {"userEnteredFormat": {"backgroundColor": _rgb("#FFF2CC")}},
                    "fields": "userEnteredFormat.backgroundColor",
                }
            },
            {
                "addConditionalFormatRule": {
                    "rule": {
                        "ranges": [{"sheetId": sheet_id, "startRowIndex": 5, "endRowIndex": len(rows), "startColumnIndex": 2, "endColumnIndex": 3}],
                        "booleanRule": {
                            "condition": {"type": "CUSTOM_FORMULA", "values": [{"userEnteredValue": '=OR($C6="VD",$C6="VDC")'}]},
                            "format": {"backgroundColor": _rgb("#FCE4D6"), "textFormat": {"bold": True}},
                        },
                    },
                    "index": 0,
                }
            },
            {
                "addConditionalFormatRule": {
                    "rule": {
                        "ranges": [{"sheetId": sheet_id, "startRowIndex": 5, "endRowIndex": len(rows), "startColumnIndex": 43, "endColumnIndex": 44}],
                        "booleanRule": {
                            "condition": {"type": "TEXT_EQ", "values": [{"userEnteredValue": "Đưa vào bài"}]},
                            "format": {"backgroundColor": _rgb("#E2EFDA"), "textFormat": {"bold": True}},
                        },
                    },
                    "index": 1,
                }
            },
            {
                "addConditionalFormatRule": {
                    "rule": {
                        "ranges": [{"sheetId": sheet_id, "startRowIndex": 5, "endRowIndex": len(rows), "startColumnIndex": 43, "endColumnIndex": 44}],
                        "booleanRule": {
                            "condition": {"type": "TEXT_CONTAINS", "values": [{"userEnteredValue": "Loại"}]},
                            "format": {"backgroundColor": _rgb("#FCE4EC")},
                        },
                    },
                    "index": 2,
                }
            },
        ]
    }
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        json.dump(style_reqs, tf, ensure_ascii=False)
        st_path = tf.name
    _run_gsheets("mutate", "raw-batch", SPREADSHEET_ID, "-f", st_path)
    Path(st_path).unlink(missing_ok=True)
    print(
        f"  ✓ Đã định dạng bảng & gắn công thức chuẩn 47 cột: "
        f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={sheet_id}",
        flush=True,
    )


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="chỉ kiểm định dữ liệu, không đẩy lên Sheet")
    ap.add_argument("--push", action="store_true", help="lưu snapshot & đẩy lên Google Sheet")
    args = ap.parse_args(argv[1:])

    lo_files = sorted(BAN_GHI_DIR.glob("lo-*.json"))
    if not lo_files:
        print(f"⚠ Chưa có file kết quả nào trong {BAN_GHI_DIR.relative_to(ROOT)} (hãy chạy workflow trước).")
        return 0 if args.dry_run else 1

    raw_records: list[dict] = []
    for f in lo_files:
        data = json.loads(f.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            print(f"✗ {f.name}: không phải mảng JSON", file=sys.stderr)
            return 1
        raw_records.extend(data)

    normed, errors = validate_and_normalize(raw_records)
    print(f"▶ Đã đọc {len(lo_files)} lô → {len(normed)} bản ghi câu hỏi.")
    if errors:
        print(f"✗ Phát hiện {len(errors)} lỗi dữ liệu:")
        for e in errors[:30]:
            print(f"  - {e}")
        return 1

    rows = build_sheet_rows(normed)
    assert all(len(r) == 47 for r in rows), "Có hàng không đủ đúng 47 cột!"

    by_muc = Counter(r["muc"] for r in normed)
    by_cd = Counter(DANG_CHUAN[r["ma_dang_chinh"]][3] for r in normed)
    print(f"  • Phân bố mức độ: {dict(by_muc)}")
    print("  • Top chuyên đề phục vụ:")
    for k, v in by_cd.most_common(10):
        print(f"      {k}: {v} câu")

    if args.push:
        SNAP_OUT.parent.mkdir(parents=True, exist_ok=True)
        SNAP_OUT.write_text(
            json.dumps(
                {"tong_so_cau": len(normed), "so_lo": len(lo_files), "ban_ghi": normed},
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"  ✓ Đã ghi snapshot repo: {SNAP_OUT.relative_to(ROOT)}")
        push_to_google_sheet(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
