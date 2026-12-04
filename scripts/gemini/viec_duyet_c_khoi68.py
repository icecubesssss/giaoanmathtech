#!/usr/bin/env python3
"""Sinh việc Gemini: DUYỆT LƯỢT 2 phiếu 8C (TrinhTT) và 6C (NhungVH).

Thầy giao 03/12/2026: soi lỗi duyệt các phiếu khối 8 và khối 6 trên sheet
"Bảng theo dõi tiến độ học liệu - Level C" (1ucQH5…), tab
"TrinhTT- Checklist duyệt phiếu chi tiết 8C" và "NhungVH - Checklist duyệt phiếu chi tiết 6C".
Chuẩn duyệt (Thầy chốt): 16 ô checklist lượt 2 + luật dựng phiếu 30/11 (docs/luat-dung-phieu.md).
Kết quả: Thầy xem bảng lỗi trước, rồi mới ghi cột AA–AY.

Phiếu do người khác dựng, repo KHÔNG có seed ⇒ duyệt trên PDF tải từ Drive về
storage/gemini/duyet-c/<lop>/<ma>/ (dap-an-gv.pdf đã chứa đề + lời giải; thuyet-minh.pdf).

Chạy:  python3 scripts/gemini/viec_duyet_c_khoi68.py [8c|6c]  ⇒ ghi việc vào storage/gemini/hang-doi/
Thợ:   python3 scripts/gemini/tho.py --tien-to duyet-8c- --song-song 3
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
GOC = REPO / "storage" / "gemini" / "duyet-c"
HANG_DOI = REPO / "storage" / "gemini" / "hang-doi"
MODEL = "gemini-4-hydrogen-medium"
SCHEMA = "scripts/gemini/schema/duyet-phieu-c.json"

# ma -> (loại, tên trên sheet, ghi chú tự duyệt lượt 1 — để thợ KIỂM CHỨNG lời tự khai)
MUC = {
    "8c": dict(lop="Toán 8 (THCS), tầng C — người làm: TrinhTT", ds=[
        ("p6.1", "phieu", "tm-6", "Phiếu 1 - Tuần 24 - Phân thức đại số và tính chất cơ bản",
         "thêm Mở màn & KT nền 5′; đủ 5 hình thức câu hỏi; bỏ VD mẫu ở mục VD → thay bằng quy trình giải; thêm ý tìm x để A=k"),
        ("p6.2", "phieu", "tm-6", "Phiếu 2 - Tuần 25 - Phép cộng và phép trừ phân thức đại số",
         "thêm Mở màn & KT bài cũ 5′; đủ 5 hình thức; bỏ VD mẫu ở mục VD → thay bằng quy trình giải; BTVN P9 rút gọn về (x-2)/(x+2)"),
        ("p6.3", "phieu", "tm-6", "Phiếu 3 - Tuần 26 - Phép nhân và phép chia phân thức đại số",
         "NB kiến thức cũ = phân tích nhân tử bằng HĐT bậc 2; bổ sung ĐKXĐ ở đề P7–P8; bỏ VD mẫu ở mục VD"),
        ("p6.4", "phieu", "tm-6", "Phiếu 4 - Tuần 27 - Luyện tập chung và ôn tập chương VI",
         "sửa 2 bài VD (P9 P=(x-3)/(x-1); BTVN P9 P=(x+1)/(x+2), x=1); nâng đủ ca 90′ (15 NB / 4 TH / 1 VD = 58,5′)"),
        ("kt-6", "kt", "tm-6", "Đề kiểm tra Chương VI (Tuần 28 - 45 phút)",
         "Câu 2 (3x-2)/(x+4); Bài 3a A=(x+4)/(x-3) tại x=4 → A=8, P=-3/(x+4), x=-1, P∈Z → {-7;-5;-1} loại x=-3"),
        ("tm-6", "tm", None, "Thuyết minh chương VI – Phân thức đại số",
         "đồng bộ 5 ca Tuần 24–28 (4 phiếu 90′ chuẩn 40-40-20 + Buổi 5 KT 45′)"),
        ("p7.1", "phieu", "tm-7", "Phiếu 1 - Tuần 29 - PT bậc nhất một ẩn và Lập PT", "100% đề 2024–2026; Mở màn 5′; đủ 5 hình thức"),
        ("p7.2", "phieu", "tm-7", "Phiếu 2 - Tuần 30 - Hàm số, đồ thị và Hàm số bậc nhất", "100% đề 2024–2026; Mở màn 5′; hình TikZ Oxy"),
        ("p7.3", "phieu", "tm-7", "Phiếu 3 - Tuần 31 - Hệ số góc của đường thẳng", "100% đề 2024–2026; Mở màn 5′"),
        ("p7.4", "phieu", "tm-7", "Phiếu 4 - Tuần 32 - Luyện tập chung và Ôn tập Chương VII", "100% đề 2024–2026; Mở màn 5′"),
        ("kt-7", "kt", "tm-7", "Đề kiểm tra Chương VII (Tuần 33 - 45 phút)", "8 TN + 3 TL (45 phút), kèm Ma trận–Đáp án"),
        ("tm-7", "tm", None, "Thuyết minh chương VII – PT bậc nhất và Hàm số bậc nhất",
         "5 buổi Tuần 29–33, rate gốc 40-40-20, 100% nguồn đề 2024–2026"),
    ]),
    "6c": dict(lop="Toán 6 (THCS), tầng C — người làm: NhungVH", ds=[
        (f"p6.{i}", "phieu", "tm-6", t, "Đã soát lỗi") for i, t in enumerate([
            "Mở rộng phân số. Phân số bằng nhau", "So sánh phân số. Hỗn số dương", "Phép cộng và phép trừ phân số",
            "Luyện cộng, trừ phân số. Tìm x", "Phép nhân và phép chia phân số", "Luyện nhân, chia phân số. Tính hợp lí",
            "Hai bài toán về phân số", "Luyện tập chương VI"], 1)
    ] + [("kt-6", "kt", "tm-6", "Kiểm tra chương VI", "Đã soát lỗi"), ("tm-6", "tm", None, "Thuyết minh chương VI – Phân số", "")]
      + [(f"p7.{i}", "phieu", "tm-7", t, "Đã soát lỗi") for i, t in enumerate([
            "Số thập phân", "Tính toán với số thập phân", "Làm tròn và ước lượng",
            "Một số bài toán về tỉ số và tỉ số phần trăm", "Luyện tập chương VII"], 1)]
      + [("kt-7", "kt", "tm-7", "Kiểm tra chương VII", "Đã soát lỗi"), ("tm-7", "tm", None, "Thuyết minh chương VII – Số thập phân", "")]),
}

TIEU_CHI = """\
16 Ô TIÊU CHÍ LƯỢT 2 (khoá JSON → nghĩa). Mỗi ô: "Đạt" / "Chưa đạt" / "Không áp dụng" + lỗi cụ thể (bài nào, ở đâu, sai gì, đề xuất sửa).
Ô "Chưa đạt" BẮT BUỘC có ít nhất 1 lỗi. Ô "Đạt" để loi = [].
- lt_dung_sgk: Lý thuyết / Kiến thức cần nhớ đúng kiến thức như SGK Kết nối tri thức trình bày (định nghĩa, quy tắc, kí hiệu, điều kiện). Không thêm kiến thức SGK không có, không dùng kiến thức chưa học tới tuần đó.
- lt_hinh_minh_hoa: Có hình minh hoạ cho lý thuyết (CHỈ bài hình học). Phiếu đại số ⇒ "Không áp dụng" (trừ khi lý thuyết cần đồ thị/trục số mà thiếu).
- mo_man: Mở màn đúng quy trình: ~5′, nêu mục tiêu/bài toán gợi động cơ gắn với bài học hoặc đề thi, kiểm tra nhanh kiến thức nền liên quan trực tiếp tới bài. Đề kiểm tra ⇒ "Không áp dụng".
- vd_dung_muc: Bài Vận dụng đúng mức VD (HS phải tự phối hợp nhiều bước, không phải bài 1 bước). Không phải TH đội lốt VD, không quá VDC với lớp C.
- vd_de_thi: Bài VD thuộc dạng THƯỜNG GẶP trong đề GK/CK/kiểm tra lớp đó ở Hà Nội. Nếu không chắc ⇒ ghi vào nghi_ngo, đừng đánh Chưa đạt.
- vd_thoi_gian: Tổng thời gian VD hợp lý với quỹ phút (VD 12′/câu trên lớp, 10,4′/câu BTVN, ví dụ VD 8′).
- th_dung_muc: Bài Thông hiểu trong nội dung đúng mức TH (áp dụng trực tiếp quy tắc vừa học, vài bước).
- th_thoi_gian: Thời gian TH hợp lý (TH 6′/câu trên lớp, 5,2′/câu BTVN, ví dụ TH 4′).
- thvd_dung_muc: Bài TH tách/ghép từ bài VD (ý TH của một đề VD) đúng mức TH.
- thvd_thoi_gian: Thời gian các bài đó hợp lý.
- thvd_tach_hop_ly: Tách hợp lý: bài TH tách ra là BÀI RIÊNG, ghi đủ giả thiết, đặt ở nhóm TH; bài VD gốc đứng ở nhóm VD, không chia ý a) b) dẫn bước ngay trong bài. Không có bài nào kiểu này ⇒ "Không áp dụng".
- nb_dung_muc: Bài Nhận biết kiến thức trong nội dung đúng mức NB (một bước, nhắc/ôn kiến thức vừa học), đứng riêng, không phải bước cắt ra từ bài TH/VD.
- nb_so_cau_thoi_gian: Số câu NB và thời gian NB hợp lý (NB 1,5′/câu trên lớp, 1,3′/câu BTVN), không lặp ý.
- nbcu_dung_muc: Bài Nhận biết kiến thức CŨ (bài trước / lớp dưới) đúng mức NB.
- nbcu_so_cau_thoi_gian: Số câu / thời gian NB kiến thức cũ hợp lý (chỉ hỏi khi thật cần).
- nbcu_du_kien_thuc: Kiến thức cũ được ôn ĐÚNG và ĐỦ cái mà bài TH/VD của phiếu sẽ dùng (không thừa, không thiếu).
Đề kiểm tra: chấm theo ma trận đề (mức từng câu, tỉ lệ, 45′); các ô không có trong đề (mở màn, TH ghép VD, NB cũ…) ⇒ "Không áp dụng".
"""

KHUNG_GIO = """\
KHUNG GIỜ LỚP 6/8 TẦNG C (config/tier_spec.json): ca 90′ = giảng/ví dụ 25′ + HS luyện trên lớp 55′ + nghỉ 10′; BTVN 40′.
Phút/câu: ví dụ NB 1 · TH 4 · VD 8 | trên lớp NB 1,5 · TH 6 · VD 12 | BTVN NB 1,3 · TH 5,2 · VD 10,4.
Tỉ lệ mốc NB-TH-VD = 40-40-20 (tính theo SỐ PHÚT hoặc số câu quy đổi, ghi rõ cách đếm). Lệch quá ±10 điểm ⇒ cảnh báo, ghi vào ô thời gian tương ứng.
Câu trắc nghiệm/Đúng-Sai/nối cột có nhiều ý: mỗi ý a), b), c) tính là 1 câu NB.
"""


def luat_30_11() -> str:
    return (REPO / "docs" / "luat-dung-phieu.md").read_text()


def prompt_phieu(lop, ma, loai, ten, tu_khai, files):
    viec_rieng = {
        "phieu": "PHIẾU HỌC TRÊN LỚP (một ca 90′). File dap-an-gv = sổ tay GV, có đủ đề + lời giải + BTVN. "
                 "File thuyet-minh = thuyết minh cả chương (tìm đúng buổi/tuần của phiếu này để đối chiếu số câu, dạng, phút).",
        "kt": "ĐỀ KIỂM TRA CHƯƠNG 45′ (đứng ngoài luật 30/11 về thứ tự — xếp như đề thi). "
              "Soát: đề khớp ma trận (mức từng câu, điểm, tổng 10đ), đủ thời gian 45′ cho HS lớp C, đáp án/HDC đúng, "
              "không trùng số liệu với phiếu học trong chương (nếu thấy). luat_30_11 ⇒ 'Không áp dụng'.",
        "tm": "THUYẾT MINH CHƯƠNG. Soát: mỗi buổi có quỹ phút khớp khung 90′ (25/55/BTVN 40), tỉ lệ 40-40-20 từng buổi, "
              "mỗi dòng một mức (không dòng gộp 'TH2+VD1'), dạng VD có ví dụ, nguồn đề ghi rõ, kiến thức đúng tuần (không dùng "
              "kiến thức chưa học), khai luat_30_11. Các ô tiêu chí phiếu ⇒ 'Không áp dụng' trừ khi TM sai ở đó (ví dụ TM xếp "
              "NB/TH/VD sai mức ⇒ ghi vào ô mức tương ứng). dap_so ⇒ [] nếu TM không có đáp số. dem_cau: ghi tổng cả chương.",
    }[loai]
    return f"""Bạn là NGƯỜI DUYỆT LƯỢT 2 học liệu Toán cho trung tâm (lớp {lop}).
