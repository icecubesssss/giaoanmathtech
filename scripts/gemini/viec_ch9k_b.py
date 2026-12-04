#!/usr/bin/env python3
"""Sinh việc Gemini cho khung phiếu B (9.5, bốn điểm cùng thuộc một đường tròn) ch.IX hình 9C — đợt KHUNG 30/11/2026.

Việc: giải ĐỘC LẬP các bài trong khung đề xuất, căn cứ SGK KNTT, ước mức và phút HS lớp C, soi trùng cấu hình.
Chạy: python3 scripts/gemini/viec_ch9k_b.py && python3 scripts/gemini/tho.py --mot ch9k-b-giai
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "storage" / "gemini" / "hang-doi" / "ch9k-b-giai.json"

BAI = [
    ("LT1-B1", "Khẳng định sau Đúng hay Sai? Nếu hai hình chữ nhật ABCD và AECF có chung đường chéo AC thì sáu đỉnh A, B, C, D, E, F cùng nằm trên một đường tròn đường kính AC. Nêu vị trí tâm đường tròn đó."),
    ("LT1-B2", "Cho đường tròn (O; R) và điểm A nằm ngoài đường tròn. Từ A vẽ hai tiếp tuyến AB và AC của (O) (B, C là hai tiếp điểm). Bốn điểm A, B, C, O cùng thuộc đường tròn có đường kính là đoạn nào? A. BC  B. AB  C. AO  D. AC"),
    ("LT1-B3", "Cho tam giác ABC nhọn nội tiếp đường tròn (O). Lấy điểm P bất kỳ trên cung nhỏ AC. Gọi D và E theo thứ tự là chân đường vuông góc kẻ từ P đến các đường thẳng AC và BC. Tứ giác PDEC nội tiếp đường tròn có đường kính là đoạn nào? A. PE  B. DC  C. PC  D. DE"),
    ("VD1", "Cho đường tròn (O; R) và điểm A nằm ngoài đường tròn. Qua A kẻ đường thẳng (d) vuông góc với OA. Lấy điểm M bất kì trên (d). Kẻ tiếp tuyến MB với đường tròn (O) (B là tiếp điểm). Chứng minh bốn điểm A, M, O, B cùng thuộc một đường tròn."),
    ("LT1-B4", "Cho đường tròn (O) và một điểm A nằm ngoài đường tròn. Từ A kẻ tiếp tuyến AB với (O) (B là tiếp điểm) và kẻ đường kính BC. Trên đoạn CO lấy điểm I (I khác O, C). Đường thẳng IA cắt (O) tại hai điểm D và E (D nằm giữa A và E). Gọi H là trung điểm của DE. Chứng minh tứ giác ABOH là tứ giác nội tiếp. (Lưu ý: SGK KNTT không có định lí 'đường kính đi qua trung điểm dây thì vuông góc dây' — phải đi qua tam giác cân ODE.)"),
    ("LT2-B5", "Cho tam giác ABC vuông tại A (AB < AC). Gọi O là trung điểm của cạnh BC, vẽ các đường thẳng a và b sao cho a vuông góc BC tại B, b vuông góc BC tại C. Đường thẳng c vuông góc OA tại A cắt các đường thẳng a và b lần lượt tại M và N. Chứng minh các điểm A, C, O, N cùng thuộc một đường tròn, chỉ rõ tâm K và bán kính của đường tròn này."),
    ("VD2", "Cho nửa đường tròn (O; R), đường kính AB và điểm M là trung điểm của đoạn OA. Đường thẳng qua M vuông góc với AB cắt nửa đường tròn tại C. Lấy điểm I bất kì thuộc đoạn MC. Tia AI cắt nửa đường tròn tại điểm thứ hai D. Chứng minh bốn điểm B, D, I, M cùng thuộc một đường tròn."),
    ("LT2-B6", "Cho đường tròn (O; R), hai đường kính AB và CD vuông góc với nhau. Điểm M bất kì trên cung nhỏ BC (M khác B và C). Tia CM cắt tia AB ở S, MD cắt AB ở F. Chứng minh tứ giác OCMF nội tiếp."),
    ("BTVN-B7", "Cho tứ giác ABCD có góc A = góc C = 90°. Giải thích vì sao bốn đỉnh của tứ giác ABCD cùng nằm trên một đường tròn có tâm là trung điểm O của đoạn BD."),
    ("BTVN-B8", "Cho tứ giác ABCD, biết rằng các đường trung trực của ba đoạn thẳng AB, AC, AD đồng quy tại một điểm. Giải thích vì sao ABCD là tứ giác nội tiếp."),
    ("BTVN-B9", "Cho tam giác ABC nội tiếp đường tròn (O). Gọi N, P lần lượt là trung điểm của các cạnh CA, AB (O không nằm trên hai cạnh đó). Chứng minh tứ giác ANOP là tứ giác nội tiếp."),
    ("BTVN-B10", "Cho nửa đường tròn (O; R) có đường kính AB. Lấy điểm C trên nửa đường tròn sao cho AC > BC. Kẻ OH vuông góc AC tại H. Tia OH cắt tiếp tuyến Ax của nửa đường tròn tại điểm D. Gọi E là giao điểm của BD với nửa đường tròn (E khác B). Chứng minh bốn điểm A, D, E, H cùng thuộc một đường tròn."),
]

PROMPT = """Bạn là giáo viên Toán THCS Việt Nam, soát học liệu hình học lớp 9 (SGK Kết nối tri thức, chương IX).
HS lớp C (trung bình yếu). Buổi này dạy "chứng minh bốn điểm cùng thuộc một đường tròn / tứ giác nội tiếp" bằng HAI GÓC VUÔNG CÙNG NHÌN MỘT ĐOẠN (hai tam giác vuông chung cạnh huyền).
Đã học: góc nội tiếp, góc nội tiếp chắn nửa đường tròn là góc vuông (Bài 27), đường tròn ngoại tiếp tam giác vuông có tâm là trung điểm cạnh huyền (Bài 28), tứ giác nội tiếp, định nghĩa, tổng hai góc đối 180° (Bài 29), đường tròn ngoại tiếp hình chữ nhật, tiếp tuyến vuông góc bán kính tại tiếp điểm (chương V), tam giác cân, trung trực (lớp 7).
CẤM dùng: dấu hiệu đảo "tứ giác có tổng hai góc đối 180° thì nội tiếp" (SGK KNTT không có), "đường kính đi qua trung điểm dây thì vuông góc dây" (KNTT không có, phải qua tam giác cân), góc tạo bởi tiếp tuyến và dây cung.

