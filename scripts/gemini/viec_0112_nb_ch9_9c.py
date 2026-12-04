#!/usr/bin/env python3
"""Giao Gemini: soạn câu NB "nhắc kiến thức tổng quát" cho 7 phiếu ch.IX 9C (Thầy chốt 01/12/2026).

Claude chốt số câu từng phiếu (đọc từ TM), kiến thức bài TH/VD của phiếu, mẫu phiếu 5 Thầy đã gật; Gemini viết câu.
  .venv/bin/python scripts/gemini/viec_0112_nb_ch9_9c.py  →  python3 scripts/gemini/tho.py --mot nb-0112-ch9-9c
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/nb-0112-ch9.json"
TM = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/thuyet-minh.json"
Y = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09/phan-dang-y.json"

PHAM_VI = {
    "1": "Chỉ dùng: góc nội tiếp, góc ở tâm, cung, góc chắn nửa đường tròn, đường tròn ngoại tiếp tam giác vuông và hình chữ nhật; "
         "kiến thức lớp 7, 8. CHƯA học tứ giác nội tiếp.",
    "2": "Thêm Bài 29: tứ giác nội tiếp, tổng hai góc đối $180^\\circ$. Bốn điểm cùng thuộc đường tròn bằng hai tam giác vuông chung cạnh huyền đã học ở chương V.",
    "3": "Như phiếu 2.", "4": "Như phiếu 2, thêm hai góc nội tiếp cùng chắn một cung của đường tròn phụ (đường tròn qua bốn điểm).",
    "5": "Như phiếu 4, thêm tam giác đồng dạng (lớp 8) để chứng minh hệ thức tích.",
    "6": "Như phiếu 5, thêm tiếp tuyến (chương V): tiếp tuyến vuông góc bán kính, hai tiếp tuyến cắt nhau. KHÔNG dùng góc tạo bởi tiếp tuyến và dây cung.",
    "7": "Cả chương (ôn tập trước kiểm tra).",
}

MAU = r"""Mẫu phiếu 5 (Thầy đã duyệt kiểu câu):
- Cho $\triangle ABC\backsim\triangle DEF$. Viết các tỉ số bằng nhau và một hệ thức tích suy ra từ đó.
- Muốn chứng minh $MA\cdot MB=MC\cdot MD$ thì cần chứng minh hai tam giác nào đồng dạng?
- Hai tam giác cần thoả mãn điều kiện gì để đồng dạng theo trường hợp góc -- góc?
- Đúng hay sai: hai tam giác vuông có một góc nhọn bằng nhau thì đồng dạng.
- Góc nội tiếp chắn nửa đường tròn có số đo bằng bao nhiêu?
- Hai góc nội tiếp cùng chắn một cung thì có quan hệ gì?
- Tam giác $OAB$ có $OA=OB$ thì hai góc nào bằng nhau? Vì sao?
- Trong tam giác vuông, hai góc nhọn có quan hệ gì?"""

P = r'''Bạn soạn CÂU NHẬN BIẾT (NB) cho 7 phiếu bài tập chương IX Hình học lớp 9, lớp học sinh yếu–trung bình (lớp C), SGK Kết nối tri thức. KHÔNG chạy lệnh, KHÔNG mở file.

## Thầy dặn (bắt buộc)
- Câu NB là câu NHẮC KIẾN THỨC, phát biểu TỔNG QUÁT, đọc riêng vẫn hiểu. KHÔNG cắt bước từ bài tập của phiếu, KHÔNG dùng hình hay tên điểm của bài tập.
- Chọn kiến thức mà bài TH, VD của phiếu sẽ dùng, cả kiến thức cũ HS hay quên (tam giác cân, tam giác đồng dạng, hai góc phụ nhau, góc so le, đồng vị, trung tuyến ứng với cạnh huyền, tiếp tuyến…).
- Hỏi hai chiều khi được: "tam giác này đồng dạng thì suy ra hệ thức nào" và "hệ thức này cần cặp tam giác nào đồng dạng".
- Mỗi câu một ý, một bước. Hình thức: câu hỏi ngắn, Đúng/Sai, trắc nghiệm 4 phương án (ghi đủ A, B, C, D trong câu), điền vào chỗ trống "…".
- Không lặp ý trong cùng một phiếu; hạn chế lặp nguyên câu giữa các phiếu (kiến thức lặp thì đổi cách hỏi).
- Không dùng kiến thức ngoài phạm vi của phiếu.
- Mỗi câu kèm đáp án đúng, ngắn.

## Trình bày
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\backsim$, $\perp$, $\parallel$, $\cdot$. JSON hợp lệ (gạch chéo nhân đôi). Không dùng "⇒", "ĐT", "TGNT".

{MAU}

## Từng phiếu: số câu, phạm vi, bài TH/VD (để chọn kiến thức)
{PHIEU}

## Đầu ra JSON: {"phieu": [{"code": "1", "tren_lop": [{"cau": "...", "dap_an": "...", "kien_thuc": "nhãn ngắn"}], "btvn": [...]}, ...], "ghi_chu": ""}. Đủ 7 phiếu, ĐÚNG số câu.
'''


def main():
    item = {"type": "object", "required": ["cau", "dap_an", "kien_thuc"],
            "properties": {k: {"type": "string"} for k in ("cau", "dap_an", "kien_thuc")}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["phieu", "ghi_chu"], "properties": {
        "phieu": {"type": "array", "items": {"type": "object", "required": ["code", "tren_lop", "btvn"], "properties": {
            "code": {"type": "string"}, "tren_lop": {"type": "array", "items": item}, "btvn": {"type": "array", "items": item}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    tm = json.loads(TM.read_text(encoding="utf-8"))
    yy = json.loads(Y.read_text(encoding="utf-8"))["y"]
    tom = {}
    for y in yy:
        tom.setdefault(y["ma_cau"], []).append(f"{y['nhan']}) [{y['muc']}] {y['tom_tat']}")
    khoi = []
    for p in tm["phieu"]:
        nb = [r for r in p["rows"] if r["band"] == "NB" and any(x.startswith("tu-soan-") for x in r["source_refs"])]
        oc = sum(1 for r in nb for x in r["source_refs"] if "-nb" in x)
        bt = sum(1 for r in nb for x in r["source_refs"] if "-btvn" in x)
        bai = [f"     · {ma}: " + "; ".join(tom.get(ma, ["(SGK)"]))
               for r in p["rows"] if r["band"] in ("TH", "VD") for ma in r["source_refs"]]
        khoi.append(f"- Phiếu {p['code']} — {p['title']}: {oc} câu trên lớp, {bt} câu BTVN. Phạm vi: {PHAM_VI[p['code']]}\n"
                    f"   Đích: {p['dich']}\n   Bài TH/VD (chỉ để biết kiến thức cần, không chép):\n" + "\n".join(bai))
    viec = {"id": "nb-0112-ch9-9c", "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.replace("{MAU}", MAU).replace("{PHIEU}", "\n".join(khoi))}
    (HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", viec["id"])


main()
