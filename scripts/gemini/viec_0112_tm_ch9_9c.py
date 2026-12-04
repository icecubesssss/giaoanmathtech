#!/usr/bin/env python3
"""Giao Gemini: chữ cấp chương cho thuyết minh ch.IX 9C bản luật 30/11 (01/12/2026). Claude chốt khung, Gemini viết.

Kết quả soát xong lưu storage/gemini/ch9-9c-0112/chu-tm.json (scripts/tm_ch9_9c_luat_30_11.py đọc).
  .venv/bin/python scripts/gemini/viec_0112_tm_ch9_9c.py   →   python3 scripts/gemini/tho.py --mot tm-0112-ch9-9c
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/chu-tm-0112-ch9.json"
CU = REPO / "storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/thuyet-minh.json"
TM = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/thuyet-minh.json"

KHOI = {
    "lythuyet": "4 mục. Giữ nguyên nội dung 3 mục đầu của bản cũ (Bài 27, 28, 29 đúng lời SGK). Mục 4 viết lại: cách trình bày "
                "dùng cả chương ($\\triangle ABC$ vuông tại $A$ nên $A$, $B$, $C$ cùng thuộc đường tròn đường kính $BC$); phiếu 1 chưa "
                "dùng tứ giác nội tiếp; không dạy góc tạo bởi tiếp tuyến và dây cung, góc ngoài của tứ giác nội tiếp (SGK không có).",
    "vidu": "3 mục. (1) Ví dụ là nơi duy nhất có điền khuyết và bài giải mẫu trình bày như đi thi; bài tập và BTVN chỉ có đề. "
            "(2) Mỗi phiếu có ví dụ mẫu cho dạng vận dụng, đặt ngay trước nhóm bài vận dụng; ví dụ thông hiểu chỉ khi gặp cách làm mới. "
            "(3) Ví dụ khác đề, khác cấu hình với mọi bài trong chương (mỗi câu một đề gốc).",
    "dang_vd": "7 mục, mỗi mục một phiếu, mở đầu \\textbf{Phiếu N:}. Phiếu 1 tính góc nội tiếp qua góc ở tâm, bán kính đường tròn "
               "ngoại tiếp hình chữ nhật; phiếu 2 tia phân giác và hai góc bằng nhau khi biết tứ giác nội tiếp; phiếu 3 bốn điểm cùng "
               "thuộc một đường tròn (HS tự tìm góc vuông); phiếu 4 tia phân giác, hai góc bằng nhau bằng góc nội tiếp cùng chắn cung "
               "của đường tròn phụ; phiếu 5 hệ thức tích qua tam giác đồng dạng có đường kính; phiếu 6 hệ thức tích có tiếp tuyến "
               "($R^2$, bình phương đoạn tiếp tuyến); phiếu 7 ý b đề thi vào 10 (tia phân giác) ở BTVN, trên lớp chỉ ý a và ý TH.",
    "loisai": "6 mục. Giữ 5 mục đầu bản cũ (nhầm góc nội tiếp với góc ở tâm; không gọi tên đường kính; sai thứ tự đỉnh đồng dạng; "
              "thiếu cát tuyến khi nói đồng vị, so le trong; coi hai góc đối bằng nhau). Mục 6 viết lại: dùng tứ giác nội tiếp ở "
              "phiếu 1, dùng góc tạo bởi tiếp tuyến và dây cung (SGK KNTT không có).",
    "kienthuc_nb": "7 mục, mỗi mục một phiếu, mở đầu \\textbf{Phiếu N:}. NB là câu ôn kiến thức đứng riêng, không phải bước của bài sau. "
                   "Phiếu 1 nhận dạng góc nội tiếp, góc chắn nửa đường tròn, tâm và bán kính đường tròn ngoại tiếp tam giác vuông; "
                   "phiếu 2 nhận biết tứ giác nội tiếp, tính góc đối $180^\\circ-\\alpha$, vị trí hai góc trên hình; phiếu 3 đọc hình "
                   "gọi đường kính của đường tròn qua bốn điểm, hình chữ nhật nội tiếp; phiếu 4 chọn góc nội tiếp cùng chắn một cung "
                   "trên hình; phiếu 5 góc chắn nửa đường tròn, số đo góc nội tiếp theo cung, góc của tứ giác nội tiếp; phiếu 6 tiếp "
                   "tuyến vuông góc bán kính, góc chắn nửa đường tròn; phiếu 7 tính góc của tứ giác nội tiếp.",
}

P = r'''Bạn viết chữ cho THUYẾT MINH chương IX Hình học lớp 9C (SGK Kết nối tri thức, Bài 27–29). KHÔNG chạy lệnh, KHÔNG mở file. Người đọc là giáo viên.

## Luật chữ
- Câu mô tả NỘI DUNG dạy, ngắn, đúng ngữ pháp. CẤM: "khuôn", "kĩ thuật", "quy trình", "ăn chắc", "chặng", "bổ đề", "bắc cầu", "mảng", "Câu IV", "TGN", "ĐT", "đk", "HCN", "⇒", dấu chấm than, chữ IN HOA nhấn mạnh, xưng hô, tên trường, mã dạng.
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\backsim$. JSON hợp lệ (gạch chéo nhân đôi). Escape \& ngoài $…$.
- Mỗi mục 1–2 câu (tối đa 55 từ), mở đầu bằng \textbf{…:}. Đúng số mục trong khung.

## Bản cũ (để giữ nguyên chỗ khung bảo giữ)
{CU}

## Khung các khối cần viết
{KHOI}

## Danh sách dòng thuyết minh mới (để hiểu nội dung từng phiếu, KHÔNG viết lại)
{DONG}

## Đầu ra: JSON {"lythuyet": [...], "vidu": [...], "dang_vd": [...], "loisai": [...], "kienthuc_nb": [...], "ghi_chu": ""}.
'''


def main():
    arr = {"type": "array", "items": {"type": "string"}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": [*KHOI, "ghi_chu"],
                                  "properties": {**{k: arr for k in KHOI}, "ghi_chu": {"type": "string"}}},
                                 ensure_ascii=False, indent=1))
    cu = json.loads(CU.read_text(encoding="utf-8"))
    tm = json.loads(TM.read_text(encoding="utf-8"))
    cu_txt = "\n".join(f"- {k}:\n" + "\n".join(f"   · {x}" for x in cu[k]) for k in ("lythuyet", "loisai"))
    dong = []
    for p in tm["phieu"]:
        dong.append(f"- {p['title']} · đích: {p['dich']}")
        dong += [f"   · [{r['band']}] {r['dang']} (ví dụ {r['vidu']}, trên lớp {r['onclass']}, BTVN {r['btvn']})" for r in p["rows"]]
    viec = {"id": "tm-0112-ch9-9c", "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.replace("{CU}", cu_txt).replace("{KHOI}", "\n".join(f"- {k}: {v}" for k, v in KHOI.items()))
                       .replace("{DONG}", "\n".join(dong))}
    (HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", viec["id"])


main()
