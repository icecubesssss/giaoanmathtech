#!/usr/bin/env python3
"""Phân dạng chương III Đại số 9 (Căn bậc hai và căn bậc ba) theo PHƯƠNG PHÁP — 14/12/2026.

Danh mục 2 cấp bám SGK KNTT Bài 7–10, tài liệu Thầy gửi (`inputs/refs/tailieuthamkhao/chude1-2-3-hept-bdt-bpt-canthuc.pdf`,
Chủ đề 3 Dạng 1–7) và cấu trúc Câu II đề thi vào 10 Hà Nội. DẠNG (C3-xx) ⊃ KỸ THUẬT (III-xx);
chỉ tách dạng khi biết làm dạng này vẫn không tự làm được dạng kia (Thầy 16/11).

Gán từng Ý giao Gemini (luật 10/12 việc chân tay giao Gemini), schema ép mã ∈ danh mục.

    python3 scripts/phan_dang_ch3_9c.py --viec            # sinh việc pd-ch3-9c-NN vào hàng đợi
    python3 scripts/gemini/tho.py --tien-to pd-ch3-9c- --song-song 6
    python3 scripts/phan_dang_ch3_9c.py [--ghi]           # gom + kiểm + in % đề; --ghi: chuong-03/phan-dang-y.json
"""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from phan_dang_ch1_9c import tach_y  # noqa: E402,F401

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03/ban-ghi"
OUT = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03/phan-dang-y.json"
GEM = ROOT / "storage/gemini"
SCHEMA = ROOT / "scripts/gemini/schema/phan-dang-y-ch3.json"
TIEN_TO = "pd-ch3-9c-"
CO_LO = 40

DANG = {
    "C3-01": ("Căn bậc hai số học, ĐKXĐ và hằng đẳng thức √(A²) = |A|", "NB"),
    "C3-02": ("Khai căn bậc hai với phép nhân và phép chia", "NB"),
    "C3-03": ("Biến đổi đơn giản biểu thức chứa căn (đưa thừa số, trục căn)", "TH"),
    "C3-04": ("Tính giá trị biểu thức chứa căn tại x = x0 (Câu II.1)", "NB"),
    "C3-05": ("Rút gọn biểu thức chứa căn bậc hai (quy đồng, Câu II.2)", "TH"),
    "C3-06": ("Giải phương trình chứa căn và tìm x để P = k", "TH"),
    "C3-07": ("So sánh P với số / giải bất phương trình chứa căn", "VD"),
    "C3-08": ("Tìm x để biểu thức P nhận giá trị nguyên", "VD"),
    "C3-09": ("Tìm GTLN, GTNN của biểu thức chứa căn", "VD"),
    "C3-10": ("Căn bậc ba và căn thức bậc ba", "NB"),
    "C3-11": ("Bài toán thực tế dùng công thức căn bậc hai / căn bậc ba", "TH"),
}

