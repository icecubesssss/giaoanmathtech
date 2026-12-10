#!/usr/bin/env python3
"""Phân dạng chương I Đại số 9 (hệ hai phương trình bậc nhất hai ẩn) theo PHƯƠNG PHÁP — 09/12/2026.

Danh mục dạng theo tài liệu Thầy gửi (`inputs/refs/tailieuthamkhao/chude1-2-3-hept-bdt-bpt-canthuc.pdf`,
Chủ đề 1 Dạng 4–7) + tài liệu lớp B (Dạng 1–3 giải hệ, lập hệ theo bối cảnh). Hai cấp: DẠNG (C1-xx) ⊃ KỸ THUẬT (I-xx).
Tiêu chí tách dạng (Thầy 16/11): chỉ tách khi biết làm dạng này vẫn không tự làm được dạng kia.

Gán từng Ý của bản ghi quét lại 09/12 (`inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/ban-ghi/*.json`)
bằng luật chữ + soát tay (OVR). In % ĐỀ (mỗi file đề = 1 đề) theo dạng và kỳ thi.

Chạy:  python3 scripts/phan_dang_ch1_9c.py [--ghi]   (--ghi: ghi chuong-01/phan-dang-y.json)
"""
import collections
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/ban-ghi"
OUT = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/phan-dang-y.json"

DANG = {
    "C1-01": ("Khái niệm phương trình, hệ bậc nhất hai ẩn; kiểm tra nghiệm", "NB"),
    "C1-02": ("Giải hệ cơ bản (thế, cộng đại số, MTCT)", "TH"),
    "C1-03": ("Giải hệ quy về bậc nhất (phá ngoặc, bỏ mẫu hằng)", "TH"),
    "C1-04": ("Giải hệ bằng đặt ẩn phụ", "VD"),
    "C1-05": ("Tìm tham số bằng hệ (đồ thị qua điểm, đồng quy, nghiệm cho trước)", "TH"),
    "C1-06": ("Giải bài toán bằng cách lập hệ — quan hệ bậc nhất trực tiếp", "VD"),
    "C1-07": ("Giải bài toán bằng cách lập hệ — làm chung, làm riêng (ẩn 1/x)", "VD"),
    "C1-08": ("Ngoài 9C: hệ chứa m có điều kiện / tối ưu / nghiệm nguyên / hệ bậc cao", "VDC"),
}
KT = {  # kỹ thuật: mã → (dạng, tên)
    "I-01": ("C1-01", "Nhận biết phương trình / hệ bậc nhất hai ẩn, hệ số a, b, c"),
    "I-02": ("C1-01", "Kiểm tra cặp số là nghiệm; số nghiệm; minh hoạ hình học"),
    "I-03": ("C1-02", "Phương pháp thế"),
    "I-04": ("C1-02", "Phương pháp cộng đại số / không nêu phương pháp / MTCT"),
    "I-05": ("C1-03", "Phá ngoặc khử xy: (x+a)(y+b) = xy + c"),
    "I-06": ("C1-03", "Bỏ mẫu hằng / chuyển vế rồi giải"),
    "I-07": ("C1-04", "Ẩn phụ ở mẫu: u = 1/(x+a), v = 1/(y+b)"),
    "I-08": ("C1-04", "Ẩn phụ chứa căn hoặc giá trị tuyệt đối"),
    "I-09": ("C1-05", "Tìm a, b: đồ thị qua hai điểm / hệ nhận nghiệm cho trước / đa thức bằng 0"),
    "I-10": ("C1-05", "Giao điểm, ba đường thẳng đồng quy"),
    "I-11": ("C1-06", "Tìm số, chữ số"),
    "I-12": ("C1-06", "Số lượng × đơn giá (mua bán, vé, xe–tải trọng, điểm số)"),
    "I-13": ("C1-06", "Phần trăm: giá niêm yết giảm %, lãi suất, VAT, vượt mức %"),
    "I-14": ("C1-06", "Hình học: chu vi, diện tích thay đổi (phá ngoặc)"),
    "I-15": ("C1-06", "Chuyển động (gặp nhau, dự định đổi vận tốc, xuôi ngược dòng)"),
    "I-16": ("C1-06", "Liên môn: hợp kim, nồng độ, dinh dưỡng, cân bằng phương trình hoá học"),
    "I-17": ("C1-07", "Làm chung, làm riêng / vòi nước (đặt ẩn là thời gian, ẩn phụ 1/x)"),
    "I-18": ("C1-08", "Hệ chứa tham số m: nghiệm duy nhất, điều kiện, cực trị"),
    "I-19": ("C1-08", "Tối ưu chi phí / nghiệm nguyên / bất phương trình hai ẩn"),
    "I-20": ("C1-08", "Hệ bậc cao, không bậc nhất (loại khỏi chương)"),
}

