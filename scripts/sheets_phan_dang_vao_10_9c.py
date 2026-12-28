#!/usr/bin/env python3
"""Dựng 3 tab phân dạng Vào 10 lớp 9C (17/12/2026) theo khuôn phân dạng chương (Dạng / Kỹ thuật / Ý, số liệu là công thức).

Đầu vào: inputs/refs/ngan-hang-sheet/lop-9/on-thi-vao-10/phan-dang-y.json (sinh bằng phan_dang_vao_10_9c.py --ghi).
Đầu ra storage/preview/pd-vao-10-9c/: 0-nhan-ban.json (raw-batch, nhân bản khuôn ch.V), y.json, ky-thuat.json, dang.json (batch).
Đề xuất, buổi, tick đọc từ DE_XUAT, PHIEU, TICK trong file này.

    python3 scripts/sheets_phan_dang_vao_10_9c.py
"""
import collections
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import phan_dang_vao_10_9c as pd  # noqa: E402

RA = ROOT / "storage/preview/pd-vao-10-9c"
KHUON = ROOT / "storage/preview/pd-ch5-9c/0-nhan-ban.json"
T_Y, T_KT, T_D = (f"{t} Vào 10 lớp 9C" for t in ("Ý", "Kỹ thuật", "Dạng"))
ID_D, ID_KT, ID_Y = 9203, 9201, 9202
KYS = ["Tất cả", "Đề Sở", "Thi thử", "KSCL 2026", "KSCL 2025"]
DONG_2 = "Thầy tick cột O các dạng dạy ở chuyên đề ôn vào 10 lớp 9C. Cột “Đề xuất (AI)” chỉ để tham khảo, em chưa tick hộ dạng nào."
GOP = [  # (tên, các dạng): mỗi câu của đề Sở nhìn gộp
    ("Câu II.3 (V10-05 đến V10-08)", ("V10-05", "V10-06", "V10-07", "V10-08")),
    ("Toán lời văn, câu III.1 và III.2 (V10-09 đến V10-11)", ("V10-09", "V10-10", "V10-11")),
    ("Viète, câu III.3 (V10-12, V10-13)", ("V10-12", "V10-13")),
    ("Chứng minh ở ý b, c câu IV.2 (V10-20 đến V10-24)", ("V10-20", "V10-21", "V10-22", "V10-23", "V10-24")),
    ("Câu V tối ưu (V10-27 đến V10-30)", ("V10-27", "V10-28", "V10-29", "V10-30")),
]
_DX = RA / "de-xuat.json"
DE_XUAT = json.loads(_DX.read_text()) if _DX.exists() else {}
PHIEU: dict = {}
TICK: dict = {}

KT = dict(pd.KT)
KT["NGOAI"] = ("NGOAI", "Ý ngoài danh mục (số học, phương trình vô tỉ, câu của đề chuyên)", "", "", "")
DANG = {k: (f"{nhom}. {ten}", nhom) for k, (ten, nhom) in pd.DANG.items()}
DANG["NGOAI"] = ("Ngoài cấu trúc đề Sở, không dạy ở chuyên đề vào 10", "Ngoài cấu trúc đề Sở")


def q(t):
    return "'" + t + "'"


def ten_de(y: dict) -> str:
    t = re.sub(r",\s*(Câu|Bài)\s[^,]*$", "", y["nguon"])
    return re.sub(r"\s+", " ", t.replace(" Toán 9 HN", "").replace(" Vào 10 HN", "")).strip()


def nhan_ban(n_y: int, n_kt: int, n_d: int, chi_so: int) -> list:
    """Nhân bản 3 tab ch.V (9053, 9051, 9052), xoá giá trị, nới dòng, dựng lại tô màu và ô tick."""
    rq = [{"duplicateSheet": {"sourceSheetId": s, "insertSheetIndex": chi_so + i, "newSheetId": d, "newSheetName": t}}
          for i, (s, d, t) in enumerate(((9053, ID_D, T_D), (9051, ID_KT, T_KT), (9052, ID_Y, T_Y)))]
    rq += [{"updateCells": {"range": {"sheetId": s}, "fields": "userEnteredValue,note,dataValidation" if s == ID_D else "userEnteredValue,note"}}
           for s in (ID_D, ID_KT, ID_Y)]
    rq += [{"appendDimension": {"sheetId": ID_D, "dimension": "ROWS", "length": 30}},
           {"appendDimension": {"sheetId": ID_KT, "dimension": "ROWS", "length": 40}}]

    def dan(s, r0, d, a, b, cot):
        rq.append({"copyPaste": {"source": {"sheetId": s, "startRowIndex": r0, "endRowIndex": r0 + 1, "startColumnIndex": 0, "endColumnIndex": cot},
                                 "destination": {"sheetId": d, "startRowIndex": a, "endRowIndex": b, "startColumnIndex": 0, "endColumnIndex": cot},
                                 "pasteType": "PASTE_FORMAT"}})
    cuoi = 4 + n_d  # dòng cuối bảng dạng (kể cả NGOAI)
    dan(9053, 4, ID_D, 4, cuoi, 20)
    dan(9053, 18, ID_D, cuoi, cuoi + 1, 20)
    dan(9053, 19, ID_D, cuoi + 1, cuoi + 1 + len(GOP), 20)
    dan(9051, 4, ID_KT, 4, 4 + n_kt, 20)
    dan(9052, 1, ID_Y, 1, min(n_y, 2807), 15)
    rq.append({"deleteDimension": {"range": {"sheetId": ID_Y, "dimension": "ROWS", "startIndex": n_y, "endIndex": 2807}}})
    cu = [x["addConditionalFormatRule"] for x in json.loads(KHUON.read_text())["requests"] if "addConditionalFormatRule" in x]
    rq += [{"deleteConditionalFormatRule": {"sheetId": ID_D, "index": 0}} for _ in cu]
    for x in cu:
        for r in x["rule"]["ranges"]:
            r["sheetId"], r["endRowIndex"] = ID_D, cuoi
        rq.append({"addConditionalFormatRule": x})
    rq.append({"setDataValidation": {"range": {"sheetId": ID_D, "startRowIndex": 4, "endRowIndex": cuoi - 1, "startColumnIndex": 14, "endColumnIndex": 15},
                                     "rule": {"condition": {"type": "BOOLEAN"}, "showCustomUi": True}}})
    return rq