# kỹ thuật: mã → (dạng, tên, mức gốc, cách làm, dấu hiệu)
KT = {
    "III-01": ("C3-01", "Căn bậc hai và căn bậc hai số học của số thực không âm", "NB",
               "Tính √a, tìm hai căn bậc hai ±√a, kiểm tra đúng/sai, so sánh √a với √b đơn giản",
               "'căn bậc hai số học của', 'căn bậc hai của', √81, √(9/25), so sánh 6 và √37"),
    "III-02": ("C3-01", "Tìm điều kiện xác định của căn thức bậc hai", "NB",
               "Đặt biểu thức trong căn ≥ 0 (mẫu ≠ 0, mẫu có căn thì > 0), giải BPT bậc nhất",
               "'điều kiện xác định', 'có nghĩa khi nào', √(2x − 4), 1/√(3 − x)"),
    "III-03": ("C3-01", "Vận dụng hằng đẳng thức √(A²) = |A| (số và chứa biến)", "TH",
               "Đưa về √(A²) = |A|, xét dấu A để bỏ trị tuyệt đối (kể cả tách √(a ± 2√b) = |√m ± √n|)",
               "√((√3 − 2)²), √(8 + 2√7), √((x − 1)²) với x < 1"),
    "III-04": ("C3-02", "Khai căn bậc hai một tích, một thương cơ bản", "NB",
               "Áp dụng √(a·b) = √a·√b, √(a/b) = √a/√b để tính nhanh biểu thức số",
               "√(9·16), √12·√3, √50/√2, √(49/64)"),
    "III-05": ("C3-02", "Rút gọn biểu thức chứa biến bằng quy tắc nhân, chia căn", "TH",
               "Kết hợp √(A·B), √(A/B) và √(A²) = |A| với điều kiện biến để rút gọn",
               "√(2a)·√(8a) với a ≥ 0, √(27x²)/√(3x²)"),
    "III-06": ("C3-03", "Đưa thừa số ra ngoài / vào trong dấu căn; so sánh có biến đổi", "NB",
               "Viết a = k²·b để đưa ra ngoài √(k²b) = |k|√b hoặc đưa vào trong để so sánh",
               "'đưa thừa số ra ngoài/vào trong dấu căn', 3√5 và 2√11, rút gọn √12 + √27"),
    "III-07": ("C3-03", "Khử mẫu của biểu thức lấy căn; trục căn thức ở mẫu", "TH",
               "Nhân cả tử và mẫu với √b (hoặc lượng liên hợp √a ∓ √b) để làm mất căn ở mẫu",
               "'trục căn thức ở mẫu', 'khử mẫu', 2/(√5 + √3), √(3/5)"),
    "III-08": ("C3-03", "Tính giá trị / rút gọn / chứng minh đẳng thức biểu thức số chứa căn", "TH",
               "Phối hợp đưa thừa số, trục căn thức, hằng đẳng thức √(A²) = |A| thu gọn biểu thức số",
               "√80 − √45 + √(40/2), 2/(√5+√3) − √((√3−2)²), chứng minh đẳng thức số chứa căn"),
    "III-09": ("C3-04", "Tính giá trị biểu thức chứa căn tại x = x0 (thay trực tiếp)", "NB",
               "Kiểm tra x0 thoả ĐKXĐ, thay thẳng √x0 tính ra số gọn",
               "Câu II.1: 'Tính giá trị của A khi x = 9 / x = 16 / x = 4/9'"),
    "III-10": ("C3-04", "Tính giá trị biểu thức tại x0 cần biến đổi trước (x0 chứa căn hoặc qua PT)", "TH",
               "Rút gọn x0 (tách bình phương √(a ± 2√b), trục căn hoặc giải PT tìm x0) rồi mới thay tính",
               "Tính A khi x = 3 − 2√2, x = 4/(√5−1), hoặc khi |x − 2| = 7"),
    "III-11": ("C3-05", "Quy đồng và rút gọn biểu thức chứa căn thức bậc hai (Câu II.2)", "TH",
               "Phân tích mẫu (x − a = (√x − √a)(√x + √a)), quy đồng, cộng trừ tử, rút gọn (hoặc CM B = …)",
               "Câu II.2: 'Rút gọn B', 'Chứng minh B = …', biểu thức 2–3 phân thức chứa √x"),
    "III-12": ("C3-06", "Giải phương trình chứa căn bậc hai (độc lập)", "TH",
               "Đặt ĐKXĐ, biến đổi về √A = m / |A| = m / gom cùng căn k√(x−a) = c / đặt ẩn phụ, bình phương hai vế, đối chiếu ĐK",
               "'Giải phương trình' / 'Tìm x biết': √(2x − 1) = 3, √(x−2) + √(9x−18) = 12, √(x²−4x+4) = 5"),
    "III-13": ("C3-06", "Câu phụ: tìm x để biểu thức sau rút gọn thoả đẳng thức (P = k, P = A, |P| = k)", "TH",
               "Lập PT từ P = k (hoặc A·B = k, |P| = k), quy đồng/đặt t = √x giải rồi đối chiếu ĐKXĐ",
               "Câu II.3: 'Tìm x để P = 1/2', 'Tìm x để A = B', 'Tìm x để |P| = P'"),
    "III-14": ("C3-07", "Câu phụ: so sánh P với số / giải bất phương trình chứa căn (P < k, P > P², x nguyên max/min)", "VD",
               "Xét hiệu P − k, quy đồng, đánh giá dấu mẫu (> 0) hoặc xét dấu tử–mẫu, kết hợp ĐKXĐ (chọn x nguyên nếu hỏi)",
               "Câu II.3: 'Tìm x để P < 1/2', 'So sánh P với 1', 'Tìm x nguyên lớn nhất để P > 0', 'P > P²'"),
    "III-15": ("C3-08", "Câu phụ: tìm x nguyên để biểu thức P nhận giá trị nguyên", "VD",
               "Chia tử cho mẫu đưa về a + b/M(√x), lập luận M(√x) ∈ Ư(b), giải tìm x nguyên, đối chiếu ĐKXĐ",
               "Câu II.3: 'Tìm các giá trị nguyên của x để P nhận giá trị nguyên'"),
    "III-16": ("C3-08", "Câu phụ: tìm x ∈ R (không yêu cầu x nguyên) để P nhận giá trị nguyên", "VDC",
               "Đánh giá chặn hai đầu m < P < M, liệt kê các giá trị nguyên của P rồi giải PT tìm x",
               "Câu II.3: 'Tìm x (không ghi x nguyên) để P nhận giá trị nguyên'"),
    "III-17": ("C3-09", "Tìm GTLN / GTNN của biểu thức chứa căn (đánh giá trực tiếp / hoàn phương)", "VD",
               "Đưa về a + b/M(√x) đánh giá M ≥ c > 0, hoặc hoàn phương theo √x, chỉ rõ dấu bằng thoả ĐK",
               "Tìm GTLN/GTNN của P = 3/(√x + 2), P = x − 2√x + 5, không cần Cô-si"),
    "III-18": ("C3-09", "Tìm GTLN / GTNN của biểu thức chứa căn bằng bất đẳng thức Cô-si (AM-GM)", "VDC",
               "Tách biểu thức về dạng a·t + b/t + c (t > 0), áp dụng BĐT Cô-si, kiểm tra dấu bằng thoả ĐK",
               "Câu II.3 nâng cao: P = √x + 4/√x, P = (x + 7)/(√x + 1), dùng Cô-si"),
    "III-19": ("C3-10", "Căn bậc ba của số thực (tính, so sánh, máy tính cầm tay)", "NB",
               "Tính ∛a (kể cả số âm), so sánh ∛a với ∛b, bấm máy tính làm tròn",
               "'căn bậc ba', ∛(−27), ∛125, so sánh ∛126 và 5"),
    "III-20": ("C3-10", "Rút gọn, tính giá trị căn thức bậc ba (∛(A³) = A)", "TH",
               "Biến đổi biểu thức trong căn bậc ba thành lập phương, rút gọn và tính giá trị tại x, y",
               "∛(x³ − 3x²y + 3xy² − y³), tính giá trị căn thức bậc ba, ĐKXĐ của căn bậc ba"),
    "III-21": ("C3-11", "Bài toán thực tế dùng công thức căn bậc hai / căn bậc ba", "TH",
               "Thay số vào công thức thực tế cho sẵn (hoặc tìm biến trong công thức bằng bình phương/lập phương), kết luận kèm đơn vị",
               "Thời gian rơi tự do, vận tốc phanh xe, tầm nhìn chân trời, chu kì con lắc, bể nước/hình lập phương/hình cầu"),
}

