#!/usr/bin/env python3
"""Phiếu 4 ch.IX 9C — sửa theo Thầy 02/12 tối: cắt cụm song song (sang phiếu 2), đổi Bài 9 (tránh dập khuôn Ví dụ 1).
Gemini viết chữ: Bài 9 mới (tl-gnt-52-tr14 ý b), 2 câu NB thay câu song song, ghi chú GV.
  python3 scripts/gemini/viec_0212b_p4_ch9_9c.py → python3 scripts/gemini/tho.py --mot sua-0212b-p4-ch9-9c
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/sua-0212b-p4-ch9.json"
ID = "sua-0212b-p4-ch9-9c"
P = r'''Bạn viết CHỮ cho vài khối của phiếu Hình học lớp 9 (KNTT), lớp học sinh yếu, Phiếu 4 "Chứng minh vuông góc, đoạn thẳng bằng nhau". KHÔNG chạy lệnh, KHÔNG mở file.

Quy ước: LaTeX trong $…$ ($\widehat{ABC}$, $\triangle ABC$, $90^\circ$, $\perp$, $\parallel$, $\Rightarrow$). Xuống dòng [[br]]. Lời giải mỗi bước một dòng, căn cứ trong ngoặc, kết thúc "Vậy …". Không văn nói, không viết tắt, không "Do đó", "Mặt khác", "suy ra", không ";" nối bước. Câu NB: đề ngắn tự đủ, không viết A./B. trong đề, đúng 4 phương án ngắn, đúng một phương án đúng; lời giải 1–3 dòng kết thúc "Vậy chọn X.". Bài TH chỉ có đề (không gợi ý, không nhắc hình, không nguồn, không thẻ [TH]).

## Khối cần viết
- nb7 (NB, trắc nghiệm): kiến thức đường trung bình của tam giác (lớp 8). Đề: "Cho $\triangle ABC$, $M$ là trung điểm của $AB$, $N$ là trung điểm của $AC$. Khẳng định nào sau đây đúng?" options: "$MN \perp BC$", "$MN \parallel BC$ và $MN = \dfrac{1}{2}BC$", "$MN = BC$", "$MN \parallel AB$"; answer "B".
- nb8 (NB, trắc nghiệm): "Cho hai đường thẳng $a \parallel b$. Đường thẳng $c$ vuông góc với $a$. Khẳng định nào sau đây đúng?" options: "$c \parallel b$", "$c$ trùng $b$", "$c \perp b$", "$c$ không cắt $b$"; answer "C". (một đường thẳng vuông góc với một trong hai đường thẳng song song thì vuông góc với đường thẳng kia, lớp 7)
- b9 (TH, HS tự vẽ). Đề (tài liệu Góc nội tiếp, Dạng 3, Bài 1 ý b, ghi đủ giả thiết): Cho đường tròn $(O)$ đường kính $AB$, điểm $D$ thuộc $(O)$ ($D$ khác $A$, $B$). Gọi $E$ là điểm đối xứng với $A$ qua $D$. Gọi $K$ là giao điểm của $EB$ với $(O)$ ($K$ khác $B$). Chứng minh $OD \perp AK$. Lời giải: $O$ là trung điểm của $AB$, $D$ là trung điểm của $AE$ ($E$ đối xứng với $A$ qua $D$) ⇒ $OD$ là đường trung bình của $\triangle ABE$ ⇒ $OD \parallel BE$; $\widehat{AKB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) ⇒ $AK \perp BE$; Vậy $OD \perp AK$ ($AK$ vuông góc với $BE$ mà $OD \parallel BE$).
- notes.nb: khoảng 20 phút, HS làm Bài 1–8, GV chốt kiến thức nào dùng ở bài nào: Bài 1, 7, 8 cho Bài 9; Bài 1, 5, 6 cho Bài 10; Bài 1, 3, 4 cho Bài 11; Bài 2 cho Ví dụ 1.
- notes.luyen2: Ví dụ 1 (trực tâm) và Ví dụ 2 (tam giác cân) là mẫu cho dạng; Bài 9 là cách khác để chứng minh vuông góc (đường trung bình + góc chắn nửa đường tròn) nên GV hỏi HS "góc vuông lấy từ đâu" trước khi làm; Ví dụ 3 mẫu bắc cầu góc cho Bài 11 (bài đích). Nhắc HS tự vẽ hình vào vở.
- notes.tongket: sơ đồ tư duy 2 phút; BTVN Bài 12–16 in phiếu riêng, Bài 15, 16 HS tự vẽ hình vào vở.
- concept_note: khoảng 6 phút, chốt 2 dạng theo câu nhớ: muốn chứng minh vuông góc thì tìm góc $90^\circ$ (góc nội tiếp chắn nửa đường tròn, trực tâm, tổng hai góc $90^\circ$); muốn chứng minh đoạn bằng nhau thì đưa về tam giác cân hoặc đường cao của tam giác cân.

## Đầu ra JSON
{"bai": [{"id": "nb7", "statement": "...", "options": [...], "answer": "B", "solution": "..."}, {"id": "nb8", ...}, {"id": "b9", "statement": "...", "options": [], "answer": "", "solution": "..."}],
 "notes": {"nb": "...", "luyen2": "...", "tongket": "..."}, "concept_note": "...", "ghi_chu": "..."}
'''
SCHEMA_OBJ = {"type": "object", "required": ["bai", "notes", "concept_note", "ghi_chu"], "properties": {
    "bai": {"type": "array", "items": {"type": "object", "required": ["id", "statement", "options", "answer", "solution"],
                                        "properties": {"id": {"type": "string"}, "statement": {"type": "string"},
                                                       "options": {"type": "array", "items": {"type": "string"}},
                                                       "answer": {"type": "string"}, "solution": {"type": "string"}}}},
    "notes": {"type": "object", "required": ["nb", "luyen2", "tongket"],
              "properties": {"nb": {"type": "string"}, "luyen2": {"type": "string"}, "tongket": {"type": "string"}}},
    "concept_note": {"type": "string"}, "ghi_chu": {"type": "string"}}}
SCHEMA.write_text(json.dumps(SCHEMA_OBJ, ensure_ascii=False, indent=1))
(REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(
    {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
     "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}, ensure_ascii=False, indent=1))
print("Đã ghi việc", ID)
