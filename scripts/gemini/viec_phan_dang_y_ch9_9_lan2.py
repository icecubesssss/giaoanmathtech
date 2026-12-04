#!/usr/bin/env python3
"""Sinh việc Gemini: PHÂN DẠNG LẠI LẦN 2 cả chương IX Hình 9 (Thầy 02/12/2026: "phân dạng lại toàn bộ chương").

Khác lần 1 (viec_phan_dang_y_ch9_9.py):
- danh mục theo khung 7 phiếu mới (P1 góc nội tiếp · P2 tứ giác nội tiếp + song song · P3 bốn điểm · P4 hai góc bằng
  nhau · P5 hệ thức tích bằng đồng dạng · P6 hệ thức có tiếp tuyến · P7 ôn), thêm mã IX-25 (hệ thức có tiếp tuyến);
- lần 1 gán "NGOAI" oan 242 ý (MA² = MB·MC, OA·OH = R² …) ⇒ siết luật NGOAI;
- chấm mức theo học sinh lớp C (luật 30/11).
Phạm vi: mọi câu của tab (snapshot + bổ sung Sở) + 5 câu GK1 mới (day/rows-moi.json). 38 câu Chủ đề 8 (tl-cd8-*)
Claude đã gán tay 02/12 (storage/preview/ch9-cd8-0212/phan-dang-lai-cd8.json) ⇒ không giao.

    .venv/bin/python scripts/danh_muc_dang_ch9_9.py --ghi
    .venv/bin/python scripts/gemini/viec_phan_dang_y_ch9_9_lan2.py [--thu]
    python3 scripts/gemini/tho.py --tien-to pd-y2-ch9-9- --song-song 4
    .venv/bin/python scripts/gom_phan_dang_y.py --chuong 09 --tien-to pd-y2-ch9-9- [--ghi]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from viec_phan_dang_y_ch6_9 import bang_danh_muc  # noqa: E402
from viec_phan_dang_y_ch9_9 import PROMPT as PROMPT_1, ghi_schema  # noqa: E402
from src.schema import ngan_hang_sheet as nhs  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
KHUNG = REPO / "config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json"
MOI = REPO / "outputs/ngan-hang-sheet/lop-9-hinh-hoc-chuong-09/day/rows-moi.json"
TIEN_TO = "pd-y2-ch9-9-"
CO_LO = 35
COT = ["de", "nguon", "band", "dang", "uu", "phieu", "phut", "thuc_te", "fmt", "muc_y", "bai", "note", "ma"]


def sua(s: str, cu: str, moi: str) -> str:
    assert cu in s, cu[:60]
    return s.replace(cu, moi)


PROMPT = PROMPT_1
PROMPT = sua(PROMPT, "KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.",
             "KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.\n\n"
             "Đây là LẦN PHÂN DẠNG THỨ HAI: lần trước bị chê làm ẩu (gán \"NGOAI\" bừa cho cả ý hệ thức có tiếp "
             "tuyến, mức lệch với độ khó thật). Đọc KỸ TOÀN BỘ đề từng câu, tự hình dung lời giải từng ý rồi mới gán mã.")
PROMPT = sua(PROMPT, "  · Chứng minh HỆ THỨC TÍCH / BÌNH PHƯƠNG (AB·AC = AE·AS, MA² = MB·MC, IA·IB = IC·ID, OH·OA = R²...) mà HS phải tự chọn cặp tam giác đồng dạng (g-g) (hoặc ghép qua tích trung gian) ⇒ IX-12. (Lưu ý: hệ thức OH·OA = R² thuần tam giác vuông chương IV/V không dùng góc nội tiếp/tứ giác nội tiếp thì ghi bien_the \"thuần Ch.V\" hoặc NGOAI nếu cả ý không dùng Ch.IX; nếu trong bài hình tổng hợp dùng đồng dạng từ góc nội tiếp/tứ giác nội tiếp thì IX-12.)",
             "  · Chứng minh HỆ THỨC TÍCH (AB·AC = AE·AS, IA·IB = IC·ID, AH·AD = AE·AC, AH² = AM·AB …) bằng tam giác đồng dạng / hệ thức lượng, trong hình KHÔNG dựa vào tiếp tuyến (hai đường cao, dây, đường kính, đường kính phụ AK) ⇒ IX-12.\n"
             "  · HỆ THỨC CÓ TIẾP TUYẾN: MA² = MB·MC (tiếp tuyến – cát tuyến), OH·OM = R², MH·MO = MA², ME·MF = MH·MO, AM·AN = AH·AO, CE·CB = CA² (CA tiếp tuyến) … — dù giải bằng đồng dạng hay hệ thức lượng trong tam giác vuông tạo bởi tiếp tuyến ⇒ IX-25. KHÔNG BAO GIỜ ghi NGOAI cho các hệ thức này (lớp 9C có hẳn Phiếu 6 dạy chúng).")
PROMPT = sua(PROMPT, "  · Chứng minh VUÔNG GÓC (vd OA ⊥ EF, đường cao/trực tâm) hoặc chứng minh TIẾP TUYẾN MỚI nhờ góc nội tiếp / tứ giác nội tiếp ⇒ IX-15.",
             "  · Chứng minh VUÔNG GÓC (vd OA ⊥ EF, đường cao/trực tâm, AD ⊥ BC từ trực tâm) hoặc chứng minh TIẾP TUYẾN MỚI nhờ góc nội tiếp / tứ giác nội tiếp ⇒ IX-15.")
PROMPT = sua(PROMPT, "- Chỉ được dùng mã trong \"Danh mục\" dưới đây.",
             "- Chỉ được dùng mã trong \"Danh mục\" dưới đây. \"NGOAI\" CHỈ dùng khi lời giải ý đó KHÔNG cần bất kỳ kiến thức "
             "nào của chương IX và cũng không phải hệ thức có tiếp tuyến (IX-25): vd tính cạnh/góc bằng tỉ số lượng giác, "
             "chứng minh MC là tiếp tuyến bằng hai tam giác bằng nhau (c.c.c/c.g.c), OM là phân giác / OM ⊥ AB thuần từ tính "
             "chất hai tiếp tuyến cắt nhau, độ dài cung, diện tích hình quạt. Phân vân giữa NGOAI và một mã IX thì chọn mã IX.")
PROMPT = sua(PROMPT, "- Mức chỉ là NB, TH, VD, VDC.",
             "- Mức chỉ là NB, TH, VD, VDC. Định nghĩa (luật 30/11 của Thầy, học sinh lớp C):\n"
             "  · NB: chỉ nhắc lại hoặc áp dụng TRỰC TIẾP đúng một kiến thức (định lí, định nghĩa) — một bước, không phối hợp.\n"
             "  · TH: phối hợp 2–3 bước quen thuộc theo đúng khuôn đã học (khuôn IV.2a, một cặp tam giác đồng dạng có sẵn góc).\n"
             "  · VD: phải tự tìm hướng: bắc cầu góc qua tứ giác nội tiếp, chọn cặp tam giác, ghép tích trung gian, nối thêm điểm.\n"
             "  · VDC: ý phân loại (thẳng hàng, đồng quy, cố định, cực trị, hệ thức tổng phức tạp).\n"
             "  Cột \"muc_cau\" là mức của CẢ CÂU trên tab và \"muc_y_cu\" là nhãn ý cũ — chỉ tham khảo, mức từng ý phải tự chấm.")


def cau_tat_ca():
    rows = list(nhs.load("lop-9", "hinh-hoc", 9)["rows"])
    co = {r["ma"] for r in rows}
    for v in json.loads(MOI.read_text()):
        r = dict(zip(COT, v))
        if r["ma"] not in co and not r["ma"].startswith("tl-cd8-"):
            rows.append(r)
    return rows


def main():
    dm = json.loads(KHUNG.read_text())["danh_muc_dang"]
    ghi_schema(dm)
    rows = cau_tat_ca()
    lo = [rows[i:i + CO_LO] for i in range(0, len(rows), CO_LO)]
    tom = PROMPT.replace("{DANH_MUC}", bang_danh_muc(dm))
    for k, chunk in enumerate(lo, 1):
        data = [{"ma": r["ma"], "de": r["de"], "nguon": r["nguon"], "bai_sgk": r.get("bai", ""),
                 "ghi_chu_tab": r.get("note", ""), "muc_cau": r.get("band", ""), "muc_y_cu": r.get("muc_y", "")}
                for r in chunk]
        vid = f"{TIEN_TO}{k:02d}"
        viec = {"id": vid, "model": "gemini-4-hydrogen-medium",
                "prompt": tom.replace("{SO}", str(len(data))) + json.dumps(data, ensure_ascii=False, indent=1) + "\n",
                "files": [], "schema": "scripts/gemini/schema/phan-dang-y-ch9.json", "timeout": "1200s",
                "meta": {"loai": "phan-dang-y", "chuong": "lop-9-hinh-hoc-09", "lan": 2, "ma": [r["ma"] for r in chunk]}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        if "--thu" not in sys.argv:
            out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print(vid, len(data), "câu", len(viec["prompt"]), "kí tự")
    print(len(rows), "câu,", len(lo), "việc")


if __name__ == "__main__":
    main()
