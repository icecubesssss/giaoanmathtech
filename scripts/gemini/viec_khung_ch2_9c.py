#!/usr/bin/env python3
"""Sinh việc Gemini: ĐỀ XUẤT KHUNG chương II 9C (mỗi bài một dòng, chọn từ ngân hàng) — 11/12/2026.

Thầy tick 11/12: dạy C2-01..05, C2-08..10; bỏ C2-06, C2-07. Chia phiếu: P1 PT quy về bậc nhất (đích VD C2-03 lập
phương trình) · P2 BĐT (đích VD C2-05 xét hiệu) · P3 BPT (đích C2-10 lập BPT) · P4 ôn tập + kiểm tra chương 90′.

Claude chốt luật + kho ứng viên (lọc theo dạng, mức, nguồn); Gemini chọn câu; `scripts/khung_ch2_9c.py` kiểm
bằng máy (mã có thật, mỗi đề một lần, NB→TH→VD, NB không KNTT, quỹ phút, tỉ lệ) rồi sinh khung .md.

    python3 scripts/gemini/viec_khung_ch2_9c.py --phieu 1 2 3        # sinh việc kh2-p1..p3
    python3 scripts/gemini/tho.py --tien-to kh2-p --song-song 3
    python3 scripts/gemini/viec_khung_ch2_9c.py --gom                # → storage/preview/khung-ch2-9c/khung.json
    python3 scripts/gemini/viec_khung_ch2_9c.py --phieu 4            # P4 + đề KT (sau khi P1–P3 đã gom)
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from phan_dang_ch1_9c import tach_y  # noqa: E402

BG = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/ban-ghi"
YF = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/phan-dang-y.json"
D = REPO / "storage/preview/khung-ch2-9c"
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = "scripts/gemini/schema/khung-ch2-9c.json"

PHIEU = {
    1: {"ten": "Phương trình quy về phương trình bậc nhất một ẩn: phương trình tích, phương trình chứa ẩn ở mẫu, giải bài toán bằng cách lập phương trình",
        "dang": ["C2-01", "C2-02", "C2-03"], "dich": "C2-03 (II-05 lập phương trình — VD)",
        "kien_thuc_nb": "A·B = 0 ⇔ A = 0 hoặc B = 0; đặt nhân tử chung, hằng đẳng thức (phân tích nhân tử); điều kiện xác định của phương trình chứa ẩn ở mẫu; mẫu thức chung, quy đồng khử mẫu; đối chiếu nghiệm với ĐKXĐ; phương trình bậc nhất ax + b = 0; công thức dùng khi lập phương trình (quãng đường = vận tốc × thời gian, năng suất, phần trăm)",
        "rieng": "Bài lập phương trình (VD) phải dẫn tới phương trình BẬC NHẤT hoặc chứa ẩn ở mẫu rút về bậc nhất. LOẠI bài dẫn tới phương trình bậc hai (thuộc chương VI), ví dụ năng suất có tích x(x + 10), 'bầy khỉ'. Bài 'lập phương trình hoặc hệ phương trình' có HAI đại lượng chưa biết là chương I — loại."},
    2: {"ten": "Bất đẳng thức và tính chất; chứng minh bất đẳng thức",
        "dang": ["C2-04", "C2-05"], "dich": "C2-05 (II-10 chứng minh bằng xét hiệu / bình phương không âm — VD)",
        "kien_thuc_nb": "đọc và viết a > b, a ≥ b, 'không nhỏ hơn / không vượt quá / ít nhất / tối đa'; tính chất bắc cầu; cộng cùng một số vào hai vế; nhân hai vế với số dương giữ chiều, số âm đổi chiều; a² ≥ 0, (a − b)² ≥ 0; so sánh hai số bằng xét hiệu",
        "rieng": "Không lấy bất đẳng thức Cô-si / bất đẳng thức có điều kiện nhiều biến (VDC, Thầy bỏ). VD đích là chứng minh bằng xét hiệu, đưa về tổng bình phương."},
    3: {"ten": "Bất phương trình bậc nhất một ẩn: khái niệm, giải, quy về bậc nhất, giải bài toán bằng cách lập bất phương trình",
        "dang": ["C2-08", "C2-09", "C2-10"], "dich": "C2-10 (II-20 lập bất phương trình từ bài toán thực tế); VD lấy bài lập BPT có hai lớp quan hệ hoặc II-19 / II-18 mức VD",
        "kien_thuc_nb": "nhận biết bất phương trình bậc nhất một ẩn (a ≠ 0); kiểm tra một số có là nghiệm; biểu diễn tập nghiệm trên trục số; quy tắc chuyển vế; quy tắc nhân/chia hai vế với số âm thì đổi chiều; dịch 'ít nhất ⇒ ≥', 'không quá ⇒ ≤'",
        "rieng": "Không lấy bất phương trình bậc hai, bất phương trình chứa căn."},
}
RATE = "lớp: NB 1,5′/thẻ · TH 6′/thẻ · VD 12′/thẻ; BTVN: NB 1,3′ · TH 5,2′ · VD 10,4′; ví dụ mẫu: NB 1′ · TH 4′ · VD 8′ (ví dụ KHÔNG tính vào quỹ bài)"

PROMPT = r'''Bạn là giáo viên Toán 9 soạn KHUNG một phiếu học tập lớp C (học lực trung bình–khá) chương II Đại số 9 (KNTT). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt. Việc của bạn: CHỌN câu từ "Kho ứng viên" và xếp thành khung mỗi bài một dòng. KHÔNG tự soạn câu, KHÔNG sửa đề.

## Phiếu {SO}: {TEN}
Dạng dạy: {DANG}. Đích VD: {DICH}.
Kiến thức NB cần ôn cho phiếu này: {KT_NB}.
Lưu ý riêng: {RIENG}

## Luật dựng phiếu (Thầy chốt 30/11, bắt buộc)
1. Thứ tự: hết NB → hết TH → VD, cả ở phần trên lớp và BTVN. MỖI BÀI MỘT MỨC (mọi ý của bài cùng mức).
2. NB = câu ôn MỘT kiến thức, MỘT bước, đứng riêng, hỏi kiến thức chung (không phải một bước cắt ra từ bài lập phương trình/BPT của đề). Mỗi câu NB phải phục vụ một bài TH/VD trong phiếu, không lặp ý (hai câu cùng hỏi một kiến thức y hệt thì giữ một, trừ khi một câu là trắc nghiệm, một câu tự luận và kiến thức trọng tâm). NB KHÔNG lấy SGK KNTT (mã bắt đầu `sgk-`): dùng Cánh Diều (`cd9-`), Chân trời sáng tạo (`ctst9-`), tài liệu (`tl-`), đề thi.
3. TH và VD: ưu tiên ĐỀ THI (nguồn "đề") trước sách; chỉ có đề, HS tự làm. Nghiệm/đáp số phải đẹp (số nguyên hoặc phân số đơn giản) — TỰ GIẢI từng câu TH/VD bạn chọn, ghi đáp số vào "dap_so"; câu nào đáp số xấu thì đổi câu khác.
4. Ví dụ mẫu (loai "vd"): mỗi dạng VD có ít nhất một ví dụ đặt ngay trước nhóm bài VD; dạng TH có cách làm mới thì được thêm ví dụ trước nhóm TH đó. Ví dụ ưu tiên mục "Ví dụ có lời giải mẫu" của tài liệu/CD/CTST. Ví dụ khác bài tập (không chỉ đổi số). Tổng phút ví dụ ≤ 45′.
5. Mỗi mã câu dùng MỘT lần trong cả phiếu (lớp + BTVN). Câu nhiều ý: lấy cả câu (mọi ý cùng mức, n_the = số ý) hoặc MỘT ý (mã dạng `<mã>/<nhãn ý>`, n_the = 1). Không lấy hai ý của cùng một câu ở hai chỗ khác nhau.
6. Phút: {RATE}. Quỹ: trên lớp 120′ (±10%), BTVN 90′ (±10%). Tỉ lệ phút NB-TH-VD trên lớp gần mốc 40-40-20 (≈ 32 thẻ NB, 8 thẻ TH, 2 thẻ VD), BTVN tương tự (≈ 28 NB, 7 TH, 2 VD). Thiếu NB đúng chuẩn thì để thiếu và ghi lý do vào "ghi_chu", KHÔNG lấy câu NB sai luật để lấp.
7. BTVN cùng dạng với trên lớp, khác câu, cùng thứ tự NB → TH → VD.

## Kho ứng viên (mã | kỹ thuật | mức | nguồn | đề của ý; "[dẫn]" là phần dẫn chung của câu)
{KHO}

## Đầu ra
JSON đúng schema: {"lop": [{"loai": "bai"|"vd", "ma", "muc", "n_the", "ghi_chu", "dap_so"}], "btvn": [...], "ghi_chu": "…"}.
- "ghi_chu" của mỗi dòng: tối đa 15 chữ, nói câu đó là gì (vd "PT tích dạng sẵn, 3 ý", "ví dụ: lập PT chuyển động").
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
    if i.startswith(("sgk-", "tl-bdtsgk", "tl-bptsgk")):   # tl-*sgk = bản chép bài tập SGK KNTT
        return "KNTT"
    if i.startswith("cd9"):
        return "CD"
    if i.startswith("ctst9"):
        return "CTST"
    return "TL"


def kho(dangs, rs, ys, bo: set[str], cap_de=28, cap_khac=18, muc_cho=("NB", "TH", "VD")):
    by_id = collections.defaultdict(list)
    for y in ys:
        by_id[y["id"]].append(y)
    dong, dem = [], collections.Counter()
    # câu thuộc dạng: ý nào thuộc dạng thì thành ứng viên ý; nếu mọi ý cùng mức và cùng dạng ⇒ thêm ứng viên cả câu
    for rid, yl in sorted(by_id.items(), key=lambda kv: (nguon(rs[kv[0]]) != "đề", kv[0])):
        if rid in bo or norm(rs[rid]["de"]) in bo:
            continue
        r = rs[rid]
        part = tach_y(r["de"], [y["y"] for y in yl])
        import os
        dan = os.path.commonprefix(list(part.values())) if len(part) > 1 else ""
        hop = [y for y in yl if y["dang"] in dangs and y["muc"] in muc_cho]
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
            vd = " (Ví dụ có lời giải mẫu)" if "Ví dụ có lời giải" in note else ""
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
        k = kho(set(p["dang"]), rs, ys, set())
        prompt = (PROMPT.replace("{SO}", str(so)).replace("{TEN}", p["ten"]).replace("{DANG}", ", ".join(p["dang"]))
                  .replace("{DICH}", p["dich"]).replace("{KT_NB}", p["kien_thuc_nb"]).replace("{RIENG}", p["rieng"])
                  .replace("{RATE}", RATE).replace("{KHO}", "\n".join(k)))
        vid = f"kh2-p{so}"
        for x in HD.glob(f"{vid}.json*"):
            x.unlink()
        (HD / f"{vid}.json").write_text(json.dumps({"id": vid, "model": "gemini-4-hydrogen-high", "prompt": prompt, "files": [],
                                                    "schema": SCHEMA, "timeout": "1800s"}, ensure_ascii=False, indent=1))
        print(vid, len(k), "ứng viên,", len(prompt), "kí tự")


def gom():
    out = {}
    for so in (1, 2, 3, 4):
        f = REPO / "storage/gemini/xong" / f"kh2-p{so}.json"
        if f.exists():
            out[so] = json.loads(f.read_text())["ket_qua"]
    (D / "khung-gemini.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("gom", list(out), "→", (D / "khung-gemini.json").relative_to(REPO))


P4 = r'''Bạn là giáo viên Toán 9 soạn KHUNG phiếu ÔN TẬP chương II (lớp C, học lực trung bình–khá) và ĐỀ KIỂM TRA CHƯƠNG 90 phút. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt. Chỉ CHỌN câu từ "Kho ứng viên", KHÔNG tự soạn, KHÔNG sửa đề. Kho đã loại mọi câu dùng ở phiếu 1–3.

Chương II gồm 8 dạng Thầy dạy: C2-01 PT tích · C2-02 PT chứa ẩn ở mẫu · C2-03 giải bài toán bằng cách lập PT (bậc nhất) · C2-04 BĐT khái niệm, tính chất · C2-05 chứng minh BĐT (xét hiệu, bình phương không âm) · C2-08 BPT bậc nhất một ẩn: khái niệm, nghiệm · C2-09 giải BPT, BPT quy về bậc nhất · C2-10 giải bài toán bằng cách lập BPT. KHÔNG lấy GTLN/GTNN, Cô-si, cực trị thực tế (Thầy bỏ), không lấy bài lập PT dẫn tới PT bậc hai, không lấy câu "lập PT hoặc hệ" có hai ẩn.

## Phần A — Phiếu 4 ôn tập (trên lớp 57′ ±10%, rồi HS làm kiểm tra 90′ ở buổi khác; BTVN 90′ ±10%)
Luật (Thầy chốt 30/11): hết NB → hết TH → VD; mỗi bài một mức; NB một bước, hỏi kiến thức chung, không cắt từ bài sau, KHÔNG lấy SGK KNTT (mã `sgk-`, `tl-bdtsgk`, `tl-bptsgk`); TH/VD ưu tiên ĐỀ THI; mỗi mã một lần (câu nhiều ý: lấy cả câu hoặc một ý `<mã>/<nhãn>`). Phiếu ôn phủ đủ 8 dạng. Ví dụ mẫu không cần (có thể 0). Tỉ lệ phút gần 40-40-20.
Phút: lớp NB 1,5′/thẻ · TH 6′ · VD 12′ (gợi ý: ≈ 15 thẻ NB, 4 TH, 1 VD); BTVN NB 1,3′ · TH 5,2′ · VD 10,4′ (≈ 28 NB, 7 TH, 2 VD).

## Phần B — Đề kiểm tra chương II (90 phút, thang 10)
- Điểm theo mức: NB 4 điểm · TH 4 điểm · VD 2 điểm. Khoảng 10–13 câu (đánh số "Câu 1", "Câu 2a"…). Phút HS làm cộng lại ≈ 80–90.
- 100% câu từ kho (ưu tiên đề thi), KHÔNG trùng mã với Phần A. NB không lấy KNTT.
- Phủ 8 dạng. Hai câu VD (1 điểm mỗi câu): một bài lập phương trình (C2-03) và một bài chứng minh BĐT bằng xét hiệu (C2-05) hoặc lập BPT (C2-10).
- Tự giải mọi câu, đáp số đẹp; ghi "dap_so".

## Kho ứng viên (mã | kỹ thuật | mức | nguồn | đề; "[dẫn]" là phần dẫn chung)
Kỹ thuật: II-01 PT tích sẵn · II-02 đưa về tích · II-03 ĐKXĐ · II-04 giải PT ẩn ở mẫu · II-05 lập PT · II-06 viết BĐT · II-07 một tính chất · II-08 so sánh · II-09 CM tính chất · II-10 xét hiệu · II-15 nhận biết BPT · II-16 kiểm nghiệm, trục số · II-17 BPT cơ bản · II-18 quy về bậc nhất · II-19 BPT vận dụng · II-20 lập BPT.
{KHO}

## Đầu ra
JSON đúng schema: "lop", "btvn" (mỗi dòng loai/ma/muc/n_the/ghi_chu ≤ 15 chữ/dap_so), "de_kt" (mỗi câu cau/ma/muc/diem/phut/ghi_chu/dap_so), "ghi_chu" chung (chỗ thiếu, lệch, phân vân).
'''


def sinh4():
    rs, ys = tai()
    kg = json.loads((D / "khung-gemini.json").read_text())
    import importlib.util
    spec = importlib.util.spec_from_file_location("k2", REPO / "scripts/khung_ch2_9c_luat_30_11.py")
    k2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(k2)
    dung = {d[1].split("/")[0] for p in k2.PHIEU for doan in ("lop", "btvn") for d in p[doan] if d[1]}
    bo = dung | {norm(rs[m]["de"]) for m in dung if m in rs}
    k = kho({"C2-01", "C2-02", "C2-03", "C2-04", "C2-05", "C2-08", "C2-09", "C2-10"}, rs, ys, bo, cap_de=9, cap_khac=5)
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
    sp = "scripts/gemini/schema/khung-ch2-9c-p4.json"
    (REPO / sp).write_text(json.dumps(sc, ensure_ascii=False, indent=1))
    prompt = P4.replace("{KHO}", "\n".join(k))
    for x in HD.glob("kh2-p4.json*"):
        x.unlink()
    (HD / "kh2-p4.json").write_text(json.dumps({"id": "kh2-p4", "model": "gemini-4-hydrogen-high", "prompt": prompt, "files": [],
                                                "schema": sp, "timeout": "1800s"}, ensure_ascii=False, indent=1))
    print("kh2-p4", len(k), "ứng viên,", len(prompt), "kí tự; loại", len(dung), "mã đã dùng")


if __name__ == "__main__":
    if "--gom" in sys.argv:
        gom()
    else:
        i = sys.argv.index("--phieu")
        if "4" in sys.argv[i + 1:]:
            sinh4()
            sys.exit()
        sinh([int(x) for x in sys.argv[i + 1:] if x.isdigit()])
