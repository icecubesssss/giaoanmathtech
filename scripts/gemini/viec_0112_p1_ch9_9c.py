#!/usr/bin/env python3
"""Giao Gemini (phiếu 1 ch.IX 9C, Thầy góp ý 01/12/2026):
  - câu NB lẻ đổi sang TRẮC NGHIỆM 4 phương án (Bài 2, 4, 5, 6, 7, 8, 15, 17);
  - lời giải mẫu điền khuyết cho Ví dụ 5 mới (SGK Bài 27, Vận dụng: R = 2 cm, BC = 2√2 cm ⇒ ∠BAC = 45°).
Claude chốt đáp án đúng từng câu; Gemini viết phương án nhiễu + chữ.
  .venv/bin/python scripts/gemini/viec_0112_p1_ch9_9c.py → python3 scripts/gemini/tho.py --mot sua-0112-p1-ch9-9c
Kết quả được scripts/dung_phieu_1_ch9_9c.py đọc lại (không dùng ap_sua_phieu vì seed sinh bằng script).
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SEED = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-1-goc-noi-tiep.json"
SCHEMA = REPO / "scripts/gemini/schema/nb-trac-nghiem.json"
ID = "sua-0112-p1-ch9-9c"

DAP_AN = {
    "Bài 2.": "nửa (một nửa) số đo góc ở tâm cùng chắn một cung",
    "Bài 4.": "$90^\\circ$",
    "Bài 5.": "$O$ là trung điểm của $BC$, $R=\\dfrac{BC}{2}$",
    "Bài 6.": "tâm là trung điểm của $BC$, bán kính $2{,}5$ cm",
    "Bài 7.": "$R = 5$ cm",
    "Bài 8.": "$R = 2$ cm (cạnh huyền $BC = 4$ cm)",
    "Bài 15.": "$R = 2{,}5$ cm (đường chéo $BD = 5$ cm)",
    "Bài 17.": "$\\triangle OAB$ cân tại $O$, $\\widehat{OAB}=\\widehat{OBA}$",
}

P = r'''Bạn sửa phiếu bài tập Hình học lớp 9 (lớp học sinh yếu, SGK Kết nối tri thức, Bài 27 góc nội tiếp, Bài 28 đường tròn ngoại tiếp tam giác vuông). KHÔNG chạy lệnh, KHÔNG mở file.

## Việc 1 — đổi 8 câu Nhận biết sang TRẮC NGHIỆM 4 phương án (Thầy: "câu NB lẻ để HS làm nhanh thì cho trắc nghiệm")
Với mỗi câu dưới đây, trả về:
- "statement": giữ nguyên thẻ "[NB] " ở đầu và giữ nguyên thẻ [[nguon:…]] nếu có; viết lại thành câu hỏi trắc nghiệm ngắn, rõ, KẾT THÚC bằng câu hỏi/khẳng định cần chọn. KHÔNG ghi A, B, C, D vào statement.
- "options": đúng 4 chuỗi (không ghi chữ A./B./… ở đầu), ngắn. ĐÚNG MỘT phương án đúng; 3 phương án nhiễu là lỗi HS hay mắc (nhầm bằng góc ở tâm, nhầm R = cạnh huyền, quên chia 2, nhầm tâm là trung điểm cạnh góc vuông, nhầm tam giác đều…). Không có hai phương án cùng đúng, không trùng nhau. Phương án đúng đặt ở vị trí khác nhau giữa các câu (không dồn một chữ).
- "answer": chữ cái của phương án đúng ("A".."D").
- "solution": 1–3 dòng, căn cứ trước kết quả sau, các dòng nối bằng [[br]], dòng cuối "Vậy chọn X." (X đúng bằng answer).
Đáp án đúng (bắt buộc giữ): {DAP_AN}

Các câu hiện tại:
{CAU}

## Việc 2 — lời giải mẫu điền khuyết cho Ví dụ 5 (label "Ví dụ 5")
Đề: Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có bán kính $2$ cm, tâm $O$ nằm trong tam giác. Biết dây $BC = 2\sqrt{2}$ cm, tính số đo góc $\widehat{BAC}$.
Đáp số: $OB^2+OC^2 = 2^2+2^2 = 8 = BC^2$ nên theo định lí Pythagore đảo $\triangle BOC$ vuông tại $O$, $\widehat{BOC}=90^\circ$; góc nội tiếp $\widehat{BAC}$ và góc ở tâm $\widehat{BOC}$ cùng chắn cung nhỏ $BC$ nên $\widehat{BAC}=\frac12\widehat{BOC}=45^\circ$.
Trả về "statement": "" và "solution": CHỈ phần lời giải (không ghi chữ "Lời giải", không chép đề), trình bày như bài thi: mỗi bước một dòng nối bằng [[br]], căn cứ trước ("Xét $\triangle BOC$ có …", "Theo định lí Pythagore đảo …"), có 4–6 ô điền dạng [[fill:…]] đặt vào chỗ HS phải suy ra (ví dụ $[[fill:8]]$, $[[fill:90^\circ]]$, $[[fill:45^\circ]]$, tên định lí), câu cuối "Vậy $\widehat{BAC} = [[fill:45^\circ]]$." Ô điền nằm trong $…$ thì viết $[[fill:90^\circ]]$. Phân số dùng \dfrac và thêm \rule[-1.2ex]{0pt}{3.7ex} cuối dòng có \dfrac.

## Trình bày chung
LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $2{,}5$ (dấu phẩy thập phân viết {,}), $\sqrt{2}$. Không dùng "⇒" chữ, không viết "Do đó", "Suy ra", "Mặt khác", "Như vậy". Không dùng dấu ";" nối hai bước. JSON hợp lệ (gạch chéo ngược nhân đôi).
Tự soát: mỗi câu đúng một phương án đúng, khớp đáp án đã cho; ghi nghi ngờ vào "ghi_chu".

## Đầu ra JSON: {"sua": [{"label": "Bài 2.", "statement": "...", "options": ["...","...","...","..."], "answer": "B", "solution": "..."}, ..., {"label": "Ví dụ 5", "statement": "", "options": [], "answer": "", "solution": "..."}], "ghi_chu": ""} — đủ 9 mục.
'''


def main():
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["sua", "ghi_chu"], "properties": {
        "sua": {"type": "array", "items": {"type": "object", "required": ["label", "statement", "options", "answer", "solution"],
                                           "properties": {"label": {"type": "string"}, "statement": {"type": "string"},
                                                          "options": {"type": "array", "items": {"type": "string"}},
                                                          "answer": {"type": "string"}, "solution": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    seed = json.loads(SEED.read_text(encoding="utf-8"))
    bai = {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}
    cau = "\n".join(f"- {k} statement: {bai[k]['statement']}\n  solution hiện tại: {bai[k]['solution']}" for k in DAP_AN)
    da = "\n".join(f"- {k} {v}" for k, v in DAP_AN.items())
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P.replace("{DAP_AN}", da).replace("{CAU}", cau)}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
