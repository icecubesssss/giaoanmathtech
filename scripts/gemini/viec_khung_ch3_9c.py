#!/usr/bin/env python3
"""Sinh việc Gemini: ĐỀ XUẤT KHUNG chương III 9C (Căn bậc hai và căn bậc ba) theo luật 30/11 — 14/12/2026.

Thầy tick 14/12: dạy C3-01..08, C3-10, C3-11; bỏ C3-09 (GTLN/GTNN) và bỏ III-16 (x ∈ R để P nguyên — 100% VDC).
Chia 4 phiếu:
  P1: Bài 7 + Bài 8 (căn bậc hai, ĐKXĐ, √(A²)=|A|, khai căn tích/thương + thực tế căn bậc hai)
  P2: Bài 9 phần 1 (đưa thừa số, khử mẫu, trục căn thức, rút gọn biểu thức số, PT chứa căn cơ bản)
  P3: Bài 9 phần 2 (Câu II: tính giá trị tại x0, quy đồng rút gọn, câu phụ P=k, đích VD: BPT / so sánh P với số)
  P4: Bài 10 (căn bậc ba) + câu phụ x ∈ Z để P ∈ Z (III-15) + ôn tập chương III + Đề kiểm tra chương 90′.

    python3 scripts/gemini/viec_khung_ch3_9c.py --phieu 1 2 3        # sinh việc kh3-p1..p3
    python3 scripts/gemini/tho.py --tien-to kh3-p --song-song 3
    python3 scripts/gemini/viec_khung_ch3_9c.py --gom                # → storage/preview/khung-ch3-9c/khung-gemini.json
    python3 scripts/gemini/viec_khung_ch3_9c.py --phieu 4            # P4 + đề KT (sau khi P1–P3 đã gom)
"""
from __future__ import annotations

import collections
import json
import os
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from phan_dang_ch1_9c import tach_y  # noqa: E402

BG = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03/ban-ghi"
YF = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03/phan-dang-y.json"
D = REPO / "storage/preview/khung-ch3-9c"
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = "scripts/gemini/schema/khung-ch3-9c.json"

PHIEU = {
    1: {
        "ten": "Bài 7 + Bài 8: Căn bậc hai, căn thức bậc hai và khai căn bậc hai với phép nhân, phép chia",
        "dang": ["C3-01", "C3-02", "C3-11"],
        "kt_cam": set(),
        "dich": "C3-01 (III-03 tách √(a ± 2√b) hoặc rút gọn √(A²) chứa biến xét dấu) hoặc C3-11 (III-21 bài toán thực tế dùng công thức căn bậc hai)",
        "kien_thuc_nb": "khái niệm căn bậc hai và căn bậc hai số học của số không âm; so sánh √a và √b; điều kiện xác định của √A (A ≥ 0); hằng đẳng thức √(A²) = |A| (số đơn giản); quy tắc khai căn bậc hai của một tích và một thương",
        "rieng": "Không lấy căn bậc ba (để Phiếu 4). Không lấy câu rút gọn phân thức chứa √x (Câu II, để Phiếu 3). VD của Phiếu 1 chọn 2 bài rõ ràng: tách √(a ± 2√b) / xét dấu |A| hoặc bài thực tế công thức căn bậc hai."
    },
    2: {
        "ten": "Bài 9 (phần 1): Biến đổi đơn giản biểu thức chứa căn thức bậc hai và phương trình chứa căn",
        "dang": ["C3-03", "C3-06"],
        "kt_cam": {"III-13"},
        "dich": "C3-03 (III-08 rút gọn / chứng minh đẳng thức biểu thức số phối hợp nhiều phép biến đổi) hoặc C3-06 (III-12 giải phương trình chứa căn bậc hai 2–3 bước)",
        "kien_thuc_nb": "đưa thừa số ra ngoài / vào trong dấu căn; so sánh hai số bằng đưa thừa số vào trong dấu căn; khử mẫu biểu thức lấy căn; trục căn thức ở mẫu đơn giản (a/√b, biểu thức liên hợp của √a ± √b); giải phương trình √x = m cơ bản",
        "rieng": "Chỉ lấy III-12 (PT chứa căn độc lập), KHÔNG lấy III-13 (câu phụ sau rút gọn Câu II, để Phiếu 3). Không lấy bài rút gọn phân thức chứa √x (C3-05). Ưu tiên đề thi CK1 cho phần rút gọn biểu thức số (III-08) và giải PT chứa căn (III-12)."
    },
    3: {
        "ten": "Bài 9 (phần 2 — Câu II đề vào 10): Tính giá trị, quy đồng rút gọn biểu thức chứa căn và câu phụ so sánh / bất phương trình",
        "dang": ["C3-04", "C3-05", "C3-06", "C3-07"],
        "kt_cam": {"III-12"},
        "dich": "C3-07 (III-14 câu phụ so sánh P với số / giải bất phương trình chứa căn P < k, P > k, x nguyên lớn nhất/nhỏ nhất — VD trọng tâm)",
        "kien_thuc_nb": "tính giá trị biểu thức chứa căn tại x = x0 (thay trực tiếp số chính phương đẹp, Câu II.1 — III-09); phân tích x − a = (√x − √a)(√x + √a), tìm ĐKXĐ và mẫu thức chung chứa √x",
        "rieng": "Đây là phiếu trọng tâm Câu II đề thi vào 10. KHÔNG lấy III-12 (PT chứa căn độc lập, đã ở P2), KHÔNG lấy C3-08/C3-09. Lưu ý: mỗi câu Câu II trong đề thi có 3 ý (a tính giá trị NB, b rút gọn TH, c câu phụ VD) — theo luật MỘT BÀI MỘT MỨC, chỉ lấy ĐÚNG MỘT Ý từ mỗi đề gốc (dạng `<mã>/a` cho NB, `<mã>/b` cho TH, `<mã>/c` cho VD) và KHÔNG dùng cùng một mã đề gốc ở hai vị trí khác nhau! Cho bài VD (III-14) ghi rõ giả thiết P đã rút gọn + ĐKXĐ."
    },
}

