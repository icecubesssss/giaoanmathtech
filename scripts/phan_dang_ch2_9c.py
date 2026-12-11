#!/usr/bin/env python3
"""Phân dạng chương II Đại số 9 (PT quy về bậc nhất · BĐT · BPT bậc nhất một ẩn) theo PHƯƠNG PHÁP — 11/12/2026.

Danh mục 2 cấp theo tài liệu Thầy gửi (`inputs/refs/tailieuthamkhao/chude1-2-3-hept-bdt-bpt-canthuc.pdf`:
Chủ đề 1 Dạng 1–3 PT tích / đưa về PT tích / PT chứa ẩn ở mẫu; Chủ đề 2 BĐT D1–D4, BPT D1–D5) + nhãn thật của
ngân hàng quét lại 11/12. DẠNG (C2-xx) ⊃ KỸ THUẬT (II-xx); chỉ tách dạng khi biết làm dạng này vẫn không tự làm
được dạng kia (Thầy 16/11).

Gán từng Ý giao Gemini (luật 10/12 việc chân tay giao Gemini), schema ép mã ∈ danh mục; nhãn ý giữ đúng như
ngân hàng (cột "Mức độ từng ý" của tab chính).

    python3 scripts/phan_dang_ch2_9c.py --viec            # sinh việc pd-ch2-9c-NN vào hàng đợi
    python3 scripts/gemini/tho.py --tien-to pd-ch2-9c- --song-song 6
    python3 scripts/phan_dang_ch2_9c.py [--ghi]           # gom + kiểm + in % đề; --ghi: chuong-02/phan-dang-y.json
"""
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from phan_dang_ch1_9c import tach_y  # noqa: E402,F401  (dùng ở sheets_phan_dang_y_ch2_9c.py)

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/ban-ghi"
OUT = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/phan-dang-y.json"
GEM = ROOT / "storage/gemini"
SCHEMA = ROOT / "scripts/gemini/schema/phan-dang-y-ch2.json"
TIEN_TO = "pd-ch2-9c-"
CO_LO = 40

