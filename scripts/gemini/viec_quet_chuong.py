#!/usr/bin/env python3
"""Quét ngân hàng chương bằng thợ Gemini (thay subagent Claude — luật 10/12/2026 "việc chân tay giao Gemini").

Bước 2 của docs/quy-trinh-ngan-hang-chuong.md, chạy sau `ngan_hang_sheet.py giao` (đã có viec/*.md + kiem-ke):

    python3 scripts/gemini/viec_quet_chuong.py --grade lop-9 --subject dai-so --chuong 2          # sinh việc
    python3 scripts/gemini/tho.py --tien-to q02- --song-song 6                                      # Gemini chạy
    python3 scripts/gemini/viec_quet_chuong.py --grade lop-9 --subject dai-so --chuong 2 --gom    # → ban-ghi/ + log/

Chia nhỏ hơn việc của subagent: đề thi 3 PDF/việc (tho.py tự render ảnh mọi trang); SGK + tài liệu render sẵn
ảnh các trang trong khoá `trang_quet` của khung (không có = cả file), 8 trang/việc, gối 1 trang sang việc sau
(trang gối chỉ để đọc nốt bài đang dở). Phần luật lấy bài + khuôn bản ghi chép nguyên từ viec/<việc>.md.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from src.schema import ngan_hang_quy_trinh as q  # noqa: E402

GEM = REPO / "storage" / "gemini"
SCHEMA = "scripts/gemini/schema/quet-ngan-hang.json"
MODEL = "gemini-4-hydrogen-high"
DE_MOI_VIEC, TRANG_MOI_VIEC = 3, 8

# tiền tố id cho tài liệu (đếm theo trang ⇒ việc nhỏ vẫn không trùng id)
TIEN_TO_TL = [
    ("chude1-2-3", "tl-cd123"), ("1. BẤT ĐẲNG THỨC", "tl-bdt"), ("2. BẤT PHƯƠNG TRÌNH", "tl-bpt"),
    ("THCS.TOANMATH", "tl-pbt"), ("batdangthuc-SGK", "tl-bdtsgk"), ("batphuongtrinhsgk", "tl-bptsgk"),
    ("toan9-hk1-toanmath-botro", "tl-hk1bt"), ("1. PHƯƠNG TRÌNH QUY VỀ", "tl-ptqv"),
    ("de-minh-hoa-vao-10", "so-hn-mh"), ("vao-10-toan-ha-noi-2025-2026", "so-hn-2025"),
    ("vao-10-toan-ha-noi-2026-2027", "so-hn-2026"), ("sách hướng dẫn thi vào 10", "tl-hd10"), ("sach hướng dẫn thi vào 10", "tl-hd10"), ("sgk-toan-9-tap-1-cd", "cd9"), ("sgk-toan-9-tap-1-ctst", "ctst9"),
]

DAU = """Bạn là thợ nhập liệu đề Toán. Làm CẨN THẬN, ĐỦ, TUYỆT ĐỐI KHÔNG BỊA.
KHÔNG chạy lệnh shell (bị cấm). Chỉ dùng công cụ xem/đọc file trong thư mục làm việc.

Việc: dựng NGÂN HÀNG BÀI {ten_chuong} lớp {lop} (SGK Kết nối tri thức).
Phạm vi chương: {pham_vi}

{phan_file}

Ảnh trang (.png) là NGUỒN CHÍNH — MỞ XEM TỪNG ẢNH. File .txt là chữ trích tự động, hay hỏng công thức hoặc
rỗng với bản scan: chỉ dùng để định vị, KHÔNG chép đề theo .txt khi chưa nhìn ảnh.
"""

PHAN_DE = """Thư mục làm việc có {n} đề (mỗi đề đã tách thành ảnh `<tiền tố>-trang-N.png` + `<tiền tố>.txt`):
{bang}
Xem HẾT các trang ĐỀ của mỗi file (một file có thể chứa nhiều mã đề hoặc cả bộ đề); bỏ trang đáp án /
hướng dẫn chấm / ma trận. File có nhiều đề khác nhau (bộ đề, đề 1, đề 2…): id thêm `-d<số đề>` trước số câu.
Mã đề song song (901/902, A/B cùng nội dung xáo số): chỉ chép mã đề đầu, ghi note."""

PHAN_TL = """Thư mục làm việc có ảnh các trang PDF {trang} của file `{file}` (tên ảnh `{slug}-trNNN.png`, NNN = số trang PDF).
{goi}
Ghi chú về nguồn: {ghi_chu}"""

LUAT_THEM = """
Luật thêm (tab cũ chương này từng bị BỊA đề — lần này soát rất chặt)
- MỌI bản ghi phải chép từ ẢNH bạn đã mở xem. Không chép theo trí nhớ, không đoán đề, không tự sửa số, không tự
  thêm câu hỏi/yêu cầu mà đề không có. `nguon` ghi rõ câu/bài và trang PDF (ví dụ ", Bài II.2 (tr.PDF 1)").