RATE = "lớp: NB 1,5′/thẻ · TH 6′/thẻ · VD 12′/thẻ; BTVN: NB 1,3′ · TH 5,2′ · VD 10,4′; ví dụ mẫu: NB 1′ · TH 4′ · VD 8′ (ví dụ KHÔNG tính vào quỹ bài)"

PROMPT = r'''Bạn là giáo viên Toán 9 soạn KHUNG một phiếu học tập lớp C (học lực trung bình–khá) chương III Đại số 9 (KNTT). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt. Việc của bạn: CHỌN câu từ "Kho ứng viên" và xếp thành khung mỗi bài một dòng. KHÔNG tự soạn câu, KHÔNG sửa đề.

## Phiếu {SO}: {TEN}
Dạng dạy: {DANG}. Đích VD: {DICH}.
Kiến thức NB cần ôn cho phiếu này: {KT_NB}.
Lưu ý riêng: {RIENG}

## Luật dựng phiếu (Thầy chốt 30/11, bắt buộc)
1. Thứ tự: hết NB → hết TH → VD, cả ở phần trên lớp và BTVN. MỖI BÀI MỘT MỨC (mọi ý của bài cùng mức).
2. NB = câu ôn MỘT kiến thức, MỘT bước, đứng riêng, hỏi kiến thức chung (không phải một bước cắt ra từ bài khó). NB KHÔNG lấy SGK KNTT (mã bắt đầu `sgk-`): dùng Cánh Diều (`cd9-`), Chân trời sáng tạo (`ctst9-`), tài liệu (`tl-`), đề thi.
3. TH và VD: ưu tiên ĐỀ THI (nguồn "đề") trước sách; chỉ có đề, HS tự làm. Nghiệm/đáp số phải đẹp (số nguyên hoặc phân số/căn đơn giản) — TỰ GIẢI từng câu TH/VD bạn chọn, ghi đáp số vào "dap_so"; câu nào đáp số xấu thì đổi câu khác.
4. Ví dụ mẫu (loai "vd"): mỗi dạng VD có ít nhất một ví dụ đặt ngay trước nhóm bài VD; dạng TH có cách làm mới thì được thêm ví dụ trước nhóm TH đó. Ví dụ ưu tiên mục "Ví dụ có lời giải mẫu" của tài liệu/CD/CTST. Ví dụ khác bài tập (không chỉ đổi số). Tổng phút ví dụ ≤ 45′.
5. Mỗi mã câu gốc (phần trước dấu `/`) chỉ được dùng MỘT lần trong cả phiếu (lớp + BTVN). Câu nhiều ý: lấy cả câu (mọi ý cùng mức, n_the = số ý) hoặc MỘT ý (mã dạng `<mã>/<nhãn ý>`, n_the = 1).
6. Phút: {RATE}. Quỹ: trên lớp 120′ (±10%), BTVN 90′ (±10%). Tỉ lệ phút NB-TH-VD trên lớp gần mốc 40-40-20 (≈ 32 thẻ NB, 8 thẻ TH, 2 thẻ VD), BTVN tương tự (≈ 28 NB, 7 TH, 2 VD). Thiếu NB đúng chuẩn thì để thiếu và ghi lý do vào "ghi_chu", KHÔNG lấy câu NB sai luật để lấp.
7. BTVN cùng dạng với trên lớp, khác câu, cùng thứ tự NB → TH → VD.

## Kho ứng viên (mã | kỹ thuật | mức | nguồn | đề của ý; "[dẫn]" là phần dẫn chung của câu)
{KHO}

## Đầu ra
JSON đúng schema: {"lop": [{"loai": "bai"|"vd", "ma", "muc", "n_the", "ghi_chu", "dap_so"}], "btvn": [...], "ghi_chu": "…"}.
- "ghi_chu" của mỗi dòng: tối đa 15 chữ, nói câu đó là gì (vd "tính căn bậc hai số học, 4 ý", "ví dụ: rút gọn biểu thức chứa √x").
- "dap_so": đáp số bạn tự giải (NB ghi đáp án ngắn; ví dụ ghi đáp số).
- "ghi_chu" chung: chỗ thiếu NB, chỗ lệch tỉ lệ, câu phân vân.
'''


