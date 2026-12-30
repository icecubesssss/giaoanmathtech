#!/usr/bin/env python3
"""Giao Gemini soát lỗi một phiếu chuyên đề ôn vào 10 lớp 9C (30/12/2026).

    .venv/bin/python scripts/viec_soat_cd_vao10_3012.py <N> [hau_to]
    → storage/gemini/hang-doi/cd<N>-soat-3012<hau_to>.json
    python3 scripts/gemini/tho.py --mot cd<N>-soat-3012<hau_to> --tu-duyet

Gói giao: seed JSON, file đề gốc (de-goc.md: đề ngân hàng từng bài + tên ảnh), ảnh trang đề gốc,
PDF HS/BTVN/GV (tho.py render 80 dpi). Gemini trả danh sách lỗi dạng thay chuỗi (cu → moi).
Claude soát lại từng lỗi rồi mới áp bằng scripts/ap_soat_cd_vao10_3012.py.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LOPC = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
OUT = REPO / "outputs/lop-9/on-thi-vao-10/lop-c"
NH = REPO / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json"
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/soat-cd-vao10-3012.json"

P = r'''Bạn là giáo viên Toán THCS dày kinh nghiệm, SOÁT LỖI một phiếu chuyên đề ôn thi vào lớp 10 Hà Nội (lớp 9, SGK Kết nối tri thức, học sinh trung bình). KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file.

## File
- {seed}: seed JSON của phiếu. Các khối cần soát: "opener"/"noted"/"para" (trường "text", có "Ví dụ k." ở noted), "problem" (trường "statement", "solution", có thể có "figure"/"hints"). Trong lời giải: [[br]] = xuống dòng; [[fill:…]] = chỗ khoét cho học sinh điền ở bản HS (bản GV hiện đáp án).
- de-goc.md: với từng bài/ví dụ, đề GỐC trong ngân hàng (mã câu, nguồn, đề) + tên ảnh trang đề gốc (anh-v10-xxx-trang-1.png). Ảnh đề gốc là nguồn sự thật khi chữ ngân hàng lệch ảnh.
- Ảnh trang PDF đã dựng: *-Phieu-HS-trang-*.png (bản học sinh trên lớp), *-Phieu-BTVN-trang-*.png (bài tập về nhà), *-Dap-an-GV-trang-*.png (bản GV có lời giải). Các file .txt cùng tên là chữ trích từ PDF.

## Soát gì (MỌI bài, cả ví dụ, cả trên lớp và BTVN)
1. Đáp án/lời giải ĐÚNG: tự giải lại từng ý, so đáp số; điều kiện xác định của ẩn, đối chiếu điều kiện, đơn vị, câu kết luận "Vậy …". Tính lại mọi phép tính số (tần số, tần số tương đối, %, xác suất, rút gọn căn, bất phương trình).
2. Đề chép ĐÚNG NGUYÊN VĂN đề gốc: số liệu, bảng, biểu đồ, điều kiện xác định ($x \ge 0$, $x \ne 4$ …), chữ thiếu/thừa. Phiếu ĐƯỢC PHÉP bỏ bớt ý không thuộc chuyên đề và đánh lại số ý, thêm nhãn mức [TH]/[VD] — đó KHÔNG phải lỗi. Chỉ báo khi số liệu/biểu thức/điều kiện/câu hỏi khác gốc.
3. Lời giải theo nhịp bài thi: đủ căn cứ, không văn nói, không viết tắt (ĐKXĐ được chấp nhận), không dòng nháp/ghi chú cho người soạn; chính tả tiếng Việt; LaTeX ($ cân, \% \& \# phải escape, lệnh đúng).
4. Mức [NB]/[TH]/[VD] hợp lí; thứ tự NB → TH → VD; kiến thức ngoài SGK lớp 9 hoặc chưa học.
5. Ví dụ: ở bản HS, kết luận/đáp số của ví dụ có bị in sẵn không (phải nằm trong [[fill:…]]); ví dụ có trùng cấu hình bài ngay sau không.
6. Trên ảnh PDF: chữ/công thức tràn lề, đè hình, hình/biểu đồ/bảng SAI so với đề gốc (số liệu cột, nhãn trục, độ rộng nhóm), trang trắng vô ích, đánh số Bài/Hình lệch, kí tự lạ/lỗi font.

## Cách báo
Mỗi lỗi một mục trong "loi":
- "label": "Bài k." hoặc "Ví dụ k." hoặc "Khám phá"/"Kiến thức cần nhớ"/"Tổng kết"/"PDF".
- "truong": statement | solution | text | figure | hints | pdf.
- "loai": 1..6 theo danh mục trên.
- "nghiem_trong": "cao" (sai toán, sai đề gốc), "vua" (thiếu căn cứ, chính tả, LaTeX), "thap" (trình bày).
- "mo_ta": mô tả ngắn bằng tiếng Việt, NÊU RÕ phép tính kiểm lại (vd "48/240 = 0,2 = 20%, phiếu ghi 25%").
- "cu": đoạn chữ NGUYÊN VĂN đang có trong seed (đúng từng kí tự sau khi giải mã JSON, đủ dài để duy nhất trong trường đó, tối đa ~300 kí tự). Lỗi chỉ thấy trên PDF hoặc không sửa bằng thay chữ được: "cu": "".
- "moi": đoạn thay thế (cùng phạm vi với "cu"). Không chắc cách sửa: "moi": "" và nói trong mo_ta.
Chỉ báo lỗi THẬT, đã tự kiểm. Không báo "góp ý văn phong" chung chung. Không đề xuất đổi bài, đổi mức, cân giờ (nếu thấy đáng lưu ý thì ghi vào "de_xuat").
Đầu ra JSON: {{"loi": [...], "de_xuat": ["Bài k: … ⇒ nên …", ...], "da_soat": ["Ví dụ 1.", "Bài 1.", ...], "ghi_chu": "..."}}
"da_soat" liệt kê MỌI bài/ví dụ bạn đã tự giải lại xong. Nhớ gạch chéo ngược trong JSON phải nhân đôi.
'''


def lam(n: int, hau_to: str = "") -> str:
    seed = next(LOPC.glob(f"phieu-{n}-cd{n}-*.json"))
    stem = seed.stem
    tm = json.loads((LOPC / "thuyet-minh.json").read_text())["phieu"][n - 1]
    nh = {b["id"]: b for b in json.loads(NH.read_text())["ban_ghi"]}
    wd = REPO / f"storage/preview/soat-cd-vao10-3012/p{n}"
    (wd / "anh-goc").mkdir(parents=True, exist_ok=True)
    files = [str(seed.relative_to(REPO))]
    md = [f"# Đề gốc phiếu {n} — {tm.get('title', '')}\n",
          "Mỗi dòng thuyết minh: một bài (dòng 'Ví dụ mẫu' gộp Ví dụ + bài HS làm ngay sau, nửa đầu mã câu là ví dụ).\n"]
    anh_da = set()
    for r in tm["rows"]:
        md.append("\n## " + r["dang"].strip() + "\n")
        for ref in r.get("source_refs", []):
            b = nh.get(ref)
            if not b:
                md.append(f"- {ref}: KHÔNG có trong ngân hàng\n")
                continue
            anh = b.get("anh") or ""
            if anh and not anh.startswith("storage/"):
                anh = "storage/gemini/vao10-hn/" + anh
            ten = ""
            if anh and (REPO / anh).exists():
                ten = f"anh-{b['ma_de']}-{Path(anh).name}"
                dich = wd / "anh-goc" / ten
                if ref.split("-")[0] and ten not in anh_da:
                    shutil.copy2(REPO / anh, dich)
                    files.append(str(dich.relative_to(REPO)))
                    anh_da.add(ten)
            md.append(f"### {ref} — {b.get('nguon', '')}\nẢnh đề gốc: {ten or 'không có'}\n\n{b['de']}\n")
    (wd / "de-goc.md").write_text("".join(md))
    files.append(str((wd / "de-goc.md").relative_to(REPO)))
    for loai in ("Phieu-HS", "Phieu-BTVN", "Dap-an-GV"):
        pdf = next((OUT / stem).glob(f"*-{loai}.pdf"))
        files.append(str(pdf.relative_to(REPO)))
    item = {"type": "object",
            "required": ["label", "truong", "loai", "nghiem_trong", "mo_ta", "cu", "moi"],
            "properties": {k: {"type": "string"} for k in
                           ("label", "truong", "nghiem_trong", "mo_ta", "cu", "moi")} | {"loai": {"type": "integer"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "de_xuat", "da_soat", "ghi_chu"],
                                  "properties": {"loi": {"type": "array", "items": item},
                                                 "de_xuat": {"type": "array", "items": {"type": "string"}},
                                                 "da_soat": {"type": "array", "items": {"type": "string"}},
                                                 "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    vid = f"cd{n}-soat-3012{hau_to}"
    viec = {"id": vid, "files": files, "render": True, "dpi": 80,
            "timeout": "1500s", "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.format(seed=seed.name), "meta": {"seed": str(seed.relative_to(REPO))}}
    (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    return f"{vid}: {len(files)} file"


if __name__ == "__main__":
    print(lam(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else ""))
