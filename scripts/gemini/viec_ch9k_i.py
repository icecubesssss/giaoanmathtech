#!/usr/bin/env python3
"""Sinh việc Gemini cho khung phiếu 9.8 (mã tạm I) ch.IX hình 9C — đợt KHUNG 30/11/2026.

Việc: giải ĐỘC LẬP các bài trong khung, CẤM góc tạo bởi tiếp tuyến và dây cung, ước mức + phút HS lớp C.
Chạy: python3 scripts/gemini/viec_ch9k_i.py && python3 scripts/gemini/tho.py --mot ch9k-i-giai
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "storage" / "gemini" / "hang-doi" / "ch9k-i-giai.json"

BAI = [
    ("NB1", "Từ điểm A nằm ngoài đường tròn (O; R) vẽ hai tiếp tuyến AB, AC (B, C là tiếp điểm). Gọi H là giao điểm của OA và BC. Tia AO cắt (O) tại M và N (M nằm giữa A và N). Góc nào bằng 90° và vì sao: góc ABO, góc MBN, góc AHB, góc BAC?"),
    ("VD1", "Cho nửa đường tròn (O; R) đường kính BC. Vẽ tiếp tuyến Bx của nửa đường tròn, A là điểm thuộc nửa đường tròn sao cho AB < AC. Tia CA cắt Bx tại E. Chứng minh CA.CE = 4R²."),
    ("LT1-B2", "Cho đường tròn (O; R) đường kính AB, lấy điểm M trên đường tròn (M khác A, B), tiếp tuyến tại A và M cắt nhau tại C. Qua O kẻ đường thẳng vuông góc với dây MB cắt tia CM tại D, OD cắt MB tại H. Chứng minh OH.OD = R²."),
    ("VD2", "Cho đường tròn (O; R) và điểm M nằm ngoài đường tròn. Qua M kẻ hai tiếp tuyến MA, MB (A, B là tiếp điểm). Kẻ đường kính AD. Đoạn thẳng MD cắt đường tròn tại C khác D. Chứng minh MA² = MC.MD và tam giác MBD đồng dạng tam giác MCB."),
    ("LT1-B3", "Cho đường tròn (O; R) đường kính AB. Trên đường tròn lấy điểm M (MA < MB). Tiếp tuyến tại M cắt tiếp tuyến tại A và tại B lần lượt ở C và D. Đường thẳng BM cắt tia AC tại E; kẻ MH vuông góc AB tại H. Chứng minh OC song song MB và ME.MB = AH.AB."),
    ("LT2-dich", "Cho (O; R) và điểm H cố định nằm ngoài đường tròn. Qua H kẻ đường thẳng d vuông góc với OH. Từ điểm M trên d (M khác H) kẻ tiếp tuyến MA, MB với (O) (A, B là tiếp điểm). Gọi I, K lần lượt là giao điểm của AB với OM, OH. a) Chứng minh 4 điểm M, H, O, A cùng thuộc một đường tròn. b) Chứng minh tam giác OIA đồng dạng tam giác OAM và OH.OK = R²."),
    ("BTVN-1", "Cho đường tròn (O; R) và điểm M cố định nằm ngoài đường tròn. Từ M kẻ các tiếp tuyến MA, MB tới (O) (A, B là tiếp điểm). a) Chứng minh bốn điểm M, A, O, B cùng thuộc một đường tròn. b) Gọi giao điểm của MO và AB là H. Chứng minh MO vuông góc AB và OH.OM = R²."),
    ("BTVN-2", "Cho tam giác ABC nhọn không cân (AB < AC) nội tiếp (O). Đường thẳng qua O vuông góc với BC tại M cắt cung BC lớn, cung BC nhỏ lần lượt tại S và K. Gọi D là giao điểm của AK và BC. Chứng minh KB² = KD.KA."),
    ("DP-1", "Cho đường tròn tâm O đường kính AB. Lấy C thuộc (O) sao cho AC > BC. Đường thẳng d là tiếp tuyến của (O) tại A. Tiếp tuyến của (O) tại C cắt d tại D. Kẻ đường kính CF. Gọi E là giao của DF với (O) (E khác F), H là giao điểm của DO và AC. Chứng minh DE.DF = DC² và góc HEF = góc DOC."),
    ("DP-2", "Cho nửa đường tròn (O), đường kính AB. Trên nửa đường tròn lấy D (khác A, B). Tiếp tuyến tại A và D cắt nhau ở C. Tia BC cắt nửa đường tròn tại E. Chứng minh CE.CB = CA² và góc CDE = góc CBD."),
]

PROMPT = """Bạn là giáo viên Toán THCS Việt Nam, soát học liệu hình học lớp 9 (SGK Kết nối tri thức).
HS lớp C (trung bình yếu). Đã học: tiếp tuyến vuông góc bán kính tại tiếp điểm, hai tiếp tuyến cắt nhau (chương V); góc nội tiếp, góc nội tiếp chắn nửa đường tròn bằng 90°, hai góc nội tiếp cùng chắn một cung (Bài 27); đường tròn ngoại tiếp tam giác vuông (Bài 28); tứ giác nội tiếp, tổng hai góc đối 180° (Bài 29); tam giác đồng dạng g.g và c.g.c, tính chất đường trung trực, hai góc cùng phụ, Pythagore (lớp 7-8).
CẤM dùng: góc tạo bởi tia tiếp tuyến và dây cung (SGK KNTT không có), phương tích, hệ thức lượng dùng thẳng (b² = a.b' phải chứng minh bằng tam giác đồng dạng), định lí "đường kính vuông góc dây thì qua trung điểm" (phải đi qua tam giác cân).

Với TỪNG bài dưới đây, GIẢI ĐỘC LẬP:
- Lời giải ngắn theo nhịp đi thi, mỗi bước có lý do ngắn. Mỗi cặp tam giác đồng dạng ghi rõ hai cặp góc (hoặc tỉ số + góc xen giữa) và lý do từng cặp.
- Nói rõ bài có NÉ ĐƯỢC góc tạo bởi tiếp tuyến và dây cung không; nếu cách thông thường dùng nó thì đưa cách né.
- Chỉ ra chỗ PHỤ THUỘC THỨ TỰ ĐIỂM trên hình và bài có thiếu giả thiết không.
- Mức NB / TH / VD theo HS lớp C; ước phút HS lớp C làm (không tính vẽ hình); vừa sức lớp C không (có/không, vì sao).
- Lỗi đề nếu có.

Bài:
{bai}

Trả về DUY NHẤT một JSON: {{"bai":[{{"ma":"...","dap_an":"...","loi_giai":"...","ne_goc_tiep_tuyen_day":"...","phu_thuoc_hinh":"...","muc":"NB|TH|VD","phut_hs_c":number,"vua_suc_lop_c":"...","loi_de":"... hoặc rỗng"}}],"nhan_xet_chung":"..."}}
"""


def main():
    bai = "\n".join(f"[{m}] {t}" for m, t in BAI)
    viec = {
        "id": "ch9k-i-giai",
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