# Soát tay: (id, nhãn ý) → mã kỹ thuật
OVR: dict[tuple[str, str], str] = {}


def ky(f: str) -> str:
    for k, t in (("giua-ki-1", "GK1"), ("cuoi-ki-1", "CK1"), ("giua-ki-2", "GK2"),
                 ("de-cuoi-ki-2", "CK2"), ("thi-thu", "Thi thử"), ("de-thi-vao-10", "Sở")):
        if k in f:
            return t
    return "SGK/TL"


def tach_y(de: str, nhan: list[str]) -> dict[str, str]:
    """Cắt đề theo nhãn ý 'a)', '1.'…; phần chung (dẫn) gắn vào mọi ý."""
    if len(nhan) <= 1:
        return {nhan[0] if nhan else "": de}
    pos = []
    for n in nhan:
        m = re.search(rf"(^|[\s/]){re.escape(n)}[\).]", de, re.M)
        pos.append((m.start() if m else -1, n))
    ok = [p for p in pos if p[0] >= 0]
    if len(ok) < len(nhan):
        return {n: de for n in nhan}
    ok.sort()
    dan = de[:ok[0][0]]
    out = {}
    for i, (s, n) in enumerate(ok):
        e = ok[i + 1][0] if i + 1 < len(ok) else len(de)
        out[n] = dan + " " + de[s:e]
    return out


def gan(t: str, dang: str, muc: str) -> str:
    s = (t + " ## " + dang).lower()
    if re.search(r"bậc cao|đối xứng phi tuyến|x³|x\^3|4x³|hệ đối xứng", s):
        return "I-20"
    if re.search(r"tối ưu|nghiệm nguyên|ít nhất.*chi phí|chi phí.*(ít|thấp) nhất|lợi nhuận.*(lớn|cao) nhất|bất phương trình hai ẩn", s):
        return "I-19"
    if re.search(r"(tìm|xác định) (các )?(giá trị )?(của )?a(,| và) b|đi qua (hai )?điểm|đa thức bằng", s):
        return "I-09"
    if re.search(r"tham số|tìm m |tìm m\b|giá trị của m|m để hệ|hệ.*có nghiệm duy nhất|cực trị biểu thức nghiệm", s) and "đồ thị" not in s:
        return "I-18"
    if re.search(r"làm chung|làm riêng|vòi nước|chảy vào bể|cùng làm|một mình|chảy riêng|chảy đầy|1/x, 1/y|ẩn phụ 1/x", s):
        return "I-17"
    lap = re.search(r"lập (hệ|phương trình)|bài toán|giải bài|toán (mua|phần trăm|năng suất|hình|chuyển|tìm|thực tế|lãi|thuế|vượt)|tính (số|giá|vận tốc|chiều|thể tích|khối lượng)|hỏi\b|bao nhiêu", s)
    if lap and not re.search(r"^(giải các hệ|giải hệ)", t.strip().lower()):
        if re.search(r"hoá học|hóa học|hợp kim|khối lượng riêng|nồng độ|dinh dưỡng|protein|vàng (14k|24k|nguyên chất)|thép chứa|g/cm", s):
            return "I-16"
        if re.search(r"vận tốc|km/h|xuôi dòng|ngược dòng|quãng đường|chuyển động|gặp nhau|đi từ", s):
            return "I-15"
        if re.search(r"chu vi|diện tích|chiều dài|chiều rộng|hình chữ nhật|cạnh đáy|mảnh (đất|vườn)", s):
            return "I-14"
        if re.search(r"%|phần trăm|lãi suất|vat|giảm giá|khuyến m|niêm yết|vượt mức|vượt kế hoạch", s):
            return "I-13"
        if re.search(r"chữ số|tìm hai số|số tự nhiên|thương|số dư|hai số", s):
            return "I-11"
        return "I-12"
    if re.search(r"đi qua (hai )?điểm|đồ thị hàm số|xác định a(,| và) b|tìm a(,| và) b|đa thức|nhận cặp số|có nghiệm (là )?\(", s):
        return "I-09"
    if re.search(r"đồng quy|giao điểm", s):
        return "I-10"
    if re.search(r"(√|sqrt)\s*\(?[^)]*[xy]|\|[^|]*[xy][^|]*\|", t.lower()):
        return "I-08"
    if re.search(r"\d\s*/\s*\(?\s*[x-y]|/\s*\(?x|/\s*\(?y|/\(x|/\(y|/x\b|/y\b|/\|", s) and not re.search(r"x/\d|y/\d", s.replace(" ", "")):
        if re.search(r"√|sqrt|căn|\|", s):
            return "I-08"
        return "I-07"
    if re.search(r"\)\s*\(|xy|phá ngoặc|\d\s*\(\s*[xy]", s):
        return "I-05"
    if re.search(r"[xy]\s*/\s*\d|\(\s*[xy][^)]*\)\s*/\s*\d|bỏ mẫu|quy đồng", s):
        return "I-06"
    if re.search(r"phương pháp thế|biểu diễn [xy] theo", s):
        return "I-03"
    if re.search(r"giải (các )?hệ|giải hệ|cộng đại số|máy tính|nghiệm của hệ.*là", s):
        return "I-04"
    if re.search(r"có phải là nghiệm|là nghiệm của|cặp số|nghiệm của phương trình|vẽ|biểu diễn|số nghiệm|vô nghiệm|vô số nghiệm|minh họa|minh hoạ", s):
        return "I-02"
    if re.search(r"phương trình bậc nhất hai ẩn|hệ hai phương trình bậc nhất|hệ số|không phải là", s):
        return "I-01"
    if re.search(r"giải|nghiệm", s):
        return "I-04"
    return "I-01"


