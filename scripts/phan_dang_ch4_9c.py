#!/usr/bin/env python3
"""Phân dạng chương IV Hình học 9 (Hệ thức lượng trong tam giác vuông) theo PHƯƠNG PHÁP — 14/12/2026.

Danh mục 2 cấp bám SGK KNTT Bài 11–12, Chủ đề 6 sách HD thi vào 10, 3 PDF nguồn lớp B và cấu trúc
đề GK1/CK1/Vào 10 Hà Nội. DẠNG (C4-xx) ⊃ KỸ THUẬT (IV-xx); chỉ tách dạng khi biết làm dạng này
vẫn không tự làm được dạng kia (Thầy 16/11).

Gán từng Ý giao Gemini (luật 10/12 việc chân tay giao Gemini), schema ép mã ∈ danh mục.

    python3 scripts/phan_dang_ch4_9c.py --viec            # sinh việc pd-ch4-9c-NN vào hàng đợi
    python3 scripts/gemini/tho.py --tien-to pd-ch4-9c- --song-song 6
    python3 scripts/phan_dang_ch4_9c.py [--ghi]           # gom + kiểm + in % đề; --ghi: chuong-04/phan-dang-y.json
"""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from phan_dang_ch1_9c import tach_y  # noqa: E402,F401

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-04/ban-ghi"
OUT = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-04/phan-dang-y.json"
GEM = ROOT / "storage/gemini"
SCHEMA = ROOT / "scripts/gemini/schema/phan-dang-y-ch4.json"
TIEN_TO = "pd-ch4-9c-"
CO_LO = 40

DANG = {
    "C4-01": ("Định nghĩa và tính tỉ số lượng giác của góc nhọn trong tam giác vuông", "NB"),
    "C4-02": ("Tỉ số lượng giác của hai góc phụ nhau, góc đặc biệt và máy tính cầm tay", "NB"),
    "C4-03": ("Hệ thức giữa cạnh và góc — giải tam giác vuông", "TH"),
    "C4-04": ("Giải tam giác thường / hình phẳng bằng cách kẻ thêm đường cao", "VD"),
    "C4-05": ("Ứng dụng thực tế tỉ số lượng giác (một tam giác vuông)", "TH"),
    "C4-06": ("Ứng dụng thực tế tỉ số lượng giác (ghép hai tam giác vuông)", "VD"),
    "C4-07": ("Hệ thức về cạnh và đường cao trong tam giác vuông (tính độ dài)", "TH"),
    "C4-08": ("Chứng minh đẳng thức đoạn thẳng, góc, lượng giác trong tam giác vuông có đường cao", "VD"),
    "C4-09": ("Bài toán cực trị, điểm cố định, tổng hợp nâng cao trong tam giác vuông", "VDC"),
}