DANG = {
    "C2-01": ("Phương trình tích và đưa về phương trình tích", "TH"),
    "C2-02": ("Phương trình chứa ẩn ở mẫu", "TH"),
    "C2-03": ("Giải bài toán bằng cách lập phương trình (bậc nhất / chứa ẩn ở mẫu)", "VD"),
    "C2-04": ("Bất đẳng thức: khái niệm, tính chất, so sánh", "NB"),
    "C2-05": ("Chứng minh bất đẳng thức", "TH"),
    "C2-06": ("Giá trị lớn nhất, nhỏ nhất của biểu thức", "VD"),
    "C2-07": ("Bài toán thực tế tìm giá trị lớn nhất, nhỏ nhất", "VDC"),
    "C2-08": ("Bất phương trình bậc nhất một ẩn: khái niệm, nghiệm, trục số", "NB"),
    "C2-09": ("Giải bất phương trình bậc nhất và quy về bậc nhất", "TH"),
    "C2-10": ("Giải bài toán bằng cách lập bất phương trình", "TH"),
}
# kỹ thuật: mã → (dạng, tên, mức gốc, cách làm, dấu hiệu)
KT = {
    "II-01": ("C2-01", "Phương trình tích có sẵn dạng A·B = 0", "NB",
              "Cho từng nhân tử bằng 0, giải hai phương trình bậc nhất, kết luận tập nghiệm",
              "(ax + b)(cx + d) = 0, vế phải bằng 0, các nhân tử bậc nhất"),
    "II-02": ("C2-01", "Đưa về phương trình tích (chuyển vế, nhân tử chung, hằng đẳng thức, nhóm)", "TH",
              "Chuyển hết sang một vế, phân tích thành nhân tử, giải phương trình tích",
              "Hai vế có nhân tử chung, x² − a², bình phương, vế phải khác 0"),
    "II-03": ("C2-02", "Tìm điều kiện xác định của phương trình chứa ẩn ở mẫu", "NB",
              "Cho mỗi mẫu khác 0, giải, kết hợp điều kiện",
              "Câu hỏi riêng 'điều kiện xác định' / 'ĐKXĐ'"),
    "II-04": ("C2-02", "Giải phương trình chứa ẩn ở mẫu", "TH",
              "Tìm ĐKXĐ → quy đồng → khử mẫu → giải phương trình bậc nhất hoặc tích → đối chiếu điều kiện",
              "Ẩn x nằm ở mẫu phân thức"),
    "II-05": ("C2-03", "Lập phương trình một ẩn từ bài toán thực tế", "VD",
              "Chọn ẩn, điều kiện → biểu diễn các đại lượng theo ẩn → lập phương trình (bậc nhất hoặc chứa ẩn ở mẫu) → giải → đối chiếu, trả lời",
              "'Giải bài toán bằng cách lập phương trình', một đại lượng chưa biết; năng suất, chuyển động, phần trăm"),
    "II-06": ("C2-04", "Viết bất đẳng thức diễn tả khẳng định / tình huống thực tế", "NB",
              "Dịch 'không nhỏ hơn, ít nhất, tối đa, không vượt quá…' thành ≥, ≤, >, <",
              "Biển báo tốc độ, 'ít nhất', 'không quá', 'dùng bất đẳng thức để diễn tả'"),
    "II-07": ("C2-04", "Xét đúng sai / suy ra bất đẳng thức bằng một tính chất (cộng, nhân, bắc cầu)", "NB",
              "Áp một tính chất: cộng cùng số giữ chiều, nhân số dương giữ chiều, nhân số âm đổi chiều, bắc cầu",
              "'Cho a > b. Khẳng định nào đúng', đúng/sai, điền dấu"),
    "II-08": ("C2-04", "So sánh hai số, hai biểu thức bằng tính chất bất đẳng thức", "TH",
              "Xuất phát từ a > b (hoặc bất đẳng thức số đúng), nhân/cộng liên tiếp để được hai vế cần so sánh",
              "'So sánh 3a + 4 và 3b + 4', so sánh hai số không cần tính"),
    "II-09": ("C2-05", "Chứng minh bất đẳng thức bằng tính chất (biến đổi từ giả thiết)", "TH",
              "Từ giả thiết, áp các tính chất cộng/nhân/bắc cầu liên tiếp đến bất đẳng thức cần chứng minh",
              "'Cho a > b, chứng minh …', không cần bình phương"),
    "II-10": ("C2-05", "Chứng minh bất đẳng thức bằng xét hiệu / bình phương không âm", "VD",
              "Xét hiệu A − B, biến đổi về tổng bình phương (… )² ≥ 0, kết luận, chỉ dấu bằng",
              "(a − b)² ≥ 0, a² + b² ≥ 2ab, x² − 2x + … ≥ 0"),
    "II-11": ("C2-05", "Bất đẳng thức nâng cao (Cô-si, có điều kiện ràng buộc)", "VDC",
              "Dùng Cô-si / bất đẳng thức phụ, kết hợp điều kiện a + b = …, kiểm tra dấu bằng",
              "a, b > 0, a + b = 1, phân thức, câu cuối đề 0,5 điểm"),
    "II-12": ("C2-06", "GTLN/GTNN của tam thức bậc hai (hoàn phương)", "VD",
              "Viết về a(x + m)² + k, suy ra GTLN/GTNN, chỉ giá trị x đạt được",
              "Biểu thức bậc hai một ẩn, 'tìm giá trị nhỏ nhất của x² − 4x + 7'"),
    "II-13": ("C2-06", "GTLN/GTNN dùng Cô-si / bất đẳng thức có điều kiện", "VDC",
              "Tách, ghép để dùng Cô-si (hoặc bất đẳng thức phụ), xét dấu bằng",
              "x > 0, phân thức a/x + bx, có điều kiện 0 < x < …"),
    "II-14": ("C2-07", "Lập biểu thức đại lượng thực tế rồi tìm GTLN/GTNN", "VDC",
              "Đặt ẩn → biểu diễn đại lượng cần tối ưu (lợi nhuận, diện tích, thể tích, chi phí) → hoàn phương hoặc Cô-si → trả lời",
              "Giảm giá tăng số lượng, rào đất, hộp không nắp, 'để … lớn nhất/nhỏ nhất'"),
    "II-15": ("C2-08", "Nhận biết bất phương trình bậc nhất một ẩn, chỉ ra a, b", "NB",
              "Đối chiếu dạng ax + b > 0 (≥, <, ≤) với a ≠ 0",
              "'Bất phương trình nào là bất phương trình bậc nhất một ẩn'"),
    "II-16": ("C2-08", "Kiểm tra nghiệm; biểu diễn tập nghiệm trên trục số", "NB",
              "Thay giá trị vào hai vế rồi so sánh; đọc/vẽ tập nghiệm trên trục số",
              "'Số nào là nghiệm', 'x = 2 có là nghiệm không', hình trục số"),
    "II-17": ("C2-09", "Giải bất phương trình bậc nhất cơ bản", "TH",
              "Chuyển vế, chia cho hệ số (âm thì đổi chiều), kết luận nghiệm",
              "ax + b > cx + d, hệ số nguyên, không ngoặc, không mẫu"),
    "II-18": ("C2-09", "Giải bất phương trình quy về bậc nhất (phá ngoặc, khử mẫu)", "TH",
              "Phá ngoặc / quy đồng khử mẫu dương, thu gọn (x² triệt tiêu), rồi giải như bậc nhất",
              "Có ngoặc, có mẫu số hằng, (x − 1)² − x² …"),
    "II-19": ("C2-09", "Vận dụng giải BPT: nghiệm nguyên, biểu thức dương/âm, so sánh biểu thức, nghiệm chung", "TH",
              "Lập bất phương trình từ yêu cầu (A > 0, A ≥ B, x nguyên lớn nhất…), giải, chọn nghiệm thoả",
              "'Tìm x để giá trị biểu thức không âm', 'số nguyên lớn nhất thoả mãn', 'nghiệm chung'"),
    "II-20": ("C2-10", "Lập bất phương trình từ bài toán thực tế", "TH",
              "Chọn ẩn, điều kiện → biểu diễn đại lượng → lập BPT (ít nhất ⇒ ≥, không quá ⇒ ≤) → giải → chọn nghiệm (thường nguyên) → trả lời",
              "Taxi, cước phí, điểm trung bình, thang máy, tiền tiết kiệm, 'ít nhất bao nhiêu', 'nhiều nhất bao nhiêu'"),
}