def norm(t):
    return re.sub(r"[^0-9a-zà-ỹ]", "", t.lower())[:160]


def tai():
    rs = {r["id"]: r for f in sorted(BG.glob("*.json")) for r in json.load(open(f, encoding="utf-8"))}
    ys = json.loads(YF.read_text())["y"]
    return rs, ys


def nguon(r):
    i = r["id"]
    if r["uu"] == 1:
        return "đề"
    if i.startswith("sgk-"):
        return "KNTT"
    if i.startswith("cd9"):
        return "CD"
    if i.startswith("ctst9"):
        return "CTST"
    return "TL"


def kho(dangs, rs, ys, bo: set[str], kt_cam: set[str] | None = None, cap_de=28, cap_khac=18, muc_cho=("NB", "TH", "VD")):
    kt_cam = kt_cam or set()
    by_id = collections.defaultdict(list)
    for y in ys:
        by_id[y["id"]].append(y)
    dong, dem = [], collections.Counter()
    for rid, yl in sorted(by_id.items(), key=lambda kv: (nguon(rs[kv[0]]) != "đề", kv[0])):
        if rid in bo or norm(rs[rid]["de"]) in bo:
            continue
        r = rs[rid]
        part = tach_y(r["de"], [y["y"] for y in yl])
        dan = os.path.commonprefix(list(part.values())) if len(part) > 1 else ""
        hop = [y for y in yl if y["dang"] in dangs and y["kt"] not in kt_cam and y["muc"] in muc_cho]
        if not hop:
            continue
        src = nguon(r)
        if src == "KNTT" and all(y["muc"] == "NB" for y in hop):
            continue
        cung = len(yl) > 1 and len(hop) == len(yl) and len({y["muc"] for y in yl}) == 1 and len({y["kt"] for y in yl}) == 1
        cands = []
        if cung or len(yl) == 1:
            y0 = yl[0]
            cands.append((rid, y0["kt"], y0["muc"], len(yl), re.sub(r"\s+", " ", r["de"]).strip()))
        else:
            for y in hop:
                t = part.get(y["y"], r["de"])
                t = t[len(dan):] if dan and len(t) > len(dan) + 5 else t
                d = re.sub(r"\s+", " ", dan).strip()
                cands.append((f"{rid}/{y['y']}", y["kt"], y["muc"], 1,
                              (f"[dẫn] {d[:220]} … " if d else "") + re.sub(r"\s+", " ", t).strip()))
        for ma, kt, muc, n, de in cands:
            if muc == "NB" and src == "KNTT":
                continue
            k = (kt, muc, src)
            if dem[k] >= (cap_de if src == "đề" else cap_khac):
                continue
            dem[k] += 1
            note = r.get("note", "")
            vd = " (Ví dụ có lời giải mẫu)" if ("Ví dụ có lời giải" in note or "Ví dụ" in r.get("nguon", "")) else ""
            dong.append(f"{ma} | {kt} | {muc}{'×' + str(n) if n > 1 else ''} | {src}{vd} | {de[:420]}")
    return dong