# kỹ thuật: mã → (dạng, tên, mức gốc, cách làm, dấu hiệu)
KT = {
    "IV-01": ("C4-01", "Viết và tính sin, cos, tan, cot của góc nhọn trong tam giác vuông", "NB",
              "Xác định cạnh đối, cạnh kề, cạnh huyền (dùng Pythagore tìm cạnh còn lại nếu thiếu), áp dụng định nghĩa sin/cos/tan/cot",
              "Cho ΔABC vuông tại A biết 2 cạnh, tính sin B, cos B, tan C, cot C; trắc nghiệm nhận diện tỉ số lượng giác"),
    "IV-02": ("C4-01", "Biết một tỉ số lượng giác, tính các tỉ số lượng giác còn lại (hoặc dựng góc)", "TH",
              "Dùng sin²α + cos²α = 1, tan α = sin α/cos α, tan α · cot α = 1 hoặc lập tam giác vuông có cạnh theo tỉ lệ để tính",
              "Biết sin α = 3/5 (hoặc tan α = 2), tính cos α, tan α, cot α; tính giá trị biểu thức đồng bậc theo sin, cos"),
    "IV-03": ("C4-02", "Tỉ số lượng giác hai góc phụ nhau và so sánh tỉ số lượng giác", "NB",
              "Dùng sin(90°−α) = cos α, tan(90°−α) = cot α và tính đơn điệu (góc tăng thì sin, tan tăng; cos, cot giảm) để đổi hoặc sắp xếp",
              "Đổi sin 72° sang cos, so sánh sin 25° và cos 60°, sắp xếp tỉ số lượng giác không dùng MTCT"),
    "IV-04": ("C4-02", "Tính giá trị / rút gọn biểu thức lượng giác (góc đặc biệt 30°, 45°, 60° và góc phụ nhau)", "TH",
              "Thay giá trị lượng giác đặc biệt 30°, 45°, 60° hoặc ghép cặp góc phụ nhau (sin²α + sin²(90°−α) = 1, tan α·tan(90°−α) = 1) để rút gọn",
              "Tính A = sin 30° + cos 60° − tan 45°; tính sin²20° + sin²70°; tan 15°·tan 75°; rút gọn biểu thức không dùng MTCT"),
    "IV-05": ("C4-02", "Dùng máy tính cầm tay tính tỉ số lượng giác và tìm số đo góc nhọn", "NB",
              "Bấm trực tiếp sin/cos/tan (cot = 1/tan) hoặc bấm shift+sin/cos/tan để tìm góc, làm tròn đúng chữ số thập phân / phút",
              "Dùng máy tính cầm tay tính sin 35°12', tìm góc α biết cos α = 0,6 (làm tròn đến độ/phút)"),
    "IV-06": ("C4-03", "Tính một cạnh hoặc một góc trong tam giác vuông bằng hệ thức cạnh – góc", "NB",
              "Chọn đúng hệ thức b = a·sin B = a·cos C hoặc b = c·tan B = c·cot C (hoặc ngược lại tìm góc qua sin/cos/tan) cho 1 yếu tố cần tìm",
              "Cho ΔABC vuông tại A biết 1 cạnh và 1 góc (hoặc 2 cạnh), tính độ dài một cạnh hoặc số đo một góc"),
    "IV-07": ("C4-03", "Giải tam giác vuông đầy đủ (tìm tất cả cạnh và góc còn lại)", "TH",
              "Phối hợp tổng hai góc nhọn 90°, Pythagore và hệ thức cạnh – góc để tìm đủ các cạnh, góc còn lại (làm tròn đúng yêu cầu)",
              "'Giải tam giác vuông ABC biết…' (cho 1 cạnh và 1 góc nhọn, hoặc cho 2 cạnh)"),
    "IV-08": ("C4-04", "Kẻ thêm đường cao giải tam giác nhọn/tù hoặc tính cạnh, góc, diện tích hình phẳng", "VD",
              "Kẻ đường cao chia tam giác thường / hình thang / hình bình hành thành các tam giác vuông, giải lần lượt từng tam giác vuông để suy ra cạnh, góc, diện tích",
              "Giải ΔABC (không vuông) biết hai cạnh và góc xen giữa / hai góc và một cạnh; tính diện tích S = ½ab·sin C; hình thang, tứ giác"),
    "IV-09": ("C4-05", "Bài toán thực tế dùng tỉ số lượng giác trên MỘT tam giác vuông", "TH",
              "Mô hình hoá bối cảnh thành 1 tam giác vuông, xác định đúng góc nâng/góc hạ và cạnh đã biết, áp dụng sin/cos/tan (cộng/trừ chiều cao mắt/giác kế nếu có)",
              "Đo chiều cao cây/cột cờ/toà nhà qua bóng nắng hoặc giác kế, thang tựa tường, máy bay cất cánh/hạ cánh, thuyền qua sông, dốc nghiêng"),
    "IV-10": ("C4-06", "Bài toán thực tế dùng tỉ số lượng giác phải GHÉP HAI tam giác vuông", "VD",
              "Đặt ẩn độ dài cạnh chung (hoặc đường cao chung), biểu diễn hai đoạn theo tan/cot của hai góc trong 2 tam giác vuông rồi lập phương trình theo hiệu/tổng khoảng cách",
              "Hai vị trí quan sát A, B nhìn đỉnh tháp dưới hai góc nâng α, β; hai tàu nhìn ngọn hải đăng; khoảng cách giữa hai toà nhà; góc nhìn toàn bộ toà nhà"),
    "IV-11": ("C4-07", "Tính độ dài cạnh, đường cao, hình chiếu bằng hệ thức lượng đường cao (qua tam giác đồng dạng)", "TH",
              "Chứng minh cặp tam giác vuông đồng dạng (hoặc dùng Pythagore) để suy ra AB² = BH·BC, AH² = BH·CH, AB·AC = AH·BC, 1/AH² = 1/AB² + 1/AC² rồi thay số tính",
              "Cho ΔABC vuông tại A, đường cao AH; biết 2 yếu tố trong {AB, AC, BC, AH, BH, CH}, tính các đoạn còn lại"),
    "IV-12": ("C4-08", "Chứng minh đẳng thức đoạn thẳng, hình chiếu, vuông góc trong tam giác vuông có đường cao", "VD",
              "Kẻ thêm hình chiếu vuông góc D, E của H lên AB, AC (hoặc đường phụ), xét tam giác đồng dạng / hệ thức lượng bắc cầu để chứng minh AD·AB = AE·AC, BH·BC = …, DE = AH, vuông góc",
              "Gọi D, E là hình chiếu của H trên AB, AC; chứng minh AD·AB = AE·AC, AM·AB = AN·AC, trung điểm, đường thẳng vuông góc"),
    "IV-13": ("C4-08", "Chứng minh đẳng thức lượng giác / tỉ số diện tích / hệ thức bậc ba trong tam giác vuông", "VD",
              "Biểu diễn các đoạn thẳng theo cạnh huyền/đường cao và sin, cos, tan hoặc tỉ số đồng dạng, biến đổi đại số về vế phải",
              "Chứng minh BD/CE = AB³/AC³, DE = BC·sin B·cos B, AH³ = BC·BD·CE, S_ADE = S_ABC·sin²B·cos²B, sin α·sin β = …"),
    "IV-14": ("C4-09", "Cực trị hình học, điểm cố định, thẳng hàng, đồng quy nâng cao trong tam giác vuông", "VDC",
              "Biểu diễn đại lượng cần tìm theo một biến hoặc dùng bất đẳng thức (Cô-si, Bunyakovsky, đường xiên–đường vuông góc) để tìm min/max hoặc chứng minh tính chất bất biến",
              "Tìm vị trí điểm để diện tích / chu vi / độ dài nhỏ nhất, lớn nhất; chứng minh đường thẳng luôn đi qua điểm cố định; chứng minh thẳng hàng / đồng quy khó"),
}