PROMPT = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm, làm việc PHÂN DẠNG ngân hàng câu hỏi chương II Đại số 9 (KNTT: Bài 4 phương trình quy về phương trình bậc nhất một ẩn — phương trình tích, phương trình chứa ẩn ở mẫu; Bài 5 bất đẳng thức và tính chất; Bài 6 bất phương trình bậc nhất một ẩn). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Luật phân dạng (bắt buộc)
- MỘT MÃ = MỘT PHƯƠNG PHÁP GIẢI (một chuỗi bước). Hai ý cùng mã khi học sinh giải bằng cùng các bước, chỉ khác số liệu, bối cảnh, hình thức (trắc nghiệm/tự luận). Khác biệt ghi vào "bien_the" (vd "trắc nghiệm", "có mẫu số", "bối cảnh taxi"), KHÔNG tạo mã mới.
- Chỉ dùng mã trong Danh mục. Ý không thuộc chương II (giải hệ, lập hệ — chương I; rút gọn biểu thức chứa căn — chương III; phương trình bậc hai giải bằng Δ / Viète — chương VI; hình học; thống kê) ⇒ mã "NGOAI".
- Chọn mã theo CHUỖI BƯỚC của lời giải, không theo từ khoá bề mặt. Phân biệt kỹ:
  · II-01 vế trái ĐÃ là tích, vế phải bằng 0. Phải chuyển vế / đặt nhân tử chung / dùng hằng đẳng thức mới thành tích ⇒ II-02.
  · Ý chỉ hỏi ĐKXĐ ⇒ II-03; giải trọn phương trình chứa ẩn ở mẫu ⇒ II-04 (kể cả khi sau khi khử mẫu phải giải phương trình tích).
  · II-07 chỉ MỘT bước áp tính chất; phải nhân/cộng hai bước liên tiếp để so sánh hai biểu thức ⇒ II-08; đề yêu cầu "chứng minh" từ giả thiết bằng tính chất ⇒ II-09.
  · Chứng minh cần bình phương / xét hiệu ⇒ II-10; cần Cô-si hoặc điều kiện ràng buộc nhiều biến ⇒ II-11.
  · GTLN/GTNN của biểu thức cho sẵn (không bối cảnh) ⇒ II-12 (bậc hai một ẩn) hoặc II-13 (Cô-si). Có bối cảnh thực tế phải tự lập biểu thức ⇒ II-14.
  · Ý "tìm x để biểu thức dương / âm / A < B", "nghiệm nguyên lớn nhất", "nghiệm chung", ý BPT trong bài rút gọn phân thức (không căn) ⇒ II-19. Ý rút gọn phân thức đứng trước đó trong cùng bài ⇒ "NGOAI" nếu chỉ là rút gọn.
  · Bài thực tế lập BẤT phương trình ⇒ II-20; lập PHƯƠNG trình một ẩn ⇒ II-05. Bài "lập phương trình hoặc hệ phương trình" mà có hai đại lượng chưa biết ⇒ "NGOAI" (chương I).
  · Ý "viết bất phương trình biểu thị tình huống" (chưa giải) ⇒ II-06 nếu chỉ dịch lời sang dấu; nếu phải biểu diễn đại lượng theo ẩn rồi lập BPT ⇒ II-20.

