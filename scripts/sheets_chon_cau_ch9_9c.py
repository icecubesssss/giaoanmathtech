#!/usr/bin/env python3
"""Tạo & đổ dữ liệu tab 'Chọn câu Ch.IX lớp 9C' (sheetId=9094) trên sheet Phân dạng lớp 9.

Clone giao diện chuẩn từ tab 'Chọn câu Ch.X lớp 9C' (9104), mở rộng đủ dòng,
đổ toàn bộ chon-cau.json (dòng 5..end), và kiểm lại toàn bộ công thức không lỗi.
"""
import json
import subprocess
from pathlib import Path

SHEET_ID = "1OuzuBOhfWQu5RQJ7BxRRpP98bs6aOin2xvN0udz8yqg"
SRC_GID = 9104
NEW_GID = 9094
TAB_NAME = "Chọn câu Ch.IX lớp 9C"
CHON_CAU_PATH = Path("inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09/chon-cau.json")
PD_TAB = "Phân dạng Ch.IX lớp 9C"

HEADERS_ROW1 = (
    "CHỌN CÂU CHƯƠNG IX LỚP 9C (23/11/2026 — dựng mới theo quy trình 16/11). Bốc từ tab 'Phân dạng Ch.IX lớp 9C' "
    "(514 câu + 3 đề Sở = 517 câu / 1.341 ý) theo ĐÚNG 10 dạng Thầy tick ở tab 'Dạng Ch.IX lớp 9C': "
    "C9-01, C9-02, C9-04, C9-05, C9-07, C9-08, C9-09, C9-10, C9-11, C9-12. "
    "KHÔNG dạy C9-03 (tam giác đều R, r), C9-06 (5 điểm/góc không vuông), C9-13, C9-14 (VDC), C9-15 (Bài 30). "
    "Thầy duyệt ở cột AB: Chờ duyệt / Hay / Không hay; ghi mã thay / chuyển phiếu ở cột AC."
)
HEADERS_ROW2 = (
    "Khung 6 buổi 90′ Hình học 9C (rate 1,5/7/10 · 2,5/10/16 · 2,2/8,7/14 — chuẩn 40-40-20): "
    "P1–P5 mỗi buổi Ví dụ 24′ (+1,5′ LT = 25,5′) · Trên lớp 58,5′ (9 NB 38% + 2 TH 34% + 1 VD 27%) · BTVN 40,2′; "
    "P6 (45′ tổng duyệt đề Sở + 45′ KT chương IX): Ví dụ 11,5′ (đề minh hoạ Sở 2025) · Trên lớp 28,5′ (đề Sở 2025) · BTVN 40,2′ (đề Sở 2026). "
    "Nguồn trên lớp cả 6 buổi: Đề thi 50–75% · SGK 25–50% · STK 0%. 0 trùng mã, 0 trùng nhóm đề. "
    "Cột M, N tự tra từ tab Phân dạng (3 đề Sở so-hn-* ghi nguyên văn). Cột AE: lưu ý / nghi ngờ của Gemini."
)
HEADERS_ROW4 = [
    "Phiếu",
    "STT",
    "Vai trò",
    "Mã dạng",
    "Mức",
    "Số ý ở mức đó",
    "Số câu NB (tách từ đề / câu nhỏ)",
    "Phút (theo định mức)",
    "Loại câu §4b",
    "Mã câu",
    "Ý bốc",
    "Hình thức",
    "Đề bài gốc (tự tra)",
    "Nguồn (tự tra)",
    "Loại nguồn",
    "T1 Trọng tâm SGK",
    "T2 Ý toán",
    "T3 Bối cảnh / mô hình",
    "T4 Phân hoá ý con",
    "T5 Lỗi sai kinh điển",
    "T6 Vừa sức lớp C",
    "T7 Dạng đề thi",
    "T8 Mở rộng",
    "Điểm (thang 10)",
    "Ngưỡng",
    "Kết luận máy",
    "Lí do chấm",
    "THẦY DUYỆT (Chờ duyệt / Hay / Không hay)",
    "Ghi chú của Thầy (mã thay, chuyển phiếu…)",
    "ĐỀ XUẤT (Gemini chấm 23/11)",
    "Nghi ngờ / lưu ý (Gemini)",
]