PROMPT = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm, làm việc PHÂN DẠNG ngân hàng câu hỏi chương IV Hình học 9 (KNTT: Bài 11 Tỉ số lượng giác của góc nhọn; Bài 12 Một số hệ thức giữa cạnh, góc trong tam giác vuông và ứng dụng; kèm Hệ thức lượng về cạnh và đường cao trong tam giác vuông thường thi GK1/CK1). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Luật phân dạng (bắt buộc)
- MỘT MÃ = MỘT PHƯƠNG PHÁP GIẢI (một chuỗi bước). Hai ý cùng mã khi học sinh giải bằng cùng các bước, chỉ khác số liệu, bối cảnh, hình thức (trắc nghiệm/tự luận). Khác biệt ghi vào "bien_the" (vd "trắc nghiệm", "góc hạ", "có chiều cao mắt"), KHÔNG tạo mã mới.
- Chỉ dùng mã trong Danh mục. Ý không thuộc chương IV (chứng minh 4 điểm cùng thuộc đường tròn, tiếp tuyến, cung – dây, góc ở tâm, góc nội tiếp, tứ giác nội tiếp — chương V & IX; thể tích/diện tích hình trụ–nón–cầu thuần tuý không dùng sin/cos/tan — chương X; đại số thuần) ⇒ mã "NGOAI".
- Chọn mã theo CHUỖI BƯỚC của lời giải, không theo từ khoá bề mặt. Phân biệt kỹ:
  · Tính sin/cos/tan/cot từ độ dài cạnh tam giác vuông (kể cả tìm cạnh thiếu bằng Pythagore) ⇒ IV-01; biết 1 TSLG tính các TSLG còn lại hoặc tính biểu thức đồng bậc theo sin/cos ⇒ IV-02.
  · Đổi TSLG góc phụ nhau / so sánh không dùng MTCT ⇒ IV-03; tính giá trị biểu thức số lượng giác (30°, 45°, 60°, sin²α + cos²α = 1, cặp góc phụ nhau) ⇒ IV-04; bấm máy tính cầm tay ⇒ IV-05.
  · Tính 1 cạnh hoặc 1 góc trong tam giác vuông (thuần hình học, không bối cảnh thực tế) ⇒ IV-06; yêu cầu "Giải tam giác vuông" (tìm đủ cạnh và góc còn lại) ⇒ IV-07; giải tam giác KHÔNG vuông / hình thang / tứ giác bằng cách kẻ thêm đường cao ⇒ IV-08.
  · Bài toán thực tế (cây, tháp, cột cờ, bóng nắng, thang, máy bay, hải đăng, thuyền, giác kế, góc nâng/hạ): chỉ cần 1 tam giác vuông (kể cả có cộng/trừ chiều cao mắt) ⇒ IV-09; phải ghép 2 tam giác vuông (hai điểm quan sát, hai góc nâng/hạ khác nhau, tính khoảng cách giữa 2 vật/2 toà nhà) ⇒ IV-10.
  · Tam giác vuông có đường cao AH: chỉ tính độ dài cạnh/đường cao/hình chiếu (dù dùng hệ thức lượng hay tam giác đồng dạng) ⇒ IV-11; chứng minh đẳng thức đoạn thẳng/hình chiếu/vuông góc (AD·AB = AE·AC, DE = AH, trung điểm…) ⇒ IV-12; chứng minh đẳng thức có chứa sin/cos/tan/cot, tỉ số lập phương, tỉ số diện tích ⇒ IV-13; cực trị min/max, điểm cố định, thẳng hàng/đồng quy khó ⇒ IV-14.
  · Bài hình tổng hợp có nhiều ý: ý nào thuộc đường tròn (chương V, IX) thì gán "NGOAI", ý nào thuộc tam giác vuông/TSLG/hệ thức lượng thì gán đúng mã IV-xx.

