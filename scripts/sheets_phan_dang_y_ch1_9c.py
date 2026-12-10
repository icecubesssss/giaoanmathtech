#!/usr/bin/env python3
"""Dựng 3 tab phân dạng chương I Đại số 9C theo KHUÔN CHƯƠNG IX (Dạng / Kỹ thuật / Ý, số liệu là công thức) — 10/12/2026.

Khuôn: các tab "Dạng/Kỹ thuật/Ý Ch.IX lớp 9C" (nhân bản để giữ định dạng, rồi ghi đè nội dung).
Khác chương IX một chỗ có chủ đích: mẫu số % đề = SỐ ĐỀ ĐÃ MỞ cùng kỳ (giá trị tĩnh ở dòng 2), không phải
"số đề có câu chương" — vì mẫu số kia thổi phồng % (Thầy bắt 09/12). Bộ nhiều đề tính mỗi đề một (cột L Đề thi
có hậu tố), mã đề song song 901/902 tính một.

Đầu vào: inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/phan-dang-y.json, ban-ghi/*.json, kiem-ke.json,
         storage/preview/pd-ch1-9c/chu.json (chữ Gemini viết: cách làm, dấu hiệu, nhóm, ví dụ mẫu, phương pháp; tuỳ chọn).
Đầu ra (--out, mặc định storage/preview/pd-ch1-9c): 3 file lô gsheets batch: dang.json, ky-thuat.json, y.json.

    python3 scripts/sheets_phan_dang_y_ch1_9c.py [--out DIR]
"""
import collections
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import phan_dang_ch1_9c as pd  # noqa: E402

KK = ROOT / "outputs/ngan-hang-sheet/lop-9-dai-so-chuong-01/kiem-ke.json"
LA_MA = "I"
T_Y, T_KT, T_D = (f"{t} Ch.{LA_MA} lớp 9C" for t in ("Ý", "Kỹ thuật", "Dạng"))
T_CHINH = f"Phân dạng Ch.{LA_MA} lớp 9C"
KY_GOC = {"giua-ki-1": "GK1", "cuoi-ki-1": "CK1", "giua-ki-2": "GK2", "de-cuoi-ki-2": "CK2",
          "thi-thu-vao-10": "Vào 10", "de-thi-thu-ha-noi": "Vào 10"}
KYS = ["Vào 10", "CK2", "GK2", "CK1", "GK1"]          # thứ tự cột như chương IX (muộn → sớm)
KY_Y = {"Thi thử": "Vào 10", "Sở": "Vào 10"}
NHOM = {"C1-01": "Bài 1. Khái niệm PT và hệ hai PT bậc nhất hai ẩn",
        "C1-02": "Bài 2. Giải hệ hai PT bậc nhất hai ẩn", "C1-03": "Bài 2. Giải hệ hai PT bậc nhất hai ẩn",
        "C1-04": "Bài 2. Giải hệ (mở rộng: đặt ẩn phụ)", "C1-05": "Bài 2. Giải hệ (ứng dụng: tìm tham số)",
        "C1-06": "Bài 3. Giải bài toán bằng cách lập hệ", "C1-07": "Bài 3. Giải bài toán bằng cách lập hệ",
        "C1-08": "Ngoài 9C"}
PHIEU = {  # Thầy chốt 10/12: 3 phiếu dạy + P4 ôn tập & kiểm tra chương
    "C1-01": "Phiếu 1 (giải hệ); ôn ở Phiếu 4", "C1-02": "Phiếu 1 (giải hệ); ôn ở Phiếu 4",
    "C1-03": "Phiếu 1 (giải hệ); ôn ở Phiếu 4", "C1-04": "Phiếu 1 (đích VD: giải hệ đặt ẩn phụ); ôn ở Phiếu 4",
    "C1-05": "không dạy (Thầy bỏ 10/12)", "C1-06": "Phiếu 2 (lập hệ trực tiếp; cuối phiếu: bài mở rộng cân bằng PT hoá học, GV tuỳ chọn); ôn ở Phiếu 4",
    "C1-07": "Phiếu 3 (làm chung – làm riêng); ôn ở Phiếu 4", "C1-08": "ngoài 9C"}