- Trường `file` = đường dẫn repo ĐÚNG như bảng ở trên (không phải tên ảnh). Trường `anh` = tên ảnh chứa câu đó.
- `y` là mảng đối tượng {{"nhan": "a", "muc": "TH"}}; câu một ý: [{{"nhan": "", "muc": "TH"}}].
- Ảnh mờ, không chắc một ký hiệu: chép như đọc được, `note` thêm "ĐỌC MỜ: …".
- Công thức viết chữ thường + Unicode: phân số a/b hoặc (x + 1)/(x − 2), luỹ thừa x², căn √(…), ≤ ≥ ≠, mũ cao x^4.
- `log`: MỖI file được giao đúng một dòng (kể cả file 0 bài): file = đường dẫn repo, so_ban_ghi, anh_da_xem = số ảnh
  bạn đã thật sự mở, ly_do = các câu đã lấy hoặc lý do 0 bài (ví dụ "đề chỉ có căn thức, hệ, hình").
- Không có bài nào thuộc chương thì ban_ghi = [] — vẫn phải có log.
Chỉ trả về MỘT đối tượng JSON {{"ban_ghi": [...], "log": [...]}} đúng schema, không thêm lời."""


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "x"


def tien_to_tl(path: str) -> str:
    name = unicodedata.normalize("NFC", Path(path).name)
    for k, v in TIEN_TO_TL:
        if unicodedata.normalize("NFC", k) in name:
            return v
    return "tl-" + slug(Path(path).stem)[:10]


def so_trang(pdf: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", out).group(1))


def phan_luat(md: str) -> str:
    """Đoạn 'Lấy bài nào' … trước 'Đầu ra' của viec/*.md (luật lấy + khuôn bản ghi)."""
    a = md.index("Lấy bài nào")
    b = md.index("Đầu ra (")
    return md[a:b].strip()


def da_mo(cd: Path) -> set[str]:
    """File đã có bản ghi hoặc đã có dòng log (NFC) — dùng cho quét bù ngân hàng đã soát là thật."""
    mo = {r.get("file", "") for p in (cd / "ban-ghi").glob("*.json") for r in json.loads(p.read_text(encoding="utf-8"))}
    mo |= {d.split(" | ")[0].strip() for p in (cd / "log").glob("*.txt") for d in p.read_text(encoding="utf-8").splitlines()}
    return {unicodedata.normalize("NFC", f) for f in mo}


def sinh(a) -> None:
    kh = q.load_khung(a.grade, a.subject, a.chuong)
    od = q.out_dir(a.grade, a.subject, a.chuong)
    items = q.kiem_ke(kh)
    if a.chi_chua_mo:
        mo = da_mo(q.chuong_dir(a.grade, a.subject, a.chuong))
        items = [it for it in items if unicodedata.normalize("NFC", it["file"]) not in mo]
    tien = f"q{a.chuong:02d}-"
    hd = GEM / "hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    for p in hd.glob(f"{tien}*.json"):
        p.unlink()
    anh_goc = REPO / "storage" / "preview" / f"quet-ch{a.chuong:02d}"
    lop = a.grade.split("-")[-1]
    trang_quet = kh.get("trang_quet", {})
    dau = dict(ten_chuong=kh["ten_chuong"], lop=lop, pham_vi=kh["pham_vi"])
    viec: dict[str, list[dict]] = defaultdict(list)
    for it in items:
        viec[it["viec"]].append(it)
    jobs = []
    for v, lst in sorted(viec.items()):
        luat = phan_luat((od / "viec" / f"{v}.md").read_text(encoding="utf-8"))
        if lst[0]["nhom"] == "de":
            for k in range(0, len(lst), DE_MOI_VIEC):
                nhom = lst[k:k + DE_MOI_VIEC]
                bang = "\n".join(f"- tiền tố `{Path(it['file']).stem}` ⇒ file `{it['file']}`" for it in nhom)
                prompt = (DAU.format(**dau, phan_file=PHAN_DE.format(n=len(nhom), bang=bang))
                          + "\n" + luat + "\n" + LUAT_THEM)
                jobs.append({"id": f"{tien}{v}-{k // DE_MOI_VIEC + 1:02d}", "viec": v,
                             "files": [it["file"] for it in nhom], "render": True, "dpi": 110,
                             "map": {Path(it["file"]).stem: it["file"] for it in nhom}, "prompt": prompt})
            continue
        # SGK / tài liệu: một file, render sẵn từng trang
        f = lst[0]["file"]
        pdf = REPO / f
        n = so_trang(pdf)
        dai = trang_quet.get(f) or [[1, n]]
        trang = [t for x, y in dai for t in range(x, min(y, n) + 1)]
        sl = slug(Path(f).stem)[:24]
        pre = "sgk" if lst[0]["nhom"] == "sgk" else tien_to_tl(f)
        for k in range(0, len(trang), TRANG_MOI_VIEC):
            rieng = trang[k:k + TRANG_MOI_VIEC]
            goi = trang[k + TRANG_MOI_VIEC:k + TRANG_MOI_VIEC + 1]
            jid = f"{tien}{v}-{k // TRANG_MOI_VIEC + 1:02d}"
            d = anh_goc / jid
            d.mkdir(parents=True, exist_ok=True)
            files = []
            for t in rieng + goi:
                png = d / f"{sl}-tr{t:03d}.png"
                if not png.exists():
                    subprocess.run(["pdftoppm", "-r", "110", "-png", "-singlefile", "-f", str(t), "-l", str(t),
                                    str(pdf), str(png.with_suffix(""))], check=True)
                files.append(str(png.relative_to(REPO)))
            txt = d / f"{sl}-tr{rieng[0]:03d}-{rieng[-1]:03d}.txt"
            subprocess.run(["pdftotext", "-layout", "-f", str(rieng[0]), "-l", str(rieng[-1]), str(pdf), str(txt)],
                           check=True)
            files.append(str(txt.relative_to(REPO)))
            goi_txt = (f"Chỉ ghi bài BẮT ĐẦU ở trang PDF {rieng[0]}–{rieng[-1]}. Ảnh trang {goi[0]} chỉ để đọc nốt bài đang dở "
                       f"ở trang {rieng[-1]}; bài bắt đầu ở trang {goi[0]} để việc sau ghi.") if goi else \
                      f"Ghi mọi bài BẮT ĐẦU ở trang PDF {rieng[0]}–{rieng[-1]}."
            if k > 0:
                goi_txt += (f" Bài bắt đầu TRƯỚC trang {rieng[0]} (đang dở ở đầu trang {rieng[0]}) đã có việc trước ghi — "
                            f"KHÔNG ghi lại.")
            if pre == "sgk":
                id_rule = None  # giữ quy ước sgk-<bài>-<loại><số> của .md
            else:
                id_rule = (f"- `id` DUY NHẤT: `{pre}-tr<số trang PDF nơi bài bắt đầu>-<số thứ tự bài trong trang, từ 1>` "
                           f"(vd `{pre}-tr{rieng[0]:03d}-2`). Câu trắc nghiệm cũng đánh số như vậy.")
            luat_tl = luat if id_rule is None else re.sub(r"^- `id` DUY NHẤT:.*$", id_rule, luat, flags=re.M)
            if pre.startswith("so-hn"):
                luat_tl = re.sub(r"`uu`: 1 đề thi", "`uu`: 1 (đề Sở) — 1 đề thi", luat_tl)
            prompt = (DAU.format(**dau, phan_file=PHAN_TL.format(
                trang=", ".join(map(str, rieng + goi)), file=f, slug=sl, goi=goi_txt,
                ghi_chu=kh.get("ghi_chu_tai_lieu", "")))
                + "\n" + luat_tl + "\n" + LUAT_THEM)
            jobs.append({"id": jid, "viec": v, "files": files, "map": {sl: f}, "prompt": prompt})
    for j in jobs:
        viec_json = {"id": j["id"], "model": a.model, "prompt": j["prompt"], "files": j["files"],
                     "schema": SCHEMA, "timeout": "1500s", "viec": j["viec"], "map": j["map"]}
        if j.get("render"):
            viec_json.update(render=True, dpi=j["dpi"])
        (hd / f"{j['id']}.json").write_text(json.dumps(viec_json, ensure_ascii=False, indent=1), encoding="utf-8")
    c = Counter(j["viec"] for j in jobs)
    print(f"{len(jobs)} việc Gemini ({a.model}) → storage/gemini/hang-doi/{tien}*.json")
    for v, n in sorted(c.items()):
        print(f"  {v:28s} {n:3d}")
    print(f"\nChạy: python3 scripts/gemini/tho.py --tien-to {tien} --song-song 6")


def gom(a) -> int:
    kh = q.load_khung(a.grade, a.subject, a.chuong)
    cd = q.chuong_dir(a.grade, a.subject, a.chuong)
    items = q.kiem_ke(kh)
    tien = f"q{a.chuong:02d}-"
    nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731
    file_cua_viec = defaultdict(list)
    for it in items:
        file_cua_viec[it["viec"]].append(nfc(it["file"]))
    da_chay = {p.name.split(".json")[0]: p for p in (GEM / "hang-doi").glob(f"{tien}*.json*")}
    xong = {p.stem: p for p in (GEM / "xong").glob(f"{tien}*.json")}
    loi_viec = sorted(set(da_chay) - set(xong))
    recs: dict[str, list] = defaultdict(list)
    logs: dict[str, list] = defaultdict(list)
    canh_bao = []
    for jid, p in sorted(xong.items()):
        job = json.loads(da_chay[jid].read_text(encoding="utf-8")) if jid in da_chay else None
        if job is None:
            canh_bao.append(f"{jid}: không thấy file việc gốc")
            continue
        v, mp = job["viec"], {k: nfc(f) for k, f in job["map"].items()}
        kq = json.loads(p.read_text(encoding="utf-8"))["ket_qua"] or {}
        hop_le = set(mp.values())

        def ra_file(s: str, anh: str = "") -> str | None:
            s = nfc(s or "")
            if s in hop_le:
                return s
            for k, f in mp.items():
                if k and (k in s or k in anh or Path(f).name in s):
                    return f
            return next(iter(hop_le)) if len(hop_le) == 1 else None

        for r in kq.get("ban_ghi", []):
            f = ra_file(r.get("file", ""), r.get("anh", ""))
            if not f:
                canh_bao.append(f"{jid}: {r.get('id')} file lạ '{r.get('file')}'")
                continue
            y = [[x.get("nhan", ""), x.get("muc", "TH")] for x in r.get("y", [])] or [["", "TH"]]
            rec = {"id": r["id"].strip(), "nguon": r["nguon"], "file": f, "uu": r["uu"], "bai": r["bai"],
                   "de": r["de"], "y": y, "dang": r["dang"], "tt": r["tt"], "fmt": r["fmt"],
                   "note": (r.get("note") or "").strip(), "viec_gemini": jid}
            if r.get("anh"):
                rec["anh"] = r["anh"]
            recs[v].append(rec)
        for l in kq.get("log", []):
            f = ra_file(l.get("file", ""))
            if not f:
                canh_bao.append(f"{jid}: log file lạ '{l.get('file')}'")
                continue
            logs[v].append(f"{f} | {l.get('so_ban_ghi')} | ảnh đã xem {l.get('anh_da_xem')} [{jid}]; {l.get('ly_do', '')}")
    # id trùng toàn chương ⇒ thêm hậu tố
    dem = Counter(r["id"] for lst in recs.values() for r in lst)
    gap = Counter()
    for lst in recs.values():
        for r in lst:
            if dem[r["id"]] > 1:
                gap[r["id"]] += 1
                if gap[r["id"]] > 1:
                    canh_bao.append(f"id trùng {r['id']} ({r['viec_gemini']}) ⇒ đổi thành {r['id']}-{gap[r['id']]}")
                    r["id"] = f"{r['id']}-{gap[r['id']]}"
    (cd / "ban-ghi").mkdir(parents=True, exist_ok=True)
    (cd / "log").mkdir(parents=True, exist_ok=True)
    thieu_log = []
    for v, fs in sorted(file_cua_viec.items()):
        if v not in recs and v not in logs:
            continue
        (cd / "ban-ghi" / f"{v}.json").write_text(json.dumps(recs[v], ensure_ascii=False, indent=1), encoding="utf-8")
        (cd / "log" / f"{v}.txt").write_text("\n".join(logs[v]) + "\n", encoding="utf-8")
        co_log = "\n".join(logs[v])
        for f in fs:
            if f not in co_log:
                thieu_log.append(f"{v}: {f}")
    tong = sum(len(x) for x in recs.values())
    muc = Counter(max((b for _, b in r["y"]), key=["NB", "TH", "VD", "VDC"].index) for x in recs.values() for r in x)
    print(f"Việc xong {len(xong)} · chưa xong/lỗi {len(loi_viec)} · bản ghi {tong} ({dict(muc)})")
    for v in sorted(file_cua_viec):
        print(f"  {v:28s} {len(recs.get(v, [])):4d} bản ghi · log {len(logs.get(v, []))}/{len(file_cua_viec[v])} file")
    if loi_viec:
        print("Chưa xong / lỗi:", ", ".join(loi_viec))
    if thieu_log:
        print(f"✗ {len(thieu_log)} file thiếu dòng log (với tài liệu nhiều việc: cần ≥1 việc ghi):")
        for m in thieu_log[:30]:
            print("   ", m)
    for m in canh_bao[:40]:
        print("  !", m)
    return 0 if not loi_viec and not thieu_log else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grade", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--chuong", type=int, required=True)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--gom", action="store_true")
    ap.add_argument("--chi-chua-mo", action="store_true", help="quét bù: bỏ file đã có bản ghi/log")
    a = ap.parse_args()
    if a.gom:
        return gom(a)
    sinh(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