Mục duyệt: [{ma}] {ten}.
{viec_rieng}

File trong thư mục làm việc (KHÔNG chạy lệnh, chỉ đọc file): {", ".join(files)}.
Ảnh trang (*-trang-N.png) là nguồn chính để đọc công thức; file .txt chỉ để tìm nhanh (công thức trong .txt có thể vỡ dòng).

Người làm tự khai ở lượt 1: "{tu_khai}". ĐỪNG tin lời tự khai — kiểm chứng trên PDF.

{TIEU_CHI}
{KHUNG_GIO}
LUẬT DỰNG PHIẾU 30/11 (Thầy chốt; áp cho phiếu học, KHÔNG áp cho đề kiểm tra). Chấm vào ô "luat_30_11": vi phạm nào cũng ghi
thành 1 lỗi riêng (thứ tự NB→TH→VD trên cả phiếu, mỗi bài một mức, TH/VD chỉ đề — không gợi ý/không chia ý dẫn bước/không
điền khuyết, điền khuyết chỉ ở ví dụ mẫu, dạng VD phải có ví dụ mẫu đặt trước nhóm bài VD, BTVN cùng thứ tự):
---
{luat_30_11()}
---

ĐÁP SỐ: tự giải lại ĐỘC LẬP MỌI bài/ý có đáp số (trên lớp + BTVN + ví dụ), so với đáp án GV, ghi vào dap_so
(khop=false nếu lệch, kể cả sai ĐKXĐ, thiếu nghiệm, thiếu ước âm, quên loại giá trị). Đề sai/không giải được cũng ghi.
Ngoài ra ghi loi_trinh_bay: lỗi chính tả, công thức vỡ, kí hiệu sai, văn nói, "⇔" lạm dụng, câu "Vậy" thiếu, hình sai, trang trắng lớn.

