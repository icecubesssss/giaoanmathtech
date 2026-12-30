#!/usr/bin/env python3
"""Soát CĐ vào 10 (30/12) lượt 2 cho phiếu 4, 5, 8: ép Gemini CHÉP LẠI đề từ ảnh gốc từng bài
và liệt kê dòng tràn lề trên ảnh PDF (lượt 1 báo 0 lỗi quá nhanh, cần bằng chứng đã đọc ảnh).
    .venv/bin/python scripts/viec_soat2_cd458_3012.py N   → hàng đợi cd<N>-soat-3012-anh
"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
HD = R / "storage/gemini/hang-doi"
n = int(sys.argv[1])
goc = json.loads((HD / f"cd{n}-soat-3012.json.da-chay").read_text())
S = {"type": "string"}
item = {"type": "object", "required": ["label", "ma_cau", "anh", "de_chep_tu_anh", "khac_seed"],
        "properties": {"label": S, "ma_cau": S, "anh": S, "de_chep_tu_anh": S, "khac_seed": S}}
trang = {"type": "object", "required": ["anh", "noi_dung_dau_trang", "loi_trinh_bay"],
         "properties": {"anh": S, "noi_dung_dau_trang": S, "loi_trinh_bay": S}}
sch = {"type": "object", "required": ["de", "trang", "ghi_chu"],
       "properties": {"de": {"type": "array", "items": item}, "trang": {"type": "array", "items": trang}, "ghi_chu": S}}
sp = R / f"scripts/gemini/schema/soat2-cd{n}-3012.json"; sp.write_text(json.dumps(sch, ensure_ascii=False, indent=1))
seed = Path(goc["meta"]["seed"]).name
P = f"""Bạn soát một phiếu Toán 9 ôn thi vào 10. KHÔNG chạy lệnh; đọc file bằng read_file (ảnh PNG đọc được bằng read_file).
File: {seed} (seed JSON: trường "statement" của khối "problem", trường "text" của khối "noted" có "Ví dụ k."), de-goc.md (mã câu ngân hàng + tên ảnh đề gốc cho từng Ví dụ/Bài), các ảnh anh-v10-*.png (ảnh trang đề GỐC), các ảnh *-Phieu-HS-trang-*.png, *-Phieu-BTVN-trang-*.png, *-Dap-an-GV-trang-*.png (phiếu đã in).

VIỆC 1 — "de": với MỖI Ví dụ và MỖI Bài trong seed, MỞ ảnh đề gốc tương ứng (tên ở de-goc.md), tìm đúng câu đó trên ảnh và CHÉP LẠI từ ảnh (không chép từ de-goc.md) toàn bộ biểu thức, điều kiện xác định, giá trị x cần thay, và câu hỏi ý cuối, bằng LaTeX. Rồi so với seed: "khac_seed" ghi cụ thể chỗ khác (số, dấu, mẫu, điều kiện, chữ "nguyên"/"nguyên dương"/"tự nhiên", "lớn nhất"/"nhỏ nhất", tên biểu thức) hoặc "khớp". Phiếu được thêm nhãn [TH]/[VD], đổi 1)/a) — không tính là khác. Ảnh mờ, không đọc được thì ghi "không đọc được".

VIỆC 2 — "trang": với MỖI ảnh trang phiếu đã in (HS, BTVN, GV), ghi "noi_dung_dau_trang" (vài chữ đầu trang để chứng minh đã mở ảnh) và "loi_trinh_bay": chữ/công thức tràn ra ngoài lề phải, chồng chữ, phân số bị cắt, kí tự lạ, ô trống [[fill]] lộ mã, trang gần như trắng; không có thì "không".

Trả JSON đúng schema. Gạch chéo ngược trong JSON nhân đôi."""
viec = dict(goc, id=f"cd{n}-soat-3012-anh", prompt=P, schema=str(sp.relative_to(R)))
(HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
print(viec["id"], len(viec["files"]))