def ghi_schema():
    dong = {"type": "object", "required": ["loai", "ma", "muc", "n_the", "ghi_chu", "dap_so"],
            "properties": {"loai": {"type": "string", "enum": ["bai", "vd"]}, "ma": {"type": "string"},
                           "muc": {"type": "string", "enum": ["NB", "TH", "VD"]}, "n_the": {"type": "integer"},
                           "ghi_chu": {"type": "string"}, "dap_so": {"type": "string"}}}
    s = {"type": "object", "required": ["lop", "btvn", "ghi_chu"],
         "properties": {"lop": {"type": "array", "items": dong}, "btvn": {"type": "array", "items": dong},
                        "ghi_chu": {"type": "string"}}}
    (REPO / SCHEMA).write_text(json.dumps(s, ensure_ascii=False, indent=1))


def sinh(sos):
    rs, ys = tai()
    ghi_schema()
    D.mkdir(parents=True, exist_ok=True)
    for so in sos:
        p = PHIEU[so]
        k = kho(set(p["dang"]), rs, ys, set(), kt_cam=p["kt_cam"])
        prompt = (PROMPT.replace("{SO}", str(so)).replace("{TEN}", p["ten"]).replace("{DANG}", ", ".join(p["dang"]))
                  .replace("{DICH}", p["dich"]).replace("{KT_NB}", p["kien_thuc_nb"]).replace("{RIENG}", p["rieng"])
                  .replace("{RATE}", RATE).replace("{KHO}", "\n".join(k)))
        vid = f"kh3-p{so}"
        for x in HD.glob(f"{vid}.json*"):
            x.unlink()
        (HD / f"{vid}.json").write_text(json.dumps({"id": vid, "model": "gemini-4-hydrogen-high", "prompt": prompt, "files": [],
                                                    "schema": SCHEMA, "timeout": "1800s"}, ensure_ascii=False, indent=1))
        print(vid, len(k), "ứng viên,", len(prompt), "kí tự")