# Đề xuất của Claude dựa trên % đề (mẫu số = đề đã mở) — 10/12/2026; Thầy chốt ở cột ✔.
DE_XUAT = {
    "C1-01": ("Dạy", "Nền NB mở Phiếu 1 (khái niệm, kiểm tra nghiệm); tự luận hầu như không ra (0–6%) ⇒ chỉ vài câu NB trắc nghiệm đầu phiếu, không làm đích"),
    "C1-02": ("Dạy", "Kỹ năng nền cho mọi dạng sau; Bài I/II đề GK1 71%, CK1 25%; Vào 10 không ra riêng (giải hệ nằm trong bài lập hệ)"),
    "C1-03": ("Dạy", "Riêng: GK1 27%, CK1 19%; còn ẩn trong bài lập hệ (diện tích, dự định đổi vận tốc) ước GK1 48%, CK1 38% ⇒ dạy ở TH Phiếu 1"),
    "C1-04": ("Dạy", "Đích VD Phiếu 1. Riêng GK1 19%, Vào 10 13%; gộp với làm chung (u = 1/x) GK1 32%, Vào 10 17%; SGK KNTT Bài 3 Ví dụ 2 dùng ẩn phụ"),
    "C1-05": ("Thầy xem", "Chỉ 2–4% mọi kỳ, dưới ngưỡng 20% ⇒ 1–2 bài TH trong Phiếu 1 hoặc BTVN, không làm đích"),
    "C1-06": ("Dạy", "Trọng tâm số 1: Vào 10 79% (đề Sở 3/3), CK1 92%, GK1 86%; GK2/CK2 31–34% ⇒ Phiếu 2 riêng, bối cảnh phần trăm chiếm nhiều nhất"),
    "C1-07": ("Dạy", "GK1 14%, CK1 10%, Vào 10 4%; cần ẩn phụ 1/x ⇒ để sau C1-04; ít nên gộp cuối Phiếu 2 hoặc Phiếu 3 ngắn"),
    "C1-08": ("Không", "VDC phân loại (tham số m, tối ưu, nghiệm nguyên, bậc cao) 2–9%; vượt lớp C"),
}


def q(t):
    return "'" + t.replace("'", "''") + "'"


def de_key(rid: str) -> str:
    k = re.sub(r"-[^-]+$", "", rid)                 # bỏ đoạn cuối = số bài
    k = re.sub(r"-[tT]?9\d\d$", "", k)              # mã đề song song 901/902
    k = re.sub(r"-(\d|9A\d)$", "", k)               # hậu tố lạc (…-2025-1, …-9A5)
    return k


