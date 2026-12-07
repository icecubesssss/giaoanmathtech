#!/usr/bin/env python3
"""4 việc Trưởng phòng Gemini Neon (gemini-4-neon-high) duyệt sau cùng toàn bộ 12 đề CK1 Toán 5 & 9 theo Công văn 6950.

    .venv/bin/python scripts/gemini/viec_duyet_neon_6950.py
    .venv/bin/python scripts/gemini/tho.py --tien-to duyet-neon-6950- --song-song 2 --tu-duyet
"""
import argparse
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HANG_DOI = REPO / "storage/gemini/hang-doi"

GROUPS = {
    "lop5-on": {
        "pham_vi": "Lớp 5 — 3 đề Ôn tập CK1 (on1, on2, on3)",
        "seeds_dir": "inputs/seeds/lop-5/de-cuoi-ki-1",
        "out_dir": "outputs/lop-5/de-cuoi-ki-1",
        "slugs": [
            ("de-on-tap-cuoi-ki-1-so-1", "ma-tran-va-dap-an-on-tap-so-1"),
            ("de-on-tap-cuoi-ki-1-so-2", "ma-tran-va-dap-an-on-tap-so-2"),
            ("de-on-tap-cuoi-ki-1-so-3", "ma-tran-va-dap-an-on-tap-so-3"),
        ],
        "extra_note": "Kiểm tra riêng Lớp 5: Phần I 4,0đ (8 câu × 0,5đ, ĐỦ 5 TN + 2 Điền khuyết + 1 Đúng-Sai); Phần II 6,0đ (ĐÚNG 4 bài tự luận); tỉ lệ nhận thức ĐÚNG 50% M1 (5,0đ) – 30% M2 (3,0đ) – 20% M3 (2,0đ); 40 phút; phạm vi gồm Phân số, Hỗn số, STP, Đổi diện tích (ha, km², m²), Tam giác, Hình thang, Đường tròn (KHÔNG có câu thời gian giờ/phút hay câu lớp khác); mỗi đề HS gọn 4 trang.",
    },
    "lop5-ct": {
        "pham_vi": "Lớp 5 — 3 đề Kiểm tra Chính thức CK1 (ct1, ct2, ct3)",
        "seeds_dir": "inputs/seeds/lop-5/de-cuoi-ki-1",
        "out_dir": "outputs/lop-5/de-cuoi-ki-1",
        "slugs": [
            ("de-kiem-tra-cuoi-ki-1-de-1", "ma-tran-va-dap-an-cuoi-ki-1-de-1"),
            ("de-kiem-tra-cuoi-ki-1-de-2", "ma-tran-va-dap-an-cuoi-ki-1-de-2"),
            ("de-kiem-tra-cuoi-ki-1-de-3", "ma-tran-va-dap-an-cuoi-ki-1-de-3"),
        ],
        "extra_note": "Kiểm tra riêng Lớp 5: Phần I 4,0đ (8 câu × 0,5đ, ĐỦ 5 TN + 2 Điền khuyết + 1 Đúng-Sai); Phần II 6,0đ (ĐÚNG 4 bài tự luận); tỉ lệ nhận thức ĐÚNG 50% M1 (5,0đ) – 30% M2 (3,0đ) – 20% M3 (2,0đ); 40 phút; phạm vi gồm Phân số, Hỗn số, STP, Đổi diện tích (ha, km², m²), Tam giác, Hình thang, Đường tròn; mỗi đề HS gọn 4 trang; Đề 1 khớp 100% với Ma trận-Đáp án 1.",
    },
    "lop9-on": {
        "pham_vi": "Lớp 9 — 3 đề Ôn tập CK1 (on1, on2, on3)",
        "seeds_dir": "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1",
        "out_dir": "outputs/lop-9/de-on-tap-cuoi-ki-1",
        "slugs": [
            ("de-on-tap-cuoi-ki-1-so-1", "ma-tran-va-dap-an-on-tap-ck1-so-1"),
            ("de-on-tap-cuoi-ki-1-so-2", "ma-tran-va-dap-an-on-tap-ck1-so-2"),
            ("de-on-tap-cuoi-ki-1-so-3", "ma-tran-va-dap-an-on-tap-ck1-so-3"),
        ],
        "extra_note": "Kiểm tra riêng Lớp 9: Tự luận 100%, 90 phút (tổng phút ma trận <= 90'); ĐÚNG 5 câu – 11 ý theo CV 6950 (Câu I: 3 ý 2,0đ [0,5+1,0+0,5]; Câu II: 2 ý 3,0đ [1,0+2,0]; Câu III Hình thực tiễn: 2 ý 1,5đ [0,5 NB + 1,0 VD]; Câu IV Hình phẳng: 3 ý 3,0đ [1,0+1,0+1,0, ý 3 thẳng hàng/đồng quy]; Câu V BĐT/GTLN-GTNN: 1 ý 0,5đ); KHÔNG có căn dạng số, KHÔNG có \\Leftrightarrow, KHÔNG dùng hệ thức lượng trực tiếp, KHÔNG dùng kiến thức HK2 (góc nội tiếp, tứ giác nội tiếp); mỗi đề HS gọn ĐÚNG 2 trang.",
    },
    "lop9-ct": {
        "pham_vi": "Lớp 9 — 3 đề Kiểm tra Chính thức CK1 (ct1, ct2, ct3)",
        "seeds_dir": "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1",
        "out_dir": "outputs/lop-9/de-on-tap-cuoi-ki-1",
        "slugs": [
            ("de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1", "ma-tran-va-dap-an-ck1-chinh-thuc-so-1"),
            ("de-kiem-tra-cuoi-ki-1-chinh-thuc-so-2", "ma-tran-va-dap-an-ck1-chinh-thuc-so-2"),
            ("de-kiem-tra-cuoi-ki-1-chinh-thuc-so-3", "ma-tran-va-dap-an-ck1-chinh-thuc-so-3"),
        ],
        "extra_note": "Kiểm tra riêng Lớp 9: Tự luận 100%, 90 phút (tổng phút ma trận <= 90'); ĐÚNG 5 câu – 11 ý theo CV 6950 (Câu I: 3 ý 2,0đ; Câu II: 2 ý 3,0đ; Câu III Hình thực tiễn: 2 ý 1,5đ; Câu IV Hình phẳng: 3 ý 3,0đ [ý 3 thẳng hàng/đồng quy]; Câu V: 1 ý 0,5đ); KHÔNG có căn dạng số, KHÔNG \\Leftrightarrow, KHÔNG hệ thức lượng trực tiếp, KHÔNG kiến thức HK2; mỗi đề HS gọn ĐÚNG 2 trang.",
    },
}