## Mức (cho học sinh học lực trung bình–khá)
- Mặc định lấy MỨC GỐC của mã. Chỉ đổi khi ý thật sự dễ/khó hơn chuỗi bước chuẩn, và PHẢI ghi "ly_do_muc" (tối đa 15 chữ). Bằng mức gốc ⇒ ly_do_muc = "".
- Hạ NB hợp lệ: IV-07 chỉ tìm 1–2 yếu tố rất trực tiếp; IV-09 bài thực tế trắc nghiệm 1 phép nhân/chia đơn giản; IV-11 tính 1 đoạn thẳng bằng 1 bước thay thẳng công thức.
- Nâng VD/VDC hợp lệ: IV-09 bài thực tế nhiều bước chuyển đổi đơn vị/vận tốc/thời gian phức tạp; IV-12/IV-13 ý c cuối bài hình tổng hợp phải kẻ thêm đường phụ khó hoặc bắc cầu nhiều bước.
- Mức chỉ là NB, TH, VD, VDC.

## Tách ý
- Dùng ĐÚNG các nhãn ý cho sẵn ở trường "y" của mỗi câu (cùng thứ tự, cùng chữ). Không thêm, không bớt, không đổi nhãn.
- "tom_tat": tối đa 15 chữ, nói ý đó hỏi gì (vd "Tính chiều cao tháp từ góc nâng 35°").

## Danh mục (mã | dạng | mức gốc | tên | cách làm | dấu hiệu)
{DANH_MUC}

## Kiểm lại trước khi nộp
- Đủ MỌI câu (đúng "ma"), đủ mọi nhãn ý; mọi ý có mã thuộc danh mục hoặc "NGOAI".
- Phân vân giữa hai mã thì chọn một và ghi vào "ghi_chu" của câu (vd "phân vân IV-09/IV-10").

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
    print(f"đề có câu chương IV (chỉ để tham khảo — mẫu số thật = đề đã mở, tính ở script Sheets): {tong}")
    print(f"{'Dạng':6s} {'tên':58s} {'ý':>4s} {'NB/TH/VD/VDC':>15s} | " + " ".join(tong))
    for d, (ten, _) in list(DANG.items()) + [("NGOAI", ("Ngoài chương", ""))]:
        yd = [y for y in ys if y["dang"] == d]
        c = collections.Counter(y["muc"] for y in yd)
        pct = [f"{len({y['file'] for y in yd if y['ky'] == k and y['uu'] == 1}):4d}" for k in tong]
        print(f"{d:6s} {ten[:58]:58s} {len(yd):4d} {c['NB']:3d}/{c['TH']:3d}/{c['VD']:3d}/{c['VDC']:3d} | " + " ".join(pct))
    print("\nKỹ thuật (ý · NB/TH/VD/VDC · số file đề):")
    for k, (d, ten, m, *_) in KT.items():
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