## Mức (cho học sinh học lực trung bình–khá)
- Mặc định lấy MỨC GỐC của mã. Chỉ đổi khi ý thật sự dễ/khó hơn chuỗi bước chuẩn, và PHẢI ghi "ly_do_muc" (tối đa 15 chữ). Bằng mức gốc ⇒ ly_do_muc = "".
- Hạ NB hợp lệ: II-17 một bước (2x > 6); II-04 trắc nghiệm chỉ hỏi nghiệm có sẵn. Nâng VD hợp lệ: II-04/II-18 nhiều phân thức, mẫu phải phân tích nhân tử; II-20 có hai lớp quan hệ (vd phần trăm chồng lên đơn giá, hai điều kiện). II-19 trong bài rút gọn mà phải giải kèm điều kiện ⇒ có thể VD.
- Mức chỉ là NB, TH, VD, VDC.

## Tách ý
- Dùng ĐÚNG các nhãn ý cho sẵn ở trường "y" của mỗi câu (cùng thứ tự, cùng chữ). Không thêm, không bớt, không đổi nhãn.
- "tom_tat": tối đa 15 chữ, nói ý đó hỏi gì (vd "Giải phương trình (2x − 3)(x + 5) = 0").

## Danh mục (mã | dạng | mức gốc | tên | cách làm | dấu hiệu)
{DANH_MUC}

## Kiểm lại trước khi nộp
- Đủ MỌI câu (đúng "ma"), đủ mọi nhãn ý; mọi ý có mã thuộc danh mục hoặc "NGOAI".
- Phân vân giữa hai mã thì chọn một và ghi vào "ghi_chu" của câu (vd "phân vân II-08/II-09").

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
    print(f"đề có câu chương II (chỉ để tham khảo — mẫu số thật = đề đã mở, tính ở script Sheets): {tong}")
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
