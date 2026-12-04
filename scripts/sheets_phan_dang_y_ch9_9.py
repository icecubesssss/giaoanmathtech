#!/usr/bin/env python3
"""Dựng mảng giá trị/công thức cho 3 tab phân dạng theo phương pháp chương IX Hình học (khuôn chương VI, VII, VIII, X).

Đầu vào: inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09/phan-dang-y.json (gom_phan_dang_y.py --chuong 09 --ghi)
         + khung config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json (danh_muc_dang)
         + snapshot inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09.json (đếm số dòng tab chính).
Đầu ra (thư mục OUT, mặc định $TMPDIR/pd9): y.json, ky-thuat.json, dang.json, batch_sheets.json, format_requests.json.

    .venv/bin/python scripts/sheets_phan_dang_y_ch9_9.py [--out DIR]
"""
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
KHUNG = REPO / "config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json"
BANK = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09.json"
PDY = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09/phan-dang-y.json"
LA_MA = "IX"
T_Y = f"Ý Ch.{LA_MA} lớp 9C"
T_KT = f"Kỹ thuật Ch.{LA_MA} lớp 9C"
T_D = f"Dạng Ch.{LA_MA} lớp 9C"
T_CHINH = f"Phân dạng Ch.{LA_MA} lớp 9C"

GID_D = 9093
GID_KT = 9091
GID_Y = 9092

PHIEU = {  # khung 7 phiếu 01/12/2026 (Thầy đánh số liền 1–7)
    "P1": "Phiếu 1 (góc nội tiếp, ngoại tiếp tam giác vuông)",
    "P2": "Phiếu 2 (tứ giác nội tiếp, song song bắc cầu góc)",
    "P3": "Phiếu 3 (bốn điểm cùng thuộc đường tròn)",
    "P4": "Phiếu 4 (hai góc bằng nhau, tia phân giác)",
    "P5": "Phiếu 5 (hệ thức tích bằng đồng dạng)",
    "P6": "Phiếu 6 (hệ thức có tiếp tuyến)",
    "P7": "Phiếu 7 (ôn bài hình vào 10 + KT chương)",
    "ngoài 9C": "ngoài 9C",
}

# Đề xuất dựa trên thống kê % đề thật (18 Vào 10 gồm 3 đề Sở, 32 CK2, 36 GK2, 51 CK1) — gom 23/11/2026:
DE_XUAT = {
    "C9-01": ("Dạy", "Nền Bài 27 (22% Vào 10, 4% CK1): góc chắn nửa ĐT = 90° & hai góc nội tiếp cùng chắn cung — công cụ bắt buộc của mọi bài hình"),
    "C9-02": ("Dạy", "Cốt lõi Bài 28 (gộp vào P1): tam giác vuông nội tiếp ĐT đường kính cạnh huyền — nền trực tiếp cho 100% Câu IV.2a"),
    "C9-03": ("Không", "Bài 28 tam giác đều R, r và S = pr: 0% Vào 10, 0% CK2, 6% GK2, 0% CK1 — không thi Câu IV.2"),
    "C9-04": ("Dạy", "Nền NB Bài 29 (tổng hai góc đối 180°, góc ngoài): làm bài mở màn & NB đầu P4"),
    "C9-05": ("Dạy", "Trọng tâm số 1 — Khuôn Câu IV.2a (100% Vào 10, 97% CK2, 97% GK2, 92% CK1): cả 3/3 đề Sở đều ra (2 đề IX-07, 1 đề IX-08)"),
    "C9-06": ("Không", "4 điểm góc không vuông / 5 điểm thuộc ĐT: 6% Vào 10, 6% CK2, 8% GK2, 2% CK1 — dưới ngưỡng 20%, quá sức lớp C"),
    "C9-07": ("Dạy", "Trọng tâm Câu IV.2b (44% Vào 10, 41% CK2, 42% GK2, 14% CK1): có trong Đề minh hoạ 2025 & Đề chính thức 2025 (tia phân giác)"),
    "C9-08": ("Dạy", "Bước đệm trực tiếp cho C9-09 (6% Vào 10, 19% CK2, 31% GK2): chứng minh Δ đồng dạng g-g + đường kính AK = 2R"),
    "C9-09": ("Dạy", "Trọng tâm số 2 — Khuôn Câu IV.2b (83% Vào 10, 62% CK2, 53% GK2, 27% CK1): cả 3/3 đề Sở đều có hệ thức tích bằng g-g"),
    "C9-10": ("Thầy xem", "Đổi trung tỉ chứng minh Δ đồng dạng c-g-c: 0% Vào 10, 6% CK2, 3% GK2, 6% CK1 (chỉ 7 ý) — rất ít thi, có thể cắt ở 9C"),
    "C9-11": ("Thầy xem", "Chứng minh song song bằng bắc cầu góc: 22% Vào 10, 19% CK2, 28% GK2, 22% CK1 — trên ngưỡng 20%, cùng kỹ thuật bắc cầu C9-07"),
    "C9-12": ("Dạy", "Vuông góc / trực tâm / tiếp tuyến: có trong Đề chính thức Sở 2026 (∠EMH = 90°); Thầy đã tick Dạy — khung 7 phiếu 01/12 chưa có chỗ nên tạm xếp P4 (cùng kỹ thuật bắc cầu góc)"),
    "C9-13": ("Không", "Trung điểm, tam giác cân, hình đặc biệt & hệ thức tổng: 17% Vào 10 (đa số là ý c/VDC: 43 VDC, 33 VD) — vượt trần 9C"),
    "C9-14": ("Không", "Ý c phân loại VDC (thẳng hàng 22% V10 / 41% CK2, cực trị 22% V10, cố định 11% V10): 90/100 ý là VDC — lớp C không dạy VDC"),
    "C9-16": ("Dạy", "Phiếu 6 mới (khung 01/12): MA² = MB·MC, OH·OM = R² — khuôn hai tiếp tuyến Câu IV.2b; lần phân dạng 1 gán nhầm NGOAI"),
    "C9-15": ("Không", "Bài 30 Đa giác đều & phép quay: 0% Vào 10, 0% CK2, 3% GK2, 0% CK1 — không xuất hiện trong đề thi"),
}