PROMPT = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm, làm việc PHÂN DẠNG ngân hàng câu hỏi chương III Đại số 9 (KNTT: Bài 7 Căn bậc hai và căn thức bậc hai; Bài 8 Khai căn bậc hai với phép nhân và phép chia; Bài 9 Biến đổi đơn giản và rút gọn biểu thức chứa căn thức bậc hai; Bài 10 Căn bậc ba và căn thức bậc ba). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Luật phân dạng (bắt buộc)
- MỘT MÃ = MỘT PHƯƠNG PHÁP GIẢI (một chuỗi bước). Hai ý cùng mã khi học sinh giải bằng cùng các bước, chỉ khác số liệu, bối cảnh, hình thức (trắc nghiệm/tự luận). Khác biệt ghi vào "bien_the" (vd "trắc nghiệm", "chứa tham số m"), KHÔNG tạo mã mới.
- Chỉ dùng mã trong Danh mục. Ý không thuộc chương III (hệ phương trình — chương I; bất đẳng thức / BPT không chứa căn — chương II; phương trình bậc hai không căn — chương VI; hình học; thống kê) ⇒ mã "NGOAI".
- Chọn mã theo CHUỖI BƯỚC của lời giải, không theo từ khoá bề mặt. Phân biệt kỹ:
  · Bài Câu II đề vào 10 thường có 3 ý: ý 1 tính giá trị tại x0 ⇒ III-09 (thay thẳng) hoặc III-10 (phải rút gọn x0 trước); ý 2 rút gọn / chứng minh B = … ⇒ III-11; ý 3 câu phụ ⇒ phân loại chính xác vào III-13 (đẳng thức P = k), III-14 (BPT / so sánh P < k / x nguyên max-min), III-15 (x nguyên để P nguyên), III-16 (x thực để P nguyên), III-17 (min/max đánh giá trực tiếp), III-18 (min/max dùng Cô-si).
  · Ý chỉ hỏi tính √a, căn bậc hai số học, so sánh √a với b (1 bước) ⇒ III-01; phải đưa thừa số ra ngoài/vào trong mới rút gọn hoặc so sánh được ⇒ III-06; biểu thức số dài phối hợp nhiều phép biến đổi (đưa thừa số + trục căn + √(A²)) ⇒ III-08.
  · Ý dùng √(A²) = |A| (kể cả tách √(a ± 2√b)) đứng riêng ⇒ III-03; nếu là bài trục căn thức ở mẫu thuần tuý ⇒ III-07.
  · Giải phương trình chứa căn đứng độc lập ⇒ III-12; tìm x để P = k sau khi rút gọn biểu thức A, B ⇒ III-13.
  · Phân biệt chặt III-15 ("tìm x nguyên / x ∈ Z để P nguyên") với III-16 ("tìm x / x ∈ R để P nguyên", phải chặn giá trị P).
  · Bài toán thực tế có công thức căn bậc hai hoặc căn bậc ba ⇒ III-21 (kể cả nếu đề nằm trong Bài 7, 8, 9 hay 10).

