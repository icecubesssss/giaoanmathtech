#!/usr/bin/env python3
"""Việc Gemini 18/12/2026: sửa đáp án GV bộ đề CK1 Toán 6 theo nhận xét tab "Đề thi HK1".

Nhận xét: Bài 1 ý d dài, điểm thành phần từng bước chưa rõ; Bài 2 đáp án thiếu kết luận ý a, b.
Thầy giao quét lỗi tương tự cả 6 đề ⇒ Gemini viết lại các bước chấm của Bài 1, Bài 2, Bài 4.
Kết quả (storage/gemini/xong/l6-hk1-sua-buoc.json) Claude soát rồi đưa vào SUA_BUOC trong scripts/de_ck1_lop6.py.

    .venv/bin/python scripts/gemini/viec_1812_sua_hk1_lop6.py
    python3 scripts/gemini/tho.py --mot l6-hk1-sua-buoc
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("g", ROOT / "scripts/de_ck1_lop6.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

ID = "l6-hk1-sua-buoc"
du_lieu = []
for k, D in g.DE.items():
    for b in D["bai"]:
        if b["so"] not in (1, 2, 4):
            continue
        for yy in b["ys"]:
            du_lieu.append(dict(ma=f"{k}|{b['so']}|{yy['nhan']}", bai=b["so"], loi_dan_bai=b["mo"], de_y=yy["de"], diem_y=yy["diem"],
                                buoc_hien_tai=[list(s) if isinstance(s, tuple) else [s, None] for s in yy["steps"]]))

PROMPT = r"""Bạn là giáo viên Toán THCS soạn HƯỚNG DẪN CHẤM (đáp án giáo viên) cho đề kiểm tra cuối học kì I Toán 6 (SGK Kết nối tri thức).
Tổ chuyên môn nhận xét bản đáp án:
 (1) Bài 1 (thực hiện phép tính): "điểm thành phần từng bước chưa rõ" — có dòng gộp nhiều phép tính vào một dòng rồi mới cho 0,25đ
     (ví dụ "=120-\{17+18:6\}=120-20=100" gộp 3 bước).
 (2) Bài 2 (tìm x): "đáp án chưa có kết luận" — cần dòng kết luận "Vậy $x=...$." và có điểm cho phần kết luận.
 (3) Quét lỗi tương tự ở Bài 4 (bài toán thực tế chu vi, diện tích): ý nào chưa có câu kết luận "Vậy ..." trả lời đúng câu hỏi thì thêm, có điểm.

Dữ liệu: danh sách các ý. Mỗi ý có "ma" (giữ nguyên), đề ý, điểm cả ý (KHÔNG được đổi), và các bước hiện tại dạng [văn bản LaTeX, điểm hoặc null].
Dòng điểm null = dòng trung gian không cho điểm riêng.

YÊU CẦU viết lại "buoc" cho TỪNG ý cần sửa:
- Tổng điểm các bước = đúng điểm của ý. Bước nhỏ nhất 0,25. Mỗi dòng có điểm là MỘT bước rõ ràng giáo viên chấm được
  (Bài 1: mỗi dòng chỉ làm một tầng ngoặc/một nhóm phép tính; được thêm dòng trung gian null để HS thấy đường đi, điểm đặt ở dòng
  đạt mốc). Không dòng nào gộp quá 2 dấu "=" mới.
- Bài 1: ý 0,5đ thì đúng 2 mốc 0,25; dòng cuối ghi kết quả. Ý nào đã rõ (mỗi dòng có điểm chỉ một bước) thì KHÔNG đưa vào kết quả.
- Bài 2: mỗi ý 0,5đ = bước biến đổi (0,25) + dòng "Vậy $x=...$." (0,25) (dòng tính ra x trước đó để null nếu cần). Ý có hai nghiệm:
  "Vậy $x\in\{..;..\}$.". Ý đã có kết luận "Vậy" đứng riêng có điểm thì không đưa vào.
- Bài 4: chỉ sửa ý CHƯA có dòng "Vậy ..." — thêm dòng kết luận trả lời đúng câu hỏi của ý (có đơn vị) mang 0,25đ, bớt 0,25đ ở dòng
  đang mang nhiều điểm nhất (ví dụ 0,5 → 0,25). Không đổi số liệu.
- Giữ nguyên số liệu, phép tính đúng; tự kiểm tra lại mọi kết quả. Viết LaTeX như dữ liệu (\cdot, :, \big[ \big], \{ \}, m$^2$,
  số lớn dạng $4\,160\,000$). Câu chữ tiếng Việt có dấu, gọn, văn phong đáp án đề thi; không văn nói.
- Không thay đổi đề.

TRẢ VỀ DUY NHẤT một JSON:
{"sua": [{"ma": "...", "buoc": [["văn bản", 0.25], ["văn bản trung gian", null], ...], "ly_do": "ngắn"}]}

DỮ LIỆU:
"""

viec = dict(id=ID, model="gemini-4-hydrogen-medium", prompt=PROMPT + json.dumps(du_lieu, ensure_ascii=False, indent=1),
            files=[], timeout="900s")
out = ROOT / "storage/gemini/hang-doi" / f"{ID}.json"
out.write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"✓ {out.relative_to(ROOT)}: {len(du_lieu)} ý")