def gom():
    out = {}
    for so in (1, 2, 3, 4):
        f = REPO / "storage/gemini/xong" / f"kh3-p{so}.json"
        if f.exists():
            out[so] = json.loads(f.read_text())["ket_qua"]
    (D / "khung-gemini.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("gom", list(out), "→", (D / "khung-gemini.json").relative_to(REPO))


P4 = r'''Bạn là giáo viên Toán 9 soạn KHUNG Phiếu 4 (Bài 10 Căn bậc ba + câu phụ tìm x nguyên để P nguyên + Ôn tập chương III, lớp C) và ĐỀ KIỂM TRA CHƯƠNG III 90 phút. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt. Chỉ CHỌN câu từ "Kho ứng viên", KHÔNG tự soạn, KHÔNG sửa đề. Kho đã loại mọi câu dùng ở phiếu 1–3.

Chương III gồm 10 dạng Thầy dạy: C3-01 căn bậc hai, ĐKXĐ, √(A²)=|A| · C3-02 khai căn tích/thương · C3-03 biến đổi đơn giản (đưa thừa số, trục căn, rút gọn số) · C3-04 tính giá trị biểu thức tại x0 · C3-05 quy đồng rút gọn biểu thức chứa √x · C3-06 giải PT chứa căn & P=k · C3-07 so sánh P / BPT chứa căn · C3-08 (CHỈ III-15 tìm x nguyên để P nguyên; CẤM III-16) · C3-10 căn bậc ba · C3-11 toán thực tế căn. KHÔNG lấy C3-09 (GTLN/GTNN) và KHÔNG lấy III-16.

## Phần A — Phiếu 4: Bài 10 Căn bậc ba + Ôn tập chương III (trên lớp 57′ ±10%, rồi kiểm tra 90′; BTVN 90′ ±10%)
Luật (Thầy chốt 30/11): hết NB → hết TH → VD; mỗi bài một mức; NB một bước, KHÔNG lấy SGK KNTT (`sgk-`); TH/VD ưu tiên ĐỀ THI; mỗi mã gốc một lần.
- Phần trên lớp (~57′): mở đầu bằng NB căn bậc ba (III-19) + NB ôn nhanh (ĐKXĐ, tính giá trị x0) → TH căn bậc ba (III-20) + rút gọn biểu thức chứa căn (III-11) + PT chứa căn/thực tế → 1 ví dụ mẫu III-15 (tìm x nguyên để P nguyên) + 1 bài VD III-15!
- Phút: lớp NB 1,5′/thẻ · TH 6′ · VD 12′ (gợi ý: ≈ 15 thẻ NB, 4 TH, 1 VD); BTVN NB 1,3′ · TH 5,2′ · VD 10,4′ (≈ 28 NB, 7 TH, 2 VD: gồm 1 bài VD III-14 BPT và 1 bài VD III-15 x nguyên).
- Tỉ lệ phút gần 40-40-20.

## Phần B — Đề kiểm tra chương III (90 phút, thang 10)
- Điểm theo mức: NB 4 điểm · TH 4 điểm · VD 2 điểm. Khoảng 10–13 câu (đánh số "Câu 1", "Câu 2a"…). Phút HS làm cộng lại ≈ 80–90.
- 100% câu từ kho (ưu tiên đề thi), KHÔNG trùng mã gốc với Phần A. NB không lấy KNTT.
- Phủ trọng tâm chương III (đặc biệt có bài rút gọn Câu II gồm ý tính giá trị NB, rút gọn TH, câu phụ BPT hoặc x nguyên VD — có thể tách từ các đề khác nhau hoặc dùng 1 đề chuẩn). Hai câu VD (1 điểm mỗi câu): 1 câu BPT chứa căn (III-14) và 1 câu tìm x nguyên để P nguyên (III-15).
- Tự giải mọi câu, đáp số đẹp; ghi "dap_so".

## Kho ứng viên (mã | kỹ thuật | mức | nguồn | đề; "[dẫn]" là phần dẫn chung)
{KHO}

## Đầu ra
JSON đúng schema: "lop", "btvn" (mỗi dòng loai/ma/muc/n_the/ghi_chu ≤ 15 chữ/dap_so), "de_kt" (mỗi câu cau/ma/muc/diem/phut/ghi_chu/dap_so), "ghi_chu" chung.
'''


def sinh4():
    rs, ys = tai()
    kg = json.loads((D / "khung-gemini.json").read_text())
    dung = {d["ma"].split("/")[0] for so in ("1", "2", "3") if so in kg for doan in ("lop", "btvn") for d in kg[so][doan] if d.get("ma")}
    bo = dung | {norm(rs[m]["de"]) for m in dung if m in rs}
    k = kho({"C3-01", "C3-02", "C3-03", "C3-04", "C3-05", "C3-06", "C3-07", "C3-08", "C3-10", "C3-11"},
            rs, ys, bo, kt_cam={"III-16"}, cap_de=10, cap_khac=6)
    k = [x for x in k if " | KNTT | " not in x or " | NB" not in x]
    dong = {"type": "object", "required": ["loai", "ma", "muc", "n_the", "ghi_chu", "dap_so"],
            "properties": {"loai": {"type": "string", "enum": ["bai", "vd"]}, "ma": {"type": "string"},
                           "muc": {"type": "string", "enum": ["NB", "TH", "VD"]}, "n_the": {"type": "integer"},
                           "ghi_chu": {"type": "string"}, "dap_so": {"type": "string"}}}
    cau = {"type": "object", "required": ["cau", "ma", "muc", "diem", "phut", "ghi_chu", "dap_so"],
           "properties": {"cau": {"type": "string"}, "ma": {"type": "string"}, "muc": {"type": "string", "enum": ["NB", "TH", "VD"]},
                          "diem": {"type": "number"}, "phut": {"type": "integer"}, "ghi_chu": {"type": "string"}, "dap_so": {"type": "string"}}}
    sc = {"type": "object", "required": ["lop", "btvn", "de_kt", "ghi_chu"],
          "properties": {"lop": {"type": "array", "items": dong}, "btvn": {"type": "array", "items": dong},
                         "de_kt": {"type": "array", "items": cau}, "ghi_chu": {"type": "string"}}}
    sp = "scripts/gemini/schema/khung-ch3-9c-p4.json"
    (REPO / sp).write_text(json.dumps(sc, ensure_ascii=False, indent=1))
    prompt = P4.replace("{KHO}", "\n".join(k))
    for x in HD.glob("kh3-p4.json*"):
        x.unlink()
    (HD / "kh3-p4.json").write_text(json.dumps({"id": "kh3-p4", "model": "gemini-4-hydrogen-high", "prompt": prompt, "files": [],
                                                "schema": sp, "timeout": "1800s"}, ensure_ascii=False, indent=1))
    print("kh3-p4", len(k), "ứng viên,", len(prompt), "kí tự; loại", len(dung), "mã đã dùng")


if __name__ == "__main__":
    if "--gom" in sys.argv:
        gom()
    else:
        i = sys.argv.index("--phieu")
        if "4" in sys.argv[i + 1:]:
            sinh4()
            sys.exit()
        sinh([int(x) for x in sys.argv[i + 1:] if x.isdigit()])