def run_gs(*args):
    cmd = ["gsheets"] + list(args)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"{cmd} failed:\n{p.stderr}\n{p.stdout}")
    return p.stdout


def main():
    rows = json.loads(CHON_CAU_PATH.read_text())
    total_rows = 4 + len(rows)

    info = json.loads(run_gs("readonly", "info", SHEET_ID, "--json"))
    sheets = {s["properties"]["sheetId"]: s for s in info["sheets"]}
    existing_by_title = {s["properties"]["title"]: s["properties"]["sheetId"] for s in info["sheets"]}

    if TAB_NAME in existing_by_title and existing_by_title[TAB_NAME] != NEW_GID:
        run_gs("mutate", "delete-sheet", SHEET_ID, str(existing_by_title[TAB_NAME]))

    if NEW_GID not in sheets:
        idx_max = max(
            s["properties"]["index"]
            for s in info["sheets"]
            if "Ch.IX" in s["properties"]["title"]
        ) + 1
        req = {
            "requests": [
                {
                    "duplicateSheet": {
                        "sourceSheetId": SRC_GID,
                        "insertSheetIndex": idx_max,
                        "newSheetId": NEW_GID,
                        "newSheetName": TAB_NAME,
                    }
                }
            ]
        }
        Path("/tmp/cc9_dup.json").write_text(json.dumps(req))
        run_gs("mutate", "raw-batch", SHEET_ID, "-f", "/tmp/cc9_dup.json")
        info = json.loads(run_gs("readonly", "info", SHEET_ID, "--json"))
        sheets = {s["properties"]["sheetId"]: s for s in info["sheets"]}

    cur_rows = sheets[NEW_GID]["properties"]["gridProperties"]["rowCount"]
    reqs = [{"clearBasicFilter": {"sheetId": NEW_GID}}]
    if cur_rows < total_rows:
        reqs.append({
            "appendDimension": {
                "sheetId": NEW_GID,
                "dimension": "ROWS",
                "length": total_rows - cur_rows,
            }
        })
    elif cur_rows > total_rows:
        reqs.append({
            "deleteDimension": {
                "range": {
                    "sheetId": NEW_GID,
                    "dimension": "ROWS",
                    "startIndex": total_rows,
                    "endIndex": cur_rows,
                }
            }
        })

    # Copy format + data validation from row 6 (index 5) across all data rows 5..total_rows
    reqs.append({
        "copyPaste": {
            "source": {"sheetId": NEW_GID, "startRowIndex": 5, "endRowIndex": 6, "startColumnIndex": 0, "endColumnIndex": 31},
            "destination": {"sheetId": NEW_GID, "startRowIndex": 4, "endRowIndex": total_rows, "startColumnIndex": 0, "endColumnIndex": 31},
            "pasteType": "PASTE_FORMAT",
        }
    })
    reqs.append({
        "copyPaste": {
            "source": {"sheetId": NEW_GID, "startRowIndex": 5, "endRowIndex": 6, "startColumnIndex": 0, "endColumnIndex": 31},
            "destination": {"sheetId": NEW_GID, "startRowIndex": 4, "endRowIndex": total_rows, "startColumnIndex": 0, "endColumnIndex": 31},
            "pasteType": "PASTE_DATA_VALIDATION",
        }
    })
    reqs.append({
        "setBasicFilter": {
            "filter": {
                "range": {"sheetId": NEW_GID, "startRowIndex": 3, "endRowIndex": total_rows, "startColumnIndex": 0, "endColumnIndex": 31}
            }
        }
    })
    sh_obj = sheets[NEW_GID]
    for cf_idx, cf in enumerate(sh_obj.get("conditionalFormats", [])):
        new_cf = json.loads(json.dumps(cf))
        for rg in new_cf.get("ranges", []):
            rg["sheetId"] = NEW_GID
            rg["endRowIndex"] = total_rows
        reqs.append({"updateConditionalFormatRule": {"sheetId": NEW_GID, "index": cf_idx, "rule": new_cf}})

    Path("/tmp/cc9_prep.json").write_text(json.dumps({"requests": reqs}, ensure_ascii=False))
    run_gs("mutate", "raw-batch", SHEET_ID, "-f", "/tmp/cc9_prep.json")
    run_gs("mutate", "clear", SHEET_ID, f"'{TAB_NAME}'!A5:AF{total_rows}")

    data_rows = []
    for stt, d in enumerate(rows, 1):
        r = 4 + stt
        T = d["T"]
        f_h = (
            f'=IF(C{r}="Ví dụ",IF(E{r}="NB",G{r}*1.5,F{r}*IF(E{r}="TH",7,10)+G{r}*1.5),'
            f'IF(C{r}="Trên lớp",G{r}*2.5+IF(E{r}="NB",0,F{r}*IF(E{r}="TH",10,16)),'
            f'G{r}*2.2+IF(E{r}="NB",0,F{r}*IF(E{r}="TH",8.7,14))))'
        )
        if d["ma"].startswith("so-hn-"):
            f_m, f_n = d["de"], d["nguon"]
        else:
            f_m = f'=IFERROR(INDEX(\'{PD_TAB}\'!A:A,MATCH(J{r},\'{PD_TAB}\'!M:M,0)),"")'
            f_n = f'=IFERROR(INDEX(\'{PD_TAB}\'!B:B,MATCH(J{r},\'{PD_TAB}\'!M:M,0)),"")'
        f_x = f"=ROUND(SUMPRODUCT(P{r}:W{r},$P$3:$W$3)/(2*SUM($P$3:$W$3))*10,1)"
        f_z = f'=IF(X{r}>=Y{r},"Đạt","Dưới ngưỡng")'
        data_rows.append([
            d["phieu"], stt, d["vai"], d["dang"], d["muc"], d["so_y"], d["so_nb"],
            f_h, d["loai"], d["ma"], d["y"], d["hinh_thuc"], f_m, f_n, d["loai_nguon"],
            T[0], T[1], T[2], T[3], T[4], T[5], T[6], T[7],
            f_x, d["nguong"], f_z, d["ly_do"],
            d.get("thay_duyet", "Chờ duyệt"),
            d.get("ghi_chu_thay", ""),
            d["de_xuat"], d["nghi_ngo"],
        ])

    batch_ops = [
        {"op": "write", "range": f"'{TAB_NAME}'!A1", "data": [[HEADERS_ROW1]]},
        {"op": "write", "range": f"'{TAB_NAME}'!A2", "data": [[HEADERS_ROW2]]},
        {"op": "write", "range": f"'{TAB_NAME}'!O3", "data": [["Trọng số lớp C →", 3, 1, 2, 1, 2, 2, 2, 0]]},
        {"op": "write", "range": f"'{TAB_NAME}'!A4", "data": [HEADERS_ROW4] + data_rows},
    ]
    Path("/tmp/cc9_values.json").write_text(json.dumps(batch_ops, ensure_ascii=False))
    run_gs("mutate", "batch", SHEET_ID, "-f", "/tmp/cc9_values.json")

    check_raw = run_gs("readonly", "read", SHEET_ID, f"'{TAB_NAME}'!A1:AE{total_rows}", "--json")
    grid = json.loads(check_raw)
    errs = []
    for r_idx, row in enumerate(grid, 1):
        for c_idx, val in enumerate(row, 1):
            s = str(val)
            if any(e in s for e in ("#REF!", "#NAME?", "#ERROR!", "#VALUE!", "#N/A", "#DIV/0!")):
                errs.append((r_idx, c_idx, s))
    assert not errs, f"Lỗi công thức: {errs}"
    empty_de = [(r_idx, row[9]) for r_idx, row in enumerate(grid[4:], 5) if not str(row[12]).strip()]
    assert not empty_de, f"Không tra được đề: {empty_de}"
    phut_by_p = {}
    for row in grid[4:]:
        phut_by_p.setdefault(row[0], {"Ví dụ": 0.0, "Trên lớp": 0.0, "BTVN": 0.0})[row[2]] += float(row[7])
    print(f"OK tab '{TAB_NAME}' (gid={NEW_GID}), {len(rows)} dòng, 0 lỗi công thức.")
    for p, m in sorted(phut_by_p.items()):
        print(f"  {p}: {m}")


if __name__ == "__main__":
    main()