## Mức (cho học sinh học lực trung bình–khá)
- Mặc định lấy MỨC GỐC của mã. Chỉ đổi khi ý thật sự dễ/khó hơn chuỗi bước chuẩn, và PHẢI ghi "ly_do_muc" (tối đa 15 chữ). Bằng mức gốc ⇒ ly_do_muc = "".
- Hạ NB hợp lệ: III-03 chỉ 1 bước √((-5)²) = 5; III-07 trục căn 1 bước 1/√2. Nâng VD/VDC hợp lệ: III-11 biểu thức cồng kềnh nhiều bước biến đổi; III-12 phương trình vô tỉ phải đặt ẩn phụ bậc hai hoặc đánh giá; III-14 phải xét dấu cả tử và mẫu phức tạp / chứa tham số m.
- Mức chỉ là NB, TH, VD, VDC.

## Tách ý
- Dùng ĐÚNG các nhãn ý cho sẵn ở trường "y" của mỗi câu (cùng thứ tự, cùng chữ). Không thêm, không bớt, không đổi nhãn.
- "tom_tat": tối đa 15 chữ, nói ý đó hỏi gì (vd "Rút gọn biểu thức B chứa √x").

## Danh mục (mã | dạng | mức gốc | tên | cách làm | dấu hiệu)
{DANH_MUC}