def main():
    RA.mkdir(parents=True, exist_ok=True)
    P = json.loads(pd.OUT.read_text())
    ys, mau = P["y"], P["mau_so"]
    Y, K, D = q(T_Y), q(T_KT), q(T_D)
    kt_end, d_end = 4 + len(KT), 4 + len(DANG)
    ten = {y["de_thi"]: ten_de(y) for y in ys}
    dem = collections.Counter(ten.values())
    ten = {k: (f"{t} [{k}]" if dem[t] > 1 else t) for k, t in ten.items()}
    assert len(set(ten.values())) == len(ten)

    rows = [["Mã câu", "Ý", "Tóm tắt ý", "Mã kỹ thuật", "Mức", "Biến thể", "Lý do đổi mức", "Tên kỹ thuật", "Nhóm",
             "Phiếu 9C", "Kỳ thi", "Đề thi", "Hạng mức (1 NB, 2 TH, 3 VD, 4 VDC)", "Mã dạng", "Tên dạng"]]
    for r, y in enumerate(ys, 2):
        tra = lambda o, cot, t=K, e=kt_end: f'=IFERROR(XLOOKUP(${o}{r},{t}!$A$5:$A${e},{t}!${cot}$5:${cot}${e}),"MÃ LẠ")'  # noqa: E731
        nhan = y["y"] if y["y"][:1] not in "=+-" else "'" + y["y"]
        rows.append([y["id"], nhan, y["tom_tat"].lstrip("=+"), y["kt"], y["muc"], y["bien_the"].lstrip("=+"), y["ly_do_muc"],
                     tra("D", "E"), tra("D", "C"), tra("D", "I"), y["ky"], ten[y["de_thi"]],
                     f'=IFERROR(MATCH($E{r},{{"NB","TH","VD","VDC"}},0),0)', y["dang"], tra("N", "B", D, d_end)])

    def loc_ky(c):
        return f'{Y}!$K$2:$K<>"Khác cấu trúc"' if c in ("J", "O*") else f"{Y}!$K$2:$K={c.strip('*')}$3"

    def pct(cot_ma, c, r, dau):
        cot = c.strip("*")
        mk = f"$A{r}" if cot_ma == "D" else f'SUBSTITUTE($D{r},", ","|")'
        return (f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,(({Y}!${cot_ma}$2:${cot_ma}=$A{r})+REGEXMATCH({Y}!$F$2:$F&\"\",{mk}))>0,"
                f"{Y}!$L$2:$L<>\"\",{loc_ky(dau)})))/{cot}$2,0)")

    giai = ("% đề = số đề có ít nhất một ý thuộc {} chia cho số đề đã mở cùng loại; đếm cả yêu cầu đi kèm trong cùng ý (cột Biến thể ghi “kèm T-…”). "
            "Không tính 15 đề chuyên hoặc khác cấu trúc đề Sở. KSCL tháng 1, 2 thường chưa có xác suất, thống kê.")
    so = [mau[k] for k in KYS]
    pk = lambda d: PHIEU.get(d, "chờ Thầy chốt") if d != "NGOAI" else "không dạy"  # noqa: E731
    kt = [[f"Kỹ thuật ôn vào 10 (cấp chi tiết dưới Dạng): mỗi ý trong tab {T_Y} mang đúng một mã kỹ thuật"],
          ["Một dạng là một phương pháp giải (một chuỗi bước). Bối cảnh, số liệu ghi ở cột Biến thể của tab Ý, không tạo dạng mới.", *[""] * 12, "Số đề đã mở", *so],
          [giai.format("kỹ thuật"), *[""] * 12, "Loại đề", *KYS],
          ["Mã kỹ thuật", "Mã dạng", "Nhóm", "Dạng chuẩn (cấp 1)", "Tên kỹ thuật", "Cách làm (chuỗi bước)", "Dấu hiệu nhận diện", "Mức gốc", "Phiếu 9C",
           "Số ý", "NB", "TH", "VD", "VDC", *["% tất cả đề", *[f"% {k}" for k in KYS[1:]]], "Dạy 9C (theo tab Dạng)"]]
    for r, (k, (d, t, m, c, h)) in enumerate(KT.items(), 5):
        kt.append([k, d, DANG[d][1], f"{d}. {DANG[d][0]}", t, c, h, m, pk(d), f"=COUNTIF({Y}!$D$2:$D,$A{r})",
                   *[f"=COUNTIFS({Y}!$D$2:$D,$A{r},{Y}!$E$2:$E,{x}$4)" for x in "KLMN"],
                   *[pct("D", x, r, "O*" if x == "O" else x) for x in "OPQRS"],
                   f"=XLOOKUP($B{r},{D}!$A$5:$A${d_end},{D}!$O$5:$O${d_end},FALSE)" if d != "NGOAI" else ""])

    dg = [["Dạng ôn thi vào 10 Hà Nội, lớp 9C: xếp theo câu của đề Sở; mỗi dạng gồm một hoặc vài kỹ thuật ở tab " + T_KT],
          [DONG_2, *[""] * 7, "Số đề đã mở", *so], [giai.format("dạng"), *[""] * 7, "Loại đề", *KYS],
          ["Mã dạng", "Tên dạng", "Phiếu 9C", "Gồm kỹ thuật", "Số ý", "NB", "TH", "VD", "VDC", *["% tất cả đề", *[f"% {k}" for k in KYS[1:]]],
           "✔ Dạy 9C (Thầy tick)", "Trạng thái", "Ví dụ mẫu (mã câu ở tab Ý)", "Phương pháp giải", "Đề xuất (AI)", "Lý do đề xuất"]]
    for r, (d, (t, _)) in enumerate(DANG.items(), 5):
        cac = [k for k in KT if KT[k][0] == d]
        # ví dụ: đề Sở trước, rồi thi thử, mỗi kỹ thuật một câu
        vd = []
        for k in cac:
            c = sorted((y for y in ys if y["kt"] == k and y["ky"] != "Khác cấu trúc"),
                       key=lambda y: (y["ky"] != "Đề Sở", y["ky"] != "Thi thử", bool(y["ghi_chu"]), y["ky"]))
            if c:
                vd.append(f"{k}: {c[0]['id']}" + (f" ý {c[0]['y'].strip(').')}" if c[0]["y"].strip() else ""))
        ng = d == "NGOAI"
        dg.append([d, t, pk(d), ", ".join(cac), f"=COUNTIF({Y}!$N$2:$N,$A{r})",
                   *[f"=COUNTIFS({Y}!$N$2:$N,$A{r},{Y}!$E$2:$E,{x}$4)" for x in "FGHI"], *[pct("N", x, r, x) for x in "JKLMN"],
                   "" if ng else TICK.get(d, False), "Ngoài cấu trúc" if ng else f'=IF($O{r},"Dạy","Không dạy")',
                   "" if ng else "; ".join(vd), "" if ng else " · ".join(f"{KT[k][1]}: {KT[k][3]}" for k in cac),
                   *(("Không", "Câu của đề chuyên hoặc kiến thức ngoài đề Sở") if ng else DE_XUAT.get(d, ("", "")))])
    dg.append([""] * 20)
    for j, (t, ds) in enumerate(GOP):
        mk = "|".join(k for k in KT if KT[k][0] in ds)
        dk = "+".join(f'({Y}!$N$2:$N="{x}")' for x in ds)
        dg.append(["Gộp", t, "", ", ".join(ds), f"=SUMPRODUCT({dk})", *[f"=SUMPRODUCT(({dk})*({Y}!$E$2:$E={x}$4))" for x in "FGHI"],
                   *[f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,({dk}+REGEXMATCH({Y}!$F$2:$F&\"\",\"{mk}\"))>0,{Y}!$L$2:$L<>\"\",{loc_ky(x)})))/{x}$2,0)" for x in "JKLMN"],
                   "", "", "", "Dòng xem thêm, không tick", "", ""])

    chi_so = int(sys.argv[sys.argv.index("--chi-so") + 1]) if "--chi-so" in sys.argv else 58
    ghi = lambda f, o: (RA / f).write_text(json.dumps(o, ensure_ascii=False))  # noqa: E731
    ghi("0-nhan-ban.json", {"requests": nhan_ban(len(rows), len(KT), len(DANG), chi_so)})
    ghi("y.json", [{"op": "write", "range": f"{Y}!A1:O{len(rows)}", "data": rows}])
    ghi("ky-thuat.json", [{"op": "write", "range": f"{K}!A1:T{len(kt)}", "data": kt}])
    ghi("dang.json", [{"op": "write", "range": f"{D}!A1:T{len(dg)}", "data": dg}])
    print(f"Ý {len(rows) - 1} · KT {len(KT)} · dạng {len(DANG)} · đề {len(ten)} · mẫu số {mau}")


if __name__ == "__main__":
    main()
