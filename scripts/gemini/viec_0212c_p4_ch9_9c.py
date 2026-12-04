#!/usr/bin/env python3
"""Phiếu 4 ch.IX 9C — Thầy 02/12 (áp cả chương): thêm 1 câu NB mỗi phiếu. Gemini viết câu NB mới + ghi chú GV theo số bài mới.
  python3 scripts/gemini/viec_0212c_p4_ch9_9c.py → python3 scripts/gemini/tho.py --mot sua-0212c-p4-ch9-9c
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/sua-0212b-p4-ch9.json"   # cùng khuôn việc 0212b
ID = "sua-0212c-p4-ch9-9c"
P = r'''Bạn viết CHỮ cho phiếu Hình học lớp 9 (KNTT), lớp học sinh yếu, Phiếu 4 "Chứng minh vuông góc, đoạn thẳng bằng nhau". KHÔNG chạy lệnh, KHÔNG mở file.
Quy ước: LaTeX trong $…$ ($\widehat{ABC}$, $\triangle ABC$, $45^\circ$). Xuống dòng [[br]]. Câu NB: đề ngắn tự đủ, không viết A./B. trong đề, đúng 4 phương án ngắn, đúng một phương án đúng; lời giải 1–3 dòng, căn cứ trong ngoặc, kết thúc "Vậy chọn X.". Không "Do đó", "Mặt khác", "suy ra", không ";" nối bước.

## Khối cần viết
- nb_moi (NB, trắc nghiệm, kiến thức lớp 7 dùng cho bài TH "chứng minh $AE = EB$" của phiếu): "Cho $\triangle ABC$ vuông tại $A$ có $\widehat{B} = 45^\circ$. Khẳng định nào sau đây đúng?" options: "$AB = BC$", "$AB = AC$", "$AC = BC$", "$\widehat{C} = 90^\circ$"; answer "B". Lời giải: hai góc nhọn của tam giác vuông phụ nhau ⇒ $\widehat{C} = 45^\circ = \widehat{B}$ ⇒ $\triangle ABC$ vuông cân tại $A$ ⇒ $AB = AC$.
- Số bài mới của phiếu: trên lớp Bài 1–9 là NB (Bài 6 là câu mới ở trên; Bài 1 góc nội tiếp chắn nửa đường tròn, Bài 2 trực tâm, Bài 3 tổng hai góc $90^\circ$ ⇒ vuông góc, Bài 4 góc ngoài tứ giác nội tiếp, Bài 5 tam giác có hai góc bằng nhau là tam giác cân, Bài 7 đường cao tam giác cân là trung tuyến (Đúng/Sai), Bài 8 đường trung bình tam giác, Bài 9 $a \parallel b$, $c \perp a$ ⇒ $c \perp b$); Ví dụ 1 (trực tâm) → Bài 10 (TH, $OD \perp AK$ dùng đường trung bình + góc chắn nửa đường tròn); Ví dụ 2 (tam giác cân) → Bài 11 (TH, $AE = EB$ với $\widehat{B} = 45^\circ$); Ví dụ 3 (bắc cầu góc) → Bài 12 (VD, bài đích $AS \perp EF$). BTVN Bài 13–17 in phiếu riêng, Bài 16, 17 HS tự vẽ hình vào vở.
- notes.nb: khoảng 22 phút, HS làm Bài 1–9, GV chốt kiến thức nào dùng ở bài nào (liệt kê theo số bài mới ở trên), mỗi ý một dòng "- …" nối [[br]].
- notes.luyen2: GV chữa Ví dụ 1, 2 (HS điền khuyết) rồi HS tự vẽ hình, tự làm Bài 10, 11; Bài 10 là cách khác chứng minh vuông góc nên GV hỏi "góc vuông lấy từ đâu" trước khi làm; Ví dụ 3 mẫu bắc cầu góc cho Bài 12 (bài đích). 3–4 dòng nối [[br]].
- notes.tongket: sơ đồ tư duy 2 phút; BTVN Bài 13–17 in phiếu riêng, Bài 16, 17 HS tự vẽ hình vào vở.
- concept_note: khoảng 6 phút, chốt 2 dạng theo câu nhớ: muốn chứng minh vuông góc thì tìm góc $90^\circ$ (góc nội tiếp chắn nửa đường tròn, trực tâm, tổng hai góc $90^\circ$); muốn chứng minh đoạn bằng nhau thì đưa về tam giác cân hoặc đường cao của tam giác cân. Mỗi ý một dòng "- …" nối [[br]].

## Đầu ra JSON
{"bai": [{"id": "nb_moi", "statement": "...", "options": [...], "answer": "B", "solution": "..."}],
 "notes": {"nb": "...", "luyen2": "...", "tongket": "..."}, "concept_note": "...", "ghi_chu": "..."}
'''
(REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(
    {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
     "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}, ensure_ascii=False, indent=1))
print("Đã ghi việc", ID)
