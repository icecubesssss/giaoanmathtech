#!/usr/bin/env python3
"""Sinh việc Gemini: DUYỆT BỔ SUNG phiếu 8C / 6C theo nhận xét Thầy 03/12/2026 (sau lượt 2).

Thầy nhắn (03/12, chiều):
  6C: nhiều khoảng trắng chưa lấp phiếu (⇒ đặt cổng kiểm soát khi duyệt); câu NB đọc chưa kĩ, phân dạng sai.
  8C: câu cần lên dòng, tiết kiệm không gian; check đề để HS đỡ hiểu nhầm; BTVN tách phiếu riêng; thiếu bài
      toán lời văn lập phân thức; nhẩm thử như HS đọc phiếu.
  Cả hai: nhiều câu điền khuyết không đúng mức độ; một số dạng không đúng trọng tâm VD; câu VD quan trọng
      lại không được luyện nhiều để thành thạo.

Lượt này KHÔNG chấm lại 16 ô (đã có ở viec_duyet_c_khoi68.py) mà soi 9 tiêu chí trên, trên BẢN HS
(khoảng trắng chỉ thấy ở bản HS) + bản GV (đáp án) + thuyết minh + bảng tần suất dạng đề Hà Nội.

Chạy:  python3 scripts/gemini/viec_duyet_bo_sung_c.py 8c   ⇒ storage/gemini/hang-doi/bs-8c-*.json
Thợ:   python3 scripts/gemini/tho.py --tien-to bs-8c- --song-song 3
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from viec_duyet_c_khoi68 import GOC, HANG_DOI, MODEL, MUC, REPO  # noqa: E402

SCHEMA = "scripts/gemini/schema/duyet-bo-sung-c.json"
TAN_SUAT = GOC / "tan-suat-dang-de.md"

NHAN_XET_THAY = """\
NHẬN XÉT CỦA THẦY (chủ trung tâm) sau khi tự xem phiếu — đây là các lỗi Thầy ĐÃ THẤY, bạn phải soát có hệ thống
để tìm HẾT các chỗ cùng loại, không chỉ chỗ Thầy nêu:
- 6C: "Có nhiều khoảng trắng chưa lấp phiếu" (ví dụ: dưới câu Điền Đ/S chỉ có 1 dòng mà để trắng nửa trang; trang
  chỉ còn tiêu đề Bài 8 nối cột rồi đẩy bảng sang trang sau). "Các câu NB đọc chưa kĩ, phân dạng sai."
- 8C: "Một số câu cần lên dòng, tiết kiệm không gian." "Cần check lại đề để HS đỡ bị hiểu nhầm (GV đỡ kêu)."
  "Check lại đề và nhẩm thử xem có vấn đề gì khi HS đọc phiếu không?" "BTVN tách ra thành phiếu riêng."
  "Thiếu bài tập cho phần bài toán lời văn lập phân thức đại số."
  Ví dụ trình bày lặp Thầy chụp: "Bài 3. Nối mỗi cặp phân thức ở Cột A với MTC đúng ở Cột B: a) 1/(2x) và 3/x²;
  b) …; c) …" RỒI lại kẻ bảng Cột A liệt kê đúng 3 cặp đó lần nữa ⇒ thừa, chỉ cần bảng.
- Cả hai lớp: "Có khá nhiều câu điền khuyết không đúng mức độ, hay một số dạng không đúng trọng tâm VD, các câu VD
  quan trọng lại không được luyện tập nhiều để thành thạo."
"""

TIEU_CHI = """\
9 TIÊU CHÍ (khoá JSON). Mỗi ô: Đạt / Chưa đạt / Không áp dụng + lỗi có VỊ TRÍ (trang bản HS, Bài số, ý).
1. khoang_trang — mở TỪNG ảnh trang bản HS (phieu-hs-trang-N.png hoặc trang-N.png). Ghi mọi chỗ: nửa trang trắng trở
   lên; khung/ô làm bài cao gấp ≥2 lần lời giải cần (so với lời giải trong bản GV); trang chỉ có tiêu đề bài rồi nội
   dung bị đẩy sang trang sau; trang cuối gần trắng. Ghi rõ "trang N, dưới Bài k, trắng khoảng x% trang".
   Chỗ trắng để HS làm bài vừa đủ (không quá 2 lần lời giải) thì KHÔNG phải lỗi.
