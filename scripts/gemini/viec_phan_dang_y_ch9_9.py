#!/usr/bin/env python3
"""Sinh việc Gemini: PHÂN DẠNG LẠI tab "Phân dạng Ch.IX lớp 9C" theo danh mục dạng đóng.

Cùng quy trình chương VI, VII, VIII, X: mỗi câu TÁCH Ý, mỗi ý gán đúng một mã kỹ thuật trong
`danh_muc_dang` của khung (scripts/danh_muc_dang_ch9_9.py) + mức + biến thể. Schema ép mã ∈ danh mục.

    .venv/bin/python scripts/danh_muc_dang_ch9_9.py --ghi
    .venv/bin/python scripts/gemini/viec_phan_dang_y_ch9_9.py [--thu]
    python3 scripts/gemini/tho.py --tien-to pd-y-ch9-9- --song-song 4
    .venv/bin/python scripts/gom_phan_dang_y.py --chuong 09 [--ghi]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_phan_dang_y_ch6_9 import bang_danh_muc  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
KHUNG = REPO / "config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json"
BANK = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09.json"
SCHEMA = REPO / "scripts/gemini/schema/phan-dang-y-ch9.json"
TIEN_TO = "pd-y-ch9-9-"
CO_LO = 37

PROMPT = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm, làm việc PHÂN DẠNG ngân hàng câu hỏi chương IX Hình học 9 (KNTT: Bài 27 Góc nội tiếp, Bài 28 Đường tròn ngoại tiếp và đường tròn nội tiếp của một tam giác, Bài 29 Tứ giác nội tiếp, Bài 30 Đa giác đều — trọng tâm Câu IV.2 đề vào 10 Hà Nội). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Luật phân dạng (bắt buộc)
- MỘT MÃ = MỘT PHƯƠNG PHÁP GIẢI (một chuỗi bước). Hai ý cùng mã khi học sinh giải bằng cùng phương pháp, chỉ khác tên điểm, hình vẽ, mô hình (đường cao / nửa đường tròn / hai tiếp tuyến / dây vuông góc đường kính), hay hình thức (trắc nghiệm / tự luận). Những khác biệt đó ghi vào "bien_the", KHÔNG tạo mã mới. Ghi rõ mô hình vào bien_the (vd "hai đường cao", "hai tiếp tuyến cắt nhau", "đường kính phụ AK", "dây vuông góc đường kính").
- Chỉ được dùng mã trong "Danh mục" dưới đây. Ý thuần kiến thức NGOÀI chương IX (chỉ giải tam giác vuông / tỉ số lượng giác / hệ thức lượng chương IV; chỉ tính độ dài cung, diện tích hình quạt, hình vành khuyên, chứng minh hai tiếp tuyến cắt nhau / OM ⊥ AB thuần chương V không dùng góc nội tiếp hay tứ giác nội tiếp) ghi mã "NGOAI".
- Đọc CÁCH LÀM của từng mã rồi chọn mã khớp nhất với LỜI GIẢI của ý:
  · Nhận diện góc nội tiếp, cung bị chắn, đổi góc nội tiếp ↔ góc ở tâm ↔ số đo cung ⇒ IX-01.
  · Góc nội tiếp chắn nửa đường tròn = 90° hoặc chỉ ra hai góc nội tiếp cùng chắn một cung bằng nhau ở mức trực tiếp ⇒ IX-02.
  · Tính số đo góc kết hợp tam giác cân / tổng góc / góc ngoài / bài toán thực tế góc sút ⇒ IX-03.
  · Tâm, bán kính đường tròn ngoại tiếp tam giác vuông (R = 1/2 cạnh huyền, kể cả dùng Pythagore tìm cạnh huyền) ⇒ IX-04.
  · Bán kính ngoại tiếp / nội tiếp tam giác đều (R = a√3/3, r = a√3/6), tam giác thường (S = pr) ⇒ IX-05.
  · Nhận biết tứ giác nội tiếp (HCN, hình vuông, hình thang cân) hoặc tính góc trong tứ giác nội tiếp (tổng hai góc đối 180°) ⇒ IX-06.
  · Chứng minh 4 điểm cùng thuộc đường tròn / tứ giác nội tiếp bằng HAI TAM GIÁC VUÔNG CHUNG CẠNH HUYỀN (hai đỉnh kề cùng nhìn 1 cạnh dưới góc 90°, vd B, E, D, C từ 2 đường cao) ⇒ IX-07.
  · Chứng minh 4 điểm cùng thuộc đường tròn / tứ giác nội tiếp bằng TỔNG HAI GÓC ĐỐI BẰNG 180° (90° + 90° = 180°, vd hai tiếp tuyến A, B, O, C hoặc tứ giác AEHF, BHEK, CHDE) ⇒ IX-08.
  · Chứng minh 4 điểm không có sẵn góc vuông, hoặc chứng minh 5 điểm cùng thuộc một đường tròn ⇒ IX-09.
  · Bắc cầu góc (từ tứ giác nội tiếp + góc nội tiếp + cùng phụ/cùng bù) để chứng minh HAI GÓC BẰNG NHAU hoặc TIA PHÂN GIÁC ⇒ IX-10.
  · Đề hỏi trực tiếp chứng minh HAI TAM GIÁC ĐỒNG DẠNG (g-g) (kể cả suy tỉ lệ thức đơn giản hoặc AB·AC = 2AD·R ngay sau khi đã hỏi chứng minh đồng dạng) ⇒ IX-11.
  · Chứng minh HỆ THỨC TÍCH / BÌNH PHƯƠNG (AB·AC = AE·AS, MA² = MB·MC, IA·IB = IC·ID, OH·OA = R²...) mà HS phải tự chọn cặp tam giác đồng dạng (g-g) (hoặc ghép qua tích trung gian) ⇒ IX-12. (Lưu ý: hệ thức OH·OA = R² thuần tam giác vuông chương IV/V không dùng góc nội tiếp/tứ giác nội tiếp thì ghi bien_the "thuần Ch.V" hoặc NGOAI nếu cả ý không dùng Ch.IX; nếu trong bài hình tổng hợp dùng đồng dạng từ góc nội tiếp/tứ giác nội tiếp thì IX-12.)
  · Đổi trung tỉ từ hệ thức tích đã có để chứng minh tam giác đồng dạng (c-g-c) (khuôn ΔAED ∽ ΔABC) và suy cặp góc bằng nhau ⇒ IX-13.
  · Chứng minh HAI ĐƯỜNG THẲNG SONG SONG qua bắc cầu góc nội tiếp / tứ giác nội tiếp ⇒ IX-14.
  · Chứng minh VUÔNG GÓC (vd OA ⊥ EF, đường cao/trực tâm) hoặc chứng minh TIẾP TUYẾN MỚI nhờ góc nội tiếp / tứ giác nội tiếp ⇒ IX-15.
  · Chứng minh ĐOẠN BẰNG NHAU, TRUNG ĐIỂM, TAM GIÁC CÂN, ĐƯỜNG TRUNG TRỰC, TỨ GIÁC ĐẶC BIỆT (HBH, hình thoi, HCN) ⇒ IX-16.
  · Chứng minh HỆ THỨC TỔNG/HIỆU/TỈ SỐ ĐẶC BIỆT (tổng hai tích, tổng tỉ số AH/AD+..., Ptoleme, EA=EB+EC, tính diện tích theo R) ⇒ IX-17.
  · Chứng minh BA ĐIỂM THẲNG HÀNG ⇒ IX-18.
  · Chứng minh BA ĐƯỜNG THẲNG ĐỒNG QUY ⇒ IX-19.
  · Chứng minh ĐIỂM CỐ ĐỊNH / ĐƯỜNG THẲNG ĐI QUA ĐIỂM CỐ ĐỊNH / ĐẠI LƯỢNG KHÔNG ĐỔI / QUỸ TÍCH ⇒ IX-20.
  · CỰC TRỊ HÌNH HỌC (GTLN / GTNN diện tích, chu vi, độ dài, tổng/tích đoạn thẳng) ⇒ IX-21.
  · Bài 30: nhận dạng, tính góc, cạnh, diện tích đa giác đều ⇒ IX-22; phép quay ⇒ IX-23; chứng minh đa giác đều / thực tế Bài 30 ⇒ IX-24.

## Tách ý
- Bài hình tổng hợp nhiều ý a), b), c) hoặc 1), 2), 3): TÁCH TỪNG Ý. Nếu một ý ghép hai yêu cầu cùng chuỗi bước nhỏ (vd "chứng minh 4 điểm cùng thuộc đường tròn và chỉ rõ tâm") giữ 1 ý; nếu ghép hai mục tiêu khác hẳn phương pháp (vd "b) Chứng minh EA là tia phân giác ∠CEK và AB·AC = AE·AS") thì tách thành "b1" (IX-10) và "b2" (IX-12) để thống kê không bỏ sót kỹ thuật!
- Câu hỏi đơn không đánh nhãn ý ⇒ 1 ý với nhan = "".
- "tom_tat": tối đa 15 chữ, nói rõ ý đó chứng minh/tính gì (vd "4 điểm B,E,D,C cùng thuộc ĐT đk BC").

## Chấm mức (cho học sinh học lực trung bình–khá, lớp C)
- Mặc định lấy MỨC GỐC của mã. Chỉ đổi khi ý thật sự dễ/khó hơn chuẩn, và PHẢI ghi "ly_do_muc" (tối đa 15 chữ). Mức bằng mức gốc thì ly_do_muc = "".
- Trong bài hình tổng hợp Câu IV.2 đề thi vào 10 / CK2:
  · Ý a (4 điểm / tứ giác nội tiếp từ 2 góc vuông): thường là TH (IX-07, IX-08).
  · Ý b (hệ thức tích / đồng dạng / tia phân giác / song song / vuông góc): thường là VD (hoặc TH nếu chỉ 1 bước g-g rõ sẵn).
  · Ý c (thẳng hàng, đồng quy, cố định, quỹ tích, cực trị, hệ thức tổng phức tạp): VDC.
- Mức chỉ là NB, TH, VD, VDC.

## Danh mục (mã | mức gốc | tên | cách làm | dấu hiệu)
{DANH_MUC}

## Kiểm lại trước khi nộp
- Đủ MỌI câu trong dữ liệu (đúng "ma"), mỗi câu ít nhất một ý; mọi ý có mã thuộc danh mục hoặc "NGOAI".
- Ý phân vân giữa hai mã thì chọn một và ghi vào "ghi_chu" của câu (vd "phân vân IX-07/IX-08").

## Đầu ra
JSON đúng schema: {"cau": [{"ma": …, "y": [{"nhan","tom_tat","ma_dang","muc","bien_the","ly_do_muc"}], "ghi_chu": ""}], "ghi_chu": ""}.
Các cột "dang_cu", "muc_y_cu" trong dữ liệu là nhãn CŨ — chỉ để tham khảo, KHÔNG chép.

## Dữ liệu ({SO} câu, JSON)
'''


def ghi_schema(dm):
    mas = [d["ma"] for d in dm["dang"]] + ["NGOAI"]
    y = {"type": "object", "required": ["nhan", "tom_tat", "ma_dang", "muc", "bien_the", "ly_do_muc"],
         "properties": {"nhan": {"type": "string"}, "tom_tat": {"type": "string"},
                        "ma_dang": {"type": "string", "enum": mas},
                        "muc": {"type": "string", "enum": ["NB", "TH", "VD", "VDC"]},
                        "bien_the": {"type": "string"}, "ly_do_muc": {"type": "string"}}}
    schema = {"type": "object", "required": ["cau", "ghi_chu"],
              "properties": {"cau": {"type": "array", "items": {
                  "type": "object", "required": ["ma", "y", "ghi_chu"],
                  "properties": {"ma": {"type": "string"}, "y": {"type": "array", "minItems": 1, "items": y},
                                 "ghi_chu": {"type": "string"}}}},
                  "ghi_chu": {"type": "string"}}}
    SCHEMA.write_text(json.dumps(schema, ensure_ascii=False, indent=2) + "\n")


def main():
    dm = json.loads(KHUNG.read_text())["danh_muc_dang"]
    ghi_schema(dm)
    rows = json.loads(BANK.read_text())["rows"]
    lo = [rows[i:i + CO_LO] for i in range(0, len(rows), CO_LO)]
    tom = PROMPT.replace("{DANH_MUC}", bang_danh_muc(dm))
    for k, chunk in enumerate(lo, 1):
        data = [{"ma": r["ma"], "de": r["de"], "nguon": r["nguon"], "bai_sgk": r["bai"], "ghi_chu_tab": r.get("note", ""),
                 "dang_cu": r["dang"], "muc_y_cu": r["muc_y"]} for r in chunk]
        vid = f"{TIEN_TO}{k:02d}"
        viec = {"id": vid, "model": "gemini-4-hydrogen-medium",
                "prompt": tom.replace("{SO}", str(len(data))) + json.dumps(data, ensure_ascii=False, indent=1) + "\n",
                "files": [], "schema": str(SCHEMA.relative_to(REPO)), "timeout": "1200s",
                "meta": {"loai": "phan-dang-y", "chuong": "lop-9-hinh-hoc-09", "ma": [r["ma"] for r in chunk]}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        if "--thu" not in sys.argv:
            out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print(vid, len(data), "câu", len(viec["prompt"]), "kí tự")


if __name__ == "__main__":
    main()
