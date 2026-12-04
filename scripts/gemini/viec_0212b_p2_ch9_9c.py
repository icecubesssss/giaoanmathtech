#!/usr/bin/env python3
"""Sửa phiếu 2 ch.IX 9C theo Thầy (02/12/2026, sau báo cáo bản 1):
bỏ dấu hiệu đảo, bỏ bài PT ẩn x, thêm phần SONG SONG (chuyển từ P4), dồn thẻ lên trang 1.
Phần chữ mới giao Gemini; các mục tái dùng (P4 bản chụp, P2 bản 01/12) đã soát toán, không qua Gemini.

  .venv/bin/python scripts/gemini/viec_0212b_p2_ch9_9c.py
  python3 scripts/gemini/tho.py --mot sua-0212b-p2-ch9-9c
  .venv/bin/python scripts/dung_phieu_2_ch9_9c_0212.py --ghi
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ID = "sua-0212b-p2-ch9-9c"
SCHEMA = REPO / "scripts/gemini/schema/phieu-p2-ch9-0212b.json"

P = r'''Bạn viết CHỮ bổ sung cho phiếu Hình học lớp 9 (lớp HỌC SINH YẾU, SGK KNTT, Bài 29 Tứ giác nội tiếp). KHÔNG chạy lệnh, KHÔNG mở file. Thầy dặn: trình bày GỌN như tài liệu Chủ đề 8, ít chữ.

Phiếu nay gồm: (1) tính góc của tứ giác nội tiếp bằng định lí THUẬN (tổng hai góc đối bằng $180^\circ$, góc ngoài bằng góc trong đối diện); (2) chứng minh hai đường thẳng song song (cùng vuông góc với đường thẳng thứ ba; hoặc bắc cầu góc qua tứ giác nội tiếp / góc nội tiếp để có cặp góc đồng vị, so le trong bằng nhau). TUYỆT ĐỐI không nhắc dấu hiệu "tổng hai góc đối bằng $180^\circ$ thì nội tiếp" (SGK không có).

## Viết
1. "the_song_song": thẻ "DẠNG 2. Chứng minh hai đường thẳng song song", mở bằng "\nhanly{Phương pháp giải.}[[br]]" rồi đúng 2 gạch đầu dòng "$\bullet$\; …" THẬT NGẮN (mỗi dòng ≤ 25 chữ):
   - Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba (vuông góc lấy từ góc nội tiếp chắn nửa đường tròn, đường cao, tính chất hai tiếp tuyến cắt nhau).
   - Một cặp góc đồng vị (hoặc so le trong) bằng nhau, tìm bằng cách bắc cầu qua hai góc nội tiếp cùng chắn một cung (trong tứ giác nội tiếp hoặc trong $(O)$).
2. "the_tinh_goc": thẻ "DẠNG 1. Tính số đo góc": "\nhanly{Phương pháp giải.}[[br]]" + 2 gạch đầu dòng ngắn: lấy $180^\circ$ trừ góc đối; góc ngoài tại một đỉnh bằng góc trong ở đỉnh đối diện (cùng bù với góc trong tại đỉnh đó). Có thể thêm dòng 3: hai cạnh đối kéo dài cắt nhau thì xét thêm tổng ba góc của tam giác (KHÔNG nhắc đặt ẩn $x$).
3. Hai câu NB trắc nghiệm tự soạn (ôn kiến thức tổng quát, tự đủ, không hình):
   - "Bài 8.": dấu hiệu song song lớp 7: đường thẳng $c$ cắt hai đường thẳng phân biệt $a$, $b$; điều kiện nào đủ để $a \parallel b$? Đúng: "Có một cặp góc đồng vị bằng nhau". Nhiễu: "Có một cặp góc kề bù", "Có một cặp góc đối đỉnh bằng nhau", "Có một cặp góc trong cùng phía bằng nhau". Đáp án đặt ở vị trí C.
   - "Bài 9.": hai góc nội tiếp cùng chắn một cung (trong một đường tròn) thì: Đúng "bằng nhau"; nhiễu "bù nhau", "phụ nhau", "góc này gấp đôi góc kia". Đáp án đặt ở vị trí B.
   Mỗi câu: "statement" mở đầu "[NB] ", là câu hỏi (không ghi A–D trong statement); "options" 4 chuỗi; "answer" chữ cái; "solution" 1–2 dòng, căn cứ trước, dòng cuối "Vậy chọn X."
4. "dich": "\textbf{Đích của buổi học:} Bài 12 — …" (biết tứ giác $AHMC$ nội tiếp, chứng minh $HM \parallel BK$ bằng bắc cầu góc).
5. "gv": ghi chú GV ngắn (2–3 câu, có số phút): "concept" (≈7 phút: thẻ 1 định nghĩa, định lí tổng hai góc đối, nhận xét góc ngoài; Dạng 1 tính góc; Dạng 2 song song), "practice1" (≈20 phút, Bài 1–9 trắc nghiệm chữa miệng; Bài 6–9 ôn công cụ chứng minh song song), "practice2" (Ví dụ 1 mẫu cho Bài 10 tính góc, Ví dụ 2 mẫu cho Bài 11 song song do cùng vuông góc, Ví dụ 3 mẫu bắc cầu góc cho Bài 12; HS tự vẽ hình vào vở, tự làm, không gợi ý), "reflection" (sơ đồ tư duy 2 phút; BTVN Bài 13–18 phiếu riêng khoảng 40 phút; Bài 17, 18 HS tự vẽ hình).

Văn phong: không văn nói, không "Do đó", "Suy ra", "Mặt khác"; LaTeX $\widehat{ABC}$, $90^\circ$, $\parallel$, $\perp$; JSON hợp lệ (gạch chéo ngược nhân đôi).

## Đầu ra JSON
{"the_tinh_goc":"…","the_song_song":"…","bai":[{"label":"Bài 8.","statement":"…","options":[…],"answer":"C","solution":"…"},{"label":"Bài 9.",…}],"dich":"…","gv":{"concept":"…","practice1":"…","practice2":"…","reflection":"…"},"ghi_chu":""}
'''


def main():
    s = {"type": "string"}
    SCHEMA.write_text(json.dumps({
        "type": "object", "required": ["the_tinh_goc", "the_song_song", "bai", "dich", "gv", "ghi_chu"],
        "properties": {"the_tinh_goc": s, "the_song_song": s, "dich": s, "ghi_chu": s,
                       "bai": {"type": "array", "items": {"type": "object", "required": ["label", "statement", "options", "answer", "solution"],
                                                          "properties": {"label": s, "statement": s, "answer": s, "solution": s,
                                                                         "options": {"type": "array", "items": s}}}},
                       "gv": {"type": "object", "required": ["concept", "practice1", "practice2", "reflection"],
                              "properties": {k: s for k in ("concept", "practice1", "practice2", "reflection")}}}},
        ensure_ascii=False, indent=1), encoding="utf-8")
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Đã ghi việc", ID)


if __name__ == "__main__":
    main()
