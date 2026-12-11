#!/usr/bin/env python3
"""Dựng 3 tab phân dạng chương II Đại số 9C (chép từ bản chương I, 11/12/2026) theo KHUÔN CHƯƠNG IX (Dạng / Kỹ thuật / Ý, số liệu là công thức) — 10/12/2026.

Khuôn: các tab "Dạng/Kỹ thuật/Ý Ch.IX lớp 9C" (nhân bản để giữ định dạng, rồi ghi đè nội dung).
Khác chương IX một chỗ có chủ đích: mẫu số % đề = SỐ ĐỀ ĐÃ MỞ cùng kỳ (giá trị tĩnh ở dòng 2), không phải
"số đề có câu chương" — vì mẫu số kia thổi phồng % (Thầy bắt 09/12). Bộ nhiều đề tính mỗi đề một (cột L Đề thi
có hậu tố), mã đề song song 901/902 tính một.

Đầu vào: inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/phan-dang-y.json, ban-ghi/*.json, kiem-ke.json,
         storage/preview/pd-ch2-9c/chu.json (chữ Gemini viết: cách làm, dấu hiệu, nhóm, ví dụ mẫu, phương pháp; tuỳ chọn).
Đầu ra (--out, mặc định storage/preview/pd-ch2-9c): 3 file lô gsheets batch: dang.json, ky-thuat.json, y.json.

    python3 scripts/sheets_phan_dang_y_ch1_9c.py [--out DIR]

Lô dựng tab (một lần): storage/preview/pd-ch2-9c/0-nhan-ban.json (nhân bản 3 tab ch.I → 9023/9021/9022, nới định dạng + tô màu) và 0-o-tick.json.
Đề xuất + tick: storage/preview/pd-ch2-9c/de-xuat.json.
"""
import collections
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import phan_dang_ch2_9c as pd  # noqa: E402

KK = ROOT / "outputs/ngan-hang-sheet/lop-9-dai-so-chuong-02/kiem-ke.json"
LA_MA = "II"
T_Y, T_KT, T_D = (f"{t} Ch.{LA_MA} lớp 9C" for t in ("Ý", "Kỹ thuật", "Dạng"))
T_CHINH = f"Phân dạng Ch.{LA_MA} lớp 9C"
KY_GOC = {"giua-ki-1": "GK1", "cuoi-ki-1": "CK1", "giua-ki-2": "GK2", "de-cuoi-ki-2": "CK2",
          "thi-thu-vao-10": "Vào 10", "de-thi-thu-ha-noi": "Vào 10"}
KYS = ["Vào 10", "CK2", "GK2", "CK1", "GK1"]          # thứ tự cột như chương IX (muộn → sớm)
KY_Y = {"Thi thử": "Vào 10", "Sở": "Vào 10"}
NHOM = {"C2-01": "Bài 4. Phương trình quy về bậc nhất một ẩn", "C2-02": "Bài 4. Phương trình quy về bậc nhất một ẩn",
        "C2-03": "Bài 4 (ứng dụng). Giải bài toán bằng cách lập phương trình",
        "C2-04": "Bài 5. Bất đẳng thức và tính chất", "C2-05": "Bài 5. Bất đẳng thức và tính chất",
        "C2-06": "Bài 5 (mở rộng). Cực trị đại số", "C2-07": "Bài 5 (mở rộng). Cực trị thực tế",
        "C2-08": "Bài 6. Bất phương trình bậc nhất một ẩn", "C2-09": "Bài 6. Bất phương trình bậc nhất một ẩn",
        "C2-10": "Bài 6 (ứng dụng). Giải bài toán bằng cách lập BPT"}
_DX = ROOT / "storage/preview/pd-ch2-9c/de-xuat.json"
_dx = json.loads(_DX.read_text()) if _DX.exists() else {}
PHIEU = {d: _dx.get("phieu", {}).get(d, "chờ Thầy chốt") for d in NHOM}
DE_XUAT = {d: tuple(_dx.get("de_xuat", {}).get(d, ["", ""])) for d in NHOM}
TICK = _dx.get("tick", {})  # Thầy tick rồi thì ghi vào đây để chạy lại không mất


KT_CT = dict(pd.KT)
KT_CT["NGOAI"] = ("NGOAI", "Ý ngoài chương II (hệ, căn thức, PT bậc hai bằng Δ, hình…)", "", "", "")
KT2 = {k: (v[0], v[1]) for k, v in KT_CT.items()}
DANG2 = dict(pd.DANG)
DANG2["NGOAI"] = ("Ngoài chương II — ý đi kèm trong cùng bài, không dạy ở chương này", "")
NHOM["NGOAI"] = "Ngoài chương"
PHIEU["NGOAI"] = "không thuộc chương II"
DE_XUAT["NGOAI"] = ("Không", "Ý của chương khác nằm cùng bài (giải hệ, rút gọn căn, PT bậc hai), chỉ để đủ ý của câu")