MAU = r"""Bạn là **Trưởng phòng Chuyên môn (Gemini Neon)** duyệt lần cuối trước khi phát hành cho **{pham_vi}**.
Hãy đối chiếu nghiêm ngặt bộ đề & ma trận-đáp án đã build với **Công văn 6950/SGDĐT-GDTrH-GDTH** (file `document-trang-*.png` trong thư mục làm việc).

Tài liệu trong thư mục làm việc:
- `document-trang-*.png` + `document.txt`: Công văn 6950 (Phụ lục I cho Lớp 5, Phụ lục II mục B cho Lớp 9).
- 3 file JSON đề (`de-*.json`) + 3 file JSON ma trận-đáp án (`ma-tran-*.json`).
- Ảnh trang PDF đã build (`*-Phieu-HS-trang-*.png` và `*-Dap-an-GV-trang-*.png`) — **BẮT BUỘC MỞ XEM TỪNG TRANG ẢNH** để kiểm tra bố cục, hình vẽ TikZ, ngắt trang, nhãn đè chữ, lỗi rớt điểm `(0,25đ)`.

YÊU CẦU DUYỆT BẮT BUỘC:
{extra_note}

CHECKLIST 5 HẠNG MỤC (thiếu/sai 1 hạng mục nghiêm trọng -> ghi vào `loi_chan` và đặt `dat = false`):
1. **Khớp 100% CV 6950:** Số câu, số ý, hình thức câu hỏi, tỉ lệ mức độ, phạm vi kiến thức, thời gian làm bài.
2. **Toán học & đáp án 100% chính xác:** Tự tính lại mọi đáp án, mọi phép tính, mọi phương án trắc nghiệm (không được có 2 phương án cùng đúng), điều kiện xác định, kết luận, tổng điểm thành phần từng ý = đúng điểm ghi trên đề = tổng 10,0đ.
3. **Luật trình bày & phạm vi:** Không dấu `\Leftrightarrow`, không dùng hệ thức lượng trực tiếp, không kiến thức HK2, không xưng "em" trong đề, escape `\%`, `\&`.
4. **Đồng bộ Đề ↔ Ma trận ↔ Đáp án:** Đề HS và file Ma trận–Đáp án khớp từng câu, từng đáp số, từng mức điểm; không trùng câu giữa các đề.
5. **Soi mắt ảnh PDF:** Kiểm tra từng trang `*-Phieu-HS-trang-*.png` và `*-Dap-an-GV-trang-*.png`: hình TikZ vẽ đúng quan hệ/số đo, không đè chữ/nhãn, không trang trắng, không rớt dòng vô lý, đúng số trang mục tiêu.

Chỉ đánh `dat: true` khi `loi_chan` RỖNG (`[]`) và cả 3 đề trong nhóm đều đạt mọi mục `kiem_tra_6950`. Trả kết quả đúng JSON schema.
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nhom", nargs="*", choices=list(GROUPS), default=list(GROUPS))
    ap.add_argument("--hau-to", default="", help="ví dụ -lan2 khi duyệt lại")
    a = ap.parse_args()

    HANG_DOI.mkdir(parents=True, exist_ok=True)
    for key in a.nhom:
        cfg = GROUPS[key]
        files = ["document.pdf"]
        for de_slug, mt_slug in cfg["slugs"]:
            files.append(f"{cfg['seeds_dir']}/{de_slug}.json")
            files.append(f"{cfg['seeds_dir']}/{mt_slug}.json")
            de_pdfs = sorted((REPO / cfg["out_dir"] / de_slug).glob("*-Phieu-HS.pdf"))
            mt_pdfs = sorted((REPO / cfg["out_dir"] / mt_slug).glob("*-Dap-an-GV.pdf"))
            assert de_pdfs, f"Thiếu PDF HS cho {de_slug}"
            assert mt_pdfs, f"Thiếu PDF Đáp án GV cho {mt_slug}"
            files.append(str(de_pdfs[0].relative_to(REPO)))
            files.append(str(mt_pdfs[0].relative_to(REPO)))
        viec = {
            "id": f"duyet-neon-6950-{key}{a.hau_to}",
            "model": "gemini-4-neon-high",
            "prompt": MAU.format(pham_vi=cfg["pham_vi"], extra_note=cfg["extra_note"]),
            "files": files,
            "render": True,
            "dpi": 90,
            "schema": "scripts/gemini/schema/duyet-neon-6950.json",
            "timeout": "1500s",
            "meta": {"loai": "duyet-neon-6950", "nhom": key},
        }
        (HANG_DOI / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"ghi {viec['id']}: {len(files)} file")


if __name__ == "__main__":
    main()