2. trinh_bay_tiet_kiem — ý a) b) c) ngắn mỗi ý một dòng (nên gộp 2–4 ý một dòng); 4 phương án TN ngắn dàn 4 dòng
   (nên 1 dòng); đề liệt kê rồi bảng lặp lại; hộp/khung trang trí thừa; tiêu đề lặp.
3. de_hs_hieu_nham — đóng vai HS lớp C (trung bình–khá), đọc TỪNG đề bản HS và nhẩm làm thử. Ghi chỗ: không rõ đề
   bắt làm gì; thiếu điều kiện (ĐKXĐ, x nguyên, đơn vị); kí hiệu/thuật ngữ chưa học; câu nối cột/Đ-S có 2 đáp án;
   số liệu xấu khiến HS kẹt; đề tham chiếu "bài trên" mà không ghi số bài; lời văn dài rối.
4. nb_phan_dang — đọc KĨ từng câu NB: có đúng NB (1 bước) không; nhãn/tiêu đề dạng trên câu có khớp nội dung; câu xếp
   vào nhóm dạng nào và có đúng nhóm đó không; đề/đáp án NB có sai không (tự làm lại).
5. dien_khuyet_muc_do — liệt kê MỌI câu có ô điền khuyết (……, ô trống, "Bước 1: …"). Với mỗi câu: nó nằm ở nhóm
   nào (NB/TH/VD/ví dụ mẫu), HS thực sự phải nghĩ gì. Lỗi khi: điền khuyết ở bài TH/VD (biến bài thành NB);
   điền khuyết mà ô chỉ chép lại số có sẵn; bài được ghi sao/mức TH-VD nhưng thực chất HS chỉ điền 1 kết quả 1 bước.
6. vd_trong_tam — đối chiếu bảng tần suất (file tan-suat-dang-de.md, kỳ GK2/CK2 đúng lớp). Dạng VD có % đề cao mà
   phiếu không có/không luyện ⇒ lỗi; dạng VD phiếu dành nhiều phút nhưng tần suất thấp hoặc không thấy trong bảng ⇒
   lỗi "lạc trọng tâm" (ghi rõ % để Thầy cân).
7. vd_luyen_du — dạng VD quan trọng (tần suất ≥ 30%) phải có ví dụ mẫu + ≥ 2 bài cùng dạng (tính cả BTVN), số liệu
   khác nhau. Dạng chỉ có 1 bài ⇒ "Thiếu luyện".
8. thieu_dang — dạng trọng tâm của bài học (theo SGK KNTT + đề thi) bị thiếu hẳn. Đặc biệt soát BÀI TOÁN LỜI VĂN /
   THỰC TẾ của bài (8C ch.VI: viết phân thức biểu thị đại lượng — thời gian = quãng đường/vận tốc, năng suất…;
   8C ch.VII: giải bài toán bằng cách lập PT, hàm số thực tế; 6C: hai bài toán về phân số, tỉ số %, mua bán).
9. btvn_tach_rieng — BTVN đang nằm cuối phiếu học hay đã tách thành phiếu/trang riêng có tiêu đề BTVN riêng.
   Thầy muốn TÁCH RIÊNG ⇒ dính cuối phiếu = Chưa đạt (mức vừa).