Với TỪNG bài dưới đây, hãy GIẢI ĐỘC LẬP:
- Lời giải ngắn theo nhịp đi thi: mỗi góc vuông nêu lý do ngắn (giả thiết / tiếp tuyến / góc nội tiếp chắn nửa đường tròn / tam giác cân), rồi "… cùng thuộc đường tròn đường kính …", rồi "Vậy …".
- Chỉ ra mọi chỗ PHỤ THUỘC THỨ TỰ ĐIỂM (điểm nằm giữa, nằm trên đoạn hay phần kéo dài, góc kề bù) và bài có thiếu giả thiết không.
- Đáp án trắc nghiệm/Đúng-Sai và kiểm tra các phương án nhiễu có phương án nào cũng đúng không.
- Mức: NB / TH / VD theo HS lớp C; ước phút HS lớp C làm (không tính vẽ hình).
- Lỗi đề nếu có.
Cuối cùng, nhận xét: có hai bài nào CÙNG CẤU HÌNH (chỉ đổi tên điểm) không.

Bài:
{bai}

Trả về DUY NHẤT một JSON: {{"bai":[{{"ma":"...","dap_an":"...","loi_giai":"...","phu_thuoc_hinh":"...","muc":"NB|TH|VD","phut_hs_c":number,"loi_de":"... hoặc rỗng"}}],"trung_cau_hinh":"...","nhan_xet_chung":"..."}}
"""


def main():
    bai = "\n".join(f"[{m}] {t}" for m, t in BAI)
    viec = {
        "id": "ch9k-b-giai",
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