VI_DU: dict = {}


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
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / "storage/preview/pd-ch2-9c"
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
    import hashlib
    seen_md5 = set()
    for x in kk:
        h = hashlib.md5((ROOT / x["file"]).read_bytes()).hexdigest()
        if x["nhom"] == "de" and h in seen_md5:
            continue
        seen_md5.add(h)
        if x["nhom"] == "de":
            mau[KY_GOC[x["goc"]]] += max(1, len(keys_of[x["file"]]))
    mau["Vào 10"] += len({y["file"] for y in ys if y["ky"] == "Sở"})
    # Cùng bộ file đề với chương I ⇒ dùng ĐÚNG mẫu số đã đếm ở chương I (bộ Đống Đa/Nghĩa Tân tách từng đề,
    # 901/902 gộp) cho hai chương so được với nhau; số tự đếm ở trên chỉ để đối chiếu.
    print("mẫu số tự đếm (đối chiếu):", dict(mau))
    mau = collections.Counter({"GK1": 77, "CK1": 48, "GK2": 35, "CK2": 32, "Vào 10": 48})

    VI_DU.clear()
    vd = collections.defaultdict(list)
    for y in ys:
        r0 = rec[y["id"]]
        if y["id"].startswith("tl-cd123") and "Ví dụ có lời giải" in r0.get("note", "") and y["dang"] != "NGOAI":
            m = re.search(r"(Dạng \d+)?[^,]*?(Ví dụ \d+)", r0["nguon"])
            nh = re.search(r"(Chủ đề \d)", r0["nguon"])
            lab = f"{nh.group(1) + ' ' if nh else ''}{m.group(0).split(' - ')[-1] if m else y['id']}"
            if lab not in vd[y["dang"]]:
                vd[y["dang"]].append(lab)
    VI_DU.update({d: "; ".join(v) for d, v in vd.items()})
    Y, KT, D = q(T_Y), q(T_KT), q(T_D)
    n_kt, n_d = len(KT2), len(DANG2)
    kt_end, d_end = 4 + n_kt, 4 + n_d

    # ---------- tab Ý (15 cột như chương IX) ----------
    rows = [["Mã câu", "Ý", "Tóm tắt ý", "Mã kỹ thuật", "Mức", "Biến thể", "Lý do đổi mức", "Tên kỹ thuật", "Nhóm",
             "Phiếu 9C", "Kỳ thi", "Đề thi", "Hạng mức (1 NB, 2 TH, 3 VD, 4 VDC)", "Mã dạng", "Tên dạng"]]
    for i, y in enumerate(ys, 2):
        r = str(i)
        rc = rec[y["id"]]
        t = re.sub(r"\s+", " ", txt.get((y["id"], y["y"]), "")).strip()
        tom = y.get("tom_tat") or (t[:160] + ("…" if len(t) > 160 else ""))
        k = ky(y)
        bien = y.get("bien_the") or rc.get("dang", "")
        if y["bien"]:
            bien = "BIÊN · " + bien
        rows.append([
            y["id"], y["y"], tom, y["kt"], y["muc"], bien, y.get("ly_do_muc", ""),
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
          ["% đề = số đề có ít nhất một ý thuộc kỹ thuật chia cho số đề đã mở cùng kỳ (kể cả đề không có câu chương II). Vào 10 gồm thi thử + đề Sở. 6 đề thi thử trùng file giữa hai thư mục nguồn chỉ tính một lần.",
           *[""] * 12, "Kỳ thi", *KYS],
          ["Mã kỹ thuật", "Mã dạng", "Nhóm", "Dạng chuẩn (cấp 1)", "Tên kỹ thuật", "Cách làm (chuỗi bước)",
           "Dấu hiệu nhận diện", "Mức gốc", "Phiếu 9C", "Số ý", "NB", "TH", "VD", "VDC",
           *[f"% đề {k}" for k in KYS], "Dạy 9C (theo tab Dạng)"]]
    for i, (k, (d, ten)) in enumerate(KT2.items(), 5):
        r = str(i)
        c = {"cach_lam": KT_CT[k][3], "dau_hieu": KT_CT[k][4]}
        kt.append([k, d, NHOM[d], d + ". " + DANG2[d][0], ten, c.get("cach_lam", ""), c.get("dau_hieu", ""),
                   KT_CT[k][2], PHIEU[d], f"=COUNTIF({Y}!$D$2:$D,$A{r})",
                   *[f"=COUNTIFS({Y}!$D$2:$D,$A{r},{Y}!$E$2:$E,{x}$4)" for x in "KLMN"],
                   *[pct("D", x, r) for x in kc],
                   f"=XLOOKUP($B{r},{D}!$A$5:$A${d_end},{D}!$O$5:$O${d_end},FALSE)"])

    # ---------- tab Dạng (A–R) ----------
    dc = "JKLMN"
    dg = [[f"Dạng chương {LA_MA} theo tài liệu chủ đề (Chủ đề 1 Dạng 1–3: PT tích, PT chứa ẩn ở mẫu; Chủ đề 2: BĐT D1–D4, BPT D1–D5) + ngân hàng quét lại 11/12; mỗi dạng gồm một hoặc vài kỹ thuật ở tab {T_KT}"],
          [_dx.get("dong_2", "Thầy tick cột O các dạng dạy 9C; số dạng VD được tick quyết định số phiếu (1 buổi 1 dạng VD) + 1 buổi ôn tập và kiểm tra chương."),
           *[""] * 7, "Số đề đã mở", *[mau[k] for k in KYS]],
          ["% đề = số đề có ít nhất một ý thuộc dạng chia cho số đề đã mở cùng kỳ (kể cả đề không có câu chương II). Bộ nhiều đề tính mỗi đề một; mã đề 901/902 tính một. Vào 10 gồm thi thử + đề Sở. Đề trùng file tính một lần.",
           *[""] * 7, "Kỳ thi", *KYS],
          ["Mã dạng", "Tên dạng", "Phiếu 9C", "Gồm kỹ thuật", "Số ý", "NB", "TH", "VD", "VDC",
           *[f"% đề {k}" for k in KYS], "✔ Dạy 9C (Thầy tick)", "Trạng thái", "Ví dụ mẫu trong tài liệu chủ đề",
           "Phương pháp giải", "Đề xuất (Claude)", "Lý do đề xuất"]]
    for i, (d, (ten, _)) in enumerate(DANG2.items(), 5):
        r = str(i)
        c = {"vi_du": VI_DU.get(d, ""), "phuong_phap": " · ".join(KT_CT[k][3] for k in KT_CT if KT_CT[k][0] == d and KT_CT[k][3])}
        dg.append([d, ten, PHIEU[d], ", ".join(k for k, (dd, _) in KT2.items() if dd == d),
                   f"=COUNTIF({Y}!$N$2:$N,$A{r})",
                   *[f"=COUNTIFS({Y}!$N$2:$N,$A{r},{Y}!$E$2:$E,{x}$4)" for x in "FGHI"],
                   *[pct("N", x, r) for x in dc],
                   TICK.get(d, False) if d != "NGOAI" else "",
                   f'=IF($O{r},"Dạy","Không dạy")' if d != "NGOAI" else "Ngoài chương", c.get("vi_du", ""), c.get("phuong_phap", ""),
                   *DE_XUAT[d]])
    # dòng gộp: dạng VD dùng kỹ thuật của dạng khác
    g0 = 5 + n_d + 1
    dg.append([""])
    for j, (ten, ds) in enumerate([("Phương trình quy về bậc nhất gộp (C2-01 + C2-02)", ("C2-01", "C2-02")),
                                   ("Lập phương trình / bất phương trình thực tế gộp (C2-03 + C2-10)", ("C2-03", "C2-10")),
                                   ("Cực trị gộp (C2-06 + C2-07)", ("C2-06", "C2-07"))]):
        r = str(g0 + j)
        cond = f'({Y}!$N$2:$N="{ds[0]}")+({Y}!$N$2:$N="{ds[1]}")'
        dg.append(["Gộp", ten, "", ", ".join(ds), f"=SUMPRODUCT({cond})",
                   *[f"=SUMPRODUCT(({cond})*({Y}!$E$2:$E={x}$4))" for x in "FGHI"],
                   *[f"=IFERROR(ROWS(UNIQUE(FILTER({Y}!$L$2:$L,{cond},{Y}!$K$2:$K={x}$3)))/{x}$2,0)" for x in dc],
                   "", "", "", "Dòng xem thêm, không tick"])

    T = lambda t: q(t)  # noqa: E731
    (out / "y.json").write_text(json.dumps([{"op": "write", "range": f"{T(T_Y)}!A1:O{len(rows)}", "data": rows}], ensure_ascii=False))
    (out / "ky-thuat.json").write_text(json.dumps([{"op": "write", "range": f"{T(T_KT)}!A1:T{len(kt)}", "data": kt}], ensure_ascii=False))
    (out / "dang.json").write_text(json.dumps([{"op": "write", "range": f"{T(T_D)}!A1:T{len(dg)}", "data": dg}], ensure_ascii=False))
    print("mẫu số:", {k: mau[k] for k in KYS}, f"· Ý {len(rows)-1} · KT {n_kt} · dạng {n_d} · tên đề {len(set(key_ten.values()))}")


if __name__ == "__main__":
    main()