bang_dang_vd: mỗi dạng VD (và dạng TH trọng tâm) một dòng: tần suất trích bảng, số ví dụ, số bài trên lớp, số bài
BTVN, đánh giá.
"""


def prompt(lop, ma, loai, ten, files):
    rieng = {
        "phieu": "PHIẾU HỌC 90′. phieu-hs = bản phát cho HS (soi khoảng trắng, trình bày, đọc như HS). "
                 "dap-an-gv = bản GV có lời giải (dùng để biết lời giải dài bao nhiêu, đáp án). "
                 "thuyet-minh.txt = thuyết minh chương (biết phiếu này dạy dạng nào).",
        "kt": "ĐỀ KIỂM TRA 45′. Chỉ soát: khoang_trang, trinh_bay_tiet_kiem, de_hs_hieu_nham, nb_phan_dang (câu NB của đề), "
              "dien_khuyet_muc_do, vd_trong_tam (câu VD có đúng dạng hay ra không). vd_luyen_du, thieu_dang, "
              "btvn_tach_rieng ⇒ 'Không áp dụng'. bang_dang_vd: các câu VD của đề.",
        "tm": "THUYẾT MINH CHƯƠNG. Chấm ở cấp CHƯƠNG: vd_trong_tam, vd_luyen_du, thieu_dang (dạng trọng tâm của chương có "
              "được phân bổ đủ buổi/bài không), nb_phan_dang (TM phân dạng NB có sai không), dien_khuyet_muc_do (TM có "
              "quy định điền khuyết sai mức không). khoang_trang, trinh_bay_tiet_kiem, de_hs_hieu_nham ⇒ 'Không áp dụng' "
              "trừ khi TM có đề in sẵn. bang_dang_vd: MỌI dạng của chương, cộng số bài cả chương.",
    }[loai]
    return f"""Bạn là NGƯỜI DUYỆT học liệu Toán (lớp {lop}), lượt soát BỔ SUNG theo nhận xét của Thầy.
Mục: [{ma}] {ten}.
{rieng}
File trong thư mục làm việc (KHÔNG chạy lệnh, chỉ đọc file): {", ".join(files)}.
Ảnh trang *.png là nguồn chính (thấy khoảng trắng, bố cục, công thức); .txt chỉ để tìm nhanh.

{NHAN_XET_THAY}
{TIEU_CHI}
YÊU CẦU:
- Mỗi lỗi phải có vị trí tìm ra ngay (trang bản HS + Bài/ý). Không nhận xét chung chung. Không bịa — không chắc ⇒ nghi_ngo.
- Đủ hết các chỗ cùng loại (ví dụ khoảng trắng: liệt kê mọi trang có), nhưng gộp các chỗ giống hệt nhau trong
  cùng một lỗi ("trang 3, 5, 7: …").
- Tiếng Việt, ngắn, giọng người duyệt chuyên môn. Trả JSON đúng schema.
"""


def main() -> int:
    lop = (sys.argv[1:] or ["8c"])[0]
    cfg = MUC[lop]
    n = 0
    for ma, loai, tm, ten, _ in cfg["ds"]:
        d = GOC / lop / ma
        pdfs = sorted(d.glob("*.pdf"))
        if not pdfs:
            print(f"! thiếu file: {d.relative_to(REPO)}")
            continue
        files = [str(p.relative_to(REPO)) for p in pdfs]
        if tm and (GOC / lop / tm / "thuyet-minh.txt").exists():
            files.append(str((GOC / lop / tm / "thuyet-minh.txt").relative_to(REPO)))
        files.append(str(TAN_SUAT.relative_to(REPO)))
        viec = {
            "id": f"bs-{lop}-{ma.replace('.', '-')}",
            "model": MODEL,
            "prompt": prompt(cfg["lop"], ma, loai, ten, [Path(f).name for f in files]),
            "files": files,
            "render": True,
            "dpi": 100,
            "schema": SCHEMA,
            "timeout": "1200s",
        }
        (HANG_DOI / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        n += 1
        print(f"+ {viec['id']}: {len(files)} file")
    print(f"Đã ghi {n} việc")
    return 0


if __name__ == "__main__":
    sys.exit(main())