## Kiểm lại trước khi nộp
- Đủ MỌI câu (đúng "ma"), đủ mọi nhãn ý; mọi ý có mã thuộc danh mục hoặc "NGOAI".
- Phân vân giữa hai mã thì chọn một và ghi vào "ghi_chu" của câu (vd "phân vân III-17/III-18").

## Đầu ra
JSON đúng schema: {"cau": [{"ma": …, "y": [{"nhan","tom_tat","ma_kt","muc","bien_the","ly_do_muc"}], "ghi_chu": ""}], "ghi_chu": ""}.
Trường "dang_cu", "muc_y_cu" là nhãn CŨ của người quét (chữ tự do) — chỉ tham khảo, KHÔNG chép.

## Dữ liệu ({SO} câu, JSON)
'''


def ky(f: str) -> str:
    for k, t in (("giua-ki-1", "GK1"), ("cuoi-ki-1", "CK1"), ("giua-ki-2", "GK2"),
                 ("de-cuoi-ki-2", "CK2"), ("thi-thu", "Thi thử"), ("de-thi-vao-10", "Sở")):
        if k in f:
            return t
    return "SGK/TL"


def ban_ghi() -> list[dict]:
    return [x for f in sorted(BG.glob("*.json")) for x in json.load(open(f, encoding="utf-8"))]


def sinh_viec() -> None:
    mas = list(KT) + ["NGOAI"]
    y = {"type": "object", "required": ["nhan", "tom_tat", "ma_kt", "muc", "bien_the", "ly_do_muc"],
         "properties": {"nhan": {"type": "string"}, "tom_tat": {"type": "string"},
                        "ma_kt": {"type": "string", "enum": mas},
                        "muc": {"type": "string", "enum": ["NB", "TH", "VD", "VDC"]},
                        "bien_the": {"type": "string"}, "ly_do_muc": {"type": "string"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["cau", "ghi_chu"], "properties": {
        "cau": {"type": "array", "items": {"type": "object", "required": ["ma", "y", "ghi_chu"], "properties": {
            "ma": {"type": "string"}, "y": {"type": "array", "minItems": 1, "items": y},
            "ghi_chu": {"type": "string"}}}}, "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    dm = "\n".join(f"{k} | {d} | {m} | {t} | {c} | {s}" for k, (d, t, m, c, s) in KT.items())
    tom = PROMPT.replace("{DANH_MUC}", dm)
    rs = ban_ghi()
    hd = GEM / "hang-doi"
    for p in hd.glob(f"{TIEN_TO}*.json"):
        p.unlink()
    for k in range(0, len(rs), CO_LO):
        chunk = rs[k:k + CO_LO]
        data = [{"ma": r["id"], "de": r["de"], "nguon": r["nguon"], "bai_sgk": r["bai"], "ghi_chu": r.get("note", ""),
                 "y": [n for n, _ in r["y"]], "dang_cu": r["dang"], "muc_y_cu": [m for _, m in r["y"]]} for r in chunk]
        vid = f"{TIEN_TO}{k // CO_LO + 1:02d}"
        viec = {"id": vid, "model": "gemini-4-hydrogen-medium",
                "prompt": tom.replace("{SO}", str(len(data))) + json.dumps(data, ensure_ascii=False, indent=1) + "\n",
                "files": [], "schema": str(SCHEMA.relative_to(ROOT)), "timeout": "1200s",
                "meta": {"ma": [r["id"] for r in chunk]}}
        (hd / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{(len(rs) + CO_LO - 1) // CO_LO} việc {TIEN_TO}* ({len(rs)} câu)")


def gom() -> tuple[list[dict], list[str]]:
    rs = {r["id"]: r for r in ban_ghi()}
    kq: dict[str, dict] = {}
    for p in sorted((GEM / "xong").glob(f"{TIEN_TO}*.json")):
        for c in (json.loads(p.read_text())["ket_qua"] or {}).get("cau", []):
            kq[c["ma"]] = c
    loi, ys = [], []
    for rid, r in rs.items():
        c = kq.get(rid)
        if not c:
            loi.append(f"{rid}: Gemini chưa gán")
            continue
        gy = {y["nhan"]: y for y in c["y"]}
        for n, m0 in r["y"]:
            g = gy.get(n) or (c["y"][0] if len(r["y"]) == 1 and len(c["y"]) == 1 else None)
            if not g:
                loi.append(f"{rid}: thiếu ý '{n}' (Gemini trả {list(gy)})")
                continue
            k = g["ma_kt"]
            ys.append({"id": rid, "y": n, "muc": g["muc"], "muc_quet": m0, "kt": k,
                       "dang": KT[k][0] if k in KT else "NGOAI", "ky": ky(r["file"]), "file": r["file"],
                       "uu": r["uu"], "bien": r.get("note", "").startswith("BIÊN"), "tom_tat": g["tom_tat"],
                       "bien_the": g["bien_the"], "ly_do_muc": g["ly_do_muc"], "ghi_chu": c.get("ghi_chu", "")})
    return ys, loi


def main() -> None:
    if "--viec" in sys.argv:
        sinh_viec()
        return
    ys, loi = gom()
    print(f"{len(ys)} ý · lỗi {len(loi)}")
    for m in loi[:30]:
        print("  ✗", m)
    de_files = collections.defaultdict(set)
    for y in ys:
        if y["uu"] == 1:
            de_files[y["ky"]].add(y["file"])
    tong = {k: len(v) for k, v in de_files.items()}
    print(f"đề có câu chương III (chỉ để tham khảo — mẫu số thật = đề đã mở, tính ở script Sheets): {tong}")
    print(f"{'Dạng':6s} {'tên':58s} {'ý':>4s} {'NB/TH/VD/VDC':>15s} | " + " ".join(tong))
    for d, (ten, _) in list(DANG.items()) + [("NGOAI", ("Ngoài chương", ""))]:
        yd = [y for y in ys if y["dang"] == d]
        c = collections.Counter(y["muc"] for y in yd)
        pct = [f"{len({y['file'] for y in yd if y['ky'] == k and y['uu'] == 1}):4d}" for k in tong]
        print(f"{d:6s} {ten[:58]:58s} {len(yd):4d} {c['NB']:3d}/{c['TH']:3d}/{c['VD']:3d}/{c['VDC']:3d} | " + " ".join(pct))
    print("\nKỹ thuật (ý · NB/TH/VD/VDC · số file đề):")
    for k, (d, ten, m, *_ ) in KT.items():
        yk = [y for y in ys if y["kt"] == k]
        c = collections.Counter(y["muc"] for y in yk)
        print(f"  {k} {d} {ten[:66]:66s} {len(yk):4d} {c['NB']}/{c['TH']}/{c['VD']}/{c['VDC']} · "
              f"{len({y['file'] for y in yk if y['uu'] == 1})}")
    doi = sum(1 for y in ys if y["muc"] != KT.get(y["kt"], ("", "", y["muc"]))[2] and not y["ly_do_muc"])
    print(f"\nĐổi mức không lý do: {doi}")
    if "--ghi" in sys.argv and not loi:
        OUT.write_text(json.dumps({"dang": DANG, "kt": {k: [v[0], v[1]] for k, v in KT.items()},
                                   "kt_chi_tiet": KT, "y": ys}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Đã ghi {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