def q(t):
    return "'" + t.replace("'", "''") + "'"


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else Path(os.environ.get("TMPDIR", "/tmp")) / "pd9"
    out.mkdir(parents=True, exist_ok=True)
    dm = json.loads(KHUNG.read_text())["danh_muc_dang"]
    ys = json.loads(PDY.read_text())["y"]
    so_dong_chinh = len(json.loads(BANK.read_text())["rows"])
    tren_tab = {r["ma"] for r in json.loads(BANK.read_text())["rows"]}
    # Cột N tab Dạng = Thầy tick "Dạy 9C": GIỮ giá trị hiện có (--giu-tick file.json: {mã dạng: true/false} đọc từ Sheets)
    giu = json.loads(Path(sys.argv[sys.argv.index("--giu-tick") + 1]).read_text()) if "--giu-tick" in sys.argv else {}
    Y, KT, D = q(T_Y), q(T_KT), q(T_D)
    n_kt, n_d = len(dm["dang"]), len(dm["dang_gop"])
    kt_end, d_end = 4 + n_kt, 4 + n_d

    # --- tab Ý ---
    rows = [["Mã câu", "Ý", "Tóm tắt ý", "Mã kỹ thuật", "Mức", "Biến thể", "Lý do đổi mức", "Tên kỹ thuật", "Nhóm",
             "Phiếu 9C", "Kỳ thi", "Đề thi", "Hạng mức (1 NB, 2 TH, 3 VD, 4 VDC)", "Mã dạng", "Tên dạng"]]
    for i, y in enumerate(ys, 2):
        r = str(i)
        l_co_dinh = (y["de_id"] or "") if (y["ma_cau"].startswith("so-hn") or y["ma_cau"] not in tren_tab) else None
        rows.append([
            y["ma_cau"], ("'" + y["nhan"]) if y["nhan"] else "", y["tom_tat"], y["ma_dang"], y["muc"], y["bien_the"],
            y["ly_do_muc"],
            f'=IF($D{r}="NGOAI","Ngoài chương {LA_MA}",IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$E$5:$E${kt_end}),"MÃ LẠ"))',
            f'=IF($D{r}="NGOAI","Ngoài chương {LA_MA}",IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$C$5:$C${kt_end}),"MÃ LẠ"))',
            f'=IF($D{r}="NGOAI","",IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$I$5:$I${kt_end}),"MÃ LẠ"))',
            f'=IF(REGEXMATCH($A{r},"^(so-hn|v10)"),"Vào 10",IF(REGEXMATCH($A{r},"^ck2"),"CK2",IF(REGEXMATCH($A{r},"^gk2"),"GK2",IF(REGEXMATCH($A{r},"^ck1"),"CK1",IF(REGEXMATCH($A{r},"^gk1"),"GK1",IF(REGEXMATCH($A{r},"^sgk"),"SGK","Sách tham khảo"))))))',
            l_co_dinh or f'=IF(OR($K{r}="SGK",$K{r}="Sách tham khảo"),"",IFERROR(TRIM(REGEXEXTRACT(XLOOKUP($A{r},{q(T_CHINH)}!$M:$M,{q(T_CHINH)}!$B:$B,""),"^[^,]*")),""))',
            f'=IFERROR(MATCH($E{r},{{"NB","TH","VD","VDC"}},0),0)',
            f'=IF($D{r}="NGOAI","NGOAI",IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$B$5:$B${kt_end}),"MÃ LẠ"))',
            f'=IF($N{r}="NGOAI","Ngoài chương {LA_MA}",IFERROR(XLOOKUP($N{r},{D}!$A$5:$A${d_end},{D}!$B$5:$B${d_end}),"MÃ LẠ"))',
        ])
    (out / "y.json").write_text(json.dumps({"range": f"{q(T_Y)}!A1", "values": rows}, ensure_ascii=False))

    def pct(col_ma, ky_cell, tong_cell, r):
        return (f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,{Y}!${col_ma}$2:${col_ma}=$A{r},{Y}!$K$2:$K={ky_cell})))"
                f"/{tong_cell},0)")

    def tong(ky_cell):
        return f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,{Y}!$K$2:$K={ky_cell}))),0)"

    # --- tab Kỹ thuật (thêm cột R = % đề CK1 vì Ch.IX có 51 đề CK1) ---
    kt = [[f"Kỹ thuật chương {LA_MA} (cấp chi tiết dưới Dạng): mỗi ý trong tab {T_Y} mang đúng một mã kỹ thuật"],
          ["Một dạng là một phương pháp giải (một chuỗi bước). Bối cảnh, số liệu, mô hình ghi ở cột Biến thể của tab Ý, không tạo dạng mới.",
           *[""] * 12, f"Số đề có câu chương {LA_MA}", tong("O$3"), tong("P$3"), tong("Q$3"), tong("R$3")],
          [f"% đề = số đề có ít nhất một ý thuộc kỹ thuật chia cho số đề có câu chương {LA_MA} cùng kỳ thi.",
           *[""] * 12, "Kỳ thi", "Vào 10", "CK2", "GK2", "CK1"],
          ["Mã kỹ thuật", "Mã dạng", "Nhóm", "Dạng chuẩn (cấp 1)", "Tên kỹ thuật", "Cách làm (chuỗi bước)",
           "Dấu hiệu nhận diện", "Mức gốc", "Phiếu 9C", "Số ý", "NB", "TH", "VD", "VDC",
           "% đề Vào 10", "% đề CK2", "% đề GK2", "% đề CK1", "Dạy 9C (theo tab Dạng)"]]
    for i, d in enumerate(dm["dang"], 5):
        r = str(i)
        kt.append([d["ma"], d["dang"], d["ten_nhom"], d["cap1"], d["ten"], d["cach_lam"], d["dau_hieu"], d["muc_goc"],
                   PHIEU[d["phieu_9c"]], f"=COUNTIF({Y}!$D$2:$D,$A{r})",
                   *[f"=COUNTIFS({Y}!$D$2:$D,$A{r},{Y}!$E$2:$E,{c}$4)" for c in "KLMN"],
                   pct("D", "O$3", "O$2", r), pct("D", "P$3", "P$2", r), pct("D", "Q$3", "Q$2", r), pct("D", "R$3", "R$2", r),
                   f"=XLOOKUP($B{r},{D}!$A$5:$A${d_end},{D}!$N$5:$N${d_end},FALSE)"])
    (out / "ky-thuat.json").write_text(json.dumps({"range": f"{q(T_KT)}!A1", "values": kt}, ensure_ascii=False))

    # --- tab Dạng (cột M = % đề CK1, cột N = Dạy 9C (Thầy chốt)) ---
    dg = [[f"Dạng chương {LA_MA} (cấp dạy): mỗi dạng gồm một hoặc vài kỹ thuật ở tab {T_KT}"],
          ["Chỉ tách hai dạng khi biết làm dạng này vẫn không tự làm được dạng kia; khác mô hình / hình vẽ thì cùng dạng.",
           *[""] * 7, f"Số đề có câu chương {LA_MA}", tong("J$3"), tong("K$3"), tong("L$3"), tong("M$3")],
          [f"% đề = số đề có ít nhất một ý thuộc dạng chia cho số đề có câu chương {LA_MA} cùng kỳ thi. Câu IV.2 đề Sở (2,5 điểm) là trọng tâm Ch.IX.",
           *[""] * 7, "Kỳ thi", "Vào 10", "CK2", "GK2", "CK1"],
          ["Mã dạng", "Tên dạng", "Phiếu 9C", "Gồm kỹ thuật", "Số ý", "NB", "TH", "VD", "VDC",
           "% đề Vào 10", "% đề CK2", "% đề GK2", "% đề CK1", "Dạy 9C (Thầy chốt)", "Đề xuất", "Lý do đề xuất", "Ghi chú"]]
    for i, g in enumerate(dm["dang_gop"], 5):
        r = str(i)
        dx, ld = DE_XUAT.get(g["ma"], ("", ""))
        dg.append([g["ma"], g["ten"], PHIEU[g["phieu_9c"]], ", ".join(g["ky_thuat"]), f"=COUNTIF({Y}!$N$2:$N,$A{r})",
                   *[f"=COUNTIFS({Y}!$N$2:$N,$A{r},{Y}!$E$2:$E,{c}$4)" for c in "FGHI"],
                   pct("N", "J$3", "J$2", r), pct("N", "K$3", "K$2", r), pct("N", "L$3", "L$2", r), pct("N", "M$3", "M$2", r),
                   giu.get(g["ma"], False), dx, ld, ""])
    (out / "dang.json").write_text(json.dumps({"range": f"{q(T_D)}!A1", "values": dg}, ensure_ascii=False))

    # --- tab chính: C, D, F, J (công thức đọc tab Ý) + P, Q mới ---
    def loc(col):
        return (f'=IFERROR(TEXTJOIN(" · ",TRUE,ARRAYFORMULA(FILTER(IF({Y}!$B$2:$B="","",REGEXREPLACE({Y}!$B$2:$B&"","[).]+$","")&") ")&{Y}!${col}$2:${col},'
                f'{Y}!$A$2:$A=$M{{r}}))),"")')
    cdfj = []
    pq = []
    for i in range(2, so_dong_chinh + 2):
        r = str(i)
        cdfj.append([
            f'=IFERROR(INDEX({{"NB","TH","VD","VDC"}},MAX(FILTER({Y}!$M$2:$M,{Y}!$A$2:$A=$M{r}))),"")',
            f'=IFERROR(LET(k,SORTN(FILTER({{{Y}!$N$2:$N,{Y}!$O$2:$O,{Y}!$M$2:$M}},{Y}!$A$2:$A=$M{r}),1,0,3,FALSE),INDEX(k,1,1)&" · "&INDEX(k,1,2)),"")',
        ])
        pq.append([loc("N").replace("{r}", r), loc("D").replace("{r}", r)])

    batch_ops = [
        {"op": "write", "range": f"{q(T_D)}!A1", "data": dg},
        {"op": "write", "range": f"{q(T_KT)}!A1", "data": kt},
        {"op": "write", "range": f"{q(T_Y)}!A1", "data": rows},
    ]
    _bo_tab_chinh = [  # tab chính đang ẨN (02/12/2026) ⇒ không ghi
        {"op": "write", "range": f"{q(T_CHINH)}!C1:D1", "data": [[
            "Mức độ (cao nhất trong bài; VD lên trước để lựa chọn)",
            f"Dạng bài (dạng chính = ý có mức cao nhất; tự tính từ tab {T_Y})",
        ]]},
        {"op": "write", "range": f"{q(T_CHINH)}!F1", "data": [[f"Phân loại vào phiếu nào? (tự tính từ tab {T_Y})"]]},
        {"op": "write", "range": f"{q(T_CHINH)}!J1", "data": [["Mức độ từng ý"]]},
        {"op": "write", "range": f"{q(T_CHINH)}!C2", "data": cdfj},
        {"op": "write", "range": f"{q(T_CHINH)}!F2", "data": [[f'=IFERROR(TEXTJOIN("; ",TRUE,UNIQUE(FILTER({Y}!$J$2:$J,{Y}!$A$2:$A=$M{i},{Y}!$J$2:$J<>""))),"")'] for i in range(2, so_dong_chinh + 2)]},
        {"op": "write", "range": f"{q(T_CHINH)}!J2", "data": [[loc("E").replace("{r}", str(i))] for i in range(2, so_dong_chinh + 2)]},
        {"op": "write", "range": f"{q(T_CHINH)}!P1", "data": [[f"Mã dạng từng ý (từ tab {T_Y})", "Mã kỹ thuật từng ý"]] + pq},
    ]
    (out / "batch_sheets.json").write_text(json.dumps(batch_ops, ensure_ascii=False))
    print(f"Ý {len(rows) - 1} dòng · kỹ thuật {n_kt} · dạng {n_d} · tab chính {so_dong_chinh} dòng → {out}")


if __name__ == "__main__":
    main()