def ten_nguon(n: str) -> str:
    t = n.split(",")[0]
    t = re.sub(r"\s*\((mã )?đề (số )?[tT]?9[\dA]\w*\)?|\s*[-–]?\s*[Mm]ã đề:? ?[tT]?9\d\d", "", t)
    return t.strip()


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / "storage/preview/pd-ch1-9c"
    out.mkdir(parents=True, exist_ok=True)
    P = json.loads(pd.OUT.read_text())
    ys = P["y"]
    chu = json.loads((out / "chu.json").read_text()) if (out / "chu.json").exists() else {}
    rec = {r["id"]: r for f in sorted(pd.BG.glob("*.json")) for r in json.load(open(f))}
    txt = {}
    for r in rec.values():
        part = pd.tach_y(r["de"], [n for n, _ in r["y"]])
        dan = os.path.commonprefix(list(part.values())) if len(part) > 1 else ""
        for n, _ in r["y"]:
            t = part.get(n, r["de"])
            txt[(r["id"], n)] = t[len(dan):] if dan and len(t) > len(dan) + 5 else t

    # kỳ thi + tên đề (L): đề trong cùng bộ thêm hậu tố để UNIQUE đếm đúng từng đề
    def ky(y):
        k = KY_Y.get(y["ky"], y["ky"])
        if k == "SGK/TL":
            return "SGK" if rec[y["id"]]["uu"] == 2 else "Sách tham khảo"
        return k
    key_ten = {}
    for y in ys:
        if ky(y) in KYS:
            key_ten.setdefault(de_key(y["id"]), ten_nguon(rec[y["id"]]["nguon"]))
    by_ten = collections.defaultdict(list)
    for k, t in key_ten.items():
        by_ten[t].append(k)
    for t, ks in by_ten.items():
        if len(ks) > 1:
            pre = os.path.commonprefix(ks)
            for k in ks:
                key_ten[k] = f"{t} — {k[len(pre):].strip('-') or k}"

    # mẫu số: số đề đã mở
    kk = json.loads(KK.read_text())
    keys_of = collections.defaultdict(set)
    for y in ys:
        keys_of[y["file"]].add(de_key(y["id"]))
    mau = collections.Counter()
    for x in kk:
        if x["nhom"] == "de":
            mau[KY_GOC[x["goc"]]] += max(1, len(keys_of[x["file"]]))
    mau["Vào 10"] += len({y["file"] for y in ys if y["ky"] == "Sở"})

    Y, KT, D = q(T_Y), q(T_KT), q(T_D)
    n_kt, n_d = len(pd.KT), len(pd.DANG)
    kt_end, d_end = 4 + n_kt, 4 + n_d

    # ---------- tab Ý (15 cột như chương IX) ----------
    rows = [["Mã câu", "Ý", "Tóm tắt ý", "Mã kỹ thuật", "Mức", "Biến thể", "Lý do đổi mức", "Tên kỹ thuật", "Nhóm",
             "Phiếu 9C", "Kỳ thi", "Đề thi", "Hạng mức (1 NB, 2 TH, 3 VD, 4 VDC)", "Mã dạng", "Tên dạng"]]
    for i, y in enumerate(ys, 2):
        r = str(i)
        rc = rec[y["id"]]
        t = re.sub(r"\s+", " ", txt.get((y["id"], y["y"]), "")).strip()
        tom = chu.get("tom_tat", {}).get(f'{y["id"]}|{y["y"]}') or (t[:160] + ("…" if len(t) > 160 else ""))
        k = ky(y)
        bien = rc.get("dang", "")
        if y["bien"]:
            bien = "BIÊN · " + bien
        rows.append([
            y["id"], y["y"], tom, y["kt"], y["muc"], bien, "",
            f'=IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$E$5:$E${kt_end}),"MÃ LẠ")',
            f'=IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$C$5:$C${kt_end}),"MÃ LẠ")',
            f'=IFERROR(XLOOKUP($D{r},{KT}!$A$5:$A${kt_end},{KT}!$I$5:$I${kt_end}),"MÃ LẠ")',
            k, key_ten.get(de_key(y["id"]), "") if k in KYS else "",
            f'=IFERROR(MATCH($E{r},{{"NB","TH","VD","VDC"}},0),0)',
            y["dang"],
            f'=IFERROR(XLOOKUP($N{r},{D}!$A$5:$A${d_end},{D}!$B$5:$B${d_end}),"MÃ LẠ")',
        ])

    def pct(col_ma, kc, r):
        return (f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,{Y}!${col_ma}$2:${col_ma}=$A{r},{Y}!$K$2:$K={kc}$3)))"
                f"/{kc}$2,0)")

    # ---------- tab Kỹ thuật (A–T) ----------
    kc = "OPQRS"
    kt = [[f"Kỹ thuật chương {LA_MA} (cấp chi tiết dưới Dạng): mỗi ý trong tab {T_Y} mang đúng một mã kỹ thuật"],
          ["Một dạng là một phương pháp giải (một chuỗi bước). Bối cảnh, số liệu, mô hình ghi ở cột Biến thể của tab Ý, không tạo dạng mới.",
           *[""] * 12, "Số đề đã mở", *[mau[k] for k in KYS]],
          ["% đề = số đề có ít nhất một ý thuộc kỹ thuật chia cho số đề đã mở cùng kỳ (kể cả đề không có câu chương I). Vào 10 gồm thi thử + đề Sở.",
           *[""] * 12, "Kỳ thi", *KYS],
          ["Mã kỹ thuật", "Mã dạng", "Nhóm", "Dạng chuẩn (cấp 1)", "Tên kỹ thuật", "Cách làm (chuỗi bước)",
           "Dấu hiệu nhận diện", "Mức gốc", "Phiếu 9C", "Số ý", "NB", "TH", "VD", "VDC",
           *[f"% đề {k}" for k in KYS], "Dạy 9C (theo tab Dạng)"]]
    for i, (k, (d, ten)) in enumerate(pd.KT.items(), 5):
        r = str(i)
        c = chu.get("ky_thuat", {}).get(k, {})
        kt.append([k, d, NHOM[d], d + ". " + pd.DANG[d][0], ten, c.get("cach_lam", ""), c.get("dau_hieu", ""),
                   pd.DANG[d][1], PHIEU[d], f"=COUNTIF({Y}!$D$2:$D,$A{r})",
                   *[f"=COUNTIFS({Y}!$D$2:$D,$A{r},{Y}!$E$2:$E,{x}$4)" for x in "KLMN"],
                   *[pct("D", x, r) for x in kc],
                   f"=XLOOKUP($B{r},{D}!$A$5:$A${d_end},{D}!$O$5:$O${d_end},FALSE)"])

    # ---------- tab Dạng (A–R) ----------
    dc = "JKLMN"
    dg = [[f"Dạng chương {LA_MA} theo tài liệu Chủ đề 1 (Dạng 4–7) + tài liệu lớp B (giải hệ, tìm tham số); mỗi dạng gồm một hoặc vài kỹ thuật ở tab {T_KT}"],
          ["Thầy đã tick 10/12: dạy 6 dạng, bỏ C1-05 và C1-08. Chia phiếu đã chốt: P1 giải hệ (đích ẩn phụ) · P2 lập hệ trực tiếp · P3 làm chung – làm riêng · P4 ôn tập + kiểm tra chương.",
           *[""] * 7, "Số đề đã mở", *[mau[k] for k in KYS]],
          ["% đề = số đề có ít nhất một ý thuộc dạng chia cho số đề đã mở cùng kỳ (kể cả đề không có câu chương I). Bộ nhiều đề tính mỗi đề một; mã đề 901/902 tính một. Vào 10 gồm thi thử + đề Sở; bài lập hệ là Bài II đề Sở.",
           *[""] * 7, "Kỳ thi", *KYS],
          ["Mã dạng", "Tên dạng", "Phiếu 9C", "Gồm kỹ thuật", "Số ý", "NB", "TH", "VD", "VDC",
           *[f"% đề {k}" for k in KYS], "✔ Dạy 9C (Thầy tick)", "Trạng thái", "Ví dụ mẫu trong tài liệu Chủ đề 1",
           "Phương pháp giải", "Đề xuất (Claude)", "Lý do đề xuất"]]
    for i, (d, (ten, _)) in enumerate(pd.DANG.items(), 5):
        r = str(i)
        c = chu.get("dang", {}).get(d, {})
        dg.append([d, ten, PHIEU[d], ", ".join(k for k, (dd, _) in pd.KT.items() if dd == d),
                   f"=COUNTIF({Y}!$N$2:$N,$A{r})",
                   *[f"=COUNTIFS({Y}!$N$2:$N,$A{r},{Y}!$E$2:$E,{x}$4)" for x in "FGHI"],
                   *[pct("N", x, r) for x in dc],
                   d not in ("C1-05", "C1-08"),  # tick Thầy chốt 10/12 — chạy lại không xoá tick
                   f'=IF($O{r},"Dạy","Không dạy")', c.get("vi_du", ""), c.get("phuong_phap", ""),
                   *DE_XUAT[d]])
    # dòng gộp: dạng VD dùng kỹ thuật của dạng khác
    g0 = 5 + n_d + 1
    dg.append([""])
    for j, (ten, ds) in enumerate([("Lập hệ gộp (C1-06 + C1-07)", ("C1-06", "C1-07")),
                                   ("Ẩn phụ gộp (C1-04 + C1-07: làm chung giải bằng ẩn phụ 1/x)", ("C1-04", "C1-07"))]):
        r = str(g0 + j)
        cond = f'({Y}!$N$2:$N="{ds[0]}")+({Y}!$N$2:$N="{ds[1]}")'
        dg.append(["Gộp", ten, "", ", ".join(ds), f"=SUMPRODUCT({cond})",
                   *[f"=SUMPRODUCT(({cond})*({Y}!$E$2:$E={x}$4))" for x in "FGHI"],
                   *[f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,{cond},{Y}!$K$2:$K={x}$3)))/{x}$2,0)" for x in dc],
                   "", "", "", "Dòng xem thêm, không tick"])
    dg.append(["Gộp", "Phá ngoặc gộp (C1-03 + phá ngoặc nằm trong bài lập hệ)", "", "", "", "", "", "", "",
               "", "", "", "", "", "", "", "",
               "Máy chưa đếm được (phá ngoặc trong bài lập hệ chưa gắn mã riêng); ước lượng 09/12: GK1 48%, CK1 38%, GK2 8%, CK2 12%, thi thử 4%"])

    T = lambda t: q(t)  # noqa: E731
    (out / "y.json").write_text(json.dumps([{"op": "write", "range": f"{T(T_Y)}!A1:O{len(rows)}", "data": rows}], ensure_ascii=False))
    (out / "ky-thuat.json").write_text(json.dumps([{"op": "write", "range": f"{T(T_KT)}!A1:T{len(kt)}", "data": kt}], ensure_ascii=False))
    (out / "dang.json").write_text(json.dumps([{"op": "write", "range": f"{T(T_D)}!A1:T{len(dg)}", "data": dg}], ensure_ascii=False))
    print("mẫu số:", {k: mau[k] for k in KYS}, f"· Ý {len(rows)-1} · KT {n_kt} · dạng {n_d} · tên đề {len(set(key_ten.values()))}")


if __name__ == "__main__":
    main()
