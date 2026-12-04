#!/usr/bin/env python3
"""Giao Gemini (phiếu 1 ch.IX 9C, Thầy góp ý lần 2 01/12/2026): "Phần điền khuyết vẫn quá nhiều, mớm quá,
cần điền nhiều hơn, không thì bản chất nó không còn là VD nữa" ⇒ khoét thêm ô ở lời giải 5 ví dụ.
  .venv/bin/python scripts/gemini/viec_0112b_p1_ch9_9c.py → python3 scripts/gemini/tho.py --mot sua-0112b-p1-ch9-9c
scripts/dung_phieu_1_ch9_9c.py đọc lại storage/gemini/xong/sua-0112b-p1-ch9-9c.json (thay phần sau "Lời giải").
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SEED = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-1-goc-noi-tiep.json"
SCHEMA = REPO / "scripts/gemini/schema/vi-du-loi-giai.json"
ID = "sua-0112b-p1-ch9-9c"
M = "{\\sffamily\\bfseries\\color{brand}Lời giải}"

P = r'''Bạn sửa LỜI GIẢI MẪU ĐIỀN KHUYẾT của 5 ví dụ trong phiếu Hình học lớp 9 (lớp học sinh yếu, Bài 27 góc nội tiếp, Bài 28). KHÔNG chạy lệnh, KHÔNG mở file.

## Thầy chê bản hiện tại
"Phần điền khuyết vẫn quá nhiều (chữ in sẵn), mớm quá, cần điền nhiều hơn, không thì bản chất nó không còn là ví dụ vận dụng nữa." Bản hiện tại chỉ khoét con số cuối; căn cứ, tên góc, tên định lí, phép tính đều in sẵn nên HS chỉ chép số.

## Quy tắc khoét mới (bắt buộc)
- GIỮ NGUYÊN cách giải, số dòng gần như cũ, mỗi bước một dòng nối bằng [[br]]. Chỉ đổi chữ in sẵn thành ô [[fill:đáp án]].
- In sẵn CHỈ khung câu: "Xét …", "Theo …", "có", "nên", "và", "cùng chắn cung", "Vậy", dấu "=", tên điểm đã có trong đề.
- KHOÉT: (1) mọi CĂN CỨ / lí do (vd [[fill:góc nội tiếp]], [[fill:góc ở tâm]], [[fill:cùng bằng bán kính]], [[fill:định lí Pythagore đảo]], [[fill:nằm bên trong đường tròn]]); (2) tên góc/cung/tam giác phải chọn ($[[fill:\widehat{BOC}]]$, $[[fill:BC]]$, $[[fill:\triangle BOC]]$); (3) hệ số, phép tính trung gian và kết quả ($[[fill:2]]\widehat{BAC}$, $[[fill:\dfrac{1}{2}]]$, $[[fill:8]]$); (4) kết luận "Vậy …" khoét hết giá trị.
- Mỗi dòng có ÍT NHẤT 2 ô (trừ dòng "Xét …:" mở đầu ngắn được 1 ô). Tổng số ô mỗi ví dụ: Ví dụ 1 ≥ 9, Ví dụ 2 ≥ 9, Ví dụ 3 ≥ 9, Ví dụ 4 ≥ 10, Ví dụ 5 ≥ 12.
- KHÔNG để "phần trên hỏi, phần dưới cho đáp án": giá trị đã khoét ở dòng trên thì dòng dưới cũng phải khoét, không in lại.
- Ô nằm trong công thức thì đặt TRONG $…$: $\widehat{BOC} = [[fill:120^\circ]]$. Ô là chữ thì đặt NGOÀI $…$. Không lồng $ trong [[fill:…]].
- Đáp án trong ô phải ĐÚNG (giữ nguyên đáp số cũ). Phân số dùng \dfrac và thêm \rule[-1.2ex]{0pt}{3.7ex} cuối dòng có \dfrac.
- Không dùng "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", không dùng dấu ";" nối bước. LaTeX: $\widehat{ABC}$, $90^\circ$, $\triangle$, $2{,}5$. JSON hợp lệ (gạch chéo ngược nhân đôi).

## 5 ví dụ (đề tóm tắt + lời giải hiện tại)
{VIDU}

## Đầu ra JSON
{"sua": [{"label": "Ví dụ 1", "solution": "..."}, ... đủ 5], "ghi_chu": ""}
"solution" là CHỈ phần sau chữ "Lời giải" (không ghi chữ "Lời giải", không bắt đầu bằng [[br]]). Tự đếm số ô mỗi ví dụ, ghi vào ghi_chu.
'''


def main():
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["sua", "ghi_chu"], "properties": {
        "sua": {"type": "array", "items": {"type": "object", "required": ["label", "solution"],
                                           "properties": {"label": {"type": "string"}, "solution": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    seed = json.loads(SEED.read_text(encoding="utf-8"))
    khoi = []
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("variant") != "example":
                continue
            t = b["text"]
            n = re.search(r"Ví dụ \d+", t).group(0)
            de, lg = t.split(M, 1)
            de = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", de, flags=re.S)
            de = re.search(r"\\textbf\{Ví dụ \d+\.\}(.*?)\[\[nguon", de, re.S).group(1).strip()
            khoi.append(f"### {n}\nĐề: {de}\nLời giải hiện tại: {lg.removeprefix('[[br]]')}\n")
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P.replace("{VIDU}", "\n".join(khoi))}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID, len(khoi), "ví dụ")


main()
