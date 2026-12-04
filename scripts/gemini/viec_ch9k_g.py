#!/usr/bin/env python3
"""Sinh việc Gemini cho khung phiếu G (9.6) ch.IX hình 9C — đợt KHUNG 30/11/2026.

Việc: giải ĐỘC LẬP các bài trong khung đề xuất, căn cứ SGK KNTT, ước mức và phút HS lớp C.
Chạy: python3 scripts/gemini/viec_ch9k_g.py && python3 scripts/gemini/tho.py --mot ch9k-g-giai
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "storage" / "gemini" / "hang-doi" / "ch9k-g-giai.json"

BAI = [
    ("NB1", "Cho tam giác ABC có AB < AC, nội tiếp đường tròn (O). Các đường cao AD, BE cắt nhau tại H. Biết tứ giác ABDE nội tiếp. Góc nào sau đây bằng góc BED? A. BAE  B. BAD  C. ABE  D. BCA"),
    ("NB2", "Cho tam giác ABC nhọn có AB < BC, nội tiếp đường tròn (O). Kẻ đường kính BK của đường tròn (O) cắt cạnh AC tại Q. Góc nào sau đây bằng góc BAC? A. KBC  B. BQC  C. BKC  D. ACK"),
    ("VD1", "Cho tam giác ABC vuông tại A. Đường tròn tâm O đường kính AC cắt cạnh BC tại D (D khác C). Kẻ AE vuông góc với OB tại E. a) Chứng minh bốn điểm A, B, D, E cùng thuộc một đường tròn. b) Chứng minh góc EAD = góc EBD."),
    ("LT1-B2", "Cho nửa đường tròn tâm O, đường kính AB. Lấy điểm C thuộc nửa đường tròn sao cho CA < CB và điểm D thuộc đoạn OA (D khác O và A). Đường thẳng qua C vuông góc với CD cắt tiếp tuyến của nửa đường tròn tại B ở F. Chứng minh góc CFD = góc CBA."),
    ("VD2", "Cho tam giác ABC vuông tại A (AB > AC). Trên cạnh AC lấy điểm M (khác A và C). Đường tròn đường kính MC cắt BC tại E và cắt đường thẳng BM tại D (E khác C, D khác M). a) Chứng minh tứ giác ABCD nội tiếp. b) Chứng minh góc ABD = góc MED."),
    ("LT1-B3", "Cho đường tròn (O) có hai đường kính AB và CD vuông góc với nhau tại O. Trên tia đối của tia CA lấy điểm M (M khác C). Kẻ CH vuông góc với BM tại H. a) Chứng minh tứ giác BOCH nội tiếp. b) Chứng minh HO là tia phân giác của góc BHC."),
    ("LT2-B4", "Cho tứ giác ABCD nội tiếp đường tròn (O), đường kính AD (điểm B thuộc cung nhỏ AC). Gọi H là giao điểm của AC và BD; kẻ HK vuông góc với AD tại K. a) Chứng minh tứ giác ABHK nội tiếp. b) Chứng minh BD là tia phân giác của góc CBK."),
    ("BTVN-NB1", "Cho tam giác ABC nhọn (AB < AC) nội tiếp đường tròn (O). Hai đường cao BE và CF cắt nhau tại H. Biết bốn điểm A, F, H, E cùng thuộc đường tròn đường kính AH. Góc nào sau đây bằng góc AEF? A. AFE  B. AHE  C. BHF  D. AHF"),
    ("BTVN-NB2", "Cho điểm I nằm ngoài đường tròn (O). Qua I kẻ hai đường thẳng lần lượt cắt (O) tại bốn điểm A, B và C, D sao cho A nằm giữa B và I, C nằm giữa D và I. Chứng minh góc IBD = góc ICA."),
    ("BTVN-3", "Cho tam giác ABC nhọn, nội tiếp đường tròn (O) và có đường cao AD. Tiếp tuyến tại điểm A của đường tròn (O) cắt đường thẳng BC tại điểm E. Gọi M là chân đường vuông góc hạ từ điểm O đến đường thẳng BC. a) Chứng minh tứ giác AOME nội tiếp đường tròn. b) Kẻ đường cao AH của tam giác OAE. Chứng minh góc OAM = góc HAD."),
]

PROMPT = """Bạn là giáo viên Toán THCS Việt Nam, soát học liệu hình học lớp 9 (SGK Kết nối tri thức, chương IX: góc nội tiếp, đường tròn ngoại tiếp tam giác vuông, tứ giác nội tiếp).
HS lớp C (trung bình yếu). Đã học: góc nội tiếp (Bài 27), đường tròn ngoại tiếp tam giác vuông (Bài 28), tứ giác nội tiếp và tổng hai góc đối 180° (Bài 29), tiếp tuyến vuông góc bán kính (chương V), kiến thức lớp 7-8.
CHƯA học (CẤM dùng): góc tạo bởi tiếp tuyến và dây cung, tam giác đồng dạng để chứng minh hệ thức tích trong chương IX (vẫn được dùng đồng dạng lớp 8 nếu thật cần nhưng ghi rõ), phương tích.

Với TỪNG bài dưới đây, hãy GIẢI ĐỘC LẬP:
- Lời giải ngắn theo nhịp đi thi, mỗi bước có lý do ngắn (tên định lí SGK hoặc giả thiết). Nêu rõ "xét đường tròn nào" khi nói cùng chắn cung.
- Chỉ ra mọi chỗ PHỤ THUỘC THỨ TỰ ĐIỂM trên hình (tia nằm giữa, điểm nằm trên đoạn hay phần kéo dài) và bài có cần giả thiết thêm không.
- Đáp án trắc nghiệm (nếu có) và kiểm tra các phương án nhiễu có phương án nào cũng đúng không.
- Mức: NB / TH / VD theo HS lớp C; ước phút HS lớp C làm (không tính vẽ hình).
- Lỗi đề nếu có (thiếu giả thiết, đề sai, hai cách hiểu).

Bài:
{bai}

Trả về DUY NHẤT một JSON: {{"bai":[{{"ma":"...","dap_an":"...","loi_giai":"...","phu_thuoc_hinh":"...","muc":"NB|TH|VD","phut_hs_c":number,"loi_de":"... hoặc rỗng"}}],"nhan_xet_chung":"..."}}
"""


def main():
    bai = "\n".join(f"[{m}] {t}" for m, t in BAI)
    viec = {
        "id": "ch9k-g-giai",
        "model": "gemini-4-hydrogen-medium",
        "prompt": PROMPT.format(bai=bai),
        "files": [],
        "timeout": "900s",
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(viec, ensure_ascii=False, indent=2), encoding="utf-8")
    print("đã ghi", OUT)


if __name__ == "__main__":
    main()