HAI CHỖ HAY SÓT — soát riêng từng câu:
(a) Câu NB nào thực chất là MỘT BƯỚC của bài TH/VD phía sau (ví dụ NB "tách phần nguyên" trong khi bài VD cần đúng bước đó)
    ⇒ lỗi luat_30_11 §2 "không cắt bước của bài TH/VD thành câu NB".
(b) Mỗi Ví dụ mẫu phải là bài giải mẫu có ≥ 2 ô điền khuyết, câu "Vậy …" có ô; ví dụ không có ô nào ⇒ lỗi luat_30_11 §5.
    Ví dụ đặt ở nhóm NB trong khi nhóm VD thiếu ví dụ ⇒ cũng ghi.

YÊU CẦU CHẤT LƯỢNG:
- Mỗi lỗi phải chỉ được VỊ TRÍ cụ thể (mục, Bài số, ý) để người làm tìm ra ngay. Không nhận xét chung chung.
- Không bịa lỗi. Chỗ không chắc ⇒ nghi_ngo.
- ket_luan_chung = "Chưa đạt" nếu có bất kỳ đáp số sai, hoặc bất kỳ lỗi mức "nặng".
- Viết tiếng Việt, ngắn gọn, giọng người duyệt chuyên môn. Trả về JSON đúng schema.
"""


def main() -> int:
    lops = sys.argv[1:] or ["8c"]
    HANG_DOI.mkdir(parents=True, exist_ok=True)
    n = 0
    for lop in lops:
        cfg = MUC[lop]
        for ma, loai, tm, ten, tu_khai in cfg["ds"]:
            thu_muc = GOC / lop / ma
            pdfs = sorted(thu_muc.glob("*.pdf"))
            if not pdfs:
                print(f"! thiếu file: {thu_muc.relative_to(REPO)}")
                continue
            if loai == "phieu" and (thu_muc / "dap-an-gv.pdf").exists():
                pdfs = [p for p in pdfs if p.name != "phieu-hs.pdf"]  # bản GV đã đủ đề (chỉ có bản HS ⇒ dùng HS)
            files = [str(p.relative_to(REPO)) for p in pdfs]
            if tm:
                tm_txt = GOC / lop / tm / "thuyet-minh.txt"
                if tm_txt.exists():
                    files.append(str(tm_txt.relative_to(REPO)))
            ten_file = [Path(f).name for f in files]
            viec = {
                "id": f"duyet-{lop}-{ma.replace('.', '-')}",
                "model": MODEL,
                "prompt": prompt_phieu(cfg["lop"], ma, loai, ten, tu_khai, ten_file),
                "files": files,
                "render": True,
                "dpi": 110,
                "schema": SCHEMA,
                "timeout": "1200s",
            }
            (HANG_DOI / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
            n += 1
            print(f"+ {viec['id']}: {len(files)} file")
    print(f"Đã ghi {n} việc vào {HANG_DOI.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
