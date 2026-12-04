#!/usr/bin/env python3
"""Phiếu 3 ch.IX 9C — sửa lần 2 (Thầy 02/12/2026 đồng ý thêm 1 câu NB mỗi phiếu): Gemini viết 1 câu NB trắc nghiệm
nhắc kiến thức tổng quát mà Ví dụ 2, Bài 10, Ví dụ 3, Bài 11 cần: hai góc nội tiếp cùng chắn một cung thì bằng nhau.
    .venv/bin/python scripts/gemini/viec_0212c_p3_ch9_9c.py → python3 scripts/gemini/tho.py --mot sua-0212c-p3-ch9-9c
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/nb-trac-nghiem.json"
ID = "sua-0212c-p3-ch9-9c"

P = r'''Bạn soạn chữ cho phiếu Hình học lớp 9 (lớp học sinh YẾU, SGK Kết nối tri thức, Chương IX). KHÔNG chạy lệnh, KHÔNG mở file.

Viết ĐÚNG MỘT câu Nhận biết trắc nghiệm, nhắc kiến thức TỔNG QUÁT (không gắn hình cụ thể, không tên điểm), tự đủ:
"Trong một đường tròn, hai góc nội tiếp cùng chắn một cung thì …" — đáp án đúng: bằng nhau.
Nhiễu: bù nhau; phụ nhau; góc này gấp đôi góc kia.
Đáp án đúng đặt ở chữ C.

Quy cách: "label": "NB9"; "statement" bắt đầu "[NB] ", không ghi A/B/C/D trong statement; "options" đúng 4 chuỗi ngắn ≤ 30 ký tự, không dấu chấm cuối; "answer": "C"; "solution" 1 dòng căn cứ (tính chất góc nội tiếp, SGK) rồi [[br]]"Vậy chọn C.". Không dùng "Do đó", "Suy ra", "Ta thấy". JSON hợp lệ.

Đầu ra JSON: {"sua": [{"label": "NB9", "statement": ..., "options": [...], "answer": "C", "solution": ...}], "ghi_chu": ""}
'''


def main():
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "600s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