def main(ghi: bool) -> None:
    rs = [x for f in sorted(BG.glob("*.json")) for x in json.load(open(f))]
    ys = []
    for r in rs:
        nhan = [n for n, _ in r["y"]]
        part = tach_y(r["de"], nhan)
        for n, m in r["y"]:
            txt = part.get(n, r["de"]).replace(" / ", "\n")
            k = OVR.get((r["id"], n)) or gan(txt, r.get("dang", "") if len(nhan) == 1 else "", m)
            ys.append({"id": r["id"], "y": n, "muc": m, "kt": k, "dang": KT[k][0], "ky": ky(r["file"]),
                       "file": r["file"], "uu": r["uu"], "bien": r.get("note", "").startswith("BIÊN")})
    # thống kê
    de_files = collections.defaultdict(set)
    for y in ys:
        if y["uu"] == 1:
            de_files[y["ky"]].add(y["file"])
    tong_de = {k: len(v) for k, v in de_files.items()}
    print(f"{len(rs)} bản ghi · {len(ys)} ý · đề có câu chương I: {tong_de}\n")
    print(f"{'Dạng':6s} {'tên':62s} {'ý':>4s} {'NB/TH/VD/VDC':>13s} | % đề có dạng (ý mức VD+): " + " ".join(tong_de))
    for d, (ten, _) in DANG.items():
        yd = [y for y in ys if y["dang"] == d]
        c = collections.Counter(y["muc"] for y in yd)
        pct = []
        for k in tong_de:
            f_all = {y["file"] for y in yd if y["ky"] == k and y["uu"] == 1}
            f_vd = {y["file"] for y in yd if y["ky"] == k and y["uu"] == 1 and y["muc"] in ("VD", "VDC")}
            pct.append(f"{100*len(f_all)//max(1,tong_de[k]):3d}({100*len(f_vd)//max(1,tong_de[k])})")
        print(f"{d:6s} {ten[:62]:62s} {len(yd):4d} {c['NB']:3d}/{c['TH']:3d}/{c['VD']:3d}/{c['VDC']:2d} | " + " ".join(pct))
    print("\nKỹ thuật:")
    for k, (d, ten) in KT.items():
        yk = [y for y in ys if y["kt"] == k]
        fe = {y["file"] for y in yk if y["uu"] == 1}
        c = collections.Counter(y["muc"] for y in yk)
        print(f"  {k:5s} {d} {ten[:70]:70s} ý {len(yk):3d} ({c['NB']}/{c['TH']}/{c['VD']}/{c['VDC']}) · {len(fe)} đề")
    if ghi:
        OUT.write_text(json.dumps({"dang": DANG, "kt": KT, "y": ys}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nĐã ghi {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--ghi" in sys.argv)
